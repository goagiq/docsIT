"""
Risk Relationships and Propagation Paths for ARMS.

This module provides comprehensive mapping of risk relationships,
including risk propagation paths, risk hotspots, and risk flow analysis.
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set, Tuple, Any
from enum import Enum
from pydantic import BaseModel, Field

from .models import Requirement, SecurityControl, SecurityLevel
from .knowledge_graph import KnowledgeGraphEngine

logger = logging.getLogger(__name__)


class RiskPropagationType(str, Enum):
    """Types of risk propagation between requirements."""
    DIRECT = "direct"  # Direct risk transfer
    CASCADE = "cascade"  # Cascading risk through dependencies
    AMPLIFICATION = "amplification"  # Risk amplification
    MITIGATION = "mitigation"  # Risk reduction
    COMPOUND = "compound"  # Combined risk effects


class RiskFlowDirection(str, Enum):
    """Direction of risk flow."""
    INBOUND = "inbound"  # Risk flowing into requirement
    OUTBOUND = "outbound"  # Risk flowing out of requirement
    BIDIRECTIONAL = "bidirectional"  # Risk flowing both ways


class RiskRelationship(BaseModel):
    """Represents a risk relationship between requirements."""
    relationship_id: str = Field(..., description="Unique identifier for the risk relationship")
    source_requirement_id: str = Field(..., description="ID of the source requirement")
    target_requirement_id: str = Field(..., description="ID of the target requirement")
    propagation_type: RiskPropagationType = Field(..., description="Type of risk propagation")
    flow_direction: RiskFlowDirection = Field(..., description="Direction of risk flow")
    risk_score: float = Field(..., description="Risk score (0.0 to 1.0)")
    confidence_level: float = Field(..., description="Confidence in risk assessment (0.0 to 1.0)")
    description: str = Field(..., description="Description of the risk relationship")
    created_date: datetime = Field(default_factory=datetime.now, description="When relationship was created")
    
    # Risk factors and mitigation
    risk_factors: List[str] = Field(default_factory=list, description="Factors contributing to risk")
    mitigation_strategies: List[str] = Field(default_factory=list, description="Risk mitigation strategies")
    monitoring_requirements: List[str] = Field(default_factory=list, description="Monitoring requirements")


class RiskPropagationPath(BaseModel):
    """Represents a path of risk propagation through multiple requirements."""
    path_id: str = Field(..., description="Unique identifier for the propagation path")
    source_requirement_id: str = Field(..., description="Starting requirement in the path")
    target_requirement_id: str = Field(..., description="Ending requirement in the path")
    path_length: int = Field(..., description="Number of requirements in the path")
    total_risk_score: float = Field(..., description="Cumulative risk score along the path")
    critical_points: List[str] = Field(default_factory=list, description="Critical requirements in the path")
    created_date: datetime = Field(default_factory=datetime.now, description="When path was created")


class RiskHotspot(BaseModel):
    """Represents a risk hotspot where multiple risks converge."""
    hotspot_id: str = Field(..., description="Unique identifier for the risk hotspot")
    requirement_id: str = Field(..., description="Requirement at the center of the hotspot")
    risk_concentration: float = Field(..., description="Concentration of risk (0.0 to 1.0)")
    affected_requirements: List[str] = Field(default_factory=list, description="Requirements affected by this hotspot")
    risk_types: List[str] = Field(default_factory=list, description="Types of risks present")
    priority_level: str = Field(..., description="Priority level for addressing this hotspot")
    created_date: datetime = Field(default_factory=datetime.now, description="When hotspot was identified")


class RiskRelationshipMapper:
    """Maps risk relationships and propagation paths between requirements."""
    
    def __init__(self, knowledge_graph: KnowledgeGraphEngine):
        self.kg_engine = knowledge_graph
        self._setup_risk_relationship_schema()
    
    def _setup_risk_relationship_schema(self):
        """Set up the risk relationship schema in Neo4j."""
        with self.kg_engine.driver.session() as session:
            # Create constraints for risk relationships
            constraints = [
                "CREATE CONSTRAINT risk_relationship_id IF NOT EXISTS FOR (rr:RiskRelationship) REQUIRE rr.relationship_id IS UNIQUE",
                "CREATE CONSTRAINT risk_propagation_path_id IF NOT EXISTS FOR (rpp:RiskPropagationPath) REQUIRE rpp.path_id IS UNIQUE",
                "CREATE CONSTRAINT risk_hotspot_id IF NOT EXISTS FOR (rh:RiskHotspot) REQUIRE rh.hotspot_id IS UNIQUE"
            ]
            
            for constraint in constraints:
                try:
                    session.run(constraint)
                except Exception as e:
                    logger.warning(f"Constraint creation warning: {e}")
            
            # Create indexes for performance
            indexes = [
                "CREATE INDEX risk_source IF NOT EXISTS FOR (rr:RiskRelationship) ON (rr.source_requirement_id)",
                "CREATE INDEX risk_target IF NOT EXISTS FOR (rr:RiskRelationship) ON (rr.target_requirement_id)",
                "CREATE INDEX risk_propagation_type IF NOT EXISTS FOR (rr:RiskRelationship) ON (rr.propagation_type)",
                "CREATE INDEX risk_score IF NOT EXISTS FOR (rr:RiskRelationship) ON (rr.risk_score)"
            ]
            
            for index in indexes:
                try:
                    session.run(index)
                except Exception as e:
                    logger.warning(f"Index creation warning: {e}")
    
    def create_risk_relationship(self, source_requirement_id: str, target_requirement_id: str,
                                propagation_type: RiskPropagationType, flow_direction: RiskFlowDirection,
                                risk_score: float, description: str, confidence_level: float = 0.8,
                                risk_factors: Optional[List[str]] = None,
                                mitigation_strategies: Optional[List[str]] = None) -> Optional[str]:
        """Create a risk relationship between two requirements."""
        try:
            # Generate unique relationship ID
            import uuid
            relationship_id = f"RISK-REL-{str(uuid.uuid4())[:8]}"
            
            # Create risk relationship record
            risk_relationship = RiskRelationship(
                relationship_id=relationship_id,
                source_requirement_id=source_requirement_id,
                target_requirement_id=target_requirement_id,
                propagation_type=propagation_type,
                flow_direction=flow_direction,
                risk_score=risk_score,
                confidence_level=confidence_level,
                description=description,
                risk_factors=risk_factors or [],
                mitigation_strategies=mitigation_strategies or []
            )
            
            # Store in Neo4j
            self._store_risk_relationship(risk_relationship)
            
            logger.info(f"Created risk relationship: {relationship_id}")
            return relationship_id
            
        except Exception as e:
            logger.error(f"Failed to create risk relationship: {e}")
            return None
    
    def _store_risk_relationship(self, risk_relationship: RiskRelationship):
        """Store a risk relationship in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (rr:RiskRelationship {
                relationship_id: $relationship_id,
                source_requirement_id: $source_requirement_id,
                target_requirement_id: $target_requirement_id,
                propagation_type: $propagation_type,
                flow_direction: $flow_direction,
                risk_score: $risk_score,
                confidence_level: $confidence_level,
                description: $description,
                created_date: $created_date,
                risk_factors: $risk_factors,
                mitigation_strategies: $mitigation_strategies,
                monitoring_requirements: $monitoring_requirements
            })
            WITH rr
            MATCH (src:Requirement {id: $source_requirement_id})
            MATCH (tgt:Requirement {id: $target_requirement_id})
            MERGE (src)-[:PROPAGATES_RISK {type: $propagation_type, direction: $flow_direction}]->(tgt)
            MERGE (rr)-[:DEFINES_RISK]->(src)
            MERGE (rr)-[:DEFINES_RISK]->(tgt)
            """
            
            session.run(query, {
                "relationship_id": risk_relationship.relationship_id,
                "source_requirement_id": risk_relationship.source_requirement_id,
                "target_requirement_id": risk_relationship.target_requirement_id,
                "propagation_type": risk_relationship.propagation_type,
                "flow_direction": risk_relationship.flow_direction,
                "risk_score": risk_relationship.risk_score,
                "confidence_level": risk_relationship.confidence_level,
                "description": risk_relationship.description,
                "created_date": risk_relationship.created_date.isoformat(),
                "risk_factors": risk_relationship.risk_factors,
                "mitigation_strategies": risk_relationship.mitigation_strategies,
                "monitoring_requirements": risk_relationship.monitoring_requirements
            })
    
    def find_risk_propagation_paths(self, source_requirement_id: str, 
                                   target_requirement_id: str, max_path_length: int = 5) -> List[RiskPropagationPath]:
        """Find all risk propagation paths between two requirements."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH path = (src:Requirement)-[:PROPAGATES_RISK*1..5]->(tgt:Requirement)
                WHERE src.id = $source_id AND tgt.id = $target_id
                RETURN path, length(path) as path_length
                ORDER BY path_length ASC
                LIMIT $max_path_length
                """
                
                result = session.run(query, {
                    "source_id": source_requirement_id,
                    "target_id": target_requirement_id,
                    "max_path_length": max_path_length
                })
                
                paths = []
                for record in result:
                    path = record["path"]
                    path_length = record["path_length"]
                    
                    # Calculate total risk score along the path
                    total_risk = self._calculate_path_risk_score(path)
                    
                    # Identify critical points
                    critical_points = self._identify_critical_points(path)
                    
                    # Create propagation path record
                    import uuid
                    path_id = f"PATH-{str(uuid.uuid4())[:8]}"
                    
                    propagation_path = RiskPropagationPath(
                        path_id=path_id,
                        source_requirement_id=source_requirement_id,
                        target_requirement_id=target_requirement_id,
                        path_length=path_length + 1,  # +1 because path length counts relationships, not nodes
                        total_risk_score=total_risk,
                        critical_points=critical_points
                    )
                    
                    paths.append(propagation_path)
                
                return paths
                
        except Exception as e:
            logger.error(f"Failed to find risk propagation paths: {e}")
            return []
    
    def _calculate_path_risk_score(self, path) -> float:
        """Calculate the total risk score along a propagation path."""
        try:
            total_risk = 0.0
            path_length = len(path.nodes) - 1  # Number of relationships
            
            for i in range(path_length):
                # Get risk relationship between consecutive nodes
                source_node = path.nodes[i]
                target_node = path.nodes[i + 1]
                
                # Find the risk relationship
                with self.kg_engine.driver.session() as session:
                    query = """
                    MATCH (src:Requirement {id: $source_id})-[:PROPAGATES_RISK]->(tgt:Requirement {id: $target_id})
                    RETURN src.id, tgt.id
                    """
                    result = session.run(query, {
                        "source_id": source_node["id"],
                        "target_id": target_node["id"]
                    })
                    
                    if result.single():
                        # For now, use a simple risk calculation
                        # In a real implementation, you'd get the actual risk score from the relationship
                        total_risk += 0.1  # Base risk per relationship
            
            return min(total_risk, 1.0)  # Cap at 1.0
            
        except Exception as e:
            logger.error(f"Failed to calculate path risk score: {e}")
            return 0.0
    
    def _identify_critical_points(self, path) -> List[str]:
        """Identify critical points along a risk propagation path."""
        try:
            critical_points = []
            
            # For now, identify requirements with high operational criticality
            # In a real implementation, you'd use more sophisticated criteria
            for node in path.nodes:
                if "operational_criticality" in node:
                    if node["operational_criticality"] in ["high", "critical"]:
                        critical_points.append(node["id"])
            
            return critical_points
            
        except Exception as e:
            logger.error(f"Failed to identify critical points: {e}")
            return []
    
    def identify_risk_hotspots(self, min_risk_concentration: float = 0.7) -> List[RiskHotspot]:
        """Identify risk hotspots where multiple risks converge."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (r:Requirement)
                OPTIONAL MATCH (r)<-[:PROPAGATES_RISK]-(incoming:Requirement)
                OPTIONAL MATCH (r)-[:PROPAGATES_RISK]->(outgoing:Requirement)
                WITH r, 
                     count(DISTINCT incoming) as incoming_risks,
                     count(DISTINCT outgoing) as outgoing_risks
                WHERE (incoming_risks + outgoing_risks) > 0
                RETURN r.id as requirement_id, 
                       incoming_risks, 
                       outgoing_risks,
                       (incoming_risks + outgoing_risks) as total_risks
                ORDER BY total_risks DESC
                """
                
                result = session.run(query)
                
                hotspots = []
                for record in result:
                    requirement_id = record["requirement_id"]
                    total_risks = record["total_risks"]
                    
                    # Calculate risk concentration (normalize to 0-1 scale)
                    risk_concentration = min(total_risks / 10.0, 1.0)  # Assume 10+ risks = max concentration
                    
                    if risk_concentration >= min_risk_concentration:
                        # Get affected requirements
                        affected = self._get_affected_requirements(requirement_id)
                        
                        # Determine priority level
                        priority = self._determine_hotspot_priority(risk_concentration, total_risks)
                        
                        # Create hotspot record
                        import uuid
                        hotspot_id = f"HOTSPOT-{str(uuid.uuid4())[:8]}"
                        
                        hotspot = RiskHotspot(
                            hotspot_id=hotspot_id,
                            requirement_id=requirement_id,
                            risk_concentration=risk_concentration,
                            affected_requirements=affected,
                            risk_types=["dependency", "security", "operational"],  # Placeholder
                            priority_level=priority
                        )
                        
                        hotspots.append(hotspot)
                
                return hotspots
                
        except Exception as e:
            logger.error(f"Failed to identify risk hotspots: {e}")
            return []
    
    def _get_affected_requirements(self, requirement_id: str) -> List[str]:
        """Get requirements affected by a risk hotspot."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (r:Requirement {id: $req_id})-[:PROPAGATES_RISK]->(affected:Requirement)
                RETURN DISTINCT affected.id as affected_id
                """
                
                result = session.run(query, {"req_id": requirement_id})
                affected = [record["affected_id"] for record in result]
                
                return affected
                
        except Exception as e:
            logger.error(f"Failed to get affected requirements: {e}")
            return []
    
    def _determine_hotspot_priority(self, risk_concentration: float, total_risks: int) -> str:
        """Determine the priority level for a risk hotspot."""
        if risk_concentration >= 0.9 or total_risks >= 8:
            return "critical"
        elif risk_concentration >= 0.7 or total_risks >= 5:
            return "high"
        elif risk_concentration >= 0.5 or total_risks >= 3:
            return "medium"
        else:
            return "low"
    
    def get_risk_relationships_for_requirement(self, requirement_id: str) -> List[RiskRelationship]:
        """Get all risk relationships for a specific requirement."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (rr:RiskRelationship)
                WHERE rr.source_requirement_id = $req_id OR rr.target_requirement_id = $req_id
                RETURN rr
                ORDER BY rr.risk_score DESC
                """
                
                result = session.run(query, {"req_id": requirement_id})
                
                relationships = []
                for record in result:
                    relationship_data = record["rr"]
                    relationships.append(RiskRelationship(**relationship_data))
                
                return relationships
                
        except Exception as e:
            logger.error(f"Failed to get risk relationships: {e}")
            return []
    
    def analyze_risk_network(self, requirement_ids: Optional[List[str]] = None) -> Dict[str, Any]:
        """Analyze the overall risk network structure."""
        try:
            with self.kg_engine.driver.session() as session:
                # Get overall statistics
                query = """
                MATCH (rr:RiskRelationship)
                RETURN count(rr) as total_relationships
                """
                
                result = session.run(query)
                stats = result.single()
                
                if not stats:
                    logger.warning("No stats returned from risk network analysis")
                    return {}
                
                logger.info(f"Stats returned: {stats}")
                
                # Get risk distribution by type
                query = """
                MATCH (rr:RiskRelationship)
                RETURN rr.propagation_type as type, count(rr) as count
                ORDER BY count DESC
                """
                
                result = session.run(query)
                type_distribution = {record["type"]: record["count"] for record in result}
                
                # Get high-risk requirements
                query = """
                MATCH (rr:RiskRelationship)
                WHERE rr.risk_score >= 0.7
                RETURN rr.source_requirement_id as source, rr.target_requirement_id as target
                LIMIT 10
                """
                
                result = session.run(query)
                high_risk_relationships = [
                    {
                        "source": record["source"],
                        "target": record["target"]
                    }
                    for record in result
                ]
                
                analysis_result = {
                    "total_relationships": stats.get("total_relationships", 0),
                    "type_distribution": type_distribution,
                    "high_risk_relationships": high_risk_relationships
                }
                
                logger.info(f"Analysis result: {analysis_result}")
                return analysis_result
                
        except Exception as e:
            logger.error(f"Failed to analyze risk network: {e}")
            return {}
