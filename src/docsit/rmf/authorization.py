"""
Authorization Management for RMF integration.

This module provides comprehensive authorization management including:
- System authorization workflows
- Risk acceptance tracking
- Authority delegation
- Authorization monitoring
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from enum import Enum
from pydantic import BaseModel

from .models import (
    AuthorizationStatus,
    RiskAssessment,
    Requirement,
    SecurityControl
)

logger = logging.getLogger(__name__)


class AuthorityLevel(str, Enum):
    """Authority levels for authorization decisions."""
    SYSTEM_OWNER = "system_owner"
    INFORMATION_OWNER = "information_owner"
    AUTHORIZING_OFFICIAL = "authorizing_official"
    RISK_EXECUTIVE = "risk_executive"
    SECURITY_OFFICER = "security_officer"


class DecisionType(str, Enum):
    """Types of authorization decisions."""
    APPROVE = "approve"
    DENY = "deny"
    CONDITIONAL_APPROVAL = "conditional_approval"
    DEFER = "defer"
    ESCALATE = "escalate"


class AuthorizationRequest(BaseModel):
    """Authorization request model."""
    request_id: str
    system_id: str
    requester: str
    request_date: datetime
    justification: str
    risk_summary: str
    requested_authority: AuthorityLevel
    supporting_documents: List[str] = []
    status: str = "pending"


class AuthorizationDecision(BaseModel):
    """Authorization decision model."""
    decision_id: str
    request_id: str
    decision_type: DecisionType
    decision_date: datetime
    decision_authority: str
    authority_level: AuthorityLevel
    rationale: str
    conditions: List[str] = []
    expiration_date: Optional[datetime] = None
    risk_acceptance: Optional[str] = None


class AuthorityTracker:
    """Track authorization authorities and their levels."""
    
    def __init__(self):
        """Initialize the authority tracker."""
        self.authorities = {}
        self.delegations = {}
    
    def register_authority(self, authority_id: str, name: str, 
                          level: AuthorityLevel, contact_info: Dict):
        """Register a new authority."""
        self.authorities[authority_id] = {
            "name": name,
            "level": level,
            "contact_info": contact_info,
            "registration_date": datetime.now(),
            "active": True
        }
        logger.info(f"Registered authority {authority_id} at level {level.value}")
    
    def get_authority(self, authority_id: str) -> Optional[Dict]:
        """Get authority information."""
        return self.authorities.get(authority_id)
    
    def get_authorities_by_level(self, level: AuthorityLevel) -> List[Dict]:
        """Get all authorities at a specific level."""
        return [
            auth for auth in self.authorities.values()
            if auth["level"] == level and auth["active"]
        ]
    
    def delegate_authority(self, from_authority: str, to_authority: str,
                          scope: str, expiration: datetime):
        """Delegate authority from one person to another."""
        self.delegations[f"{from_authority}:{to_authority}"] = {
            "from": from_authority,
            "to": to_authority,
            "scope": scope,
            "delegation_date": datetime.now(),
            "expiration_date": expiration,
            "active": True
        }
        logger.info(f"Delegated authority from {from_authority} to {to_authority}")


class RiskAcceptor:
    """Manage risk acceptance decisions."""
    
    def __init__(self):
        """Initialize the risk acceptor."""
        self.acceptance_records = {}
    
    def accept_risk(self, risk_id: str, authority: str, 
                   acceptance_level: AuthorityLevel, rationale: str,
                   conditions: List[str] = []) -> str:
        """Accept a specific risk."""
        acceptance_id = f"RA-{risk_id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        self.acceptance_records[acceptance_id] = {
            "risk_id": risk_id,
            "authority": authority,
            "acceptance_level": acceptance_level,
            "acceptance_date": datetime.now(),
            "rationale": rationale,
            "conditions": conditions,
            "status": "active"
        }
        
        logger.info(f"Risk {risk_id} accepted by {authority}")
        return acceptance_id
    
    def get_risk_acceptance(self, risk_id: str) -> Optional[Dict]:
        """Get risk acceptance record for a specific risk."""
        for record in self.acceptance_records.values():
            if record["risk_id"] == risk_id and record["status"] == "active":
                return record
        return None
    
    def revoke_risk_acceptance(self, acceptance_id: str, 
                              revoked_by: str, reason: str):
        """Revoke a risk acceptance decision."""
        if acceptance_id in self.acceptance_records:
            self.acceptance_records[acceptance_id]["status"] = "revoked"
            self.acceptance_records[acceptance_id]["revocation_date"] = datetime.now()
            self.acceptance_records[acceptance_id]["revoked_by"] = revoked_by
            self.acceptance_records[acceptance_id]["revocation_reason"] = reason
            
            logger.info(f"Risk acceptance {acceptance_id} revoked by {revoked_by}")


class AuthorizationWorkflow:
    """Manage authorization workflows."""
    
    def __init__(self):
        """Initialize the authorization workflow."""
        self.workflows = {}
        self.current_requests = {}
    
    def create_authorization_request(self, system_id: str, requester: str,
                                   justification: str, risk_summary: str,
                                   requested_authority: AuthorityLevel) -> str:
        """Create a new authorization request."""
        request_id = f"AUTH-{system_id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        request = AuthorizationRequest(
            request_id=request_id,
            system_id=system_id,
            requester=requester,
            request_date=datetime.now(),
            justification=justification,
            risk_summary=risk_summary,
            requested_authority=requested_authority
        )
        
        self.current_requests[request_id] = request
        logger.info(f"Created authorization request {request_id} for system {system_id}")
        
        return request_id
    
    def process_authorization_request(self, request_id: str, 
                                   decision_type: DecisionType,
                                   decision_authority: str,
                                   authority_level: AuthorityLevel,
                                   rationale: str,
                                   conditions: List[str] = []) -> str:
        """Process an authorization request and make a decision."""
        if request_id not in self.current_requests:
            raise ValueError(f"Authorization request {request_id} not found")
        
        request = self.current_requests[request_id]
        
        # Create decision
        decision_id = f"DEC-{request_id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        decision = AuthorizationDecision(
            decision_id=decision_id,
            request_id=request_id,
            decision_type=decision_type,
            decision_date=datetime.now(),
            decision_authority=decision_authority,
            authority_level=authority_level,
            rationale=rationale,
            conditions=conditions
        )
        
        # Set expiration date based on decision type
        if decision_type == DecisionType.APPROVE:
            decision.expiration_date = datetime.now() + timedelta(days=365)  # 1 year
        elif decision_type == DecisionType.CONDITIONAL_APPROVAL:
            decision.expiration_date = datetime.now() + timedelta(days=180)  # 6 months
        
        # Store decision
        if request_id not in self.workflows:
            self.workflows[request_id] = []
        self.workflows[request_id].append(decision)
        
        # Update request status
        request.status = decision_type.value
        
        logger.info(f"Processed authorization request {request_id} with decision {decision_type.value}")
        
        return decision_id
    
    def get_authorization_status(self, system_id: str) -> Dict:
        """Get current authorization status for a system."""
        # Find requests for this system
        system_requests = [
            req for req in self.current_requests.values()
            if req.system_id == system_id
        ]
        
        if not system_requests:
            return {"status": "no_authorization_request"}
        
        # Get the most recent request
        latest_request = max(system_requests, key=lambda x: x.request_date)
        
        # Get decisions for this request
        decisions = self.workflows.get(latest_request.request_id, [])
        
        if not decisions:
            return {
                "status": "pending",
                "request_id": latest_request.request_id,
                "request_date": latest_request.request_date
            }
        
        # Get the most recent decision
        latest_decision = max(decisions, key=lambda x: x.decision_date)
        
        return {
            "status": latest_decision.decision_type.value,
            "request_id": latest_request.request_id,
            "decision_id": latest_decision.decision_id,
            "decision_date": latest_decision.decision_date,
            "decision_authority": latest_decision.decision_authority,
            "expiration_date": latest_decision.expiration_date,
            "conditions": latest_decision.conditions
        }


class AuthorizationManager:
    """Main authorization manager for RMF integration."""
    
    def __init__(self):
        """Initialize the authorization manager."""
        self.authority_tracker = AuthorityTracker()
        self.risk_acceptor = RiskAcceptor()
        self.authorization_workflow = AuthorizationWorkflow()
        
        logger.info("Authorization Manager initialized")
    
    def request_authorization(self, system_id: str, requester: str,
                            justification: str, risk_summary: str,
                            requested_authority: AuthorityLevel) -> str:
        """Request authorization for a system."""
        return self.authorization_workflow.create_authorization_request(
            system_id, requester, justification, risk_summary, requested_authority
        )
    
    def process_authorization(self, request_id: str, decision_type: DecisionType,
                           decision_authority: str, authority_level: AuthorityLevel,
                           rationale: str, conditions: List[str] = []) -> str:
        """Process an authorization request."""
        return self.authorization_workflow.process_authorization_request(
            request_id, decision_type, decision_authority, authority_level,
            rationale, conditions
        )
    
    def manage_risk_acceptance(self, risk_id: str, authority: str,
                             acceptance_level: AuthorityLevel, rationale: str,
                             conditions: List[str] = []) -> str:
        """Accept a risk with specified conditions."""
        return self.risk_acceptor.accept_risk(
            risk_id, authority, acceptance_level, rationale, conditions
        )
    
    def get_system_authorization_status(self, system_id: str) -> Dict:
        """Get current authorization status for a system."""
        return self.authorization_workflow.get_authorization_status(system_id)
    
    def register_authority(self, authority_id: str, name: str,
                          level: AuthorityLevel, contact_info: Dict):
        """Register a new authority."""
        self.authority_tracker.register_authority(authority_id, name, level, contact_info)
    
    def get_authorities_by_level(self, level: AuthorityLevel) -> List[Dict]:
        """Get all authorities at a specific level."""
        return self.authority_tracker.get_authorities_by_level(level)
    
    def continuous_authorization_monitoring(self, system_id: str) -> Dict:
        """Monitor authorization status continuously."""
        current_status = self.get_system_authorization_status(system_id)
        
        # Check for expiring authorizations
        if "expiration_date" in current_status and current_status["expiration_date"]:
            expiration_date = current_status["expiration_date"]
            days_until_expiration = (expiration_date - datetime.now()).days
            
            if days_until_expiration <= 30:
                current_status["expiration_warning"] = True
                current_status["days_until_expiration"] = days_until_expiration
            else:
                current_status["expiration_warning"] = False
                current_status["days_until_expiration"] = days_until_expiration
        
        return current_status
