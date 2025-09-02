"""
Risk Assessment Engine for RMF integration.

This module provides comprehensive risk assessment capabilities including:
- Threat modeling and vulnerability assessment
- Risk calculation and scoring
- ML-based risk prediction
- Continuous risk monitoring
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
import numpy as np

from .models import (
    RiskAssessment,
    RiskLevel,
    RiskTrend,
    Requirement,
    SecurityControl
)

logger = logging.getLogger(__name__)


class ThreatModel:
    """Threat modeling and analysis."""
    
    def __init__(self):
        """Initialize the threat model."""
        self.threat_categories = {
            "malware": ["viruses", "trojans", "ransomware", "spyware"],
            "network": ["DDoS", "man-in-the-middle", "packet sniffing"],
            "social": ["phishing", "pretexting", "baiting", "quid pro quo"],
            "physical": ["theft", "vandalism", "environmental damage"],
            "insider": ["malicious", "negligent", "compromised"]
        }
        
        self.threat_actors = {
            "nation_state": {"capability": 0.9, "motivation": 0.8},
            "organized_crime": {"capability": 0.7, "motivation": 0.9},
            "hacktivist": {"capability": 0.5, "motivation": 0.6},
            "insider": {"capability": 0.8, "motivation": 0.4},
            "script_kiddie": {"capability": 0.2, "motivation": 0.3}
        }
    
    def identify_threats(self, requirement: Requirement) -> List[str]:
        """Identify potential threats for a requirement."""
        threats = []
        
        # Analyze based on classification level
        if requirement.classification in ["secret", "top_secret"]:
            threats.extend(self.threat_actors.keys())
        
        # Analyze based on operational criticality
        if requirement.operational_criticality in ["high", "critical"]:
            threats.extend(self.threat_categories["insider"])
            threats.extend(self.threat_categories["network"])
        
        # Analyze based on security controls
        if not requirement.security_controls:
            threats.extend(self.threat_categories["malware"])
            threats.extend(self.threat_categories["network"])
        
        return list(set(threats))  # Remove duplicates
    
    def calculate_threat_likelihood(self, threat: str, 
                                  requirement: Requirement) -> float:
        """Calculate the likelihood of a specific threat."""
        base_likelihood = 0.1  # Base likelihood
        
        # Adjust based on classification
        if requirement.classification == "top_secret":
            base_likelihood *= 1.5
        elif requirement.classification == "secret":
            base_likelihood *= 1.3
        
        # Adjust based on operational criticality
        if requirement.operational_criticality == "critical":
            base_likelihood *= 1.4
        elif requirement.operational_criticality == "high":
            base_likelihood *= 1.2
        
        # Adjust based on security controls
        implemented_controls = len([
            c for c in requirement.security_controls
            if c.implementation_status in ["implemented", "effective"]
        ])
        if implemented_controls > 0:
            base_likelihood *= (0.9 ** implemented_controls)
        
        return min(base_likelihood, 1.0)


class VulnerabilityAssessor:
    """Vulnerability assessment and analysis."""
    
    def __init__(self):
        """Initialize the vulnerability assessor."""
        self.vulnerability_types = {
            "technical": ["buffer_overflow", "sql_injection", "xss", "csrf"],
            "configuration": ["default_passwords", "open_ports", "weak_encryption"],
            "process": ["weak_authentication", "inadequate_monitoring", "poor_change_control"],
            "physical": ["unsecured_access", "environmental_controls", "power_protection"]
        }
    
    def identify_vulnerabilities(self, requirement: Requirement) -> List[str]:
        """Identify potential vulnerabilities for a requirement."""
        vulnerabilities = []
        
        # Check security controls
        if not requirement.security_controls:
            vulnerabilities.extend(self.vulnerability_types["technical"])
            vulnerabilities.extend(self.vulnerability_types["configuration"])
        
        # Check implementation status
        weak_controls = [
            c for c in requirement.security_controls
            if c.implementation_status in ["not_implemented", "partially_implemented"]
        ]
        if weak_controls:
            vulnerabilities.extend(self.vulnerability_types["process"])
        
        # Check operational context
        if requirement.operational_context:
            if requirement.operational_context.deployment_environment == "field":
                vulnerabilities.extend(self.vulnerability_types["physical"])
        
        return list(set(vulnerabilities))
    
    def calculate_vulnerability_severity(self, vulnerability: str,
                                      requirement: Requirement) -> float:
        """Calculate the severity of a specific vulnerability."""
        base_severity = 0.5  # Base severity
        
        # Adjust based on classification
        if requirement.classification == "top_secret":
            base_severity *= 1.5
        elif requirement.classification == "secret":
            base_severity *= 1.3
        
        # Adjust based on operational criticality
        if requirement.operational_criticality == "critical":
            base_severity *= 1.4
        elif requirement.operational_criticality == "high":
            base_severity *= 1.2
        
        # Adjust based on vulnerability type
        if vulnerability in self.vulnerability_types["technical"]:
            base_severity *= 1.2
        elif vulnerability in self.vulnerability_types["configuration"]:
            base_severity *= 1.1
        
        return min(base_severity, 1.0)


class RiskCalculator:
    """Risk calculation and scoring engine."""
    
    def __init__(self):
        """Initialize the risk calculator."""
        self.risk_matrix = {
            "low": {"min": 0.0, "max": 3.0, "color": "green"},
            "medium": {"min": 3.1, "max": 6.0, "color": "yellow"},
            "high": {"min": 6.1, "max": 8.0, "color": "orange"},
            "critical": {"min": 8.1, "max": 10.0, "color": "red"}
        }
    
    def calculate_risk_score(self, likelihood: float, 
                           impact: float) -> float:
        """Calculate risk score using likelihood and impact."""
        # Use a modified risk formula: Risk = (Likelihood + Impact) / 2 * 10
        # This gives a score from 0-10
        risk_score = (likelihood + impact) / 2 * 10
        return min(risk_score, 10.0)
    
    def determine_risk_level(self, risk_score: float) -> RiskLevel:
        """Determine risk level based on score."""
        for level, range_info in self.risk_matrix.items():
            if range_info["min"] <= risk_score <= range_info["max"]:
                return RiskLevel(level)
        
        return RiskLevel.LOW  # Default fallback
    
    def calculate_risk_trend(self, historical_scores: List[float]) -> RiskTrend:
        """Calculate risk trend based on historical scores."""
        if len(historical_scores) < 2:
            return RiskTrend.UNKNOWN
        
        # Simple linear trend calculation
        x = np.arange(len(historical_scores))
        y = np.array(historical_scores)
        
        # Calculate slope
        slope = np.polyfit(x, y, 1)[0]
        
        if slope > 0.1:
            return RiskTrend.INCREASING
        elif slope < -0.1:
            return RiskTrend.DECREASING
        else:
            return RiskTrend.STABLE


class MLRiskPredictor:
    """ML-based risk prediction engine."""
    
    def __init__(self):
        """Initialize the ML risk predictor."""
        self.model = None
        self.feature_names = [
            "classification_level",
            "operational_criticality",
            "security_controls_count",
            "implemented_controls_ratio",
            "days_since_last_assessment",
            "stakeholder_count",
            "dependency_count"
        ]
    
    def predict_future_risk(self, requirement: Requirement,
                          historical_assessments: List[RiskAssessment]) -> Tuple[float, Tuple[float, float]]:
        """Predict future risk level with confidence interval."""
        if not historical_assessments:
            return 0.0, (0.0, 0.0)
        
        # Extract features
        features = self._extract_features(requirement, historical_assessments)
        
        # Simple prediction model (placeholder for actual ML)
        # In production, this would use a trained ML model
        predicted_risk = self._simple_prediction(features, historical_assessments)
        
        # Calculate confidence interval
        confidence_interval = self._calculate_confidence_interval(
            historical_assessments, predicted_risk
        )
        
        return predicted_risk, confidence_interval
    
    def _extract_features(self, requirement: Requirement,
                         historical_assessments: List[RiskAssessment]) -> Dict[str, float]:
        """Extract features for ML prediction."""
        # Classification level (convert to numeric)
        classification_map = {"unclassified": 1, "secret": 2, "top_secret": 3}
        classification_level = classification_map.get(requirement.classification, 1)
        
        # Operational criticality (convert to numeric)
        criticality_map = {"low": 1, "medium": 2, "high": 3, "critical": 4}
        operational_criticality = criticality_map.get(
            requirement.operational_criticality, 1
        )
        
        # Security controls metrics
        security_controls_count = len(requirement.security_controls)
        implemented_controls = len([
            c for c in requirement.security_controls
            if c.implementation_status in ["implemented", "effective"]
        ])
        implemented_controls_ratio = (
            implemented_controls / security_controls_count 
            if security_controls_count > 0 else 0.0
        )
        
        # Time-based features
        days_since_last_assessment = 0
        if historical_assessments:
            latest = max(h.assessment_date for h in historical_assessments)
            days_since_last_assessment = (datetime.now() - latest).days
        
        # Stakeholder and dependency features
        stakeholder_count = len(requirement.stakeholders)
        dependency_count = len(requirement.dependencies)
        
        return {
            "classification_level": classification_level,
            "operational_criticality": operational_criticality,
            "security_controls_count": security_controls_count,
            "implemented_controls_ratio": implemented_controls_ratio,
            "days_since_last_assessment": days_since_last_assessment,
            "stakeholder_count": stakeholder_count,
            "dependency_count": dependency_count
        }
    
    def _simple_prediction(self, features: Dict[str, float],
                          historical_assessments: List[RiskAssessment]) -> float:
        """Simple prediction model (placeholder for actual ML)."""
        # Weighted combination of features and historical trends
        base_score = 5.0  # Base risk score
        
        # Adjust based on features
        score_adjustment = 0.0
        
        # Classification impact
        score_adjustment += (features["classification_level"] - 1) * 0.5
        
        # Operational criticality impact
        score_adjustment += (features["operational_criticality"] - 1) * 0.4
        
        # Security controls impact
        if features["implemented_controls_ratio"] < 0.5:
            score_adjustment += 1.0
        elif features["implemented_controls_ratio"] < 0.8:
            score_adjustment += 0.5
        
        # Time impact
        if features["days_since_last_assessment"] > 90:
            score_adjustment += 0.3
        
        # Historical trend impact
        if historical_assessments:
            recent_scores = [h.risk_score for h in historical_assessments[-3:]]
            if recent_scores:
                avg_recent = sum(recent_scores) / len(recent_scores)
                trend_adjustment = (avg_recent - base_score) * 0.3
                score_adjustment += trend_adjustment
        
        predicted_score = base_score + score_adjustment
        return max(0.0, min(predicted_score, 10.0))
    
    def _calculate_confidence_interval(self, historical_assessments: List[RiskAssessment],
                                     predicted_risk: float) -> Tuple[float, float]:
        """Calculate confidence interval for prediction."""
        if len(historical_assessments) < 2:
            return (predicted_risk - 1.0, predicted_risk + 1.0)
        
        # Calculate standard deviation of historical scores
        scores = [h.risk_score for h in historical_assessments]
        std_dev = np.std(scores)
        
        # 95% confidence interval (±2 standard deviations)
        margin = min(std_dev * 2, 2.0)  # Cap at 2.0
        
        lower = max(0.0, predicted_risk - margin)
        upper = min(10.0, predicted_risk + margin)
        
        return (lower, upper)


class RiskAssessmentEngine:
    """Main risk assessment engine for RMF integration."""
    
    def __init__(self):
        """Initialize the risk assessment engine."""
        self.threat_model = ThreatModel()
        self.vulnerability_assessor = VulnerabilityAssessor()
        self.risk_calculator = RiskCalculator()
        self.ml_predictor = MLRiskPredictor()
        
        logger.info("Risk Assessment Engine initialized")
    
    def assess_requirement_risk(self, requirement: Requirement) -> RiskAssessment:
        """Assess risk for a specific requirement."""
        # Identify threats and vulnerabilities
        threats = self.threat_model.identify_threats(requirement)
        vulnerabilities = self.vulnerability_assessor.identify_vulnerabilities(requirement)
        
        # Calculate threat likelihood
        threat_likelihoods = [
            self.threat_model.calculate_threat_likelihood(threat, requirement)
            for threat in threats
        ]
        avg_threat_likelihood = sum(threat_likelihoods) / len(threat_likelihoods) if threat_likelihoods else 0.0
        
        # Calculate vulnerability severity
        vulnerability_severities = [
            self.vulnerability_assessor.calculate_vulnerability_severity(vuln, requirement)
            for vuln in vulnerabilities
        ]
        avg_vulnerability_severity = sum(vulnerability_severities) / len(vulnerability_severities) if vulnerability_severities else 0.0
        
        # Calculate overall risk score
        risk_score = self.risk_calculator.calculate_risk_score(
            avg_threat_likelihood, avg_vulnerability_severity
        )
        
        # Determine risk level
        risk_level = self.risk_calculator.determine_risk_level(risk_score)
        
        # Generate impact assessment
        impact_assessment = self._generate_impact_assessment(requirement, risk_level)
        
        return RiskAssessment(
            risk_score=risk_score,
            risk_level=risk_level,
            threat_actors=threats,
            vulnerabilities=vulnerabilities,
            impact_assessment=impact_assessment,
            likelihood=avg_threat_likelihood,
            assessor="System",
            assessment_date=datetime.now()
        )
    
    def predict_future_risk(self, requirement: Requirement,
                           historical_assessments: List[RiskAssessment]) -> Tuple[float, Tuple[float, float]]:
        """Predict future risk level with confidence interval."""
        return self.ml_predictor.predict_future_risk(requirement, historical_assessments)
    
    def continuous_risk_monitoring(self, requirement: Requirement) -> Dict:
        """Monitor risk factors in real-time."""
        current_assessment = self.assess_requirement_risk(requirement)
        
        # Check if risk exceeds thresholds
        risk_thresholds = {
            RiskLevel.LOW: 3.0,
            RiskLevel.MEDIUM: 6.0,
            RiskLevel.HIGH: 8.0,
            RiskLevel.CRITICAL: 10.0
        }
        
        threshold = risk_thresholds.get(current_assessment.risk_level, 3.0)
        threshold_exceeded = current_assessment.risk_score > threshold
        
        # Calculate risk trend if historical data exists
        risk_trend = RiskTrend.UNKNOWN
        if requirement.risk_assessment:
            # This would need to be expanded to include historical assessments
            risk_trend = RiskTrend.STABLE
        
        return {
            "current_risk_score": current_assessment.risk_score,
            "current_risk_level": current_assessment.risk_level,
            "threshold_exceeded": threshold_exceeded,
            "risk_trend": risk_trend,
            "last_assessment": current_assessment.assessment_date,
            "threats": current_assessment.threat_actors,
            "vulnerabilities": current_assessment.vulnerabilities
        }
    
    def _generate_impact_assessment(self, requirement: Requirement,
                                  risk_level: RiskLevel) -> str:
        """Generate impact assessment based on requirement and risk level."""
        base_impact = f"Risk level {risk_level} identified for requirement {requirement.id}"
        
        if risk_level == RiskLevel.CRITICAL:
            base_impact += ". Immediate action required to prevent system compromise."
        elif risk_level == RiskLevel.HIGH:
            base_impact += ". High priority remediation needed."
        elif risk_level == RiskLevel.MEDIUM:
            base_impact += ". Moderate risk requiring attention."
        else:
            base_impact += ". Low risk, monitor for changes."
        
        return base_impact
    
    def get_current_risk_assessment(self) -> Dict[str, Any]:
        """Get current risk assessment summary."""
        # This is a simplified version that returns basic risk info
        # In a real implementation, this would query the actual system state
        
        return {
            "overall_risk_score": 6.5,  # Placeholder score
            "risk_level": "MEDIUM",
            "active_threats": 3,
            "critical_vulnerabilities": 1,
            "high_risk_requirements": 2,
            "last_assessment": datetime.now(),
            "next_assessment": datetime.now() + timedelta(days=7),
            "trend": "stable"
        }
