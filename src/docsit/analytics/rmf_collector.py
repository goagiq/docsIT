"""
RMF Analytics Collector for docsIT

This module provides RMF-specific metrics collection and analysis
for integration with the main analytics system.
"""

import logging
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class RMFAnalyticsCollector:
    """Collects and analyzes RMF metrics for analytics integration."""
    
    def __init__(self, db_path: str = "analytics.db"):
        """Initialize RMF analytics collector."""
        self.db_path = db_path
        self.rmf_intelligence = None
        self._initialize_rmf_intelligence()
    
    def _initialize_rmf_intelligence(self):
        """Initialize RMF intelligence module."""
        try:
            from ..intelligence.rmf_intelligence import RMFIntelligence
            # Use current directory as project path for now
            self.rmf_intelligence = RMFIntelligence(Path("."))
            logger.info("RMF intelligence module initialized successfully")
        except ImportError as e:
            logger.warning(f"RMF intelligence module not available: {e}")
            self.rmf_intelligence = None
        except Exception as e:
            logger.error(f"Error initializing RMF intelligence: {e}")
            self.rmf_intelligence = None
    
    def collect_rmf_metrics(self, project_path: str = None) -> Dict[str, Any]:
        """Collect RMF metrics for analytics."""
        if not self.rmf_intelligence:
            return {
                'status': 'error',
                'error': 'RMF intelligence module not available',
                'timestamp': datetime.now().isoformat()
            }
        
        try:
            logger.info("Collecting RMF metrics for analytics")
            
            # Get RMF insights
            rmf_insights = self.rmf_intelligence.get_rmf_insights()
            
            # Extract key metrics
            metrics = {
                'rmf_score': rmf_insights.get('overall_score', 0),
                'rmf_grade': rmf_insights.get('overall_grade', 'F'),
                'security_posture': self._extract_security_metrics(rmf_insights),
                'compliance_status': self._extract_compliance_metrics(rmf_insights),
                'risk_assessment': self._extract_risk_metrics(rmf_insights),
                'monitoring_status': self._extract_monitoring_metrics(rmf_insights),
                'recommendations': self._extract_recommendation_metrics(rmf_insights),
                'timestamp': datetime.now().isoformat(),
                'project_path': project_path or str(Path.cwd())
            }
            
            logger.info(f"Successfully collected RMF metrics: score={metrics['rmf_score']:.2f}")
            return metrics
            
        except Exception as e:
            logger.error(f"Error collecting RMF metrics: {e}")
            return {
                'status': 'error',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    def _extract_security_metrics(self, insights: Dict[str, Any]) -> Dict[str, Any]:
        """Extract security posture metrics."""
        security = insights.get('security_posture', {})
        
        return {
            'implementation_rate': security.get('implementation_rate', 0),
            'total_controls': security.get('total_controls', 0),
            'implemented_controls': security.get('implemented_controls', 0),
            'partially_implemented': security.get('partially_implemented', 0),
            'not_implemented': security.get('not_implemented', 0),
            'status': security.get('status', 'unknown')
        }
    
    def _extract_compliance_metrics(self, insights: Dict[str, Any]) -> Dict[str, Any]:
        """Extract compliance status metrics."""
        compliance = insights.get('compliance_status', {})
        
        return {
            'overall_compliance': compliance.get('overall_compliance', 0),
            'standards_covered': compliance.get('standards_covered', []),
            'compliance_gaps_count': len(compliance.get('gaps', [])),
            'last_assessment': compliance.get('last_assessment'),
            'next_assessment': compliance.get('next_assessment'),
            'status': compliance.get('status', 'unknown')
        }
    
    def _extract_risk_metrics(self, insights: Dict[str, Any]) -> Dict[str, Any]:
        """Extract risk assessment metrics."""
        risk = insights.get('risk_assessment', {})
        
        return {
            'overall_risk_score': risk.get('overall_risk_score', 0),
            'risk_level': risk.get('risk_level', 'unknown'),
            'high_risk_count': len(risk.get('high_risk_items', [])),
            'medium_risk_count': len(risk.get('medium_risk_items', [])),
            'low_risk_count': len(risk.get('low_risk_items', [])),
            'trend': risk.get('trend', 'stable'),
            'last_assessment': risk.get('last_assessment'),
            'next_assessment': risk.get('next_assessment'),
            'status': risk.get('status', 'unknown')
        }
    
    def _extract_monitoring_metrics(self, insights: Dict[str, Any]) -> Dict[str, Any]:
        """Extract monitoring status metrics."""
        monitoring = insights.get('monitoring_insights', {})
        
        return {
            'monitoring_active': monitoring.get('monitoring_active', False),
            'anomalies_detected': monitoring.get('anomalies_detected', 0),
            'predictions_generated': monitoring.get('predictions_generated', 0),
            'last_monitoring_run': monitoring.get('last_monitoring_run'),
            'next_monitoring_run': monitoring.get('next_monitoring_run'),
            'status': monitoring.get('status', 'unknown')
        }
    
    def _extract_recommendation_metrics(self, insights: Dict[str, Any]) -> Dict[str, Any]:
        """Extract recommendation metrics."""
        recommendations = insights.get('recommendations', [])
        
        return {
            'total_recommendations': len(recommendations),
            'critical_recommendations': len([r for r in recommendations if r.get('priority') == 'critical']),
            'high_recommendations': len([r for r in recommendations if r.get('priority') == 'high']),
            'medium_recommendations': len([r for r in recommendations if r.get('priority') == 'medium']),
            'low_recommendations': len([r for r in recommendations if r.get('priority') == 'low']),
            'by_category': self._group_recommendations_by_category(recommendations)
        }
    
    def _group_recommendations_by_category(self, recommendations: List[Dict[str, Any]]) -> Dict[str, int]:
        """Group recommendations by category."""
        categories = {}
        for rec in recommendations:
            category = rec.get('category', 'unknown')
            categories[category] = categories.get(category, 0) + 1
        return categories
    
    def get_rmf_trends(self, days: int = 30) -> Dict[str, Any]:
        """Get RMF metrics trends over time."""
        # This would typically query the analytics database
        # For now, return mock trend data
        return {
            'trend_period': f"Last {days} days",
            'rmf_score_trend': 'improving',
            'security_trend': 'stable',
            'compliance_trend': 'improving',
            'risk_trend': 'decreasing',
            'monitoring_trend': 'stable',
            'recommendations_trend': 'decreasing'
        }
    
    def get_rmf_benchmarks(self) -> Dict[str, Any]:
        """Get RMF performance benchmarks."""
        return {
            'excellent_score': 0.9,
            'good_score': 0.8,
            'acceptable_score': 0.7,
            'poor_score': 0.6,
            'critical_score': 0.5,
            'industry_average': 0.75,
            'best_practice': 0.95
        }
    
    def generate_rmf_analytics_report(self, project_path: str = None) -> Dict[str, Any]:
        """Generate comprehensive RMF analytics report."""
        try:
            # Collect current metrics
            current_metrics = self.collect_rmf_metrics(project_path)
            
            if current_metrics.get('status') == 'error':
                return current_metrics
            
            # Get trends and benchmarks
            trends = self.get_rmf_trends()
            benchmarks = self.get_rmf_benchmarks()
            
            # Generate insights
            insights = self._generate_rmf_insights(current_metrics, trends, benchmarks)
            
            report = {
                'status': 'success',
                'current_metrics': current_metrics,
                'trends': trends,
                'benchmarks': benchmarks,
                'insights': insights,
                'recommendations': self._generate_analytics_recommendations(current_metrics, trends),
                'generated_at': datetime.now().isoformat()
            }
            
            return report
            
        except Exception as e:
            logger.error(f"Error generating RMF analytics report: {e}")
            return {
                'status': 'error',
                'error': str(e),
                'generated_at': datetime.now().isoformat()
            }
    
    def _generate_rmf_insights(self, metrics: Dict[str, Any], 
                               trends: Dict[str, Any], 
                               benchmarks: Dict[str, Any]) -> List[str]:
        """Generate insights from RMF metrics and trends."""
        insights = []
        
        # Score insights
        rmf_score = metrics.get('rmf_score', 0)
        if rmf_score >= benchmarks['excellent_score']:
            insights.append("RMF score is excellent - maintain current practices")
        elif rmf_score >= benchmarks['good_score']:
            insights.append("RMF score is good - focus on continuous improvement")
        elif rmf_score >= benchmarks['acceptable_score']:
            insights.append("RMF score is acceptable - address priority areas")
        else:
            insights.append("RMF score needs immediate attention - critical improvements required")
        
        # Security insights
        security_metrics = metrics.get('security_posture', {})
        implementation_rate = security_metrics.get('implementation_rate', 0)
        if implementation_rate < 0.8:
            insights.append(f"Security control implementation rate ({implementation_rate:.1%}) below target (80%)")
        
        # Compliance insights
        compliance_metrics = metrics.get('compliance_status', {})
        compliance_score = compliance_metrics.get('overall_compliance', 0)
        if compliance_score < 0.8:
            insights.append(f"Compliance score ({compliance_score:.1%}) indicates gaps requiring attention")
        
        # Risk insights
        risk_metrics = metrics.get('risk_assessment', {})
        risk_score = risk_metrics.get('overall_risk_score', 0)
        if risk_score > 6:
            insights.append(f"Risk score ({risk_score}/10) is high - prioritize risk mitigation")
        
        # Monitoring insights
        monitoring_metrics = metrics.get('monitoring_status', {})
        if not monitoring_metrics.get('monitoring_active'):
            insights.append("Risk monitoring is inactive - enable for proactive risk management")
        
        return insights
    
    def _generate_analytics_recommendations(self, metrics: Dict[str, Any], 
                                          trends: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate analytics-based recommendations."""
        recommendations = []
        
        # Score-based recommendations
        rmf_score = metrics.get('rmf_score', 0)
        if rmf_score < 0.7:
            recommendations.append({
                'category': 'score_improvement',
                'priority': 'high',
                'title': 'Improve Overall RMF Score',
                'description': f'Current score ({rmf_score:.2f}) is below acceptable threshold',
                'action': 'Focus on security controls, compliance gaps, and risk mitigation'
            })
        
        # Security recommendations
        security_metrics = metrics.get('security_posture', {})
        implementation_rate = security_metrics.get('implementation_rate', 0)
        if implementation_rate < 0.8:
            recommendations.append({
                'category': 'security',
                'priority': 'high',
                'title': 'Enhance Security Control Implementation',
                'description': f'Implementation rate ({implementation_rate:.1%}) needs improvement',
                'action': 'Review and implement missing security controls'
            })
        
        # Compliance recommendations
        compliance_metrics = metrics.get('compliance_status', {})
        compliance_score = compliance_metrics.get('overall_compliance', 0)
        if compliance_score < 0.8:
            recommendations.append({
                'category': 'compliance',
                'priority': 'medium',
                'title': 'Address Compliance Gaps',
                'description': f'Compliance score ({compliance_score:.1%}) indicates gaps',
                'action': 'Review compliance gaps and implement remediation'
            })
        
        # Monitoring recommendations
        monitoring_metrics = metrics.get('monitoring_status', {})
        if not monitoring_metrics.get('monitoring_active'):
            recommendations.append({
                'category': 'monitoring',
                'priority': 'medium',
                'title': 'Activate Risk Monitoring',
                'description': 'Predictive monitoring is not active',
                'action': 'Enable and configure risk monitoring system'
            })
        
        return recommendations

