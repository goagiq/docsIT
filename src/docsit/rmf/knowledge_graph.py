"""
Knowledge Graph Engine for ARMS with Neo4j integration.

This module provides comprehensive knowledge graph capabilities for:
- Requirement relationship mapping
- Stakeholder and system component tracking
- Requirement evolution and versioning
- Conflict and dependency detection
- Real-time requirement tracking
"""

import logging
from datetime import datetime
from typing import Dict, List, Optional, Set, Tuple, Any
from neo4j import GraphDatabase, Driver, Session
from neo4j.exceptions import ServiceUnavailable, AuthError

from .models import (
    Requirement, SecurityCategorization, SecurityControl,
    RiskAssessment, AuthorizationStatus, Stakeholder
)

logger = logging.getLogger(__name__)


class KnowledgeGraphEngine:
    """Neo4j-based knowledge graph engine for requirement management."""
    
    def __init__(self, uri: str = "bolt://localhost:7687", 
                 user: str = "neo4j", password: str = "arms12345"):
        """Initialize the knowledge graph engine."""
        self.uri = uri
        self.user = user
        self.password = password
        self.driver: Optional[Driver] = None
        
        # Node labels and relationship types
        self.labels = {
            "requirement": "Requirement",
            "stakeholder": "Stakeholder", 
            "system": "System",
            "security_control": "SecurityControl",
            "risk_assessment": "RiskAssessment",
            "operational_context": "OperationalContext"
        }
        
        self.relationships = {
            "depends_on": "DEPENDS_ON",
            "conflicts_with": "CONFLICTS_WITH",
            "implements": "IMPLEMENTS",
            "assesses": "ASSESSES",
            "stakeholder_of": "STAKEHOLDER_OF",
            "part_of": "PART_OF",
            "triggers": "TRIGGERS",
            "evolves_from": "EVOLVES_FROM"
        }
        
        self._connect()
        self._create_constraints()
    
    def _connect(self):
        """Establish connection to Neo4j database."""
        try:
            self.driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))
            # Test connection
            with self.driver.session() as session:
                session.run("RETURN 1")
            logger.info("Successfully connected to Neo4j database")
        except (ServiceUnavailable, AuthError) as e:
            logger.error(f"Failed to connect to Neo4j: {e}")
            raise
    
    def _create_constraints(self):
        """Create database constraints and indexes."""
        with self.driver.session() as session:
            # Create unique constraints
            constraints = [
                "CREATE CONSTRAINT requirement_id IF NOT EXISTS FOR (r:Requirement) REQUIRE r.id IS UNIQUE",
                "CREATE CONSTRAINT stakeholder_id IF NOT EXISTS FOR (s:Stakeholder) REQUIRE s.id IS UNIQUE",
                "CREATE CONSTRAINT system_id IF NOT EXISTS FOR (sys:System) REQUIRE sys.id IS UNIQUE"
            ]
            
            for constraint in constraints:
                try:
                    session.run(constraint)
                except Exception as e:
                    logger.warning(f"Constraint creation warning: {e}")
            
            # Create indexes for performance
            indexes = [
                "CREATE INDEX requirement_classification IF NOT EXISTS FOR (r:Requirement) ON (r.classification)",
                "CREATE INDEX requirement_priority IF NOT EXISTS FOR (r:Requirement) ON (r.priority)",
                "CREATE INDEX requirement_operational_criticality IF NOT EXISTS FOR (r:Requirement) ON (r.operational_criticality)",
                "CREATE INDEX requirement_authorization_status IF NOT EXISTS FOR (r:Requirement) ON (r.authorization_status)"
            ]
            
            for index in indexes:
                try:
                    session.run(index)
                except Exception as e:
                    logger.warning(f"Index creation warning: {e}")
    
    def create_requirement_node(self, requirement: Requirement) -> bool:
        """Create a requirement node in the knowledge graph."""
        with self.driver.session() as session:
            try:
                # Create the main requirement node
                query = """
                CREATE (r:Requirement {
                    id: $id,
                    title: $title,
                    description: $description,
                    priority: $priority,
                    classification: $classification,
                    operational_criticality: $operational_criticality,
                    created_date: $created_date,
                    modified_date: $modified_date,
                    authorization_status: $authorization_status
                })
                """
                
                session.run(query, {
                    "id": requirement.id,
                    "title": requirement.title,
                    "description": requirement.description,
                    "priority": requirement.priority,
                    "classification": requirement.classification,
                    "operational_criticality": requirement.operational_criticality,
                    "created_date": requirement.created_date.isoformat(),
                    "modified_date": requirement.modified_date.isoformat(),
                    "authorization_status": requirement.authorization_status
                })
                
                # Create stakeholder nodes and relationships
                for stakeholder in requirement.stakeholders:
                    self._create_stakeholder_node(session, stakeholder, requirement.id)
                
                # Create security control nodes and relationships
                for control in requirement.security_controls:
                    self._create_security_control_node(session, control, requirement.id)
                
                # Create operational context if available
                if requirement.operational_context:
                    self._create_operational_context_node(session, requirement.operational_context, requirement.id)
                
                logger.info(f"Created requirement node: {requirement.id}")
                return True
                
            except Exception as e:
                logger.error(f"Failed to create requirement node: {e}")
                return False
    
    def _create_stakeholder_node(self, session: Session, stakeholder: Stakeholder, requirement_id: str):
        """Create stakeholder node and relationship."""
        query = """
        MERGE (s:Stakeholder {id: $stakeholder_id})
        SET s.name = $name, s.role = $role, s.clearance_level = $clearance_level
        WITH s
        MATCH (r:Requirement {id: $requirement_id})
        MERGE (s)-[:STAKEHOLDER_OF]->(r)
        """
        
        session.run(query, {
            "stakeholder_id": stakeholder.id,
            "name": stakeholder.name,
            "role": stakeholder.role,
            "clearance_level": stakeholder.clearance_level,
            "requirement_id": requirement_id
        })
    
    def _create_security_control_node(self, session: Session, control: SecurityControl, requirement_id: str):
        """Create security control node and relationship."""
        query = """
        MERGE (sc:SecurityControl {control_id: $control_id})
        SET sc.control_title = $control_title, 
            sc.control_family = $control_family,
            sc.implementation_status = $implementation_status
        WITH sc
        MATCH (r:Requirement {id: $requirement_id})
        MERGE (r)-[:IMPLEMENTS]->(sc)
        """
        
        session.run(query, {
            "control_id": control.control_id,
            "control_title": control.control_title,
            "control_family": control.control_family,
            "implementation_status": control.implementation_status,
            "requirement_id": requirement_id
        })
    
    def _create_operational_context_node(self, session: Session, context, requirement_id: str):
        """Create operational context node and relationship."""
        query = """
        CREATE (oc:OperationalContext {
            mission_area: $mission_area,
            operational_unit: $operational_unit,
            operational_tempo: $operational_tempo,
            deployment_environment: $deployment_environment
        })
        WITH oc
        MATCH (r:Requirement {id: $requirement_id})
        MERGE (r)-[:PART_OF]->(oc)
        """
        
        session.run(query, {
            "mission_area": context.mission_area,
            "operational_unit": context.operational_unit,
            "operational_tempo": context.operational_tempo,
            "deployment_environment": context.deployment_environment,
            "requirement_id": requirement_id
        })
    
    def create_dependency_relationship(self, requirement_id: str, dependency_id: str) -> bool:
        """Create a dependency relationship between requirements."""
        with self.driver.session() as session:
            try:
                query = """
                MATCH (r1:Requirement {id: $requirement_id})
                MATCH (r2:Requirement {id: $dependency_id})
                MERGE (r1)-[:DEPENDS_ON]->(r2)
                RETURN r1, r2
                """
                
                result = session.run(query, {
                    "requirement_id": requirement_id,
                    "dependency_id": dependency_id
                })
                
                if result.single():
                    logger.info(f"Created dependency: {requirement_id} -> {dependency_id}")
                    return True
                else:
                    logger.warning(f"One or both requirements not found")
                    return False
                    
            except Exception as e:
                logger.error(f"Failed to create dependency: {e}")
                return False
    
    def create_conflict_relationship(self, requirement_id: str, conflict_id: str, 
                                   conflict_type: str = "general") -> bool:
        """Create a conflict relationship between requirements."""
        with self.driver.session() as session:
            try:
                query = """
                MATCH (r1:Requirement {id: $requirement_id})
                MATCH (r2:Requirement {id: $conflict_id})
                MERGE (r1)-[:CONFLICTS_WITH {type: $conflict_type}]->(r2)
                RETURN r1, r2
                """
                
                result = session.run(query, {
                    "requirement_id": requirement_id,
                    "conflict_id": conflict_id,
                    "conflict_type": conflict_type
                })
                
                if result.single():
                    logger.info(f"Created conflict: {requirement_id} <-> {conflict_id}")
                    return True
                else:
                    logger.warning(f"One or both requirements not found")
                    return False
                    
            except Exception as e:
                logger.error(f"Failed to create conflict: {e}")
                return False
    
    def detect_conflicts(self, requirement_id: str) -> List[Dict[str, Any]]:
        """Detect potential conflicts for a requirement."""
        with self.driver.session() as session:
            try:
                query = """
                MATCH (r:Requirement {id: $requirement_id})
                OPTIONAL MATCH (r)-[:CONFLICTS_WITH]->(conflict:Requirement)
                OPTIONAL MATCH (r)-[:DEPENDS_ON]->(dep:Requirement)
                WHERE dep.authorization_status = 'denied' OR dep.authorization_status = 'revoked'
                RETURN DISTINCT conflict, dep
                """
                
                result = session.run(query, {"requirement_id": requirement_id})
                conflicts = []
                
                for record in result:
                    if record["conflict"]:
                        conflicts.append({
                            "type": "direct_conflict",
                            "requirement_id": record["conflict"]["id"],
                            "title": record["conflict"]["title"],
                            "description": "Direct conflict relationship"
                        })
                    
                    if record["dep"]:
                        conflicts.append({
                            "type": "dependency_issue",
                            "requirement_id": record["dep"]["id"],
                            "title": record["dep"]["title"],
                            "description": "Dependency requirement has authorization issues"
                        })
                
                return conflicts
                
            except Exception as e:
                logger.error(f"Failed to detect conflicts: {e}")
                return []
    
    def find_affected_requirements(self, change_type: str, 
                                 classification: str = None,
                                 operational_criticality: str = None) -> List[Dict[str, Any]]:
        """Find requirements affected by operational changes."""
        with self.driver.session() as session:
            try:
                # Build dynamic query based on filters
                where_clause = ""
                params = {"change_type": change_type}
                
                if classification:
                    where_clause += " AND r.classification = $classification"
                    params["classification"] = classification
                
                if operational_criticality:
                    where_clause += " AND r.operational_criticality = $operational_criticality"
                    params["operational_criticality"] = operational_criticality
                
                query = f"""
                MATCH (r:Requirement)
                WHERE 1=1 {where_clause}
                RETURN r.id, r.title, r.priority, r.classification, r.operational_criticality
                ORDER BY r.priority DESC, r.operational_criticality DESC
                """
                
                result = session.run(query, params)
                affected = []
                
                for record in result:
                    affected.append({
                        "id": record["r.id"],
                        "title": record["r.title"],
                        "priority": record["r.priority"],
                        "classification": record["r.classification"],
                        "operational_criticality": record["r.operational_criticality"]
                    })
                
                return affected
                
            except Exception as e:
                logger.error(f"Failed to find affected requirements: {e}")
                return []
    
    def get_requirement_traceability(self, requirement_id: str) -> Dict[str, Any]:
        """Get complete traceability information for a requirement."""
        with self.driver.session() as session:
            try:
                query = """
                MATCH (r:Requirement {id: $requirement_id})
                OPTIONAL MATCH (r)-[:DEPENDS_ON]->(deps:Requirement)
                OPTIONAL MATCH (r)<-[:DEPENDS_ON]-(dependents:Requirement)
                OPTIONAL MATCH (r)-[:CONFLICTS_WITH]->(conflicts:Requirement)
                OPTIONAL MATCH (r)-[:IMPLEMENTS]->(controls:SecurityControl)
                OPTIONAL MATCH (r)-[:STAKEHOLDER_OF]-(stakeholders:Stakeholder)
                OPTIONAL MATCH (r)-[:PART_OF]->(context:OperationalContext)
                RETURN r, deps, dependents, conflicts, controls, stakeholders, context
                """
                
                result = session.run(query, {"requirement_id": requirement_id})
                record = result.single()
                
                if not record:
                    return {"error": "Requirement not found"}
                
                # Build traceability graph
                traceability = {
                    "requirement": {
                        "id": record["r"]["id"],
                        "title": record["r"]["title"],
                        "priority": record["r"]["priority"],
                        "classification": record["r"]["classification"],
                        "operational_criticality": record["r"]["operational_criticality"]
                    },
                    "dependencies": [],
                    "dependents": [],
                    "conflicts": [],
                    "security_controls": [],
                    "stakeholders": [],
                    "operational_context": None
                }
                
                # Process relationships
                if record["deps"]:
                    traceability["dependencies"].append({
                        "id": record["deps"]["id"],
                        "title": record["deps"]["title"]
                    })
                
                if record["dependents"]:
                    traceability["dependents"].append({
                        "id": record["dependents"]["id"],
                        "title": record["dependents"]["title"]
                    })
                
                if record["conflicts"]:
                    traceability["conflicts"].append({
                        "id": record["conflicts"]["id"],
                        "title": record["conflicts"]["title"]
                    })
                
                if record["controls"]:
                    traceability["security_controls"].append({
                        "control_id": record["controls"]["control_id"],
                        "title": record["controls"]["control_title"]
                    })
                
                if record["stakeholders"]:
                    traceability["stakeholders"].append({
                        "id": record["stakeholders"]["id"],
                        "name": record["stakeholders"]["name"],
                        "role": record["stakeholders"]["role"]
                    })
                
                if record["context"]:
                    traceability["operational_context"] = {
                        "mission_area": record["context"]["mission_area"],
                        "operational_unit": record["context"]["operational_unit"]
                    }
                
                return traceability
                
            except Exception as e:
                logger.error(f"Failed to get traceability: {e}")
                return {"error": str(e)}
    
    def update_requirement_status(self, requirement_id: str, 
                                status_updates: Dict[str, Any]) -> bool:
        """Update requirement status and properties."""
        with self.driver.session() as session:
            try:
                # Build dynamic update query
                set_clause = ", ".join([f"r.{key} = ${key}" for key in status_updates.keys()])
                query = f"""
                MATCH (r:Requirement {{id: $requirement_id}})
                SET {set_clause}, r.modified_date = $modified_date
                RETURN r
                """
                
                # Add modified date
                status_updates["modified_date"] = datetime.now().isoformat()
                status_updates["requirement_id"] = requirement_id
                
                result = session.run(query, status_updates)
                
                if result.single():
                    logger.info(f"Updated requirement: {requirement_id}")
                    return True
                else:
                    logger.warning(f"Requirement not found: {requirement_id}")
                    return False
                    
            except Exception as e:
                logger.error(f"Failed to update requirement: {e}")
                return False
    
    def close(self):
        """Close the database connection."""
        if self.driver:
            self.driver.close()
            logger.info("Neo4j connection closed")
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
