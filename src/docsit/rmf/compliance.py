"""
Compliance Engine for RMF integration.

This module provides comprehensive compliance checking including:
- DoDAF/NAF standards compliance
- RMF compliance validation
- Security control assessment
- Compliance reporting
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any

from .models import (
    SecurityControl,
    ControlStatus,
    Requirement,
    SecurityCategorization
)

logger = logging.getLogger(__name__)


class ComplianceEngine:
    """Main compliance engine for RMF integration."""
    
    def __init__(self):
        """Initialize the compliance engine."""
        self.compliance_standards = {
            "dodaf": "DoDAF 2.02",
            "naf": "NATO Architecture Framework v4",
            "rmf": "Risk Management Framework",
            "nist": "NIST SP 800-53"
        }
        
        logger.info("Compliance Engine initialized")
    
    def check_dodaf_compliance(self, system_data: Dict) -> Dict:
        """Check DoDAF compliance for a system."""
        compliance_results = {
            "standard": "DoDAF 2.02",
            "check_date": datetime.now(),
            "overall_compliance": "unknown",
            "compliance_score": 0.0,
            "findings": [],
            "recommendations": []
        }
        
        # Basic DoDAF compliance checks
        required_views = [
            "all", "capability", "operational", "services", 
            "systems", "data", "project", "standards"
        ]
        
        found_views = system_data.get("architecture_views", [])
        missing_views = [view for view in required_views if view not in found_views]
        
        if missing_views:
            compliance_results["findings"].append(
                f"Missing DoDAF views: {', '.join(missing_views)}"
            )
        
        # Calculate compliance score
        if found_views:
            compliance_results["compliance_score"] = len(found_views) / len(required_views)
        
        # Determine overall compliance
        if compliance_results["compliance_score"] >= 0.8:
            compliance_results["overall_compliance"] = "compliant"
        elif compliance_results["compliance_score"] >= 0.6:
            compliance_results["overall_compliance"] = "partially_compliant"
        else:
            compliance_results["overall_compliance"] = "non_compliant"
        
        return compliance_results
    
    def check_naf_compliance(self, system_data: Dict) -> Dict:
        """Check NAF compliance for a system."""
        compliance_results = {
            "standard": "NAF v4",
            "check_date": datetime.now(),
            "overall_compliance": "unknown",
            "compliance_score": 0.0,
            "findings": [],
            "recommendations": []
        }
        
        # Basic NAF compliance checks
        required_views = [
            "nav", "ncv", "npv", "nsv", "niv", "nrv", "nrv"
        ]
        
        found_views = system_data.get("naf_views", [])
        missing_views = [view for view in required_views if view not in found_views]
        
        if missing_views:
            compliance_results["findings"].append(
                f"Missing NAF views: {', '.join(missing_views)}"
            )
        
        # Calculate compliance score
        if found_views:
            compliance_results["compliance_score"] = len(found_views) / len(required_views)
        
        # Determine overall compliance
        if compliance_results["compliance_score"] >= 0.8:
            compliance_results["overall_compliance"] = "compliant"
        elif compliance_results["compliance_score"] >= 0.6:
            compliance_results["overall_compliance"] = "partially_compliant"
        else:
            compliance_results["overall_compliance"] = "non_compliant"
        
        return compliance_results
    
    def check_rmf_compliance(self, system_data: Dict) -> Dict:
        """Check RMF compliance for a system."""
        compliance_results = {
            "standard": "RMF",
            "check_date": datetime.now(),
            "overall_compliance": "unknown",
            "compliance_score": 0.0,
            "findings": [],
            "recommendations": []
        }
        
        # Check security controls implementation
        security_controls = system_data.get("security_controls", [])
        implemented_controls = [
            c for c in security_controls 
            if c.implementation_status in [ControlStatus.IMPLEMENTED, ControlStatus.EFFECTIVE]
        ]
        
        if security_controls:
            control_compliance = len(implemented_controls) / len(security_controls)
            compliance_results["compliance_score"] = control_compliance
            
            if control_compliance < 0.8:
                compliance_results["findings"].append(
                    f"Only {len(implemented_controls)}/{len(security_controls)} security controls implemented"
                )
        
        # Check security categorization
        if "security_categorization" not in system_data:
            compliance_results["findings"].append("Missing security categorization")
        
        # Check risk assessment
        if "risk_assessment" not in system_data:
            compliance_results["findings"].append("Missing risk assessment")
        
        # Determine overall compliance
        if compliance_results["compliance_score"] >= 0.8 and not compliance_results["findings"]:
            compliance_results["overall_compliance"] = "compliant"
        elif compliance_results["compliance_score"] >= 0.6:
            compliance_results["overall_compliance"] = "partially_compliant"
        else:
            compliance_results["overall_compliance"] = "non_compliant"
        
        return compliance_results
    
    def generate_compliance_report(self, system_id: str, 
                                 system_data: Dict) -> Dict:
        """Generate comprehensive compliance report for a system."""
        report = {
            "system_id": system_id,
            "report_date": datetime.now(),
            "standards": {},
            "overall_compliance": "unknown",
            "summary": {}
        }
        
        # Check each standard
        dodaf_compliance = self.check_dodaf_compliance(system_data)
        naf_compliance = self.check_naf_compliance(system_data)
        rmf_compliance = self.check_rmf_compliance(system_data)
        
        report["standards"] = {
            "dodaf": dodaf_compliance,
            "naf": naf_compliance,
            "rmf": rmf_compliance
        }
        
        # Calculate overall compliance
        compliance_scores = [
            dodaf_compliance["compliance_score"],
            naf_compliance["compliance_score"],
            rmf_compliance["compliance_score"]
        ]
        
        avg_compliance = sum(compliance_scores) / len(compliance_scores)
        
        if avg_compliance >= 0.8:
            report["overall_compliance"] = "compliant"
        elif avg_compliance >= 0.6:
            report["overall_compliance"] = "partially_compliant"
        else:
            report["overall_compliance"] = "non_compliant"
        
        # Generate summary
        report["summary"] = {
            "total_standards": len(report["standards"]),
            "compliant_standards": len([
                s for s in report["standards"].values() 
                if s["overall_compliance"] == "compliant"
            ]),
            "average_compliance_score": avg_compliance,
            "critical_findings": len([
                f for s in report["standards"].values() 
                for f in s["findings"]
            ])
        }
        
        return report
    
    def get_compliance_status(self) -> Dict[str, Any]:
        """Get overall compliance status for the system."""
        # This is a simplified version that returns basic compliance info
        # In a real implementation, this would query the actual system state
        
        return {
            "overall_score": 0.75,  # Placeholder score
            "standards_covered": ["DoDAF", "NAF", "RMF"],
            "gaps": [
                "Security control implementation incomplete",
                "Risk assessment documentation missing"
            ],
            "last_assessment": datetime.now(),
            "next_assessment": datetime.now() + timedelta(days=30),
            "status": "partially_compliant"
        }
