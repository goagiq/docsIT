"""
Data models for the Risk Management Framework (RMF) integration.

This module defines the core data structures for requirements, security controls,
risk assessments, and authorization management.
"""

from datetime import datetime
from typing import List, Optional, Tuple, Dict
from enum import Enum
from pydantic import BaseModel, Field


class PriorityLevel(str, Enum):
    """Priority levels for requirements."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class SecurityLevel(str, Enum):
    """Security classification levels."""
    UNCLASSIFIED = "unclassified"
    SECRET = "secret"
    TOP_SECRET = "top_secret"
    SCI = "sci"  # Sensitive Compartmented Information


class CriticalityLevel(str, Enum):
    """Operational criticality levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ImpactLevel(str, Enum):
    """FIPS 199 impact levels."""
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"


class ControlStatus(str, Enum):
    """Security control implementation status."""
    NOT_IMPLEMENTED = "not_implemented"
    PARTIALLY_IMPLEMENTED = "partially_implemented"
    IMPLEMENTED = "implemented"
    EFFECTIVE = "effective"


class RiskLevel(str, Enum):
    """Risk levels for assessment."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class RiskTrend(str, Enum):
    """Risk trend indicators."""
    INCREASING = "increasing"
    DECREASING = "decreasing"
    STABLE = "stable"
    UNKNOWN = "unknown"


class AuthorizationStatus(str, Enum):
    """System authorization status."""
    PENDING = "pending"
    AUTHORIZED = "authorized"
    DENIED = "denied"
    EXPIRED = "expired"
    REVOKED = "revoked"


class Stakeholder(BaseModel):
    """Stakeholder information."""
    id: str
    name: str
    role: str
    clearance_level: SecurityLevel
    contact_info: Dict[str, str]
    responsibilities: List[str]


class Version(BaseModel):
    """Version information for requirements."""
    version_number: str
    created_date: datetime
    created_by: str
    change_description: str
    security_impact: str
    approval_status: str


class OperationalContext(BaseModel):
    """Operational context for requirements."""
    mission_area: str
    operational_unit: str
    operational_tempo: str
    deployment_environment: str
    critical_functions: List[str]


class SecurityCategorization(BaseModel):
    """FIPS 199 security categorization."""
    confidentiality_level: ImpactLevel = Field(
        ..., description="Confidentiality impact level"
    )
    integrity_level: ImpactLevel = Field(
        ..., description="Integrity impact level"
    )
    availability_level: ImpactLevel = Field(
        ..., description="Availability impact level"
    )
    overall_impact: ImpactLevel = Field(
        ..., description="Overall system impact level"
    )
    categorization_date: datetime = Field(default_factory=datetime.now)
    categorized_by: str
    justification: str


class AssessmentResult(BaseModel):
    """Security control assessment result."""
    assessment_date: datetime
    assessor: str
    result: str
    findings: List[str]
    recommendations: List[str]
    remediation_plan: Optional[str] = None
    next_assessment_date: Optional[datetime] = None


class SecurityControl(BaseModel):
    """NIST SP 800-53 security control."""
    control_id: str = Field(..., description="Control identifier (e.g., AC-1)")
    control_title: str = Field(..., description="Control title")
    control_family: str = Field(..., description="Control family (e.g., Access Control)")
    implementation_status: ControlStatus = Field(default=ControlStatus.NOT_IMPLEMENTED)
    assessment_results: List[AssessmentResult] = Field(default_factory=list)
    remediation_plan: Optional[str] = None
    risk_mitigation: Optional[str] = None
    implementation_date: Optional[datetime] = None
    last_assessment_date: Optional[datetime] = None
    next_assessment_date: Optional[datetime] = None


class PrivacyControl(BaseModel):
    """Privacy control information."""
    control_id: str
    control_title: str
    implementation_status: ControlStatus
    privacy_impact_assessment: Optional[str] = None
    data_handling_procedures: List[str] = Field(default_factory=list)


class RiskAssessment(BaseModel):
    """Risk assessment with predictive capabilities."""
    risk_score: float = Field(..., ge=0.0, le=10.0, description="Risk score from 0-10")
    risk_level: RiskLevel = Field(..., description="Qualitative risk level")
    threat_actors: List[str] = Field(default_factory=list, description="Identified threat actors")
    vulnerabilities: List[str] = Field(default_factory=list, description="Identified vulnerabilities")
    impact_assessment: str = Field(..., description="Assessment of potential impact")
    likelihood: float = Field(..., ge=0.0, le=1.0, description="Likelihood of occurrence (0-1)")
    risk_trend: RiskTrend = Field(default=RiskTrend.UNKNOWN, description="Risk trend indicator")
    predicted_risk: Optional[float] = Field(None, ge=0.0, le=10.0, description="ML-predicted future risk")
    confidence_interval: Optional[Tuple[float, float]] = Field(None, description="Confidence interval for prediction")
    assessment_date: datetime = Field(default_factory=datetime.now)
    assessor: str
    next_assessment_date: Optional[datetime] = None


class ContinuousMonitoring(BaseModel):
    """Continuous monitoring configuration and status."""
    monitoring_enabled: bool = Field(default=True)
    monitoring_frequency: str = Field(default="daily", description="Monitoring frequency")
    last_monitoring_check: Optional[datetime] = None
    next_monitoring_check: Optional[datetime] = None
    monitoring_metrics: List[str] = Field(default_factory=list)
    alert_thresholds: Dict[str, float] = Field(default_factory=dict)
    monitoring_status: str = Field(default="active")


class Requirement(BaseModel):
    """Requirement with comprehensive RMF integration."""
    id: str = Field(..., description="Unique requirement identifier")
    title: str = Field(..., description="Requirement title")
    description: str = Field(..., description="Detailed requirement description")
    priority: PriorityLevel = Field(..., description="Requirement priority level")
    classification: SecurityLevel = Field(..., description="Security classification level")
    operational_criticality: CriticalityLevel = Field(..., description="Operational criticality")
    stakeholders: List[Stakeholder] = Field(default_factory=list, description="Associated stakeholders")
    dependencies: List[str] = Field(default_factory=list, description="Dependent requirement IDs")
    conflicts: List[str] = Field(default_factory=list, description="Conflicting requirement IDs")
    version_history: List[Version] = Field(default_factory=list, description="Version history")
    created_date: datetime = Field(default_factory=datetime.now)
    modified_date: datetime = Field(default_factory=datetime.now)
    operational_context: Optional[OperationalContext] = None
    
    # RMF Integration Fields
    security_categorization: Optional[SecurityCategorization] = None
    security_controls: List[SecurityControl] = Field(default_factory=list)
    privacy_controls: List[PrivacyControl] = Field(default_factory=list)
    authorization_status: AuthorizationStatus = Field(default=AuthorizationStatus.PENDING)
    risk_assessment: Optional[RiskAssessment] = None
    continuous_monitoring: ContinuousMonitoring = Field(default_factory=ContinuousMonitoring)
    
    # Metadata
    tags: List[str] = Field(default_factory=list)
    external_references: Dict[str, str] = Field(default_factory=dict)
    notes: Optional[str] = None
    
    class Config:
        """Pydantic configuration."""
        use_enum_values = True
        validate_assignment = True
