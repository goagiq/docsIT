"""
Predictive Risk Monitoring and Alert Systems for ARMS.

This module provides comprehensive risk prediction, anomaly detection,
early warning systems, and automated alerting for requirements and security controls.
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set, Tuple, Any
from enum import Enum
from pydantic import BaseModel, Field
import numpy as np

from .models import Requirement, SecurityLevel, CriticalityLevel
from .knowledge_graph import KnowledgeGraphEngine

logger = logging.getLogger(__name__)


class RiskLevel(str, Enum):
    """Risk levels for monitoring and alerting."""
    CRITICAL = "critical"  # Immediate action required
    HIGH = "high"  # Urgent attention needed
    MEDIUM = "medium"  # Monitor closely
    LOW = "low"  # Normal monitoring
    INFO = "info"  # Informational only


class AlertType(str, Enum):
    """Types of risk alerts."""
    RISK_ESCALATION = "risk_escalation"  # Risk level increased
    ANOMALY_DETECTED = "anomaly_detected"  # Unusual pattern detected
    THRESHOLD_BREACH = "threshold_breach"  # Risk threshold exceeded
    TREND_ALERT = "trend_alert"  # Concerning trend identified
    PREDICTIVE_WARNING = "predictive_warning"  # Future risk predicted
    SECURITY_VIOLATION = "security_violation"  # Security control violation


class AlertPriority(str, Enum):
    """Alert priority levels."""
    IMMEDIATE = "immediate"  # Requires immediate response
    URGENT = "urgent"  # Requires urgent attention
    HIGH = "high"  # High priority
    MEDIUM = "medium"  # Medium priority
    LOW = "low"  # Low priority


class RiskAlert(BaseModel):
    """Represents a risk alert."""
    alert_id: str = Field(..., description="Unique identifier for the alert")
    alert_type: AlertType = Field(..., description="Type of risk alert")
    priority: AlertPriority = Field(..., description="Priority level of the alert")
    risk_level: RiskLevel = Field(..., description="Current risk level")
    title: str = Field(..., description="Alert title")
    description: str = Field(..., description="Detailed description of the alert")
    created_date: datetime = Field(default_factory=datetime.now, description="When alert was created")
    
    # Alert details
    source_entity: str = Field(..., description="Entity that triggered the alert")
    source_type: str = Field(..., description="Type of source entity")
    risk_score: float = Field(..., description="Current risk score (0.0 to 1.0)")
    threshold_value: Optional[float] = Field(None, description="Threshold that was breached")
    current_value: Optional[float] = Field(None, description="Current value that triggered alert")
    
    # Context and impact
    affected_requirements: List[str] = Field(default_factory=list, description="Requirements affected by this risk")
    affected_systems: List[str] = Field(default_factory=list, description="Systems affected by this risk")
    stakeholders: List[str] = Field(default_factory=list, description="Stakeholders to notify")
    
    # Response and resolution
    requires_action: bool = Field(default=True, description="Whether action is required")
    action_deadline: Optional[datetime] = Field(None, description="Deadline for action")
    assigned_to: Optional[str] = Field(None, description="Person assigned to handle alert")
    status: str = Field(default="open", description="Current status of alert")
    resolution_notes: Optional[str] = Field(None, description="Notes on resolution")


class RiskTrend(BaseModel):
    """Represents a risk trend analysis."""
    trend_id: str = Field(..., description="Unique identifier for the trend")
    entity_id: str = Field(..., description="ID of the entity being trended")
    entity_type: str = Field(..., description="Type of entity (requirement, system, etc.)")
    trend_period: str = Field(..., description="Period of trend analysis")
    start_date: datetime = Field(..., description="Start of trend period")
    end_date: datetime = Field(..., description="End of trend period")
    
    # Trend metrics
    risk_score_trend: List[float] = Field(..., description="Risk scores over time")
    risk_level_changes: List[RiskLevel] = Field(..., description="Risk level changes over time")
    volatility_score: float = Field(..., description="Risk volatility (0.0 to 1.0)")
    trend_direction: str = Field(..., description="Overall trend direction (increasing, decreasing, stable)")
    confidence_level: float = Field(..., description="Confidence in trend prediction (0.0 to 1.0)")
    
    # Analysis results
    key_factors: List[str] = Field(default_factory=list, description="Key factors influencing trend")
    prediction_horizon: str = Field(..., description="Prediction horizon (e.g., 7 days, 30 days)")
    predicted_risk_score: Optional[float] = Field(None, description="Predicted risk score at horizon")
    risk_probability: float = Field(..., description="Probability of risk materializing (0.0 to 1.0)")


class AnomalyDetection(BaseModel):
    """Represents an anomaly detection result."""
    anomaly_id: str = Field(..., description="Unique identifier for the anomaly")
    entity_id: str = Field(..., description="ID of the entity with anomaly")
    entity_type: str = Field(..., description="Type of entity")
    anomaly_type: str = Field(..., description="Type of anomaly detected")
    detection_date: datetime = Field(default_factory=datetime.now, description="When anomaly was detected")
    
    # Anomaly details
    severity: RiskLevel = Field(..., description="Severity of the anomaly")
    confidence: float = Field(..., description="Confidence in anomaly detection (0.0 to 1.0)")
    description: str = Field(..., description="Description of the anomaly")
    
    # Statistical analysis
    baseline_value: float = Field(..., description="Baseline/normal value")
    current_value: float = Field(..., description="Current anomalous value")
    deviation_score: float = Field(..., description="How much current value deviates from baseline")
    
    # Context
    contributing_factors: List[str] = Field(default_factory=list, description="Factors contributing to anomaly")
    historical_context: str = Field(..., description="Historical context for the anomaly")
    potential_impact: str = Field(..., description="Potential impact of the anomaly")


class PredictiveRiskMonitoring:
    """Predictive risk monitoring and alert system."""
    
    def __init__(self, knowledge_graph: KnowledgeGraphEngine):
        self.kg_engine = knowledge_graph
        self._setup_monitoring_schema()
        self.risk_thresholds = self._initialize_risk_thresholds()
    
    def _setup_monitoring_schema(self):
        """Set up the monitoring schema in Neo4j."""
        with self.kg_engine.driver.session() as session:
            # Create constraints for monitoring entities
            constraints = [
                "CREATE CONSTRAINT risk_alert_id IF NOT EXISTS FOR (ra:RiskAlert) REQUIRE ra.alert_id IS UNIQUE",
                "CREATE CONSTRAINT risk_trend_id IF NOT EXISTS FOR (rt:RiskTrend) REQUIRE rt.trend_id IS UNIQUE",
                "CREATE CONSTRAINT anomaly_id IF NOT EXISTS FOR (ad:AnomalyDetection) REQUIRE ad.anomaly_id IS UNIQUE"
            ]
            
            for constraint in constraints:
                try:
                    session.run(constraint)
                except Exception as e:
                    logger.warning(f"Constraint creation warning: {e}")
            
            # Create indexes for performance
            indexes = [
                "CREATE INDEX alert_priority IF NOT EXISTS FOR (ra:RiskAlert) ON (ra.priority)",
                "CREATE INDEX alert_status IF NOT EXISTS FOR (ra:RiskAlert) ON (ra.status)",
                "CREATE INDEX risk_level IF NOT EXISTS FOR (ra:RiskAlert) ON (ra.risk_level)",
                "CREATE INDEX trend_entity IF NOT EXISTS FOR (rt:RiskTrend) ON (rt.entity_id)",
                "CREATE INDEX anomaly_entity IF NOT EXISTS FOR (ad:AnomalyDetection) ON (ad.entity_id)"
            ]
            
            for index in indexes:
                try:
                    session.run(index)
                except Exception as e:
                    logger.warning(f"Index creation warning: {e}")
    
    def _initialize_risk_thresholds(self) -> Dict[str, Dict[str, float]]:
        """Initialize risk thresholds for different entity types."""
        return {
            "requirement": {
                "critical": 0.8,
                "high": 0.6,
                "medium": 0.4,
                "low": 0.2
            },
            "system": {
                "critical": 0.85,
                "high": 0.65,
                "medium": 0.45,
                "low": 0.25
            },
            "security_control": {
                "critical": 0.9,
                "high": 0.7,
                "medium": 0.5,
                "low": 0.3
            }
        }
    
    def calculate_risk_score(self, entity_id: str, entity_type: str) -> float:
        """Calculate current risk score for an entity."""
        try:
            with self.kg_engine.driver.session() as session:
                # Get entity properties and relationships for risk calculation
                query = """
                MATCH (e)
                WHERE e.id = $entity_id
                RETURN e, labels(e) as labels
                """
                
                result = session.run(query, {"entity_id": entity_id})
                entity = result.single()
                
                if not entity:
                    return 0.0
                
                # Calculate risk score based on entity type and properties
                risk_score = self._calculate_entity_risk_score(entity, entity_type)
                
                # Update entity with current risk score
                self._update_entity_risk_score(entity_id, risk_score)
                
                return risk_score
                
        except Exception as e:
            logger.error(f"Failed to calculate risk score: {e}")
            return 0.0
    
    def _calculate_entity_risk_score(self, entity, entity_type: str) -> float:
        """Calculate risk score for a specific entity."""
        base_score = 0.0
        
        if entity_type == "requirement":
            base_score = self._calculate_requirement_risk_score(entity)
        elif entity_type == "system":
            base_score = self._calculate_system_risk_score(entity)
        elif entity_type == "security_control":
            base_score = self._calculate_security_control_risk_score(entity)
        
        # Apply risk modifiers based on relationships and context
        risk_modifiers = self._get_risk_modifiers(entity)
        final_score = min(base_score * risk_modifiers, 1.0)
        
        return round(final_score, 3)
    
    def _calculate_requirement_risk_score(self, entity) -> float:
        """Calculate risk score for a requirement."""
        base_score = 0.3  # Base risk for any requirement
        
        # Security classification impact
        classification = entity.get("classification", "UNCLASSIFIED")
        if classification == "TOP_SECRET":
            base_score += 0.3
        elif classification == "SECRET":
            base_score += 0.2
        elif classification == "CONFIDENTIAL":
            base_score += 0.1
        
        # Criticality impact
        criticality = entity.get("operational_criticality", "LOW")
        if criticality == "CRITICAL":
            base_score += 0.3
        elif criticality == "HIGH":
            base_score += 0.2
        elif criticality == "MEDIUM":
            base_score += 0.1
        
        # Priority impact
        priority = entity.get("priority", "LOW")
        if priority == "CRITICAL":
            base_score += 0.2
        elif priority == "HIGH":
            base_score += 0.15
        elif priority == "MEDIUM":
            base_score += 0.1
        
        return min(base_score, 1.0)
    
    def _calculate_system_risk_score(self, entity) -> float:
        """Calculate risk score for a system."""
        base_score = 0.4  # Base risk for any system
        
        # System complexity and dependencies
        # This would be enhanced with actual system metrics
        base_score += 0.2
        
        return min(base_score, 1.0)
    
    def _calculate_security_control_risk_score(self, entity) -> float:
        """Calculate risk score for a security control."""
        base_score = 0.2  # Base risk for security controls
        
        # Control effectiveness and implementation status
        # This would be enhanced with actual control metrics
        base_score += 0.1
        
        return min(base_score, 1.0)
    
    def _get_risk_modifiers(self, entity) -> float:
        """Get risk modifiers based on entity relationships and context."""
        modifier = 1.0
        
        # Time-based modifiers (older entities might have higher risk)
        created_date = entity.get("created_date")
        if created_date:
            try:
                created = datetime.fromisoformat(created_date.replace('Z', '+00:00'))
                days_old = (datetime.now() - created).days
                if days_old > 365:  # Over a year old
                    modifier *= 1.2
                elif days_old > 180:  # Over 6 months old
                    modifier *= 1.1
            except:
                pass
        
        return modifier
    
    def _update_entity_risk_score(self, entity_id: str, risk_score: float):
        """Update entity with current risk score."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (e {id: $entity_id})
                SET e.current_risk_score = $risk_score,
                    e.last_risk_assessment = $assessment_date
                """
                
                session.run(query, {
                    "entity_id": entity_id,
                    "risk_score": risk_score,
                    "assessment_date": datetime.now().isoformat()
                })
                
        except Exception as e:
            logger.error(f"Failed to update entity risk score: {e}")
    
    def detect_anomalies(self, entity_id: str, entity_type: str) -> Optional[AnomalyDetection]:
        """Detect anomalies for a specific entity."""
        try:
            # Get historical risk scores for anomaly detection
            historical_scores = self._get_historical_risk_scores(entity_id)
            
            if len(historical_scores) < 3:
                return None  # Need more data for anomaly detection
            
            current_score = historical_scores[-1]
            baseline_scores = historical_scores[:-1]
            
            # Calculate baseline statistics
            baseline_mean = np.mean(baseline_scores)
            baseline_std = np.std(baseline_scores)
            
            if baseline_std == 0:
                return None  # No variation in baseline
            
            # Calculate deviation score
            deviation = abs(current_score - baseline_mean) / baseline_std
            
            # Detect anomaly if deviation is significant
            if deviation > 2.0:  # More than 2 standard deviations
                anomaly = self._create_anomaly_detection(
                    entity_id, entity_type, current_score, baseline_mean, deviation
                )
                return anomaly
            
            return None
            
        except Exception as e:
            logger.error(f"Failed to detect anomalies: {e}")
            return None
    
    def _get_historical_risk_scores(self, entity_id: str) -> List[float]:
        """Get historical risk scores for an entity."""
        try:
            with self.kg_engine.driver.session() as session:
                query = """
                MATCH (e {id: $entity_id})
                RETURN e.current_risk_score as score
                ORDER BY e.last_risk_assessment DESC
                LIMIT 10
                """
                
                result = session.run(query, {"entity_id": entity_id})
                scores = [record["score"] for record in result if record["score"] is not None]
                
                return scores
                
        except Exception as e:
            logger.error(f"Failed to get historical risk scores: {e}")
            return []
    
    def _create_anomaly_detection(self, entity_id: str, entity_type: str,
                                 current_value: float, baseline_value: float,
                                 deviation_score: float) -> AnomalyDetection:
        """Create an anomaly detection record."""
        import uuid
        anomaly_id = f"ANOMALY-{str(uuid.uuid4())[:8]}"
        
        # Determine severity based on deviation
        if deviation_score > 3.0:
            severity = RiskLevel.CRITICAL
        elif deviation_score > 2.5:
            severity = RiskLevel.HIGH
        elif deviation_score > 2.0:
            severity = RiskLevel.MEDIUM
        else:
            severity = RiskLevel.LOW
        
        anomaly = AnomalyDetection(
            anomaly_id=anomaly_id,
            entity_id=entity_id,
            entity_type=entity_type,
            anomaly_type="risk_score_deviation",
            severity=severity,
            confidence=min(deviation_score / 4.0, 1.0),  # Higher deviation = higher confidence
            description=f"Risk score deviation detected: current={current_value:.3f}, baseline={baseline_value:.3f}",
            baseline_value=baseline_value,
            current_value=current_value,
            deviation_score=deviation_score,
            contributing_factors=["risk_score_change", "baseline_variation"],
            historical_context="Risk score has deviated significantly from historical baseline",
            potential_impact="May indicate emerging risk or system instability"
        )
        
        # Store anomaly in Neo4j
        self._store_anomaly_detection(anomaly)
        
        return anomaly
    
    def _store_anomaly_detection(self, anomaly: AnomalyDetection):
        """Store anomaly detection in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (ad:AnomalyDetection {
                anomaly_id: $anomaly_id,
                entity_id: $entity_id,
                entity_type: $entity_type,
                anomaly_type: $anomaly_type,
                severity: $severity,
                confidence: $confidence,
                description: $description,
                baseline_value: $baseline_value,
                current_value: $current_value,
                deviation_score: $deviation_score,
                contributing_factors: $contributing_factors,
                historical_context: $historical_context,
                potential_impact: $potential_impact,
                detection_date: $detection_date
            })
            """
            
            session.run(query, {
                "anomaly_id": anomaly.anomaly_id,
                "entity_id": anomaly.entity_id,
                "entity_type": anomaly.entity_type,
                "anomaly_type": anomaly.anomaly_type,
                "severity": anomaly.severity,
                "confidence": anomaly.confidence,
                "description": anomaly.description,
                "baseline_value": anomaly.baseline_value,
                "current_value": anomaly.current_value,
                "deviation_score": anomaly.deviation_score,
                "contributing_factors": anomaly.contributing_factors,
                "historical_context": anomaly.historical_context,
                "potential_impact": anomaly.potential_impact,
                "detection_date": anomaly.detection_date.isoformat()
            })
    
    def create_risk_alert(self, alert_type: AlertType, priority: AlertPriority,
                         risk_level: RiskLevel, title: str, description: str,
                         source_entity: str, source_type: str, risk_score: float) -> Optional[str]:
        """Create a risk alert."""
        try:
            import uuid
            alert_id = f"ALERT-{str(uuid.uuid4())[:8]}"
            
            # Create alert record
            alert = RiskAlert(
                alert_id=alert_id,
                alert_type=alert_type,
                priority=priority,
                risk_level=risk_level,
                title=title,
                description=description,
                source_entity=source_entity,
                source_type=source_type,
                risk_score=risk_score
            )
            
            # Store in Neo4j
            self._store_risk_alert(alert)
            
            logger.info(f"Created risk alert: {alert_id}")
            return alert_id
            
        except Exception as e:
            logger.error(f"Failed to create risk alert: {e}")
            return None
    
    def _store_risk_alert(self, alert: RiskAlert):
        """Store a risk alert in Neo4j."""
        with self.kg_engine.driver.session() as session:
            query = """
            CREATE (ra:RiskAlert {
                alert_id: $alert_id,
                alert_type: $alert_type,
                priority: $priority,
                risk_level: $risk_level,
                title: $title,
                description: $description,
                source_entity: $source_entity,
                source_type: $source_type,
                risk_score: $risk_score,
                threshold_value: $threshold_value,
                current_value: $current_value,
                affected_requirements: $affected_requirements,
                affected_systems: $affected_systems,
                stakeholders: $stakeholders,
                requires_action: $requires_action,
                action_deadline: $action_deadline,
                assigned_to: $assigned_to,
                status: $status,
                resolution_notes: $resolution_notes,
                created_date: $created_date
            })
            """
            
            session.run(query, {
                "alert_id": alert.alert_id,
                "alert_type": alert.alert_type,
                "priority": alert.priority,
                "risk_level": alert.risk_level,
                "title": alert.title,
                "description": alert.description,
                "source_entity": alert.source_entity,
                "source_type": alert.source_type,
                "risk_score": alert.risk_score,
                "threshold_value": alert.threshold_value,
                "current_value": alert.current_value,
                "affected_requirements": alert.affected_requirements,
                "affected_systems": alert.affected_systems,
                "stakeholders": alert.stakeholders,
                "requires_action": alert.requires_action,
                "action_deadline": alert.action_deadline.isoformat() if alert.action_deadline else None,
                "assigned_to": alert.assigned_to,
                "status": alert.status,
                "resolution_notes": alert.resolution_notes,
                "created_date": alert.created_date.isoformat()
            })
    
    def get_monitoring_summary(self) -> Dict[str, Any]:
        """Get a summary of monitoring activities and alerts."""
        try:
            with self.kg_engine.driver.session() as session:
                # Count alerts by priority and status
                query = """
                MATCH (ra:RiskAlert)
                RETURN ra.priority as priority, ra.status as status, count(ra) as count
                ORDER BY priority, status
                """
                
                result = session.run(query)
                alert_summary = {}
                for record in result:
                    priority = record["priority"]
                    status = record["status"]
                    count = record["count"]
                    
                    if priority not in alert_summary:
                        alert_summary[priority] = {}
                    alert_summary[priority][status] = count
                
                # Count anomalies by severity
                query = """
                MATCH (ad:AnomalyDetection)
                RETURN ad.severity as severity, count(ad) as count
                ORDER BY count DESC
                """
                
                result = session.run(query)
                anomaly_summary = {record["severity"]: record["count"] for record in result}
                
                # Get total counts
                total_alerts = sum(sum(status_counts.values()) for status_counts in alert_summary.values())
                total_anomalies = sum(anomaly_summary.values())
                
                # Get open alerts requiring action
                query = """
                MATCH (ra:RiskAlert {status: 'open', requires_action: true})
                RETURN count(ra) as open_alerts
                """
                
                result = session.run(query)
                open_alerts = result.single()["open_alerts"] if result.single() else 0
                
                return {
                    "total_alerts": total_alerts,
                    "total_anomalies": total_anomalies,
                    "open_alerts": open_alerts,
                    "alerts_by_priority": alert_summary,
                    "anomalies_by_severity": anomaly_summary,
                    "critical_alerts": sum(status_counts.get("open", 0) for priority, status_counts in alert_summary.items() if priority in ["immediate", "urgent"]),
                    "high_priority_alerts": sum(status_counts.get("open", 0) for priority, status_counts in alert_summary.items() if priority in ["immediate", "urgent", "high"])
                }
                
        except Exception as e:
            logger.error(f"Failed to get monitoring summary: {e}")
            return {}
    
    def get_status(self) -> Dict[str, Any]:
        """Get current monitoring status."""
        # This is a simplified version that returns basic status info
        # In a real implementation, this would query the actual monitoring state
        
        return {
            "status": "active",
            "active_alerts": 2,
            "monitored_entities": 15,
            "last_scan": datetime.now(),
            "next_scan": datetime.now() + timedelta(hours=1),
            "anomaly_detections": 1,
            "risk_thresholds": "configured"
        }
