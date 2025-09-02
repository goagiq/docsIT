"""
Authorization Boundaries and Access Controls for ARMS.

This module provides comprehensive authorization boundary management,
access control enforcement, and boundary monitoring for requirements and systems.
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set, Tuple, Any
from enum import Enum
from pydantic import BaseModel, Field

from .models import Requirement, SecurityLevel, CriticalityLevel
from .knowledge_graph import KnowledgeGraphEngine

logger = logging.getLogger(__name__)


class BoundaryType(str, Enum):
    """Types of authorization boundaries."""
    SYSTEM_BOUNDARY = "system_boundary"  # System-level boundary
    REQUIREMENT_BOUNDARY = "requirement_boundary"  # Requirement-level boundary
    DATA_BOUNDARY = "data_boundary"  # Data classification boundary
    NETWORK_BOUNDARY = "network_boundary"  # Network segmentation boundary
    PHYSICAL_BOUNDARY = "physical_boundary"  # Physical access boundary


class AccessLevel(str, Enum):
    """Access levels for authorization boundaries."""
    NO_ACCESS = "no_access"  # No access permitted
    READ_ONLY = "read_only"  # Read-only access
    LIMITED_WRITE = "limited_write"  # Limited write access
    FULL_ACCESS = "full_access"  # Full access
    ADMINISTRATIVE = "administrative"  # Administrative access


class BoundaryStatus(str, Enum):
    """Status of authorization boundaries."""
    ACTIVE = "active"  # Boundary is active and enforced
    INACTIVE = "inactive"  # Boundary is inactive
    SUSPENDED = "suspended"  # Boundary is temporarily suspended
    UNDER_REVIEW = "under_review"  # Boundary is under review
    DEPRECATED = "deprecated"  # Boundary is deprecated


class AuthorizationBoundary(BaseModel):
    """Represents an authorization boundary."""
    boundary_id: str = Field(..., description="Unique identifier for the boundary")
    boundary_type: BoundaryType = Field(..., description="Type of authorization boundary")
    name: str = Field(..., description="Name of the boundary")
    description: str = Field(..., description="Description of the boundary")
    status: BoundaryStatus = Field(..., description="Current status of the boundary")
    created_date: datetime = Field(default_factory=datetime.now, description="When boundary was created")
    
    # Boundary configuration
    security_level: SecurityLevel = Field(..., description="Security level of the boundary")
    criticality_level: CriticalityLevel = Field(..., description="Criticality level of the boundary")
    enforcement_rules: List[str] = Field(default_factory=list, description="Enforcement rules")
    monitoring_requirements: List[str] = Field(default_factory=list, description="Monitoring requirements")
    
    # Boundary scope
    scope_description: str = Field(..., description="Description of what the boundary protects")
    included_entities: List[str] = Field(default_factory=list, description="Entities included in boundary")
    excluded_entities: List[str] = Field(default_factory=list, description="Entities excluded from boundary")


class AccessControlPolicy(BaseModel):
    """Represents an access control policy for a boundary."""
    policy_id: str = Field(..., description="Unique identifier for the policy")
    boundary_id: str = Field(..., description="ID of the boundary this policy applies to")
    policy_name: str = Field(..., description="Name of the access control policy")
    description: str = Field(..., description="Description of the policy")
    created_date: datetime = Field(default_factory=datetime.now, description="When policy was created")
    
    # Policy configuration
    default_access_level: AccessLevel = Field(..., description="Default access level")
    role_based_access: Dict[str, AccessLevel] = Field(default_factory=dict, description="Role-based access levels")
    attribute_based_access: Dict[str, str] = Field(default_factory=dict, description="Attribute-based access rules")
    time_based_restrictions: List[str] = Field(default_factory=list, description="Time-based access restrictions")
    
    # Policy enforcement
    enforcement_priority: int = Field(..., description="Priority for policy enforcement (1=highest)")
    requires_approval: bool = Field(default=False, description="Whether access requires approval")
    approval_workflow: Optional[str] = Field(None, description="Approval workflow to follow")


class AccessRequest(BaseModel):
    """Represents a request for access to a boundary."""
    request_id: str = Field(..., description="Unique identifier for the access request")
    requester_id: str = Field(..., description="ID of the person requesting access")
    boundary_id: str = Field(..., description="ID of the boundary access is requested for")
    requested_access_level: AccessLevel = Field(..., description="Requested access level")
    justification: str = Field(..., description="Justification for access request")
    created_date: datetime = Field(default_factory=datetime.now, description="When request was created")
    
    # Request details
    requested_duration: Optional[str] = Field(None, description="Requested duration of access")
    business_need: str = Field(..., description="Business need for access")
    risk_assessment: Optional[str] = Field(None, description="Risk assessment of access")
    
    # Request status
    status: str = Field(default="pending", description="Current status of request")
    approver_id: Optional[str] = Field(None, description="ID of person who approved/denied")
    approval_date: Optional[datetime] = Field(None, description="When request was approved/denied")
    approval_notes: Optional[str] = Field(None, description="Notes from approver")


class BoundaryViolation(BaseModel):
    """Represents a violation of an authorization boundary."""
    violation_id: str = Field(..., description="Unique identifier for the violation")
    boundary_id: str = Field(..., description="ID of the boundary that was violated")
    violator_id: str = Field(..., description="ID of the person who violated the boundary")
    violation_type: str = Field(..., description="Type of violation")
    description: str = Field(..., description="Description of the violation")
    detected_date: datetime = Field(default_factory=datetime.now, description="When violation was detected")
    
    # Violation details
    severity: str = Field(..., description="Severity of the violation")
    impact_assessment: str = Field(..., description="Assessment of violation impact")
    affected_entities: List[str] = Field(default_factory=list, description="Entities affected by violation")
    
    # Response and resolution
    response_required: bool = Field(default=True, description="Whether response is required")
    response_deadline: Optional[datetime] = Field(None, description="Deadline for response")
    resolution_status: str = Field(default="open", description="Current resolution status")
    resolution_notes: Optional[str] = Field(None, description="Notes on resolution")


class AuthorizationBoundaryManager:
    """Manages authorization boundaries and access controls."""
    
    def __init__(self, knowledge_graph: KnowledgeGraphEngine):
        self.kg_engine = knowledge_graph
        self._setup_authorization_schema()
    
    def _setup_authorization_schema(self):
        """Set up the authorization schema in Neo4j."""
        with self.kg_engine.driver.session() as session:
            # Create constraints for authorization entities
            constraints = [
                "CREATE CONSTRAINT authorization_boundary_id IF NOT EXISTS FOR (ab:AuthorizationBoundary) REQUIRE ab.boundary_id IS UNIQUE",
                "CREATE CONSTRAINT access_control_policy_id IF NOT EXISTS FOR (acp:AccessControlPolicy) REQUIRE acp.policy_id IS UNIQUE",
                "CREATE CONSTRAINT access_request_id IF NOT EXISTS FOR (ar:AccessRequest) REQUIRE ar.request_id IS UNIQUE",
                "CREATE CONSTRAINT boundary_violation_id IF NOT EXISTS FOR (bv:BoundaryViolation) REQUIRE bv.violation_id IS UNIQUE"
            ]
            
            for constraint in constraints:
                try:
                    session.run(constraint)
                except Exception as e:
                    logger.warning(f"Constraint creation warning: {e}")
            
            # Create indexes for performance
            indexes = [
                "CREATE INDEX boundary_type IF NOT EXISTS FOR (ab:AuthorizationBoundary) ON (ab.boundary_type)",
                "CREATE INDEX boundary_status IF NOT EXISTS FOR (ab:AuthorizationBoundary) ON (ab.status)",
                "CREATE INDEX access_request_status IF NOT EXISTS FOR (ar:AccessRequest) ON (ar.status)",
                "CREATE INDEX violation_severity IF NOT EXISTS FOR (bv:BoundaryViolation) ON (bv.severity)"
            ]
            
            for index in indexes:
                try:
                    session.run(index)
                except Exception as e:
                    logger.warning(f"Index creation warning: {e}")
    
    def create_authorization_boundary(self, boundary_type: BoundaryType, name: str, 
                                    description: str, security_level: SecurityLevel,
                                    criticality_level: CriticalityLevel, scope_description: str) -> Optional[str]:
        """Create a new authorization boundary."""
        try:
            import uuid
            boundary_id = f"BOUNDARY-{str(uuid.uuid4())[:8]}"
            
            # Create boundary record
            boundary = AuthorizationBoundary(
                boundary_id=boundary_id,
                boundary_type=boundary_type,
                name=name,
                description=description,
                status=BoundaryStatus.ACTIVE,
                security_level=security_level,
                criticality_level=criticality_level,
                scope_description=scope_description
            )
            
            # Store in Neo4j
            self._store_authorization_boundary(boundary)
            
            logger.info(f"Created authorization boundary: {boundary_id}")
            return boundary_id
            
        except Exception as e:
            logger.error(f"Failed to create authorization boundary: {e}")
            return None
    
    def _store_authorization_boundary(self, boundary: AuthorizationBoundary):
        """Store an authorization boundary in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (ab:AuthorizationBoundary {
                boundary_id: $boundary_id,
                boundary_type: $boundary_type,
                name: $name,
                description: $description,
                status: $status,
                security_level: $security_level,
                criticality_level: $criticality_level,
                scope_description: $scope_description,
                enforcement_rules: $enforcement_rules,
                monitoring_requirements: $monitoring_requirements,
                included_entities: $included_entities,
                excluded_entities: $excluded_entities,
                created_date: $created_date
            })
            """
            
            session.run(query, {
                "boundary_id": boundary.boundary_id,
                "boundary_type": boundary.boundary_type,
                "name": boundary.boundary_id,
                "description": boundary.description,
                "status": boundary.status,
                "security_level": boundary.security_level,
                "criticality_level": boundary.criticality_level,
                "scope_description": boundary.scope_description,
                "enforcement_rules": boundary.enforcement_rules,
                "monitoring_requirements": boundary.monitoring_requirements,
                "included_entities": boundary.included_entities,
                "excluded_entities": boundary.excluded_entities,
                "created_date": boundary.created_date.isoformat()
            })
    
    def create_access_control_policy(self, boundary_id: str, policy_name: str,
                                   description: str, default_access_level: AccessLevel,
                                   enforcement_priority: int) -> Optional[str]:
        """Create an access control policy for a boundary."""
        try:
            import uuid
            policy_id = f"POLICY-{str(uuid.uuid4())[:8]}"
            
            # Create policy record
            policy = AccessControlPolicy(
                policy_id=policy_id,
                boundary_id=boundary_id,
                policy_name=policy_name,
                description=description,
                default_access_level=default_access_level,
                enforcement_priority=enforcement_priority
            )
            
            # Store in Neo4j
            self._store_access_control_policy(policy)
            
            logger.info(f"Created access control policy: {policy_id}")
            return policy_id
            
        except Exception as e:
            logger.error(f"Failed to create access control policy: {e}")
            return None
    
    def _store_access_control_policy(self, policy: AccessControlPolicy):
        """Store an access control policy in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (acp:AccessControlPolicy {
                policy_id: $policy_id,
                boundary_id: $boundary_id,
                policy_name: $policy_name,
                description: $description,
                default_access_level: $default_access_level,
                role_based_access: $role_based_access,
                attribute_based_access: $attribute_based_access,
                time_based_restrictions: $time_based_restrictions,
                enforcement_priority: $enforcement_priority,
                requires_approval: $requires_approval,
                approval_workflow: $approval_workflow,
                created_date: $created_date
            })
            WITH acp
            MATCH (ab:AuthorizationBoundary {boundary_id: $boundary_id})
            MERGE (acp)-[:CONTROLS_ACCESS_TO]->(ab)
            """
            
            session.run(query, {
                "policy_id": policy.policy_id,
                "boundary_id": policy.boundary_id,
                "policy_name": policy.policy_name,
                "description": policy.description,
                "default_access_level": policy.default_access_level,
                "role_based_access": policy.role_based_access if policy.role_based_access else [],
                "attribute_based_access": policy.attribute_based_access if policy.attribute_based_access else [],
                "time_based_restrictions": policy.time_based_restrictions if policy.time_based_restrictions else [],
                "enforcement_priority": policy.enforcement_priority,
                "requires_approval": policy.requires_approval,
                "approval_workflow": policy.approval_workflow,
                "created_date": policy.created_date.isoformat()
            })
    
    def request_access(self, requester_id: str, boundary_id: str,
                      requested_access_level: AccessLevel, justification: str,
                      business_need: str, requested_duration: Optional[str] = None) -> Optional[str]:
        """Request access to an authorization boundary."""
        try:
            import uuid
            request_id = f"ACCESS-REQ-{str(uuid.uuid4())[:8]}"
            
            # Create access request record
            access_request = AccessRequest(
                request_id=request_id,
                requester_id=requester_id,
                boundary_id=boundary_id,
                requested_access_level=requested_access_level,
                justification=justification,
                business_need=business_need,
                requested_duration=requested_duration
            )
            
            # Store in Neo4j
            self._store_access_request(access_request)
            
            logger.info(f"Created access request: {request_id}")
            return request_id
            
        except Exception as e:
            logger.error(f"Failed to create access request: {e}")
            return None
    
    def _store_access_request(self, access_request: AccessRequest):
        """Store an access request in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (ar:AccessRequest {
                request_id: $request_id,
                requester_id: $requester_id,
                boundary_id: $boundary_id,
                requested_access_level: $requested_access_level,
                justification: $justification,
                business_need: $business_need,
                requested_duration: $requested_duration,
                risk_assessment: $risk_assessment,
                status: $status,
                approver_id: $approver_id,
                approval_date: $approval_date,
                approval_notes: $approval_notes,
                created_date: $created_date
            })
            WITH ar
            MATCH (ab:AuthorizationBoundary {boundary_id: $boundary_id})
            MERGE (ar)-[:REQUESTS_ACCESS_TO]->(ab)
            """
            
            session.run(query, {
                "request_id": access_request.request_id,
                "requester_id": access_request.requester_id,
                "boundary_id": access_request.boundary_id,
                "requested_access_level": access_request.requested_access_level,
                "justification": access_request.justification,
                "business_need": access_request.business_need,
                "requested_duration": access_request.requested_duration,
                "risk_assessment": access_request.risk_assessment,
                "status": access_request.status,
                "approver_id": access_request.approver_id,
                "approval_date": access_request.approval_date.isoformat() if access_request.approval_date else None,
                "approval_notes": access_request.approval_notes,
                "created_date": access_request.created_date.isoformat()
            })
    
    def approve_access_request(self, request_id: str, approver_id: str,
                             approval_notes: Optional[str] = None) -> bool:
        """Approve an access request."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (ar:AccessRequest {request_id: $request_id})
                SET ar.status = 'approved',
                    ar.approver_id = $approver_id,
                    ar.approval_date = $approval_date,
                    ar.approval_notes = $approval_notes
                RETURN ar
                """
                
                result = session.run(query, {
                    "request_id": request_id,
                    "approver_id": approver_id,
                    "approval_date": datetime.now().isoformat(),
                    "approval_notes": approval_notes
                })
                
                if result.single():
                    logger.info(f"Approved access request: {request_id}")
                    return True
                else:
                    logger.error(f"Access request not found: {request_id}")
                    return False
                    
        except Exception as e:
            logger.error(f"Failed to approve access request: {e}")
            return False
    
    def deny_access_request(self, request_id: str, approver_id: str,
                          denial_notes: str) -> bool:
        """Deny an access request."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (ar:AccessRequest {request_id: $request_id})
                SET ar.status = 'denied',
                    ar.approver_id = $approver_id,
                    ar.approval_date = $approval_date,
                    ar.approval_notes = $denial_notes
                RETURN ar
                """
                
                result = session.run(query, {
                    "request_id": request_id,
                    "approver_id": approver_id,
                    "approval_date": datetime.now().isoformat(),
                    "denial_notes": denial_notes
                })
                
                if result.single():
                    logger.info(f"Denied access request: {request_id}")
                    return True
                else:
                    logger.error(f"Access request not found: {request_id}")
                    return False
                    
        except Exception as e:
            logger.error(f"Failed to deny access request: {e}")
            return False
    
    def record_boundary_violation(self, boundary_id: str, violator_id: str,
                                violation_type: str, description: str,
                                severity: str, impact_assessment: str) -> Optional[str]:
        """Record a violation of an authorization boundary."""
        try:
            import uuid
            violation_id = f"VIOLATION-{str(uuid.uuid4())[:8]}"
            
            # Create violation record
            violation = BoundaryViolation(
                violation_id=violation_id,
                boundary_id=boundary_id,
                violator_id=violator_id,
                violation_type=violation_type,
                description=description,
                severity=severity,
                impact_assessment=impact_assessment
            )
            
            # Store in Neo4j
            self._store_boundary_violation(violation)
            
            logger.info(f"Recorded boundary violation: {violation_id}")
            return violation_id
            
        except Exception as e:
            logger.error(f"Failed to record boundary violation: {e}")
            return None
    
    def _store_boundary_violation(self, violation: BoundaryViolation):
        """Store a boundary violation in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (bv:BoundaryViolation {
                violation_id: $violation_id,
                boundary_id: $boundary_id,
                violator_id: $violator_id,
                violation_type: $violation_type,
                description: $description,
                severity: $severity,
                impact_assessment: $impact_assessment,
                affected_entities: $affected_entities,
                response_required: $response_required,
                response_deadline: $response_deadline,
                resolution_status: $resolution_status,
                resolution_notes: $resolution_notes,
                detected_date: $detected_date
            })
            WITH bv
            MATCH (ab:AuthorizationBoundary {boundary_id: $boundary_id})
            MERGE (bv)-[:VIOLATES]->(ab)
            """
            
            session.run(query, {
                "violation_id": violation.violation_id,
                "boundary_id": violation.boundary_id,
                "violator_id": violation.violator_id,
                "violation_type": violation.violation_type,
                "description": violation.description,
                "severity": violation.severity,
                "impact_assessment": violation.impact_assessment,
                "affected_entities": violation.affected_entities,
                "response_required": violation.response_required,
                "response_deadline": violation.response_deadline.isoformat() if violation.response_deadline else None,
                "resolution_status": violation.resolution_status,
                "resolution_notes": violation.resolution_notes,
                "detected_date": violation.detected_date.isoformat()
            })
    
    def get_boundary_summary(self) -> Dict[str, Any]:
        """Get a summary of all authorization boundaries and access controls."""
        try:
            with self.kg_engine.driver.session() as session:
                # Count boundaries by type and status
                query = """
                MATCH (ab:AuthorizationBoundary)
                RETURN ab.boundary_type as type, ab.status as status, count(ab) as count
                ORDER BY type, status
                """
                
                result = session.run(query)
                boundary_summary = {}
                for record in result:
                    boundary_type = record["type"]
                    status = record["status"]
                    count = record["count"]
                    
                    if boundary_type not in boundary_summary:
                        boundary_summary[boundary_type] = {}
                    boundary_summary[boundary_type][status] = count
                
                # Count access requests by status
                query = """
                MATCH (ar:AccessRequest)
                RETURN ar.status as status, count(ar) as count
                ORDER BY count DESC
                """
                
                result = session.run(query)
                access_request_summary = {record["status"]: record["count"] for record in result}
                
                # Count violations by severity
                query = """
                MATCH (bv:BoundaryViolation)
                RETURN bv.severity as severity, count(bv) as count
                ORDER BY count DESC
                """
                
                result = session.run(query)
                violation_summary = {record["severity"]: record["count"] for record in result}
                
                # Get total counts
                total_boundaries = sum(sum(status_counts.values()) for status_counts in boundary_summary.values())
                total_access_requests = sum(access_request_summary.values())
                total_violations = sum(violation_summary.values())
                
                return {
                    "total_boundaries": total_boundaries,
                    "total_access_requests": total_access_requests,
                    "total_violations": total_violations,
                    "boundaries_by_type": boundary_summary,
                    "access_requests_by_status": access_request_summary,
                    "violations_by_severity": violation_summary,
                    "active_boundaries": sum(status_counts.get("active", 0) for status_counts in boundary_summary.values()),
                    "pending_requests": access_request_summary.get("pending", 0),
                    "open_violations": violation_summary.get("open", 0)
                }
                
        except Exception as e:
            logger.error(f"Failed to get boundary summary: {e}")
            return {}
    
    def check_access_permission(self, user_id: str, boundary_id: str,
                               requested_access: AccessLevel) -> Tuple[bool, str]:
        """Check if a user has permission to access a boundary."""
        try:
            with self.kg_engine.driver.session() as session:
                # Check if user has an approved access request
                query = """
                MATCH (ar:AccessRequest {requester_id: $user_id, boundary_id: $boundary_id})
                WHERE ar.status = 'approved'
                RETURN ar.requested_access_level as requested_access_level, ar.approval_date as approval_date
                ORDER BY ar.approval_date DESC
                LIMIT 1
                """
                
                result = session.run(query, {
                    "user_id": user_id,
                    "boundary_id": boundary_id
                })
                
                approved_request = result.single()
                
                if approved_request:
                    approved_level = approved_request.get("requested_access_level")
                    if approved_level:
                        # Check if requested access level is within approved level
                        if self._access_level_implies(approved_level, requested_access):
                            return True, f"Access granted based on approved request: {approved_level}"
                        else:
                            return False, f"Requested access level {requested_access} exceeds approved level {approved_level}"
                    else:
                        return False, "Approved request missing access level information"
                else:
                    return False, "No approved access request found for this boundary"
                    
        except Exception as e:
            logger.error(f"Failed to check access permission: {e}")
            return False, f"Error checking access permission: {e}"
    
    def _access_level_implies(self, granted_level: AccessLevel, requested_level: AccessLevel) -> bool:
        """Check if a granted access level implies the requested access level."""
        # Define access level hierarchy (from lowest to highest)
        access_hierarchy = [
            AccessLevel.NO_ACCESS,
            AccessLevel.READ_ONLY,
            AccessLevel.LIMITED_WRITE,
            AccessLevel.FULL_ACCESS,
            AccessLevel.ADMINISTRATIVE
        ]
        
        try:
            granted_index = access_hierarchy.index(granted_level)
            requested_index = access_hierarchy.index(requested_level)
            return granted_index >= requested_index
        except ValueError:
            # If levels are not in hierarchy, assume no implication
            return False
