"""
Security Control Management for RMF integration.

This module provides comprehensive security control management including:
- NIST SP 800-53 security controls implementation
- DoD 8500.01 cybersecurity requirements
- Security control assessment and monitoring
- Control effectiveness tracking
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set

from .models import (
    SecurityControl,
    ControlStatus,
    AssessmentResult,
    SecurityCategorization
)

logger = logging.getLogger(__name__)


class NISTControlLibrary:
    """Library of NIST SP 800-53 security controls."""
    
    def __init__(self):
        """Initialize the NIST control library."""
        self.controls = self._initialize_controls()
    
    def _initialize_controls(self) -> Dict[str, SecurityControl]:
        """Initialize the standard NIST SP 800-53 controls."""
        controls = {}
        
        # Access Control (AC) Family
        controls["AC-1"] = SecurityControl(
            control_id="AC-1",
            control_title="Access Control Policy and Procedures",
            control_family="Access Control"
        )
        controls["AC-2"] = SecurityControl(
            control_id="AC-2",
            control_title="Account Management",
            control_family="Access Control"
        )
        controls["AC-3"] = SecurityControl(
            control_id="AC-3",
            control_title="Access Enforcement",
            control_family="Access Control"
        )
        
        # Audit and Accountability (AU) Family
        controls["AU-1"] = SecurityControl(
            control_id="AU-1",
            control_title="Audit and Accountability Policy and Procedures",
            control_family="Audit and Accountability"
        )
        controls["AU-2"] = SecurityControl(
            control_id="AU-2",
            control_title="Audit Events",
            control_family="Audit and Accountability"
        )
        
        # Configuration Management (CM) Family
        controls["CM-1"] = SecurityControl(
            control_id="CM-1",
            control_title="Configuration Management Policy and Procedures",
            control_family="Configuration Management"
        )
        controls["CM-2"] = SecurityControl(
            control_id="CM-2",
            control_title="Baseline Configuration",
            control_family="Configuration Management"
        )
        
        # Incident Response (IR) Family
        controls["IR-1"] = SecurityControl(
            control_id="IR-1",
            control_title="Incident Response Policy and Procedures",
            control_family="Incident Response"
        )
        controls["IR-2"] = SecurityControl(
            control_id="IR-2",
            control_title="Incident Response Training",
            control_family="Incident Response"
        )
        
        # Risk Assessment (RA) Family
        controls["RA-1"] = SecurityControl(
            control_id="RA-1",
            control_title="Risk Assessment Policy and Procedures",
            control_family="Risk Assessment"
        )
        controls["RA-2"] = SecurityControl(
            control_id="RA-2",
            control_title="Security Categorization",
            control_family="Risk Assessment"
        )
        
        return controls
    
    def get_control(self, control_id: str) -> Optional[SecurityControl]:
        """Get a specific security control by ID."""
        return self.controls.get(control_id)
    
    def get_controls_by_family(self, family: str) -> List[SecurityControl]:
        """Get all controls in a specific family."""
        return [
            control for control in self.controls.values()
            if control.control_family == family
        ]
    
    def get_all_controls(self) -> List[SecurityControl]:
        """Get all available security controls."""
        return list(self.controls.values())


class DoDControlLibrary:
    """Library of DoD 8500.01 cybersecurity requirements."""
    
    def __init__(self):
        """Initialize the DoD control library."""
        self.controls = self._initialize_dod_controls()
    
    def _initialize_dod_controls(self) -> Dict[str, SecurityControl]:
        """Initialize DoD-specific cybersecurity controls."""
        controls = {}
        
        # DoD-specific controls
        controls["DoD-AC-1"] = SecurityControl(
            control_id="DoD-AC-1",
            control_title="DoD Access Control Requirements",
            control_family="DoD Access Control"
        )
        controls["DoD-AU-1"] = SecurityControl(
            control_id="DoD-AU-1",
            control_title="DoD Audit Requirements",
            control_family="DoD Audit and Accountability"
        )
        
        return controls
    
    def get_all_controls(self) -> List[SecurityControl]:
        """Get all available DoD controls."""
        return list(self.controls.values())


class ControlAssessmentEngine:
    """Engine for assessing security control effectiveness."""
    
    def __init__(self):
        """Initialize the assessment engine."""
        self.assessment_templates = self._initialize_templates()
    
    def _initialize_templates(self) -> Dict[str, Dict]:
        """Initialize assessment templates for different control types."""
        return {
            "access_control": {
                "criteria": [
                    "Policy exists and is documented",
                    "Procedures are implemented",
                    "Access controls are enforced",
                    "Regular reviews are conducted"
                ],
                "weighting": [0.3, 0.3, 0.3, 0.1]
            },
            "audit": {
                "criteria": [
                    "Audit policy exists",
                    "Audit events are captured",
                    "Audit logs are protected",
                    "Audit reviews are conducted"
                ],
                "weighting": [0.25, 0.25, 0.25, 0.25]
            }
        }
    
    def assess_control(self, control: SecurityControl, 
                      assessment_data: Dict) -> AssessmentResult:
        """Assess a security control and generate results."""
        template = self._get_assessment_template(control)
        
        if not template:
            return self._create_basic_assessment(control, assessment_data)
        
        # Calculate assessment score
        score = self._calculate_assessment_score(template, assessment_data)
        
        # Generate findings and recommendations
        findings = self._generate_findings(score, assessment_data)
        recommendations = self._generate_recommendations(score, template)
        
        return AssessmentResult(
            assessment_date=datetime.now(),
            assessor=assessment_data.get("assessor", "System"),
            result=f"Score: {score:.2f}/1.0",
            findings=findings,
            recommendations=recommendations,
            next_assessment_date=datetime.now() + timedelta(days=90)
        )
    
    def _get_assessment_template(self, control: SecurityControl) -> Optional[Dict]:
        """Get assessment template for a control family."""
        family_lower = control.control_family.lower()
        
        if "access control" in family_lower:
            return self.assessment_templates["access_control"]
        elif "audit" in family_lower:
            return self.assessment_templates["audit"]
        
        return None
    
    def _calculate_assessment_score(self, template: Dict, 
                                  data: Dict) -> float:
        """Calculate assessment score based on template and data."""
        total_score = 0.0
        
        for i, criterion in enumerate(template["criteria"]):
            weight = template["weighting"][i]
            criterion_score = data.get(f"criterion_{i}", 0.0)
            total_score += weight * criterion_score
        
        return min(total_score, 1.0)
    
    def _generate_findings(self, score: float, data: Dict) -> List[str]:
        """Generate findings based on assessment score and data."""
        findings = []
        
        if score < 0.5:
            findings.append("Control implementation is inadequate")
        elif score < 0.8:
            findings.append("Control implementation needs improvement")
        else:
            findings.append("Control implementation is adequate")
        
        # Add specific findings from data
        for key, value in data.items():
            if key.startswith("finding_"):
                findings.append(str(value))
        
        return findings
    
    def _generate_recommendations(self, score: float, 
                                template: Dict) -> List[str]:
        """Generate recommendations based on assessment score."""
        recommendations = []
        
        if score < 0.5:
            recommendations.append("Implement control immediately")
            recommendations.append("Develop implementation plan")
        elif score < 0.8:
            recommendations.append("Address identified gaps")
            recommendations.append("Enhance existing implementation")
        else:
            recommendations.append("Maintain current implementation")
            recommendations.append("Plan for continuous improvement")
        
        return recommendations
    
    def _create_basic_assessment(self, control: SecurityControl,
                               data: Dict) -> AssessmentResult:
        """Create a basic assessment when no template is available."""
        return AssessmentResult(
            assessment_date=datetime.now(),
            assessor=data.get("assessor", "System"),
            result="Basic assessment completed",
            findings=["Standard assessment template not available"],
            recommendations=["Use detailed manual assessment"]
        )


class SecurityControlManager:
    """Main security control manager for RMF integration."""
    
    def __init__(self):
        """Initialize the security control manager."""
        self.nist_controls = NISTControlLibrary()
        self.dod_controls = DoDControlLibrary()
        self.control_assessments = ControlAssessmentEngine()
        self.implemented_controls: Dict[str, SecurityControl] = {}
        
        logger.info("Security Control Manager initialized")
    
    def implement_control(self, control_id: str, 
                         system_id: str) -> SecurityControl:
        """Implement a specific security control for a system."""
        # Get control from appropriate library
        control = (self.nist_controls.get_control(control_id) or 
                  self.dod_controls.get_control(control_id))
        
        if not control:
            raise ValueError(f"Control {control_id} not found")
        
        # Create system-specific implementation
        system_control = SecurityControl(
            control_id=control.control_id,
            control_title=control.control_title,
            control_family=control.control_family,
            implementation_status=ControlStatus.IMPLEMENTED,
            implementation_date=datetime.now()
        )
        
        # Store implementation
        key = f"{system_id}:{control_id}"
        self.implemented_controls[key] = system_control
        
        logger.info(f"Implemented control {control_id} for system {system_id}")
        return system_control
    
    def assess_control(self, control_id: str, 
                      system_id: str) -> AssessmentResult:
        """Assess a specific security control for a system."""
        key = f"{system_id}:{control_id}"
        control = self.implemented_controls.get(key)
        
        if not control:
            raise ValueError(f"Control {control_id} not implemented for system {system_id}")
        
        # Prepare assessment data
        assessment_data = {
            "assessor": "System",
            "control_id": control_id,
            "system_id": system_id
        }
        
        # Perform assessment
        result = self.control_assessments.assess_control(control, assessment_data)
        
        # Update control with assessment results
        control.assessment_results.append(result)
        control.last_assessment_date = result.assessment_date
        control.next_assessment_date = result.next_assessment_date
        
        logger.info(f"Assessed control {control_id} for system {system_id}")
        return result
    
    def monitor_control(self, control_id: str, 
                       system_id: str) -> Dict:
        """Monitor a security control's effectiveness."""
        key = f"{system_id}:{control_id}"
        control = self.implemented_controls.get(key)
        
        if not control:
            return {"status": "not_implemented"}
        
        # Check if assessment is due
        assessment_due = False
        if control.next_assessment_date:
            assessment_due = datetime.now() > control.next_assessment_date
        
        # Get latest assessment
        latest_assessment = None
        if control.assessment_results:
            latest_assessment = control.assessment_results[-1]
        
        return {
            "status": control.implementation_status.value,
            "last_assessment": control.last_assessment_date,
            "next_assessment": control.next_assessment_date,
            "assessment_due": assessment_due,
            "latest_assessment": latest_assessment,
            "implementation_date": control.implementation_date
        }
    
    def get_system_controls(self, system_id: str) -> List[SecurityControl]:
        """Get all controls implemented for a specific system."""
        controls = []
        
        for key, control in self.implemented_controls.items():
            if key.startswith(f"{system_id}:"):
                controls.append(control)
        
        return controls
    
    def get_all_controls(self) -> List[SecurityControl]:
        """Get all available security controls from all libraries."""
        all_controls = []
        
        # Get NIST controls
        all_controls.extend(self.nist_controls.get_all_controls())
        
        # Get DoD controls
        all_controls.extend(self.dod_controls.get_all_controls())
        
        # Get implemented controls
        all_controls.extend(self.implemented_controls.values())
        
        return all_controls
    
    def get_control_status_summary(self, system_id: str) -> Dict:
        """Get a summary of control status for a system."""
        controls = self.get_system_controls(system_id)
        
        status_counts = {
            ControlStatus.NOT_IMPLEMENTED.value: 0,
            ControlStatus.PARTIALLY_IMPLEMENTED.value: 0,
            ControlStatus.IMPLEMENTED.value: 0,
            ControlStatus.EFFECTIVE.value: 0
        }
        
        for control in controls:
            status_counts[control.implementation_status.value] += 1
        
        return {
            "total_controls": len(controls),
            "status_breakdown": status_counts,
            "compliance_percentage": (
                (status_counts[ControlStatus.IMPLEMENTED.value] + 
                 status_counts[ControlStatus.EFFECTIVE.value]) / 
                len(controls) * 100 if controls else 0
            )
        }
