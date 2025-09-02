"""
Security Control Dependencies and Relationships for ARMS.

This module provides comprehensive tracking of security control dependencies,
including control relationships, impact analysis, and compliance tracking.
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set, Tuple, Any
from enum import Enum
from pydantic import BaseModel, Field

from .models import Requirement, SecurityControl, SecurityLevel
from .knowledge_graph import KnowledgeGraphEngine

logger = logging.getLogger(__name__)


class DependencyType(str, Enum):
    """Types of security control dependencies."""
    REQUIRES = "requires"  # One control requires another
    ENHANCES = "enhances"  # One control enhances another
    CONFLICTS = "conflicts"  # One control conflicts with another
    SUPPORTS = "supports"  # One control supports another
    REPLACES = "replaces"  # One control replaces another
    EXTENDS = "extends"  # One control extends another


class ControlImpactLevel(str, Enum):
    """Levels of impact when security controls change."""
    NONE = "none"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class SecurityControlDependency(BaseModel):
    """Represents a dependency between security controls."""
    dependency_id: str = Field(..., description="Unique identifier for the dependency")
    source_control_id: str = Field(..., description="ID of the source security control")
    target_control_id: str = Field(..., description="ID of the target security control")
    dependency_type: DependencyType = Field(..., description="Type of dependency")
    impact_level: ControlImpactLevel = Field(..., description="Impact level of the dependency")
    description: str = Field(..., description="Description of the dependency")
    created_date: datetime = Field(default_factory=datetime.now, description="When dependency was created")
    
    # Compliance and validation
    compliance_standard: str = Field(..., description="Compliance standard (NIST, DoD, etc.)")
    validation_status: str = Field(default="pending", description="Validation status")
    validated_by: Optional[str] = Field(None, description="Who validated the dependency")
    validation_date: Optional[datetime] = Field(None, description="When validation occurred")


class SecurityControlRelationship(BaseModel):
    """Represents a relationship between security controls and requirements."""
    relationship_id: str = Field(..., description="Unique identifier for the relationship")
    control_id: str = Field(..., description="ID of the security control")
    requirement_id: str = Field(..., description="ID of the requirement")
    relationship_type: str = Field(..., description="Type of relationship")
    implementation_status: str = Field(default="planned", description="Implementation status")
    effectiveness_score: Optional[float] = Field(None, description="Effectiveness score (0-100)")
    last_assessed: Optional[datetime] = Field(None, description="Last assessment date")


class SecurityDependencyAnalyzer:
    """Analyzes security control dependencies and their impact."""
    
    def __init__(self):
        self.dependency_rules = {
            DependencyType.REQUIRES: self._analyze_requires_dependency,
            DependencyType.ENHANCES: self._analyze_enhances_dependency,
            DependencyType.CONFLICTS: self._analyze_conflicts_dependency,
            DependencyType.SUPPORTS: self._analyze_supports_dependency,
            DependencyType.REPLACES: self._analyze_replaces_dependency,
            DependencyType.EXTENDS: self._analyze_extends_dependency
        }
    
    def analyze_dependency_impact(self, dependency_type: DependencyType, 
                                 source_control: SecurityControl,
                                 target_control: SecurityControl) -> Dict[str, Any]:
        """Analyze the impact of a security control dependency."""
        if dependency_type in self.dependency_rules:
            return self.dependency_rules[dependency_type](source_control, target_control)
        else:
            return self._analyze_general_dependency(source_control, target_control)
    
    def _analyze_requires_dependency(self, source_control: SecurityControl, 
                                   target_control: SecurityControl) -> Dict[str, Any]:
        """Analyze impact of a 'requires' dependency."""
        # High impact if source control requires target control
        impact_level = ControlImpactLevel.HIGH
        description = f"Control {source_control.control_id} requires {target_control.control_id} to function properly"
        
        return {
            "impact_level": impact_level,
            "description": description,
            "risk_factors": ["dependency_failure", "cascade_effect"],
            "mitigation_strategies": ["redundant_controls", "monitoring", "testing"],
            "compliance_implications": ["must_implement_both", "validation_required"]
        }
    
    def _analyze_enhances_dependency(self, source_control: SecurityControl, 
                                   target_control: SecurityControl) -> Dict[str, Any]:
        """Analyze impact of an 'enhances' dependency."""
        # Medium impact if source control enhances target control
        impact_level = ControlImpactLevel.MEDIUM
        description = f"Control {source_control.control_id} enhances the effectiveness of {target_control.control_id}"
        
        return {
            "impact_level": impact_level,
            "description": description,
            "risk_factors": ["reduced_effectiveness", "partial_coverage"],
            "mitigation_strategies": ["baseline_implementation", "effectiveness_monitoring"],
            "compliance_implications": ["recommended_combination", "performance_optimization"]
        }
    
    def _analyze_conflicts_dependency(self, source_control: SecurityControl, 
                                    target_control: SecurityControl) -> Dict[str, Any]:
        """Analyze impact of a 'conflicts' dependency."""
        # Critical impact if controls conflict
        impact_level = ControlImpactLevel.CRITICAL
        description = f"Control {source_control.control_id} conflicts with {target_control.control_id}"
        
        return {
            "impact_level": impact_level,
            "description": description,
            "risk_factors": ["security_gaps", "compliance_violations", "operational_conflicts"],
            "mitigation_strategies": ["conflict_resolution", "alternative_controls", "risk_acceptance"],
            "compliance_implications": ["must_resolve_conflicts", "audit_required"]
        }
    
    def _analyze_supports_dependency(self, source_control: SecurityControl, 
                                   target_control: SecurityControl) -> Dict[str, Any]:
        """Analyze impact of a 'supports' dependency."""
        # Low impact if source control supports target control
        impact_level = ControlImpactLevel.LOW
        description = f"Control {source_control.control_id} supports {target_control.control_id}"
        
        return {
            "impact_level": impact_level,
            "description": description,
            "risk_factors": ["reduced_support", "maintenance_overhead"],
            "mitigation_strategies": ["standard_implementation", "regular_maintenance"],
            "compliance_implications": ["optional_combination", "best_practice"]
        }
    
    def _analyze_replaces_dependency(self, source_control: SecurityControl, 
                                   target_control: SecurityControl) -> Dict[str, Any]:
        """Analyze impact of a 'replaces' dependency."""
        # High impact if one control replaces another
        impact_level = ControlImpactLevel.HIGH
        description = f"Control {source_control.control_id} replaces {target_control.control_id}"
        
        return {
            "impact_level": impact_level,
            "description": description,
            "risk_factors": ["migration_risks", "coverage_gaps", "training_requirements"],
            "mitigation_strategies": ["phased_migration", "parallel_operation", "training"],
            "compliance_implications": ["migration_plan_required", "validation_required"]
        }
    
    def _analyze_extends_dependency(self, source_control: SecurityControl, 
                                  target_control: SecurityControl) -> Dict[str, Any]:
        """Analyze impact of an 'extends' dependency."""
        # Medium impact if one control extends another
        impact_level = ControlImpactLevel.MEDIUM
        description = f"Control {source_control.control_id} extends {target_control.control_id}"
        
        return {
            "impact_level": impact_level,
            "description": description,
            "risk_factors": ["scope_creep", "complexity_increase"],
            "mitigation_strategies": ["scope_management", "complexity_reduction"],
            "compliance_implications": ["extended_coverage", "additional_validation"]
        }
    
    def _analyze_general_dependency(self, source_control: SecurityControl, 
                                  target_control: SecurityControl) -> Dict[str, Any]:
        """Analyze impact of a general dependency."""
        return {
            "impact_level": ControlImpactLevel.LOW,
            "description": f"General relationship between {source_control.control_id} and {target_control.control_id}",
            "risk_factors": ["unknown_risks"],
            "mitigation_strategies": ["monitoring", "assessment"],
            "compliance_implications": ["standard_validation"]
        }


class SecurityDependencyManager:
    """Manages security control dependencies and relationships."""
    
    def __init__(self, knowledge_graph: KnowledgeGraphEngine):
        self.kg_engine = knowledge_graph
        self.dependency_analyzer = SecurityDependencyAnalyzer()
        self._setup_security_dependency_schema()
    
    def _setup_security_dependency_schema(self):
        """Set up the security dependency schema in Neo4j."""
        with self.kg_engine.driver.session() as session:
            # Create constraints for security dependencies
            constraints = [
                "CREATE CONSTRAINT security_dependency_id IF NOT EXISTS FOR (sd:SecurityDependency) REQUIRE sd.dependency_id IS UNIQUE",
                "CREATE CONSTRAINT security_control_relationship_id IF NOT EXISTS FOR (scr:SecurityControlRelationship) REQUIRE scr.relationship_id IS UNIQUE"
            ]
            
            for constraint in constraints:
                try:
                    session.run(constraint)
                except Exception as e:
                    logger.warning(f"Constraint creation warning: {e}")
            
            # Create indexes for performance
            indexes = [
                "CREATE INDEX dependency_source IF NOT EXISTS FOR (sd:SecurityDependency) ON (sd.source_control_id)",
                "CREATE INDEX dependency_target IF NOT EXISTS FOR (sd:SecurityDependency) ON (sd.target_control_id)",
                "CREATE INDEX dependency_type IF NOT EXISTS FOR (sd:SecurityDependency) ON (sd.dependency_type)",
                "CREATE INDEX control_relationship IF NOT EXISTS FOR (scr:SecurityControlRelationship) ON (scr.control_id)"
            ]
            
            for index in indexes:
                try:
                    session.run(index)
                except Exception as e:
                    logger.warning(f"Index creation warning: {e}")
    
    def create_control_dependency(self, source_control_id: str, target_control_id: str,
                                 dependency_type: DependencyType, description: str,
                                 compliance_standard: str = "NIST") -> Optional[str]:
        """Create a dependency relationship between security controls."""
        try:
            # Generate unique dependency ID
            import uuid
            dependency_id = f"DEP-{dependency_type}-{str(uuid.uuid4())[:8]}"
            
            # Analyze the dependency impact
            # For now, we'll create placeholder controls for analysis
            source_control = SecurityControl(
                control_id=source_control_id,
                control_title=f"Control {source_control_id}",
                control_family="placeholder",
                implementation_status="implemented"
            )
            
            target_control = SecurityControl(
                control_id=target_control_id,
                control_title=f"Control {target_control_id}",
                control_family="placeholder",
                implementation_status="implemented"
            )
            
            impact_analysis = self.dependency_analyzer.analyze_dependency_impact(
                dependency_type, source_control, target_control
            )
            
            # Create dependency record
            dependency = SecurityControlDependency(
                dependency_id=dependency_id,
                source_control_id=source_control_id,
                target_control_id=target_control_id,
                dependency_type=dependency_type,
                impact_level=impact_analysis["impact_level"],
                description=description,
                compliance_standard=compliance_standard
            )
            
            # Store in Neo4j
            self._store_control_dependency(dependency)
            
            logger.info(f"Created security control dependency: {dependency_id}")
            return dependency_id
            
        except Exception as e:
            logger.error(f"Failed to create control dependency: {e}")
            return None
    
    def _store_control_dependency(self, dependency: SecurityControlDependency):
        """Store a security control dependency in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (sd:SecurityDependency {
                dependency_id: $dependency_id,
                source_control_id: $source_control_id,
                target_control_id: $target_control_id,
                dependency_type: $dependency_type,
                impact_level: $impact_level,
                description: $description,
                created_date: $created_date,
                compliance_standard: $compliance_standard,
                validation_status: $validation_status
            })
            WITH sd
            MATCH (sc:SecurityControl {control_id: $source_control_id})
            MATCH (tc:SecurityControl {control_id: $target_control_id})
            MERGE (sc)-[:DEPENDS_ON {type: $dependency_type}]->(tc)
            MERGE (sd)-[:DEFINES_DEPENDENCY]->(sc)
            MERGE (sd)-[:DEFINES_DEPENDENCY]->(tc)
            """
            
            session.run(query, {
                "dependency_id": dependency.dependency_id,
                "source_control_id": dependency.source_control_id,
                "target_control_id": dependency.target_control_id,
                "dependency_type": dependency.dependency_type,
                "impact_level": dependency.impact_level,
                "description": dependency.description,
                "created_date": dependency.created_date.isoformat(),
                "compliance_standard": dependency.compliance_standard,
                "validation_status": dependency.validation_status
            })
    
    def create_control_relationship(self, control_id: str, requirement_id: str,
                                  relationship_type: str, implementation_status: str = "planned") -> Optional[str]:
        """Create a relationship between a security control and a requirement."""
        try:
            # Generate unique relationship ID
            import uuid
            relationship_id = f"REL-{str(uuid.uuid4())[:8]}"
            
            # Create relationship record
            relationship = SecurityControlRelationship(
                relationship_id=relationship_id,
                control_id=control_id,
                requirement_id=requirement_id,
                relationship_type=relationship_type,
                implementation_status=implementation_status
            )
            
            # Store in Neo4j
            self._store_control_relationship(relationship)
            
            logger.info(f"Created security control relationship: {relationship_id}")
            return relationship_id
            
        except Exception as e:
            logger.error(f"Failed to create control relationship: {e}")
            return None
    
    def _store_control_relationship(self, relationship: SecurityControlRelationship):
        """Store a security control relationship in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (scr:SecurityControlRelationship {
                relationship_id: $relationship_id,
                control_id: $control_id,
                requirement_id: $requirement_id,
                relationship_type: $relationship_type,
                implementation_status: $implementation_status,
                effectiveness_score: $effectiveness_score,
                last_assessed: $last_assessed
            })
            WITH scr
            MATCH (sc:SecurityControl {control_id: $control_id})
            MATCH (r:Requirement {id: $requirement_id})
            MERGE (sc)-[:RELATES_TO {type: $relationship_type}]->(r)
            MERGE (scr)-[:DEFINES_RELATIONSHIP]->(sc)
            MERGE (scr)-[:DEFINES_RELATIONSHIP]->(r)
            """
            
            session.run(query, {
                "relationship_id": relationship.relationship_id,
                "control_id": relationship.control_id,
                "requirement_id": relationship.requirement_id,
                "relationship_type": relationship.relationship_type,
                "implementation_status": relationship.implementation_status,
                "effectiveness_score": relationship.effectiveness_score,
                "last_assessed": relationship.last_assessed.isoformat() if relationship.last_assessed else None
            })
    
    def get_control_dependencies(self, control_id: str) -> List[SecurityControlDependency]:
        """Get all dependencies for a specific security control."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (sd:SecurityDependency)
                WHERE sd.source_control_id = $control_id OR sd.target_control_id = $control_id
                RETURN sd
                ORDER BY sd.created_date DESC
                """
                
                result = session.run(query, {"control_id": control_id})
                
                dependencies = []
                for record in result:
                    dependency_data = record["sd"]
                    dependencies.append(SecurityControlDependency(**dependency_data))
                
                return dependencies
                
        except Exception as e:
            logger.error(f"Failed to get control dependencies: {e}")
            return []
    
    def get_requirement_controls(self, requirement_id: str) -> List[SecurityControlRelationship]:
        """Get all security controls related to a requirement."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (scr:SecurityControlRelationship {requirement_id: $requirement_id})
                RETURN scr
                ORDER BY scr.relationship_id
                """
                
                result = session.run(query, {"requirement_id": requirement_id})
                
                relationships = []
                for record in result:
                    relationship_data = record["scr"]
                    relationships.append(SecurityControlRelationship(**relationship_data))
                
                return relationships
                
        except Exception as e:
            logger.error(f"Failed to get requirement controls: {e}")
            return []
    
    def analyze_dependency_impact(self, control_id: str) -> Dict[str, Any]:
        """Analyze the impact of dependencies for a security control."""
        try:
            dependencies = self.get_control_dependencies(control_id)
            
            impact_analysis = {
                "total_dependencies": len(dependencies),
                "high_impact_dependencies": 0,
                "critical_impact_dependencies": 0,
                "dependency_types": {},
                "risk_factors": set(),
                "mitigation_strategies": set(),
                "compliance_implications": set()
            }
            
            for dependency in dependencies:
                # Count by impact level
                if dependency.impact_level == ControlImpactLevel.HIGH:
                    impact_analysis["high_impact_dependencies"] += 1
                elif dependency.impact_level == ControlImpactLevel.CRITICAL:
                    impact_analysis["critical_impact_dependencies"] += 1
                
                # Count by dependency type
                dep_type = dependency.dependency_type
                impact_analysis["dependency_types"][dep_type] = impact_analysis["dependency_types"].get(dep_type, 0) + 1
                
                # Analyze impact using the analyzer
                source_control = SecurityControl(
                    control_id=dependency.source_control_id,
                    control_title=f"Control {dependency.source_control_id}",
                    control_family="placeholder",
                    implementation_status="implemented"
                )
                
                target_control = SecurityControl(
                    control_id=dependency.target_control_id,
                    control_title=f"Control {dependency.target_control_id}",
                    control_family="placeholder",
                    implementation_status="implemented"
                )
                
                analysis = self.dependency_analyzer.analyze_dependency_impact(
                    dependency.dependency_type, source_control, target_control
                )
                
                # Collect risk factors, mitigation strategies, and compliance implications
                impact_analysis["risk_factors"].update(analysis["risk_factors"])
                impact_analysis["mitigation_strategies"].update(analysis["mitigation_strategies"])
                impact_analysis["compliance_implications"].update(analysis["compliance_implications"])
            
            # Convert sets to lists for JSON serialization
            impact_analysis["risk_factors"] = list(impact_analysis["risk_factors"])
            impact_analysis["mitigation_strategies"] = list(impact_analysis["mitigation_strategies"])
            impact_analysis["compliance_implications"] = list(impact_analysis["compliance_implications"])
            
            return impact_analysis
            
        except Exception as e:
            logger.error(f"Failed to analyze dependency impact: {e}")
            return {}
    
    def find_affected_controls(self, control_id: str) -> List[str]:
        """Find all controls that would be affected if a specific control changes."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (c:SecurityControl {control_id: $control_id})
                OPTIONAL MATCH (c)-[:DEPENDS_ON]->(affected:SecurityControl)
                OPTIONAL MATCH (affecting:SecurityControl)-[:DEPENDS_ON]->(c)
                RETURN DISTINCT affected.control_id as affected_id, affecting.control_id as affecting_id
                """
                
                result = session.run(query, {"control_id": control_id})
                
                affected_controls = set()
                for record in result:
                    if record["affected_id"]:
                        affected_controls.add(record["affected_id"])
                    if record["affecting_id"]:
                        affected_controls.add(record["affecting_id"])
                
                return list(affected_controls)
                
        except Exception as e:
            logger.error(f"Failed to find affected controls: {e}")
            return []
    
    def validate_dependency(self, dependency_id: str, validator_id: str) -> bool:
        """Validate a security control dependency."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (sd:SecurityDependency {dependency_id: $dependency_id})
                SET sd.validation_status = 'validated',
                    sd.validated_by = $validator_id,
                    sd.validation_date = $timestamp
                RETURN sd
                """
                
                result = session.run(query, {
                    "dependency_id": dependency_id,
                    "validator_id": validator_id,
                    "timestamp": datetime.now().isoformat()
                })
                
                if result.single():
                    logger.info(f"Dependency {dependency_id} validated by {validator_id}")
                    return True
                else:
                    logger.warning(f"Dependency {dependency_id} not found")
                    return False
                    
        except Exception as e:
            logger.error(f"Failed to validate dependency: {e}")
            return False
