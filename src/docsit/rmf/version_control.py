"""
Version Control and Change Tracking with Security Impact for ARMS.

This module provides comprehensive version control capabilities for requirements,
including change tracking, security impact assessment, and audit trails.
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set, Tuple, Any
from enum import Enum
from pydantic import BaseModel, Field

from .models import Requirement, SecurityLevel, CriticalityLevel, PriorityLevel
from .knowledge_graph import KnowledgeGraphEngine

logger = logging.getLogger(__name__)


class ChangeType(str, Enum):
    """Types of changes that can occur to requirements."""
    CREATED = "created"
    UPDATED = "updated"
    DELETED = "deleted"
    CLASSIFICATION_CHANGED = "classification_changed"
    PRIORITY_CHANGED = "priority_changed"
    SECURITY_CONTROL_ADDED = "security_control_added"
    SECURITY_CONTROL_REMOVED = "security_control_removed"
    STAKEHOLDER_ADDED = "stakeholder_added"
    STAKEHOLDER_REMOVED = "stakeholder_removed"
    DEPENDENCY_ADDED = "dependency_added"
    DEPENDENCY_REMOVED = "dependency_removed"


class SecurityImpactLevel(str, Enum):
    """Levels of security impact from requirement changes."""
    NONE = "none"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ChangeRecord(BaseModel):
    """Record of a single change to a requirement."""
    change_id: str = Field(..., description="Unique identifier for the change")
    requirement_id: str = Field(..., description="ID of the requirement that changed")
    change_type: ChangeType = Field(..., description="Type of change made")
    timestamp: datetime = Field(default_factory=datetime.now, description="When the change occurred")
    user_id: str = Field(..., description="ID of the user who made the change")
    user_clearance: SecurityLevel = Field(..., description="Clearance level of the user")
    
    # Change details
    old_value: Optional[str] = Field(None, description="Previous value before change")
    new_value: Optional[str] = Field(None, description="New value after change")
    
    # Security impact assessment
    security_impact: SecurityImpactLevel = Field(..., description="Security impact level")
    security_impact_details: str = Field(..., description="Detailed explanation of security impact")
    affected_security_controls: List[str] = Field(default_factory=list, description="Security controls affected")
    
    # Operational impact
    operational_impact: str = Field(..., description="Description of operational impact")
    affected_systems: List[str] = Field(default_factory=list, description="Systems affected by the change")
    
    # Approval and authorization
    requires_approval: bool = Field(..., description="Whether this change requires approval")
    approval_status: str = Field(default="pending", description="Current approval status")
    approved_by: Optional[str] = Field(None, description="User who approved the change")
    approval_timestamp: Optional[datetime] = Field(None, description="When approval was granted")


class VersionHistory(BaseModel):
    """Complete version history for a requirement."""
    requirement_id: str = Field(..., description="ID of the requirement")
    current_version: int = Field(..., description="Current version number")
    total_changes: int = Field(..., description="Total number of changes")
    first_created: datetime = Field(..., description="When the requirement was first created")
    last_modified: datetime = Field(..., description="When the requirement was last modified")
    changes: List[ChangeRecord] = Field(default_factory=list, description="List of all changes")


class SecurityImpactAnalyzer:
    """Analyzes the security impact of requirement changes."""
    
    def __init__(self):
        self.security_impact_rules = {
            ChangeType.CLASSIFICATION_CHANGED: self._analyze_classification_change,
            ChangeType.SECURITY_CONTROL_ADDED: self._analyze_security_control_change,
            ChangeType.SECURITY_CONTROL_REMOVED: self._analyze_security_control_change,
            ChangeType.PRIORITY_CHANGED: self._analyze_priority_change,
            ChangeType.DEPENDENCY_ADDED: self._analyze_dependency_change,
            ChangeType.DEPENDENCY_REMOVED: self._analyze_dependency_change
        }
    
    def analyze_change_impact(self, change_type: ChangeType, old_value: Any, 
                             new_value: Any, requirement: Requirement) -> Dict[str, Any]:
        """Analyze the security impact of a specific change."""
        if change_type in self.security_impact_rules:
            return self.security_impact_rules[change_type](old_value, new_value, requirement)
        else:
            return self._analyze_general_change(old_value, new_value, requirement)
    
    def _analyze_classification_change(self, old_value: str, new_value: str, 
                                     requirement: Requirement) -> Dict[str, Any]:
        """Analyze impact of classification level changes."""
        old_level = SecurityLevel(old_value) if old_value else SecurityLevel.UNCLASSIFIED
        new_level = SecurityLevel(new_value) if new_value else SecurityLevel.UNCLASSIFIED
        
        # Determine security impact based on classification change
        if new_level == SecurityLevel.TOP_SECRET and old_level != SecurityLevel.TOP_SECRET:
            impact_level = SecurityImpactLevel.CRITICAL
            details = "Upgrade to TOP SECRET requires additional security controls and access restrictions"
        elif old_level == SecurityLevel.TOP_SECRET and new_level != SecurityLevel.TOP_SECRET:
            impact_level = SecurityImpactLevel.HIGH
            details = "Downgrade from TOP SECRET may expose sensitive information"
        elif new_level == SecurityLevel.SECRET and old_level == SecurityLevel.UNCLASSIFIED:
            impact_level = SecurityImpactLevel.MEDIUM
            details = "Upgrade to SECRET requires enhanced security measures"
        else:
            impact_level = SecurityImpactLevel.LOW
            details = "Classification change within same security tier"
        
        return {
            "security_impact": impact_level,
            "security_impact_details": details,
            "affected_security_controls": self._get_affected_controls_for_classification(new_level),
            "operational_impact": f"Access control changes for {new_level} classification",
            "affected_systems": ["access_control", "audit_logging", "encryption"],
            "requires_approval": impact_level in [SecurityImpactLevel.HIGH, SecurityImpactLevel.CRITICAL]
        }
    
    def _analyze_security_control_change(self, old_value: Any, new_value: Any, 
                                        requirement: Requirement) -> Dict[str, Any]:
        """Analyze impact of security control changes."""
        if isinstance(new_value, list) and isinstance(old_value, list):
            added_controls = set(new_value) - set(old_value)
            removed_controls = set(old_value) - set(new_value)
            
            if added_controls:
                impact_level = SecurityImpactLevel.MEDIUM
                details = f"Added security controls: {', '.join(added_controls)}"
            elif removed_controls:
                impact_level = SecurityImpactLevel.HIGH
                details = f"Removed security controls: {', '.join(removed_controls)}"
            else:
                impact_level = SecurityImpactLevel.LOW
                details = "Security controls reordered or modified"
        else:
            impact_level = SecurityImpactLevel.MEDIUM
            details = "Security control configuration changed"
        
        return {
            "security_impact": impact_level,
            "security_impact_details": details,
            "affected_security_controls": list(added_controls) if 'added_controls' in locals() else [],
            "operational_impact": "Security posture and compliance requirements may change",
            "affected_systems": ["security_monitoring", "compliance_reporting"],
            "requires_approval": impact_level == SecurityImpactLevel.HIGH
        }
    
    def _analyze_priority_change(self, old_value: str, new_value: str, 
                                requirement: Requirement) -> Dict[str, Any]:
        """Analyze impact of priority changes."""
        old_priority = PriorityLevel(old_value) if old_value else PriorityLevel.MEDIUM
        new_priority = PriorityLevel(new_value) if new_value else PriorityLevel.MEDIUM
        
        if new_priority == PriorityLevel.CRITICAL and old_priority != PriorityLevel.CRITICAL:
            impact_level = SecurityImpactLevel.MEDIUM
            details = "Upgrade to CRITICAL priority may require additional security oversight"
        elif old_priority == PriorityLevel.CRITICAL and new_priority != PriorityLevel.CRITICAL:
            impact_level = SecurityImpactLevel.LOW
            details = "Downgrade from CRITICAL priority reduces security oversight requirements"
        else:
            impact_level = SecurityImpactLevel.LOW
            details = "Priority change within same security tier"
        
        return {
            "security_impact": impact_level,
            "security_impact_details": details,
            "affected_security_controls": [],
            "operational_impact": "Resource allocation and monitoring requirements may change",
            "affected_systems": ["resource_management", "monitoring"],
            "requires_approval": False
        }
    
    def _analyze_dependency_change(self, old_value: Any, new_value: Any, 
                                  requirement: Requirement) -> Dict[str, Any]:
        """Analyze impact of dependency changes."""
        impact_level = SecurityImpactLevel.MEDIUM
        details = "Dependency changes may affect security posture and risk assessment"
        
        return {
            "security_impact": impact_level,
            "security_impact_details": details,
            "affected_security_controls": ["dependency_analysis", "risk_assessment"],
            "operational_impact": "System integration and security boundaries may change",
            "affected_systems": ["integration_services", "risk_monitoring"],
            "requires_approval": True
        }
    
    def _analyze_general_change(self, old_value: Any, new_value: Any, 
                               requirement: Requirement) -> Dict[str, Any]:
        """Analyze impact of general changes."""
        return {
            "security_impact": SecurityImpactLevel.LOW,
            "security_impact_details": "General change with minimal security impact",
            "affected_security_controls": [],
            "operational_impact": "Standard operational impact assessment required",
            "affected_systems": [],
            "requires_approval": False
        }
    
    def _get_affected_controls_for_classification(self, classification: SecurityLevel) -> List[str]:
        """Get security controls affected by classification level."""
        control_mapping = {
            SecurityLevel.UNCLASSIFIED: ["basic_access_control", "audit_logging"],
            SecurityLevel.SECRET: ["enhanced_access_control", "encryption", "audit_logging", "monitoring"],
            SecurityLevel.TOP_SECRET: ["strict_access_control", "encryption", "audit_logging", "monitoring", "physical_security"]
        }
        return control_mapping.get(classification, [])


class VersionControlManager:
    """Manages version control and change tracking for requirements."""
    
    def __init__(self, knowledge_graph: KnowledgeGraphEngine):
        self.kg_engine = knowledge_graph
        self.security_analyzer = SecurityImpactAnalyzer()
        self._setup_version_control_schema()
    
    def _setup_version_control_schema(self):
        """Set up the version control schema in Neo4j."""
        with self.kg_engine.driver.session() as session:
            # Create constraints for version control
            constraints = [
                "CREATE CONSTRAINT change_id IF NOT EXISTS FOR (c:ChangeRecord) REQUIRE c.change_id IS UNIQUE",
                "CREATE CONSTRAINT version_history_id IF NOT EXISTS FOR (vh:VersionHistory) REQUIRE vh.requirement_id IS UNIQUE"
            ]
            
            for constraint in constraints:
                try:
                    session.run(constraint)
                except Exception as e:
                    logger.warning(f"Constraint creation warning: {e}")
            
            # Create indexes for performance
            indexes = [
                "CREATE INDEX change_timestamp IF NOT EXISTS FOR (c:ChangeRecord) ON (c.timestamp)",
                "CREATE INDEX change_requirement IF NOT EXISTS FOR (c:ChangeRecord) ON (c.requirement_id)",
                "CREATE INDEX change_type IF NOT EXISTS FOR (c:ChangeRecord) ON (c.change_type)",
                "CREATE INDEX security_impact IF NOT EXISTS FOR (c:ChangeRecord) ON (c.security_impact)"
            ]
            
            for index in indexes:
                try:
                    session.run(index)
                except Exception as e:
                    logger.warning(f"Index creation warning: {e}")
    
    def record_change(self, requirement_id: str, change_type: ChangeType, 
                     old_value: Any, new_value: Any, user_id: str, 
                     user_clearance: SecurityLevel) -> Optional[str]:
        """Record a change to a requirement with security impact analysis."""
        try:
            # Get the current requirement to analyze impact
            traceability = self.kg_engine.get_requirement_traceability(requirement_id)
            if "error" in traceability:
                logger.error(f"Cannot record change: {traceability['error']}")
                return None
            
            # Analyze security impact
            impact_analysis = self.security_analyzer.analyze_change_impact(
                change_type, old_value, new_value, traceability["requirement"]
            )
            
            # Create change record with unique ID
            import uuid
            change_record = ChangeRecord(
                change_id=f"CHG-{datetime.now().strftime('%Y%m%d-%H%M%S')}-{str(uuid.uuid4())[:8]}-{requirement_id}",
                requirement_id=requirement_id,
                change_type=change_type,
                old_value=str(old_value) if old_value is not None else None,
                new_value=str(new_value) if new_value is not None else None,
                user_id=user_id,
                user_clearance=user_clearance,
                security_impact=impact_analysis["security_impact"],
                security_impact_details=impact_analysis["security_impact_details"],
                affected_security_controls=impact_analysis["affected_security_controls"],
                operational_impact=impact_analysis["operational_impact"],
                affected_systems=impact_analysis["affected_systems"],
                requires_approval=impact_analysis["requires_approval"]
            )
            
            # Store in Neo4j
            self._store_change_record(change_record)
            
            # Update version history
            self._update_version_history(requirement_id, change_record)
            
            logger.info(f"Recorded change {change_record.change_id} for requirement {requirement_id}")
            return change_record.change_id
            
        except Exception as e:
            logger.error(f"Failed to record change: {e}")
            return None
    
    def _store_change_record(self, change_record: ChangeRecord):
        """Store a change record in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (c:ChangeRecord {
                change_id: $change_id,
                requirement_id: $requirement_id,
                change_type: $change_type,
                timestamp: $timestamp,
                user_id: $user_id,
                user_clearance: $user_clearance,
                old_value: $old_value,
                new_value: $new_value,
                security_impact: $security_impact,
                security_impact_details: $security_impact_details,
                affected_security_controls: $affected_security_controls,
                operational_impact: $operational_impact,
                affected_systems: $affected_systems,
                requires_approval: $requires_approval,
                approval_status: $approval_status
            })
            WITH c
            MATCH (r:Requirement {id: $requirement_id})
            MERGE (c)-[:RECORDS_CHANGE]->(r)
            """
            
            session.run(query, {
                "change_id": change_record.change_id,
                "requirement_id": change_record.requirement_id,
                "change_type": change_record.change_type,
                "timestamp": change_record.timestamp.isoformat(),
                "user_id": change_record.user_id,
                "user_clearance": change_record.user_clearance,
                "old_value": change_record.old_value,
                "new_value": change_record.new_value,
                "security_impact": change_record.security_impact,
                "security_impact_details": change_record.security_impact_details,
                "affected_security_controls": change_record.affected_security_controls,
                "operational_impact": change_record.operational_impact,
                "affected_systems": change_record.affected_systems,
                "requires_approval": change_record.requires_approval,
                "approval_status": change_record.approval_status
            })
    
    def _update_version_history(self, requirement_id: str, change_record: ChangeRecord):
        """Update the version history for a requirement."""
        with self.kg_engine.driver.session() as session:
            # Check if version history exists
            query = """
            MATCH (vh:VersionHistory {requirement_id: $requirement_id})
            RETURN vh
            """
            
            result = session.run(query, {"requirement_id": requirement_id})
            existing_history = result.single()
            
            if existing_history:
                # Update existing history
                update_query = """
                MATCH (vh:VersionHistory {requirement_id: $requirement_id})
                SET vh.current_version = vh.current_version + 1,
                    vh.total_changes = vh.total_changes + 1,
                    vh.last_modified = $timestamp
                """
                session.run(update_query, {
                    "requirement_id": requirement_id,
                    "timestamp": change_record.timestamp.isoformat()
                })
            else:
                # Create new version history
                create_query = """
                CREATE (vh:VersionHistory {
                    requirement_id: $requirement_id,
                    current_version: 1,
                    total_changes: 1,
                    first_created: $timestamp,
                    last_modified: $timestamp
                })
                WITH vh
                MATCH (r:Requirement {id: $requirement_id})
                MERGE (vh)-[:TRACKS_VERSION]->(r)
                """
                session.run(create_query, {
                    "requirement_id": requirement_id,
                    "timestamp": change_record.timestamp.isoformat()
                })
    
    def get_change_history(self, requirement_id: str, 
                          limit: int = 50) -> List[ChangeRecord]:
        """Get the change history for a requirement."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (c:ChangeRecord {requirement_id: $requirement_id})
                RETURN c
                ORDER BY c.timestamp DESC
                LIMIT $limit
                """
                
                result = session.run(query, {
                    "requirement_id": requirement_id,
                    "limit": limit
                })
                
                changes = []
                for record in result:
                    change_data = record["c"]
                    changes.append(ChangeRecord(**change_data))
                
                return changes
                
        except Exception as e:
            logger.error(f"Failed to get change history: {e}")
            return []
    
    def get_security_impact_summary(self, requirement_id: str, 
                                   days: int = 30) -> Dict[str, Any]:
        """Get a summary of security impact over a time period."""
        try:
            cutoff_date = datetime.now() - timedelta(days=days)
            
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (c:ChangeRecord {requirement_id: $requirement_id})
                WHERE c.timestamp >= $cutoff_date
                RETURN c.security_impact, c.security_impact_details, c.change_type
                ORDER BY c.timestamp DESC
                """
                
                result = session.run(query, {
                    "requirement_id": requirement_id,
                    "cutoff_date": cutoff_date.isoformat()
                })
                
                impact_summary = {
                    "total_changes": 0,
                    "high_impact_changes": 0,
                    "critical_impact_changes": 0,
                    "security_control_changes": 0,
                    "classification_changes": 0,
                    "recent_impacts": []
                }
                
                for record in result:
                    impact_summary["total_changes"] += 1
                    
                    if record["c.security_impact"] == SecurityImpactLevel.HIGH:
                        impact_summary["high_impact_changes"] += 1
                    elif record["c.security_impact"] == SecurityImpactLevel.CRITICAL:
                        impact_summary["critical_impact_changes"] += 1
                    
                    if record["c.change_type"] in [ChangeType.SECURITY_CONTROL_ADDED, 
                                                   ChangeType.SECURITY_CONTROL_REMOVED]:
                        impact_summary["security_control_changes"] += 1
                    elif record["c.change_type"] == ChangeType.CLASSIFICATION_CHANGED:
                        impact_summary["classification_changes"] += 1
                    
                    impact_summary["recent_impacts"].append({
                        "impact": record["c.security_impact"],
                        "details": record["c.security_impact_details"],
                        "change_type": record["c.change_type"]
                    })
                
                return impact_summary
                
        except Exception as e:
            logger.error(f"Failed to get security impact summary: {e}")
            return {}
    
    def approve_change(self, change_id: str, approver_id: str) -> bool:
        """Approve a change that requires approval."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (c:ChangeRecord {change_id: $change_id})
                SET c.approval_status = 'approved',
                    c.approved_by = $approver_id,
                    c.approval_timestamp = $timestamp
                RETURN c
                """
                
                result = session.run(query, {
                    "change_id": change_id,
                    "approver_id": approver_id,
                    "timestamp": datetime.now().isoformat()
                })
                
                if result.single():
                    logger.info(f"Change {change_id} approved by {approver_id}")
                    return True
                else:
                    logger.warning(f"Change {change_id} not found")
                    return False
                    
        except Exception as e:
            logger.error(f"Failed to approve change: {e}")
            return False
    
    def get_pending_approvals(self) -> List[ChangeRecord]:
        """Get all changes pending approval."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (c:ChangeRecord)
                WHERE c.requires_approval = true AND c.approval_status = 'pending'
                RETURN c
                ORDER BY c.timestamp ASC
                """
                
                result = session.run(query)
                
                pending_changes = []
                for record in result:
                    change_data = record["c"]
                    pending_changes.append(ChangeRecord(**change_data))
                
                return pending_changes
                
        except Exception as e:
            logger.error(f"Failed to get pending approvals: {e}")
            return []
