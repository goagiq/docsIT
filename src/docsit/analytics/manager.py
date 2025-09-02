"""
Analytics Manager Module

This module provides the main interface for coordinating all analytics
components and managing the analytics workflow.
"""

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Any, Union
import logging

from .metrics import MetricsCollector, MetricPoint
from .historical import HistoricalAnalyzer, TrendAnalysis, ImprovementReport
from .insights import InsightsGenerator, InsightReport
from .trends import TrendAnalyzer, TrendForecast, TrendBreakpoint
from .reporting import ReportGenerator, ReportConfig, AnalyticsReport
from .rmf_collector import RMFAnalyticsCollector

logger = logging.getLogger(__name__)


class AnalyticsManager:
    """Main manager for coordinating all analytics operations."""
    
    def __init__(self, db_path: str = "analytics.db"):
        """Initialize the analytics manager.
        
        Args:
            db_path: Path to SQLite database for storing metrics
        """
        self.metrics_collector = MetricsCollector(db_path)
        self.historical_analyzer = HistoricalAnalyzer(self.metrics_collector)
        self.insights_generator = InsightsGenerator(self.metrics_collector, self.historical_analyzer)
        self.trend_analyzer = TrendAnalyzer(self.metrics_collector)
        self.report_generator = ReportGenerator(
            self.metrics_collector, 
            self.historical_analyzer, 
            self.insights_generator, 
            self.trend_analyzer
        )
        self.rmf_collector = RMFAnalyticsCollector(db_path)
        
        logger.info("Analytics Manager initialized successfully")
    
    def collect_project_metrics(self, project_path: str, 
                              code_quality_metrics: Dict[str, Any] = None,
                              project_health_metrics: Dict[str, Any] = None,
                              performance_metrics: Dict[str, Any] = None) -> bool:
        """Collect comprehensive metrics for a project.
        
        Args:
            project_path: Path to the project
            code_quality_metrics: Code quality metrics dictionary
            project_health_metrics: Project health metrics dictionary
            performance_metrics: Performance metrics dictionary
            
        Returns:
            True if successful, False otherwise
        """
        try:
            success = True
            
            # Collect code quality metrics
            if code_quality_metrics:
                success &= self.metrics_collector.record_code_quality_metrics(
                    project_path, code_quality_metrics
                )
            
            # Collect project health metrics
            if project_health_metrics:
                overall_score = project_health_metrics.get('overall_score', 0)
                success &= self.metrics_collector.record_project_health_metrics(
                    project_path, overall_score, project_health_metrics
                )
            
            # Collect performance metrics
            if performance_metrics:
                for operation, data in performance_metrics.items():
                    if isinstance(data, dict):
                        duration = data.get('duration', 0)
                        success_flag = data.get('success', True)
                        metadata = data.get('metadata', {})
                    else:
                        duration = data
                        success_flag = True
                        metadata = {}
                    
                    success &= self.metrics_collector.record_performance_metrics(
                        operation, duration, success_flag, metadata
                    )
            
            if success:
                logger.info(f"Successfully collected metrics for project: {project_path}")
            else:
                logger.warning(f"Some metrics collection failed for project: {project_path}")
            
            return success
            
        except Exception as e:
            logger.error(f"Failed to collect project metrics: {e}")
            return False
    
    def collect_rmf_metrics(self, project_path: str = None) -> bool:
        """Collect RMF metrics for analytics.
        
        Args:
            project_path: Path to the project (optional)
            
        Returns:
            True if successful, False otherwise
        """
        try:
            logger.info("Collecting RMF metrics for analytics")
            
            # Collect RMF metrics
            rmf_metrics = self.rmf_collector.collect_rmf_metrics(project_path)
            
            if rmf_metrics.get('status') == 'error':
                logger.warning(f"RMF metrics collection failed: {rmf_metrics.get('error')}")
                return False
            
            # Store RMF metrics in the metrics collector
            success = self.metrics_collector.record_rmf_metrics(
                project_path or str(Path.cwd()),
                rmf_metrics
            )
            
            if success:
                logger.info("Successfully collected and stored RMF metrics")
            else:
                logger.warning("Failed to store RMF metrics")
            
            return success
            
        except Exception as e:
            logger.error(f"Failed to collect RMF metrics: {e}")
            return False
    
    def generate_rmf_analytics_report(self, project_path: str = None) -> Dict[str, Any]:
        """Generate comprehensive RMF analytics report.
        
        Args:
            project_path: Path to the project (optional)
            
        Returns:
            Dictionary containing RMF analytics report
        """
        try:
            logger.info("Generating RMF analytics report")
            
            # Generate RMF analytics report
            report = self.rmf_collector.generate_rmf_analytics_report(project_path)
            
            if report.get('status') == 'success':
                logger.info("Successfully generated RMF analytics report")
            else:
                logger.warning(f"RMF analytics report generation failed: {report.get('error')}")
            
            return report
            
        except Exception as e:
            logger.error(f"Failed to generate RMF analytics report: {e}")
            return {
                'status': 'error',
                'error': str(e),
                'generated_at': datetime.now().isoformat()
            }
    
    def analyze_project_trends(self, project_path: str, 
                              period_days: int = 30) -> List[TrendAnalysis]:
        """Analyze trends for a project over a specified period.
        
        Args:
            project_path: Path to the project
            period_days: Number of days to analyze
            
        Returns:
            List of TrendAnalysis objects
        """
        try:
            end_time = datetime.now()
            start_time = end_time - timedelta(days=period_days)
            
            trends = []
            key_metrics = [
                'code_quality.overall_score',
                'project_health.overall_score',
                'performance.documentation_generation.duration',
                'performance.code_analysis.duration'
            ]
            
            for metric_name in key_metrics:
                trend = self.historical_analyzer.analyze_trend(metric_name, start_time, end_time)
                if trend:
                    trends.append(trend)
            
            logger.info(f"Generated {len(trends)} trend analyses for project: {project_path}")
            return trends
            
        except Exception as e:
            logger.error(f"Failed to analyze project trends: {e}")
            return []
    
    def generate_project_insights(self, project_path: str, 
                                period_days: int = 30) -> Optional[InsightReport]:
        """Generate insights for a project.
        
        Args:
            project_path: Path to the project
            period_days: Number of days to analyze
            
        Returns:
            InsightReport object or None if generation fails
        """
        try:
            insights = self.insights_generator.generate_insights(project_path, period_days)
            
            if insights:
                logger.info(f"Generated insights report for project: {project_path}")
                logger.info(f"Total insights: {insights.total_insights}")
                logger.info(f"Critical insights: {len(insights.critical_insights)}")
                logger.info(f"High priority insights: {len(insights.high_priority_insights)}")
            else:
                logger.warning(f"No insights generated for project: {project_path}")
            
            return insights
            
        except Exception as e:
            logger.error(f"Failed to generate project insights: {e}")
            return None
    
    def forecast_project_metrics(self, project_path: str, 
                               forecast_days: int = 30) -> List[TrendForecast]:
        """Generate forecasts for project metrics.
        
        Args:
            project_path: Path to the project
            forecast_days: Number of days to forecast
            
        Returns:
            List of TrendForecast objects
        """
        try:
            forecasts = []
            key_metrics = [
                'code_quality.overall_score',
                'project_health.overall_score'
            ]
            
            for metric_name in key_metrics:
                forecast = self.trend_analyzer.forecast_trend(metric_name, forecast_days)
                if forecast:
                    forecasts.append(forecast)
            
            logger.info(f"Generated {len(forecasts)} forecasts for project: {project_path}")
            return forecasts
            
        except Exception as e:
            logger.error(f"Failed to forecast project metrics: {e}")
            return []
    
    def detect_trend_breakpoints(self, project_path: str, 
                                period_days: int = 90) -> List[TrendBreakpoint]:
        """Detect trend breakpoints for a project.
        
        Args:
            project_path: Path to the project
            period_days: Number of days to analyze
            
        Returns:
            List of TrendBreakpoint objects
        """
        try:
            end_time = datetime.now()
            start_time = end_time - timedelta(days=period_days)
            
            breakpoints = []
            key_metrics = [
                'code_quality.overall_score',
                'project_health.overall_score'
            ]
            
            for metric_name in key_metrics:
                metric_breakpoints = self.trend_analyzer.detect_trend_breakpoints(
                    metric_name, start_time, end_time
                )
                for bp in metric_breakpoints:
                    bp.metric_name = metric_name
                breakpoints.extend(metric_breakpoints)
            
            logger.info(f"Detected {len(breakpoints)} trend breakpoints for project: {project_path}")
            return breakpoints
            
        except Exception as e:
            logger.error(f"Failed to detect trend breakpoints: {e}")
            return []
    
    def generate_improvement_report(self, project_path: str, 
                                  period_days: int = 30) -> Optional[ImprovementReport]:
        """Generate improvement report for a project.
        
        Args:
            project_path: Path to the project
            period_days: Number of days to analyze
            
        Returns:
            ImprovementReport object or None if generation fails
        """
        try:
            improvement_report = self.historical_analyzer.generate_improvement_report(
                project_path, period_days
            )
            
            if improvement_report:
                logger.info(f"Generated improvement report for project: {project_path}")
                logger.info(f"Overall improvement score: {improvement_report.overall_improvement_score:.1f}")
                logger.info(f"Metrics improved: {len(improvement_report.metrics_improved)}")
                logger.info(f"Areas of concern: {len(improvement_report.areas_of_concern)}")
            else:
                logger.warning(f"No improvement report generated for project: {project_path}")
            
            return improvement_report
            
        except Exception as e:
            logger.error(f"Failed to generate improvement report: {e}")
            return None
    
    def generate_comprehensive_report(self, project_path: str, 
                                   output_format: str = 'html',
                                   time_period: str = '30d',
                                   output_path: str = None,
                                   include_insights: bool = True,
                                   include_forecasts: bool = True,
                                   include_breakpoints: bool = True) -> Optional[AnalyticsReport]:
        """Generate a comprehensive analytics report.
        
        Args:
            project_path: Path to the project
            output_format: Output format ('json', 'csv', 'html', 'markdown')
            time_period: Time period to analyze ('7d', '30d', '90d', '1y')
            output_path: Path to save the report
            include_insights: Whether to include insights
            include_forecasts: Whether to include forecasts
            include_breakpoints: Whether to include breakpoints
            
        Returns:
            AnalyticsReport object or None if generation fails
        """
        try:
            config = ReportConfig(
                output_format=output_format,
                include_charts=False,  # Not implemented yet
                include_insights=include_insights,
                include_forecasts=include_forecasts,
                include_breakpoints=include_breakpoints,
                time_period=time_period,
                output_path=output_path
            )
            
            report = self.report_generator.generate_comprehensive_report(project_path, config)
            
            if report:
                logger.info(f"Generated comprehensive report for project: {project_path}")
                logger.info(f"Report ID: {report.report_id}")
                logger.info(f"Total insights: {report.insights.total_insights if report.insights else 0}")
                logger.info(f"Total recommendations: {len(report.recommendations)}")
            else:
                logger.warning(f"No comprehensive report generated for project: {project_path}")
            
            return report
            
        except Exception as e:
            logger.error(f"Failed to generate comprehensive report: {e}")
            return None
    
    def get_metrics_summary(self, project_path: str, 
                           period_days: int = 30) -> Dict[str, Any]:
        """Get a summary of key metrics for a project.
        
        Args:
            project_path: Path to the project
            period_days: Number of days to analyze
            
        Returns:
            Dictionary containing metrics summary
        """
        try:
            end_time = datetime.now()
            start_time = end_time - timedelta(days=period_days)
            
            summary = {}
            key_metrics = [
                'code_quality.overall_score',
                'project_health.overall_score',
                'performance.documentation_generation.duration',
                'performance.code_analysis.duration'
            ]
            
            for metric_name in key_metrics:
                metrics = self.metrics_collector.get_metrics_for_period(
                    metric_name, start_time, end_time
                )
                
                if metrics:
                    values = []
                    for metric in metrics:
                        try:
                            value = float(metric.metric_value)
                            values.append(value)
                        except (ValueError, TypeError):
                            continue
                    
                    if values:
                        summary[metric_name] = {
                            'count': len(values),
                            'latest': values[-1],
                            'average': sum(values) / len(values),
                            'min': min(values),
                            'max': max(values),
                            'trend': self._calculate_simple_trend(values)
                        }
            
            return summary
            
        except Exception as e:
            logger.error(f"Failed to get metrics summary: {e}")
            return {}
    
    def _calculate_simple_trend(self, values: List[float]) -> str:
        """Calculate simple trend direction."""
        if len(values) < 2:
            return 'stable'
        
        # Compare first and last values
        first_avg = sum(values[:len(values)//3]) / (len(values)//3)
        last_avg = sum(values[-len(values)//3:]) / (len(values)//3)
        
        change = (last_avg - first_avg) / first_avg if first_avg != 0 else 0
        
        if abs(change) < 0.05:
            return 'stable'
        elif change > 0:
            return 'increasing'
        else:
            return 'decreasing'
    
    def cleanup_old_metrics(self, days_to_keep: int = 365) -> int:
        """Clean up metrics older than specified days.
        
        Args:
            days_to_keep: Number of days of metrics to keep
            
        Returns:
            Number of records deleted
        """
        try:
            deleted_count = self.metrics_collector.cleanup_old_metrics(days_to_keep)
            logger.info(f"Cleaned up {deleted_count} old metrics")
            return deleted_count
            
        except Exception as e:
            logger.error(f"Failed to cleanup old metrics: {e}")
            return 0
    
    def get_analytics_status(self) -> Dict[str, Any]:
        """Get the current status of the analytics system.
        
        Returns:
            Dictionary containing system status information
        """
        try:
            status = {
                'metrics_collector': 'active',
                'historical_analyzer': 'active',
                'insights_generator': 'active',
                'trend_analyzer': 'active',
                'report_generator': 'active',
                'database_path': str(self.metrics_collector.db_path),
                'last_cleanup': 'unknown',  # Could be enhanced to track this
                'total_metrics': 0,
                'system_health': 'healthy'
            }
            
            # Count total metrics
            try:
                import sqlite3
                with sqlite3.connect(self.metrics_collector.db_path) as conn:
                    cursor = conn.execute("SELECT COUNT(*) FROM metrics")
                    status['total_metrics'] = cursor.fetchone()[0]
            except Exception:
                status['total_metrics'] = 'unknown'
            
            return status
            
        except Exception as e:
            logger.error(f"Failed to get analytics status: {e}")
            return {
                'error': str(e),
                'system_health': 'error'
            }
