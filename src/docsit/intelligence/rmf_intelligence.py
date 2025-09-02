"""
RMF Intelligence Module for docsIT

This module provides AI-powered intelligent processes for RMF (Risk Management Framework)
analysis, security insights, and compliance recommendations.
"""

import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class RMFIntelligence:
    """Intelligence module for RMF analysis and insights."""
    
    def __init__(self, project_path: Path):
        """Initialize RMF intelligence module."""
        self.project_path = project_path
        self.rmf_components = {}
        self._initialize_rmf_components()
    
    def _initialize_rmf_components(self):
        """Initialize RMF system components."""
        try:
            # Import RMF components
            from ..rmf.knowledge_graph import KnowledgeGraphEngine
            from ..rmf.security_controls import SecurityControlManager
            from ..rmf.risk_assessment import RiskAssessmentEngine
            from ..rmf.compliance import ComplianceEngine
            from ..rmf.predictive_monitoring import PredictiveRiskMonitoring
            
            # Create knowledge graph first
            knowledge_graph = KnowledgeGraphEngine()
            
            self.rmf_components = {
                'knowledge_graph': knowledge_graph,
                'security_controls': SecurityControlManager(),
                'risk_assessment': RiskAssessmentEngine(),
                'compliance': ComplianceEngine(),
                'monitoring': PredictiveRiskMonitoring(knowledge_graph)
            }
            logger.info("RMF components initialized successfully")
        except ImportError as e:
            logger.warning(f"Some RMF components not available: {e}")
            self.rmf_components = {}
        except Exception as e:
            logger.error(f"Error initializing RMF components: {e}")
            self.rmf_components = {}
    
    def get_rmf_insights(self) -> Dict[str, Any]:
        """Get comprehensive RMF insights and analysis."""
        logger.info("Generating RMF intelligence insights")
        
        try:
            insights = {
                'security_posture': self._analyze_security_posture(),
                'compliance_status': self._analyze_compliance_status(),
                'risk_assessment': self._analyze_risk_assessment(),
                'monitoring_insights': self._analyze_monitoring_insights(),
                'recommendations': self._generate_rmf_recommendations(),
                'overall_score': 0.0,
                'overall_grade': 'F',
                'last_updated': datetime.now().isoformat()
            }
            
            # Calculate overall score
            insights['overall_score'] = self._calculate_rmf_score(insights)
            insights['overall_grade'] = self._calculate_rmf_grade(insights['overall_score'])
            
            return insights
            
        except Exception as e:
            logger.error(f"Error generating RMF insights: {e}")
            return {
                'error': str(e),
                'overall_score': 0.0,
                'overall_grade': 'F',
                'last_updated': datetime.now().isoformat()
            }
    
    def _analyze_security_posture(self) -> Dict[str, Any]:
        """Analyze overall security posture."""
        try:
            if 'security_controls' not in self.rmf_components:
                return {'status': 'Component not available'}
            
            sc_manager = self.rmf_components['security_controls']
            controls = sc_manager.get_all_controls()
            
            total_controls = len(controls)
            implemented_controls = sum(1 for c in controls if c.implementation_status.value == 'implemented')
            partially_implemented = sum(1 for c in controls if c.implementation_status.value == 'partially_implemented')
            
            implementation_rate = (implemented_controls + (partially_implemented * 0.5)) / total_controls if total_controls > 0 else 0
            
            return {
                'total_controls': total_controls,
                'implemented_controls': implemented_controls,
                'partially_implemented': partially_implemented,
                'not_implemented': total_controls - implemented_controls - partially_implemented,
                'implementation_rate': implementation_rate,
                'status': 'healthy' if implementation_rate >= 0.8 else 'warning' if implementation_rate >= 0.6 else 'critical'
            }
        except Exception as e:
            logger.error(f"Error analyzing security posture: {e}")
            return {'status': 'error', 'error': str(e)}
    
    def _analyze_compliance_status(self) -> Dict[str, Any]:
        """Analyze compliance status."""
        try:
            if 'compliance' not in self.rmf_components:
                return {'status': 'Component not available'}
            
            compliance_engine = self.rmf_components['compliance']
            compliance_report = compliance_engine.get_compliance_status()
            
            return {
                'overall_compliance': compliance_report.get('overall_score', 0),
                'standards_covered': compliance_report.get('standards_covered', []),
                'compliance_gaps': compliance_report.get('gaps', []),
                'last_assessment': compliance_report.get('last_assessment'),
                'next_assessment': compliance_report.get('next_assessment'),
                'status': 'compliant' if compliance_report.get('overall_score', 0) >= 0.8 else 'non_compliant'
            }
        except Exception as e:
            logger.error(f"Error analyzing compliance status: {e}")
            return {'status': 'error', 'error': str(e)}
    
    def _analyze_risk_assessment(self) -> Dict[str, Any]:
        """Analyze risk assessment results."""
        try:
            if 'risk_assessment' not in self.rmf_components:
                return {'status': 'Component not available'}
            
            risk_engine = self.rmf_components['risk_assessment']
            risk_report = risk_engine.get_current_risk_assessment()
            
            return {
                'overall_risk_score': risk_report.get('overall_risk_score', 0),
                'risk_level': risk_report.get('risk_level', 'unknown'),
                'high_risk_items': risk_report.get('high_risk_items', []),
                'medium_risk_items': risk_report.get('medium_risk_items', []),
                'low_risk_items': risk_report.get('low_risk_items', []),
                'trend': risk_report.get('trend', 'stable'),
                'last_assessment': risk_report.get('last_assessment'),
                'next_assessment': risk_report.get('next_assessment'),
                'status': 'low' if risk_report.get('overall_risk_score', 0) <= 3 else 'medium' if risk_report.get('overall_risk_score', 0) <= 6 else 'high'
            }
        except Exception as e:
            logger.error(f"Error analyzing risk assessment: {e}")
            return {'status': 'error', 'error': str(e)}
    
    def _analyze_monitoring_insights(self) -> Dict[str, Any]:
        """Analyze monitoring and predictive insights."""
        try:
            if 'monitoring' not in self.rmf_components:
                return {'status': 'Component not available'}
            
            monitoring = self.rmf_components['monitoring']
            monitoring_status = monitoring.get_status()
            
            return {
                'monitoring_active': monitoring_status.get('healthy', False),
                'anomalies_detected': monitoring_status.get('anomalies_detected', 0),
                'predictions_generated': monitoring_status.get('predictions_generated', 0),
                'last_monitoring_run': monitoring_status.get('last_run'),
                'next_monitoring_run': monitoring_status.get('next_run'),
                'trend_analysis': monitoring_status.get('trend_analysis', {}),
                'status': 'active' if monitoring_status.get('healthy', False) else 'inactive'
            }
        except Exception as e:
            logger.error(f"Error analyzing monitoring insights: {e}")
            return {'status': 'error', 'error': str(e)}
    
    def _generate_rmf_recommendations(self) -> List[Dict[str, Any]]:
        """Generate RMF-specific recommendations."""
        recommendations = []
        
        try:
            # Security posture recommendations
            security_posture = self._analyze_security_posture()
            if security_posture.get('status') == 'critical':
                recommendations.append({
                    'category': 'security',
                    'priority': 'critical',
                    'title': 'Improve Security Control Implementation',
                    'description': f"Only {security_posture.get('implementation_rate', 0):.1%} of security controls are fully implemented",
                    'action': 'Review and implement missing security controls'
                })
            
            # Compliance recommendations
            compliance_status = self._analyze_compliance_status()
            if compliance_status.get('status') == 'non_compliant':
                recommendations.append({
                    'category': 'compliance',
                    'priority': 'high',
                    'title': 'Address Compliance Gaps',
                    'description': f"Compliance score is {compliance_status.get('overall_compliance', 0):.1%}",
                    'action': 'Review compliance gaps and implement remediation'
                })
            
            # Risk management recommendations
            risk_assessment = self._analyze_risk_assessment()
            if risk_assessment.get('status') == 'high':
                recommendations.append({
                    'category': 'risk',
                    'priority': 'high',
                    'title': 'Mitigate High-Risk Items',
                    'description': f"Risk score is {risk_assessment.get('overall_risk_score', 0)}/10",
                    'action': 'Prioritize and address high-risk items'
                })
            
            # Monitoring recommendations
            monitoring_insights = self._analyze_monitoring_insights()
            if not monitoring_insights.get('monitoring_active'):
                recommendations.append({
                    'category': 'monitoring',
                    'priority': 'medium',
                    'title': 'Activate Risk Monitoring',
                    'description': 'Predictive risk monitoring is not active',
                    'action': 'Enable and configure risk monitoring system'
                })
            
            # Add general recommendations if none specific
            if not recommendations:
                recommendations.append({
                    'category': 'general',
                    'priority': 'low',
                    'title': 'Maintain Current RMF Posture',
                    'description': 'RMF system is operating within acceptable parameters',
                    'action': 'Continue monitoring and periodic assessments'
                })
            
        except Exception as e:
            logger.error(f"Error generating RMF recommendations: {e}")
            recommendations.append({
                'category': 'error',
                'priority': 'critical',
                'title': 'RMF System Error',
                'description': f'Error occurred while analyzing RMF system: {e}',
                'action': 'Check RMF system configuration and logs'
            })
        
        return recommendations
    
    def _calculate_rmf_score(self, insights: Dict[str, Any]) -> float:
        """Calculate overall RMF score from insights."""
        scores = []
        
        # Security posture score (40% weight)
        security_posture = insights.get('security_posture', {})
        if 'implementation_rate' in security_posture:
            scores.append(security_posture['implementation_rate'] * 0.4)
        
        # Compliance score (30% weight)
        compliance_status = insights.get('compliance_status', {})
        if 'overall_compliance' in compliance_status:
            scores.append(compliance_status['overall_compliance'] * 0.3)
        
        # Risk score (20% weight) - inverse relationship
        risk_assessment = insights.get('risk_assessment', {})
        if 'overall_risk_score' in risk_assessment:
            risk_score = risk_assessment['overall_risk_score']
            normalized_risk = max(0, 1 - (risk_score / 10))  # Convert 0-10 to 0-1
            scores.append(normalized_risk * 0.2)
        
        # Monitoring score (10% weight)
        monitoring_insights = insights.get('monitoring_insights', {})
        if 'monitoring_active' in monitoring_insights:
            monitoring_score = 1.0 if monitoring_insights['monitoring_active'] else 0.0
            scores.append(monitoring_score * 0.1)
        
        return sum(scores) if scores else 0.0
    
    def _calculate_rmf_grade(self, score: float) -> str:
        """Calculate RMF letter grade from score."""
        if score >= 0.9:
            return "A"
        elif score >= 0.8:
            return "B"
        elif score >= 0.7:
            return "C"
        elif score >= 0.6:
            return "D"
        else:
            return "F"
    
    def get_rmf_metrics(self) -> Dict[str, Any]:
        """Get RMF metrics for analytics integration."""
        try:
            insights = self.get_rmf_insights()
            
            return {
                'rmf_score': insights.get('overall_score', 0),
                'rmf_grade': insights.get('overall_grade', 'F'),
                'security_implementation_rate': insights.get('security_posture', {}).get('implementation_rate', 0),
                'compliance_score': insights.get('compliance_status', {}).get('overall_compliance', 0),
                'risk_score': insights.get('risk_assessment', {}).get('overall_risk_score', 0),
                'monitoring_active': insights.get('monitoring_insights', {}).get('monitoring_active', False),
                'total_recommendations': len(insights.get('recommendations', [])),
                'critical_recommendations': len([r for r in insights.get('recommendations', []) if r.get('priority') == 'critical']),
                'high_recommendations': len([r for r in insights.get('recommendations', []) if r.get('priority') == 'high']),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            logger.error(f"Error getting RMF metrics: {e}")
            return {
                'rmf_score': 0,
                'rmf_grade': 'F',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }

