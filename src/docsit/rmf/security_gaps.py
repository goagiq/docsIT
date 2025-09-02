"""
Security Control Gaps and Conflicts Identification for ARMS.

This module provides comprehensive identification of security control gaps,
conflicts, and recommendations for addressing security weaknesses.
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set, Tuple, Any
from enum import Enum
from pydantic import BaseModel, Field

from .models import Requirement, SecurityControl, SecurityLevel
from .knowledge_graph import KnowledgeGraphEngine

logger = logging.getLogger(__name__)


class GapType(str, Enum):
    """Types of security control gaps."""
    MISSING_CONTROL = "missing_control"  # Required control not implemented
    INCOMPLETE_IMPLEMENTATION = "incomplete_implementation"  # Control partially implemented
    OUTDATED_CONTROL = "outdated_control"  # Control version is outdated
    INSUFFICIENT_COVERAGE = "insufficient_coverage"  # Control doesn't cover all requirements
    COMPLIANCE_GAP = "compliance_gap"  # Control doesn't meet compliance standards


class ConflictType(str, Enum):
    """Types of security control conflicts."""
    MUTUALLY_EXCLUSIVE = "mutually_exclusive"  # Controls that cannot coexist
    OVERLAPPING_SCOPE = "overlapping_scope"  # Controls with conflicting scope
    RESOURCE_CONFLICT = "resource_conflict"  # Controls competing for resources
    TIMING_CONFLICT = "timing_conflict"  # Controls with conflicting timing requirements
    POLICY_CONFLICT = "policy_conflict"  # Controls with conflicting policies


class GapSeverity(str, Enum):
    """Severity levels for security gaps."""
    CRITICAL = "critical"  # Immediate security risk
    HIGH = "high"  # Significant security risk
    MEDIUM = "medium"  # Moderate security risk
    LOW = "low"  # Minor security risk


class SecurityGap(BaseModel):
    """Represents a security control gap."""
    gap_id: str = Field(..., description="Unique identifier for the gap")
    requirement_id: str = Field(..., description="ID of the requirement with the gap")
    gap_type: GapType = Field(..., description="Type of security gap")
    severity: GapSeverity = Field(..., description="Severity level of the gap")
    description: str = Field(..., description="Description of the gap")
    affected_security_controls: List[str] = Field(default_factory=list, description="Security controls affected")
    compliance_impact: List[str] = Field(default_factory=list, description="Compliance standards impacted")
    risk_score: float = Field(..., description="Risk score (0.0 to 1.0)")
    created_date: datetime = Field(default_factory=datetime.now, description="When gap was identified")
    
    # Gap details
    current_state: str = Field(..., description="Current state of security control")
    required_state: str = Field(..., description="Required state of security control")
    remediation_effort: str = Field(..., description="Effort required to remediate")
    estimated_cost: Optional[float] = Field(None, description="Estimated cost to remediate")


class SecurityConflict(BaseModel):
    """Represents a conflict between security controls."""
    conflict_id: str = Field(..., description="Unique identifier for the conflict")
    control_ids: List[str] = Field(..., description="IDs of conflicting controls")
    conflict_type: ConflictType = Field(..., description="Type of conflict")
    severity: GapSeverity = Field(..., description="Severity level of the conflict")
    description: str = Field(..., description="Description of the conflict")
    affected_requirements: List[str] = Field(default_factory=list, description="Requirements affected by conflict")
    impact_assessment: str = Field(..., description="Assessment of conflict impact")
    resolution_strategies: List[str] = Field(default_factory=list, description="Possible resolution strategies")
    created_date: datetime = Field(default_factory=datetime.now, description="When conflict was identified")


class GapRemediation(BaseModel):
    """Represents a remediation plan for a security gap."""
    remediation_id: str = Field(..., description="Unique identifier for the remediation")
    gap_id: str = Field(..., description="ID of the gap being remediated")
    remediation_type: str = Field(..., description="Type of remediation")
    description: str = Field(..., description="Description of the remediation")
    steps: List[str] = Field(..., description="Steps to implement remediation")
    estimated_duration: str = Field(..., description="Estimated time to complete")
    required_resources: List[str] = Field(default_factory=list, description="Resources required")
    dependencies: List[str] = Field(default_factory=list, description="Dependencies for remediation")
    created_date: datetime = Field(default_factory=datetime.now, description="When remediation was planned")


class SecurityGapAnalyzer:
    """Analyzes security control gaps and conflicts."""
    
    def __init__(self, knowledge_graph: KnowledgeGraphEngine):
        self.kg_engine = knowledge_graph
        self._setup_gap_analysis_schema()
    
    def _setup_gap_analysis_schema(self):
        """Set up the gap analysis schema in Neo4j."""
        with self.kg_engine.driver.session() as session:
            # Create constraints for gap analysis
            constraints = [
                "CREATE CONSTRAINT security_gap_id IF NOT EXISTS FOR (sg:SecurityGap) REQUIRE sg.gap_id IS UNIQUE",
                "CREATE CONSTRAINT security_conflict_id IF NOT EXISTS FOR (sc:SecurityConflict) REQUIRE sc.conflict_id IS UNIQUE",
                "CREATE CONSTRAINT gap_remediation_id IF NOT EXISTS FOR (gr:GapRemediation) REQUIRE gr.remediation_id IS UNIQUE"
            ]
            
            for constraint in constraints:
                try:
                    session.run(constraint)
                except Exception as e:
                    logger.warning(f"Constraint creation warning: {e}")
            
            # Create indexes for performance
            indexes = [
                "CREATE INDEX gap_requirement IF NOT EXISTS FOR (sg:SecurityGap) ON (sg.requirement_id)",
                "CREATE INDEX gap_type IF NOT EXISTS FOR (sg:SecurityGap) ON (sg.gap_type)",
                "CREATE INDEX gap_severity IF NOT EXISTS FOR (sg:SecurityGap) ON (sg.severity)",
                "CREATE INDEX conflict_controls IF NOT EXISTS FOR (sc:SecurityConflict) ON (sc.control_ids)"
            ]
            
            for index in indexes:
                try:
                    session.run(index)
                except Exception as e:
                    logger.warning(f"Index creation warning: {e}")
    
    def identify_security_gaps(self, requirement_ids: Optional[List[str]] = None) -> List[SecurityGap]:
        """Identify security control gaps for requirements."""
        try:
            with self.kg_engine.driver.session() as session:
                # Query to find requirements with missing or incomplete security controls
                if requirement_ids:
                    query = """
                    MATCH (r:Requirement)
                    WHERE r.id IN $req_ids
                    OPTIONAL MATCH (r)-[:REQUIRES_CONTROL]->(sc:SecurityControl)
                    WITH r, collect(sc) as required_controls
                    OPTIONAL MATCH (r)-[:IMPLEMENTS_CONTROL]->(ic:SecurityControl)
                    WITH r, required_controls, collect(ic) as implemented_controls
                    WHERE size(required_controls) > size(implemented_controls)
                    RETURN r.id as requirement_id,
                           size(required_controls) as required_count,
                           size(implemented_controls) as implemented_count,
                           [sc in required_controls WHERE NOT sc IN implemented_controls | sc.id] as missing_controls
                    """
                    result = session.run(query, {"req_ids": requirement_ids})
                else:
                    query = """
                    MATCH (r:Requirement)
                    OPTIONAL MATCH (r)-[:REQUIRES_CONTROL]->(sc:SecurityControl)
                    WITH r, collect(sc) as required_controls
                    OPTIONAL MATCH (r)-[:IMPLEMENTS_CONTROL]->(ic:SecurityControl)
                    WITH r, required_controls, collect(ic) as implemented_controls
                    WHERE size(required_controls) > size(implemented_controls)
                    RETURN r.id as requirement_id,
                           size(required_controls) as required_count,
                           size(implemented_controls) as implemented_count,
                           [sc in required_controls WHERE NOT sc IN implemented_controls | sc.id] as missing_controls
                    """
                    result = session.run(query)
                
                gaps = []
                for record in result:
                    requirement_id = record["requirement_id"]
                    missing_controls = record["missing_controls"]
                    
                    # Determine gap type and severity
                    gap_type = self._determine_gap_type(record)
                    severity = self._determine_gap_severity(record)
                    
                    # Calculate risk score
                    risk_score = self._calculate_gap_risk_score(record)
                    
                    # Create gap record
                    import uuid
                    gap_id = f"GAP-{str(uuid.uuid4())[:8]}"
                    
                    gap = SecurityGap(
                        gap_id=gap_id,
                        requirement_id=requirement_id,
                        gap_type=gap_type,
                        severity=severity,
                        description=f"Missing {len(missing_controls)} security controls",
                        affected_security_controls=missing_controls,
                        compliance_impact=["NIST SP 800-53", "DoD 8500.01"],  # Placeholder
                        risk_score=risk_score,
                        current_state=f"Implemented: {record['implemented_count']}",
                        required_state=f"Required: {record['required_count']}",
                        remediation_effort=self._estimate_remediation_effort(record),
                        estimated_cost=self._estimate_remediation_cost(record)
                    )
                    
                    gaps.append(gap)
                
                return gaps
                
        except Exception as e:
            logger.error(f"Failed to identify security gaps: {e}")
            return []
    
    def _determine_gap_type(self, record) -> GapType:
        """Determine the type of security gap."""
        required_count = record["required_count"]
        implemented_count = record["implemented_count"]
        missing_count = required_count - implemented_count
        
        if missing_count == required_count:
            return GapType.MISSING_CONTROL
        elif missing_count > 0:
            return GapType.INCOMPLETE_IMPLEMENTATION
        else:
            return GapType.INSUFFICIENT_COVERAGE
    
    def _determine_gap_severity(self, record) -> GapSeverity:
        """Determine the severity of a security gap."""
        required_count = record["required_count"]
        implemented_count = record["implemented_count"]
        missing_ratio = (required_count - implemented_count) / required_count
        
        if missing_ratio >= 0.8:
            return GapSeverity.CRITICAL
        elif missing_ratio >= 0.5:
            return GapSeverity.HIGH
        elif missing_ratio >= 0.2:
            return GapSeverity.MEDIUM
        else:
            return GapSeverity.LOW
    
    def _calculate_gap_risk_score(self, record) -> float:
        """Calculate the risk score for a security gap."""
        required_count = record["required_count"]
        implemented_count = record["implemented_count"]
        missing_ratio = (required_count - implemented_count) / required_count
        
        # Base risk score based on missing controls
        base_risk = missing_ratio * 0.8
        
        # Additional risk for critical requirements (placeholder logic)
        criticality_multiplier = 1.2  # Could be based on requirement criticality
        
        return min(base_risk * criticality_multiplier, 1.0)
    
    def _estimate_remediation_effort(self, record) -> str:
        """Estimate the effort required to remediate a gap."""
        missing_count = record["required_count"] - record["implemented_count"]
        
        if missing_count >= 5:
            return "high"
        elif missing_count >= 3:
            return "medium"
        else:
            return "low"
    
    def _estimate_remediation_cost(self, record) -> float:
        """Estimate the cost to remediate a gap."""
        missing_count = record["required_count"] - record["implemented_count"]
        
        # Base cost per control (placeholder values)
        base_cost_per_control = 10000  # $10K per control
        
        return missing_count * base_cost_per_control
    
    def detect_security_conflicts(self, control_ids: Optional[List[str]] = None) -> List[SecurityConflict]:
        """Detect conflicts between security controls."""
        try:
            with self.kg_engine.driver.session() as session:
                # Query to find conflicting security controls
                if control_ids:
                    query = """
                    MATCH (sc1:SecurityControl)-[:CONFLICTS_WITH]->(sc2:SecurityControl)
                    WHERE sc1.id IN $control_ids OR sc2.id IN $control_ids
                    RETURN sc1.id as control1, sc2.id as control2,
                           sc1.conflict_type as conflict_type,
                           sc1.conflict_description as description
                    """
                    result = session.run(query, {"control_ids": control_ids})
                else:
                    query = """
                    MATCH (sc1:SecurityControl)-[:CONFLICTS_WITH]->(sc2:SecurityControl)
                    RETURN sc1.id as control1, sc2.id as control2,
                           sc1.conflict_type as conflict_type,
                           sc1.conflict_description as description
                    """
                    result = session.run(query)
                
                conflicts = []
                for record in result:
                    control1 = record["control1"]
                    control2 = record["control2"]
                    
                    # Determine conflict type and severity
                    conflict_type = self._determine_conflict_type(record)
                    severity = self._determine_conflict_severity(record)
                    
                    # Get affected requirements
                    affected_requirements = self._get_conflict_affected_requirements(control1, control2)
                    
                    # Create conflict record
                    import uuid
                    conflict_id = f"CONFLICT-{str(uuid.uuid4())[:8]}"
                    
                    conflict = SecurityConflict(
                        conflict_id=conflict_id,
                        control_ids=[control1, control2],
                        conflict_type=conflict_type,
                        severity=severity,
                        description=record["description"] or f"Conflict between {control1} and {control2}",
                        affected_requirements=affected_requirements,
                        impact_assessment=self._assess_conflict_impact(control1, control2),
                        resolution_strategies=self._suggest_resolution_strategies(conflict_type)
                    )
                    
                    conflicts.append(conflict)
                
                return conflicts
                
        except Exception as e:
            logger.error(f"Failed to detect security conflicts: {e}")
            return []
    
    def _determine_conflict_type(self, record) -> ConflictType:
        """Determine the type of security control conflict."""
        conflict_type = record.get("conflict_type", "policy_conflict")
        
        # Map string values to enum
        type_mapping = {
            "mutually_exclusive": ConflictType.MUTUALLY_EXCLUSIVE,
            "overlapping_scope": ConflictType.OVERLAPPING_SCOPE,
            "resource_conflict": ConflictType.RESOURCE_CONFLICT,
            "timing_conflict": ConflictType.TIMING_CONFLICT,
            "policy_conflict": ConflictType.POLICY_CONFLICT
        }
        
        return type_mapping.get(conflict_type, ConflictType.POLICY_CONFLICT)
    
    def _determine_conflict_severity(self, record) -> GapSeverity:
        """Determine the severity of a security control conflict."""
        # For now, use a simple heuristic
        # In a real implementation, this would be based on the conflict type and impact
        return GapSeverity.MEDIUM
    
    def _get_conflict_affected_requirements(self, control1: str, control2: str) -> List[str]:
        """Get requirements affected by a control conflict."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (r:Requirement)-[:IMPLEMENTS_CONTROL]->(sc:SecurityControl)
                WHERE sc.id IN [$control1, $control2]
                RETURN DISTINCT r.id as requirement_id
                """
                
                result = session.run(query, {"control1": control1, "control2": control2})
                affected = [record["requirement_id"] for record in result]
                
                return affected
                
        except Exception as e:
            logger.error(f"Failed to get affected requirements: {e}")
            return []
    
    def _assess_conflict_impact(self, control1: str, control2: str) -> str:
        """Assess the impact of a control conflict."""
        # Placeholder implementation
        return f"Conflict between {control1} and {control2} may cause security control failures"
    
    def _suggest_resolution_strategies(self, conflict_type: ConflictType) -> List[str]:
        """Suggest resolution strategies for a conflict."""
        strategies = {
            ConflictType.MUTUALLY_EXCLUSIVE: [
                "Choose one control over the other",
                "Implement controls in different phases",
                "Use alternative controls"
            ],
            ConflictType.OVERLAPPING_SCOPE: [
                "Redefine control boundaries",
                "Implement controls with clear scope separation",
                "Use control hierarchy"
            ],
            ConflictType.RESOURCE_CONFLICT: [
                "Prioritize critical controls",
                "Implement controls sequentially",
                "Increase resource allocation"
            ],
            ConflictType.TIMING_CONFLICT: [
                "Adjust implementation timing",
                "Use phased implementation",
                "Coordinate control deployment"
            ],
            ConflictType.POLICY_CONFLICT: [
                "Review and update policies",
                "Create policy exceptions",
                "Implement policy reconciliation"
            ]
        }
        
        return strategies.get(conflict_type, ["Review and resolve conflict"])
    
    def create_remediation_plan(self, gap_id: str, remediation_type: str, 
                               description: str, steps: List[str]) -> Optional[str]:
        """Create a remediation plan for a security gap."""
        try:
            import uuid
            remediation_id = f"REMED-{str(uuid.uuid4())[:8]}"
            
            # Create remediation record
            remediation = GapRemediation(
                remediation_id=remediation_id,
                gap_id=gap_id,
                remediation_type=remediation_type,
                description=description,
                steps=steps,
                estimated_duration=self._estimate_remediation_duration(steps),
                required_resources=self._identify_required_resources(steps),
                dependencies=self._identify_remediation_dependencies(steps)
            )
            
            # Store in Neo4j
            self._store_remediation_plan(remediation)
            
            logger.info(f"Created remediation plan: {remediation_id}")
            return remediation_id
            
        except Exception as e:
            logger.error(f"Failed to create remediation plan: {e}")
            return None
    
    def _estimate_remediation_duration(self, steps: List[str]) -> str:
        """Estimate the duration to complete remediation steps."""
        # Simple heuristic based on number of steps
        if len(steps) >= 10:
            return "4-6 weeks"
        elif len(steps) >= 5:
            return "2-3 weeks"
        elif len(steps) >= 3:
            return "1-2 weeks"
        else:
            return "3-5 days"
    
    def _identify_required_resources(self, steps: List[str]) -> List[str]:
        """Identify resources required for remediation."""
        resources = []
        
        # Simple resource identification based on step content
        for step in steps:
            step_lower = step.lower()
            if "security" in step_lower:
                resources.append("Security Team")
            if "development" in step_lower or "code" in step_lower:
                resources.append("Development Team")
            if "testing" in step_lower:
                resources.append("Testing Team")
            if "deployment" in step_lower:
                resources.append("Operations Team")
        
        # Ensure unique resources
        return list(set(resources)) if resources else ["Security Team"]
    
    def _identify_remediation_dependencies(self, steps: List[str]) -> List[str]:
        """Identify dependencies for remediation steps."""
        dependencies = []
        
        # Simple dependency identification
        for step in steps:
            step_lower = step.lower()
            if "test" in step_lower:
                dependencies.append("Development Complete")
            if "deploy" in step_lower:
                dependencies.append("Testing Complete")
            if "validate" in step_lower:
                dependencies.append("Deployment Complete")
        
        return dependencies
    
    def _store_remediation_plan(self, remediation: GapRemediation):
        """Store a remediation plan in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (gr:GapRemediation {
                remediation_id: $remediation_id,
                gap_id: $gap_id,
                remediation_type: $remediation_type,
                description: $description,
                steps: $steps,
                estimated_duration: $estimated_duration,
                required_resources: $required_resources,
                dependencies: $dependencies,
                created_date: $created_date
            })
            WITH gr
            MATCH (sg:SecurityGap {gap_id: $gap_id})
            MERGE (gr)-[:REMEDIATES]->(sg)
            """
            
            session.run(query, {
                "remediation_id": remediation.remediation_id,
                "gap_id": remediation.gap_id,
                "remediation_type": remediation.remediation_type,
                "description": remediation.description,
                "steps": remediation.steps,
                "estimated_duration": remediation.estimated_duration,
                "required_resources": remediation.required_resources,
                "dependencies": remediation.dependencies,
                "created_date": remediation.created_date.isoformat()
            })
    
    def get_gap_summary(self) -> Dict[str, Any]:
        """Get a summary of all security gaps and conflicts."""
        try:
            with self.kg_engine.driver.session() as session:
                # Count gaps by severity
                query = """
                MATCH (sg:SecurityGap)
                RETURN sg.severity as severity, count(sg) as count
                ORDER BY count DESC
                """
                
                result = session.run(query)
                gap_summary = {record["severity"]: record["count"] for record in result}
                
                # Count conflicts by type
                query = """
                MATCH (sc:SecurityConflict)
                RETURN sc.conflict_type as type, count(sc) as count
                ORDER BY count DESC
                """
                
                result = session.run(query)
                conflict_summary = {record["type"]: record["count"] for record in result}
                
                # Get total counts
                total_gaps = sum(gap_summary.values())
                total_conflicts = sum(conflict_summary.values())
                
                return {
                    "total_gaps": total_gaps,
                    "total_conflicts": total_conflicts,
                    "gaps_by_severity": gap_summary,
                    "conflicts_by_type": conflict_summary,
                    "critical_gaps": gap_summary.get("critical", 0),
                    "high_priority_items": gap_summary.get("critical", 0) + gap_summary.get("high", 0)
                }
                
        except Exception as e:
            logger.error(f"Failed to get gap summary: {e}")
            return {}
