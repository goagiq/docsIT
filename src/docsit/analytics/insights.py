"""
Insights Generation Module

This module provides intelligent insights generation from analytics data,
helping developers understand patterns and make informed decisions.
"""

import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass
import logging

from .metrics import MetricPoint
from .historical import TrendAnalysis

logger = logging.getLogger(__name__)


@dataclass
class Insight:
    """A single insight with actionable information."""
    insight_id: str
    title: str
    description: str
    insight_type: str  # 'trend', 'anomaly', 'correlation', 'recommendation'
    severity: str  # 'low', 'medium', 'high', 'critical'
    confidence: float  # 0.0 to 1.0
    actionable: bool
    action_items: List[str]
    related_metrics: List[str]
    timestamp: datetime
    expires_at: Optional[datetime] = None


@dataclass
class InsightReport:
    """Comprehensive report of insights."""
    report_id: str
    generated_at: datetime
    period_start: datetime
    period_end: datetime
    total_insights: int
    insights_by_type: Dict[str, int]
    insights_by_severity: Dict[str, int]
    critical_insights: List[Insight]
    high_priority_insights: List[Insight]
    medium_priority_insights: List[Insight]
    low_priority_insights: List[Insight]
    summary: str
    next_actions: List[str]


class InsightsGenerator:
    """Generates intelligent insights from analytics data."""
    
    def __init__(self, metrics_collector, historical_analyzer):
        """Initialize the insights generator.
        
        Args:
            metrics_collector: MetricsCollector instance
            historical_analyzer: HistoricalAnalyzer instance
        """
        self.metrics_collector = metrics_collector
        self.historical_analyzer = historical_analyzer
        self.insight_patterns = self._load_insight_patterns()
    
    def _load_insight_patterns(self) -> Dict[str, Any]:
        """Load predefined patterns for insight generation."""
        return {
            "performance_degradation": {
                "title": "Performance Degradation Detected",
                "description": "Performance metrics show consistent decline over time",
                "type": "trend",
                "severity": "high",
                "threshold": 0.1,  # 10% decline
                "action_items": [
                    "Investigate recent code changes",
                    "Check for resource constraints",
                    "Review performance monitoring",
                    "Consider performance optimization"
                ]
            },
            "quality_improvement": {
                "title": "Code Quality Improving",
                "description": "Code quality metrics show positive trends",
                "type": "trend",
                "severity": "low",
                "threshold": 0.05,  # 5% improvement
                "action_items": [
                    "Continue current practices",
                    "Document successful strategies",
                    "Share best practices with team"
                ]
            },
            "anomaly_detected": {
                "title": "Anomalous Activity Detected",
                "description": "Unusual patterns detected in metrics",
                "type": "anomaly",
                "severity": "medium",
                "action_items": [
                    "Investigate root cause",
                    "Check for external factors",
                    "Monitor for recurrence"
                ]
            },
            "correlation_found": {
                "title": "Metric Correlation Discovered",
                "description": "Strong correlation between related metrics",
                "type": "correlation",
                "severity": "medium",
                "action_items": [
                    "Analyze relationship",
                    "Consider optimization opportunities",
                    "Monitor for changes"
                ]
            }
        }
    
    def generate_insights(self, project_path: str, 
                         period_days: int = 30) -> InsightReport:
        """Generate comprehensive insights for a project.
        
        Args:
            project_path: Path to the project
            period_days: Number of days to analyze
            
        Returns:
            InsightReport object
        """
        try:
            end_time = datetime.now()
            start_time = end_time - timedelta(days=period_days)
            
            # Collect all insights
            all_insights = []
            
            # Generate trend-based insights
            trend_insights = self._generate_trend_insights(project_path, start_time, end_time)
            all_insights.extend(trend_insights)
            
            # Generate anomaly-based insights
            anomaly_insights = self._generate_anomaly_insights(project_path, start_time, end_time)
            all_insights.extend(anomaly_insights)
            
            # Generate correlation-based insights
            correlation_insights = self._generate_correlation_insights(project_path, start_time, end_time)
            all_insights.extend(correlation_insights)
            
            # Generate recommendation-based insights
            recommendation_insights = self._generate_recommendation_insights(project_path, start_time, end_time)
            all_insights.extend(recommendation_insights)
            
            # Categorize insights by priority
            critical_insights = [i for i in all_insights if i.severity == 'critical']
            high_priority_insights = [i for i in all_insights if i.severity == 'high']
            medium_priority_insights = [i for i in all_insights if i.severity == 'medium']
            low_priority_insights = [i for i in all_insights if i.severity == 'low']
            
            # Count insights by type and severity
            insights_by_type = {}
            insights_by_severity = {}
            
            for insight in all_insights:
                insights_by_type[insight.insight_type] = insights_by_type.get(insight.insight_type, 0) + 1
                insights_by_severity[insight.severity] = insights_by_severity.get(insight.severity, 0) + 1
            
            # Generate summary and next actions
            summary = self._generate_summary(all_insights)
            next_actions = self._generate_next_actions(all_insights)
            
            return InsightReport(
                report_id=f"insights_{project_path.replace('/', '_')}_{end_time.strftime('%Y%m%d_%H%M%S')}",
                generated_at=end_time,
                period_start=start_time,
                period_end=end_time,
                total_insights=len(all_insights),
                insights_by_type=insights_by_type,
                insights_by_severity=insights_by_severity,
                critical_insights=critical_insights,
                high_priority_insights=high_priority_insights,
                medium_priority_insights=medium_priority_insights,
                low_priority_insights=low_priority_insights,
                summary=summary,
                next_actions=next_actions
            )
            
        except Exception as e:
            logger.error(f"Failed to generate insights: {e}")
            return self._create_empty_insight_report(project_path, period_days)
    
    def _generate_trend_insights(self, project_path: str, 
                                start_time: datetime, 
                                end_time: datetime) -> List[Insight]:
        """Generate insights based on trend analysis."""
        insights = []
        
        # Key metrics to analyze for trends
        key_metrics = [
            'code_quality.overall_score',
            'project_health.overall_score',
            'performance.documentation_generation.duration',
            'performance.code_analysis.duration'
        ]
        
        for metric_name in key_metrics:
            trend = self.historical_analyzer.analyze_trend(metric_name, start_time, end_time)
            if trend and trend.confidence > 0.6:  # Only high-confidence trends
                insight = self._create_trend_insight(trend, project_path)
                if insight:
                    insights.append(insight)
        
        return insights
    
    def _create_trend_insight(self, trend: TrendAnalysis, project_path: str) -> Optional[Insight]:
        """Create an insight from trend analysis."""
        if trend.trend_direction == 'decreasing' and trend.change_rate < -0.1:
            # Performance degradation
            pattern = self.insight_patterns["performance_degradation"]
            return Insight(
                insight_id=f"trend_{trend.metric_name}_{trend.period_start.strftime('%Y%m%d')}",
                title=pattern["title"],
                description=f"{pattern['description']}: {trend.metric_name} declined by {abs(trend.change_rate)*100:.1f}%",
                insight_type=pattern["type"],
                severity=pattern["severity"],
                confidence=trend.confidence,
                actionable=True,
                action_items=pattern["action_items"],
                related_metrics=[trend.metric_name],
                timestamp=datetime.now(),
                expires_at=datetime.now() + timedelta(days=7)
            )
        elif trend.trend_direction == 'increasing' and trend.change_rate > 0.05:
            # Quality improvement
            pattern = self.insight_patterns["quality_improvement"]
            return Insight(
                insight_id=f"trend_{trend.metric_name}_{trend.period_start.strftime('%Y%m%d')}",
                title=pattern["title"],
                description=f"{pattern['description']}: {trend.metric_name} improved by {trend.change_rate*100:.1f}%",
                insight_type=pattern["type"],
                severity=pattern["severity"],
                confidence=trend.confidence,
                actionable=True,
                action_items=pattern["action_items"],
                related_metrics=[trend.metric_name],
                timestamp=datetime.now(),
                expires_at=datetime.now() + timedelta(days=30)
            )
        
        return None
    
    def _generate_anomaly_insights(self, project_path: str, 
                                  start_time: datetime, 
                                  end_time: datetime) -> List[Insight]:
        """Generate insights based on anomaly detection."""
        insights = []
        
        # Get metrics with anomalies
        key_metrics = [
            'code_quality.overall_score',
            'project_health.overall_score'
        ]
        
        for metric_name in key_metrics:
            trend = self.historical_analyzer.analyze_trend(metric_name, start_time, end_time)
            if trend and trend.anomalies:
                pattern = self.insight_patterns["anomaly_detected"]
                insight = Insight(
                    insight_id=f"anomaly_{metric_name}_{len(trend.anomalies)}",
                    title=pattern["title"],
                    description=f"{pattern['description']}: {len(trend.anomalies)} anomalies in {metric_name}",
                    insight_type=pattern["type"],
                    severity="medium",
                    confidence=trend.confidence,
                    actionable=True,
                    action_items=pattern["action_items"],
                    related_metrics=[metric_name],
                    timestamp=datetime.now(),
                    expires_at=datetime.now() + timedelta(days=3)
                )
                insights.append(insight)
        
        return insights
    
    def _generate_correlation_insights(self, project_path: str, 
                                     start_time: datetime, 
                                     end_time: datetime) -> List[Insight]:
        """Generate insights based on metric correlations."""
        insights = []
        
        # This is a simplified correlation analysis
        # In a full implementation, you would use statistical correlation methods
        
        # Example: Check if code quality and project health are correlated
        quality_trend = self.historical_analyzer.analyze_trend(
            'code_quality.overall_score', start_time, end_time
        )
        health_trend = self.historical_analyzer.analyze_trend(
            'project_health.overall_score', start_time, end_time
        )
        
        if (quality_trend and health_trend and 
            quality_trend.trend_direction == health_trend.trend_direction):
            pattern = self.insight_patterns["correlation_found"]
            insight = Insight(
                insight_id=f"correlation_quality_health_{start_time.strftime('%Y%m%d')}",
                title=pattern["title"],
                description="Code quality and project health show similar trends",
                insight_type=pattern["type"],
                severity="medium",
                confidence=min(quality_trend.confidence, health_trend.confidence),
                actionable=True,
                action_items=pattern["action_items"],
                related_metrics=['code_quality.overall_score', 'project_health.overall_score'],
                timestamp=datetime.now(),
                expires_at=datetime.now() + timedelta(days=14)
            )
            insights.append(insight)
        
        return insights
    
    def _generate_recommendation_insights(self, project_path: str, 
                                        start_time: datetime, 
                                        end_time: datetime) -> List[Insight]:
        """Generate insights based on improvement recommendations."""
        insights = []
        
        # Get improvement report
        improvement_report = self.historical_analyzer.generate_improvement_report(
            project_path, (end_time - start_time).days
        )
        
        if improvement_report:
            # Create insights for areas of concern
            for metric_name, decline_rate in improvement_report.areas_of_concern:
                insight = Insight(
                    insight_id=f"recommendation_{metric_name}_{start_time.strftime('%Y%m%d')}",
                    title="Area of Concern Identified",
                    description=f"{metric_name} declined by {decline_rate:.1f}% - requires attention",
                    insight_type="recommendation",
                    severity="high" if decline_rate > 10 else "medium",
                    confidence=0.8,
                    actionable=True,
                    action_items=[
                        "Investigate root cause",
                        "Implement corrective measures",
                        "Monitor progress",
                        "Set improvement goals"
                    ],
                    related_metrics=[metric_name],
                    timestamp=datetime.now(),
                    expires_at=datetime.now() + timedelta(days=14)
                )
                insights.append(insight)
            
            # Create insights for top improvements
            for metric_name, improvement_rate in improvement_report.top_improvements[:3]:
                insight = Insight(
                    insight_id=f"improvement_{metric_name}_{start_time.strftime('%Y%m%d')}",
                    title="Significant Improvement Achieved",
                    description=f"{metric_name} improved by {improvement_rate:.1f}%",
                    insight_type="recommendation",
                    severity="low",
                    confidence=0.9,
                    actionable=True,
                    action_items=[
                        "Document successful practices",
                        "Share with team",
                        "Maintain momentum",
                        "Set new goals"
                    ],
                    related_metrics=[metric_name],
                    timestamp=datetime.now(),
                    expires_at=datetime.now() + timedelta(days=30)
                )
                insights.append(insight)
        
        return insights
    
    def _generate_summary(self, insights: List[Insight]) -> str:
        """Generate a summary of all insights."""
        if not insights:
            return "No significant insights generated for this period."
        
        critical_count = len([i for i in insights if i.severity == 'critical'])
        high_count = len([i for i in insights if i.severity == 'high'])
        medium_count = len([i for i in insights if i.severity == 'medium'])
        low_count = len([i for i in insights if i.severity == 'low'])
        
        summary = f"Generated {len(insights)} insights: "
        summary += f"{critical_count} critical, {high_count} high, "
        summary += f"{medium_count} medium, {low_count} low priority. "
        
        if critical_count > 0:
            summary += "Immediate action required on critical issues. "
        elif high_count > 0:
            summary += "High priority items need attention. "
        else:
            summary += "All insights are manageable priority levels."
        
        return summary
    
    def _generate_next_actions(self, insights: List[Insight]) -> List[str]:
        """Generate prioritized next actions from insights."""
        actions = []
        
        # Critical actions first
        critical_insights = [i for i in insights if i.severity == 'critical']
        for insight in critical_insights:
            actions.extend(insight.action_items[:2])  # Top 2 actions
        
        # High priority actions
        high_insights = [i for i in insights if i.severity == 'high']
        for insight in high_insights:
            actions.extend(insight.action_items[:1])  # Top action
        
        # Medium priority actions (limit to avoid overwhelming)
        medium_insights = [i for i in insights if i.severity == 'medium']
        for insight in medium_insights[:3]:  # Limit to 3 insights
            if len(actions) < 10:  # Keep total actions manageable
                actions.extend(insight.action_items[:1])
        
        # Remove duplicates and limit total
        unique_actions = list(dict.fromkeys(actions))  # Preserve order
        return unique_actions[:10]
    
    def _create_empty_insight_report(self, project_path: str, period_days: int) -> InsightReport:
        """Create an empty insight report when generation fails."""
        end_time = datetime.now()
        start_time = end_time - timedelta(days=period_days)
        
        return InsightReport(
            report_id=f"insights_empty_{project_path.replace('/', '_')}_{end_time.strftime('%Y%m%d_%H%M%S')}",
            generated_at=end_time,
            period_start=start_time,
            period_end=end_time,
            total_insights=0,
            insights_by_type={},
            insights_by_severity={},
            critical_insights=[],
            high_priority_insights=[],
            medium_priority_insights=[],
            low_priority_insights=[],
            summary="Failed to generate insights. Please check logs for errors.",
            next_actions=["Retry insight generation", "Check system logs", "Verify data availability"]
        )
