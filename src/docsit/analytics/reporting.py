"""
Report Generation Module

This module provides comprehensive report generation capabilities for
analytics data, supporting multiple output formats and customization.
"""

import json
import csv
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass, asdict
import logging

from .metrics import MetricPoint, MetricSummary
from .historical import TrendAnalysis, ImprovementReport
from .insights import InsightReport
from .trends import TrendForecast, TrendBreakpoint

logger = logging.getLogger(__name__)


@dataclass
class ReportConfig:
    """Configuration for report generation."""
    output_format: str  # 'json', 'csv', 'html', 'markdown', 'pdf'
    include_charts: bool
    include_insights: bool
    include_forecasts: bool
    include_breakpoints: bool
    time_period: str  # '7d', '30d', '90d', '1y', 'custom'
    custom_start: Optional[datetime] = None
    custom_end: Optional[datetime] = None
    output_path: Optional[str] = None
    template: Optional[str] = None


@dataclass
class AnalyticsReport:
    """Comprehensive analytics report."""
    report_id: str
    generated_at: datetime
    period_start: datetime
    period_end: datetime
    project_path: str
    metrics_summary: Dict[str, Any]
    trends_analysis: List[TrendAnalysis]
    insights: Optional[InsightReport]
    forecasts: List[TrendForecast]
    breakpoints: List[TrendBreakpoint]
    improvement_summary: Optional[ImprovementReport]
    recommendations: List[str]
    metadata: Dict[str, Any]


class ReportGenerator:
    """Generates comprehensive analytics reports."""
    
    def __init__(self, metrics_collector, historical_analyzer, 
                 insights_generator, trend_analyzer):
        """Initialize the report generator.
        
        Args:
            metrics_collector: MetricsCollector instance
            historical_analyzer: HistoricalAnalyzer instance
            insights_generator: InsightsGenerator instance
            trend_analyzer: TrendAnalyzer instance
        """
        self.metrics_collector = metrics_collector
        self.historical_analyzer = historical_analyzer
        self.insights_generator = insights_generator
        self.trend_analyzer = trend_analyzer
    
    def generate_comprehensive_report(self, project_path: str, 
                                   config: ReportConfig) -> AnalyticsReport:
        """Generate a comprehensive analytics report.
        
        Args:
            project_path: Path to the project
            config: Report configuration
            
        Returns:
            AnalyticsReport object
        """
        try:
            # Determine time period
            start_time, end_time = self._get_time_period(config)
            
            # Collect all data
            metrics_summary = self._collect_metrics_summary(project_path, start_time, end_time)
            trends_analysis = self._collect_trends_analysis(project_path, start_time, end_time)
            insights = self._collect_insights(project_path, config.include_insights, start_time, end_time)
            forecasts = self._collect_forecasts(project_path, config.include_forecasts)
            breakpoints = self._collect_breakpoints(project_path, config.include_breakpoints, start_time, end_time)
            improvement_summary = self._collect_improvement_summary(project_path, start_time, end_time)
            
            # Generate recommendations
            recommendations = self._generate_recommendations(
                trends_analysis, insights, forecasts, breakpoints, improvement_summary
            )
            
            # Create report
            report = AnalyticsReport(
                report_id=f"analytics_{project_path.replace('/', '_')}_{end_time.strftime('%Y%m%d_%H%M%S')}",
                generated_at=datetime.now(),
                period_start=start_time,
                period_end=end_time,
                project_path=project_path,
                metrics_summary=metrics_summary,
                trends_analysis=trends_analysis,
                insights=insights,
                forecasts=forecasts,
                breakpoints=breakpoints,
                improvement_summary=improvement_summary,
                recommendations=recommendations,
                metadata={
                    'config': asdict(config),
                    'generator_version': '1.0.0',
                    'data_sources': ['metrics', 'trends', 'insights', 'forecasts', 'breakpoints']
                }
            )
            
            # Export report if output path specified
            if config.output_path:
                self._export_report(report, config)
            
            return report
            
        except Exception as e:
            logger.error(f"Failed to generate comprehensive report: {e}")
            raise
    
    def _get_time_period(self, config: ReportConfig) -> tuple[datetime, datetime]:
        """Get start and end times based on configuration."""
        end_time = datetime.now()
        
        if config.custom_start and config.custom_end:
            return config.custom_start, config.custom_end
        
        if config.time_period == '7d':
            start_time = end_time - timedelta(days=7)
        elif config.time_period == '30d':
            start_time = end_time - timedelta(days=30)
        elif config.time_period == '90d':
            start_time = end_time - timedelta(days=90)
        elif config.time_period == '1y':
            start_time = end_time - timedelta(days=365)
        else:
            start_time = end_time - timedelta(days=30)  # Default to 30 days
        
        return start_time, end_time
    
    def _collect_metrics_summary(self, project_path: str, 
                                start_time: datetime, 
                                end_time: datetime) -> Dict[str, Any]:
        """Collect summary of key metrics."""
        summary = {}
        
        # Key metrics to summarize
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
    
    def _collect_trends_analysis(self, project_path: str, 
                                start_time: datetime, 
                                end_time: datetime) -> List[TrendAnalysis]:
        """Collect trends analysis for key metrics."""
        trends = []
        
        key_metrics = [
            'code_quality.overall_score',
            'project_health.overall_score'
        ]
        
        for metric_name in key_metrics:
            trend = self.historical_analyzer.analyze_trend(metric_name, start_time, end_time)
            if trend:
                trends.append(trend)
        
        return trends
    
    def _collect_insights(self, project_path: str, 
                         include_insights: bool, 
                         start_time: datetime, 
                         end_time: datetime) -> Optional[InsightReport]:
        """Collect insights if requested."""
        if not include_insights:
            return None
        
        period_days = (end_time - start_time).days
        return self.insights_generator.generate_insights(project_path, period_days)
    
    def _collect_forecasts(self, project_path: str, 
                          include_forecasts: bool) -> List[TrendForecast]:
        """Collect forecasts if requested."""
        if not include_forecasts:
            return []
        
        forecasts = []
        
        key_metrics = [
            'code_quality.overall_score',
            'project_health.overall_score'
        ]
        
        for metric_name in key_metrics:
            forecast = self.trend_analyzer.forecast_trend(metric_name, forecast_days=30)
            if forecast:
                forecasts.append(forecast)
        
        return forecasts
    
    def _collect_breakpoints(self, project_path: str, 
                            include_breakpoints: bool, 
                            start_time: datetime, 
                            end_time: datetime) -> List[TrendBreakpoint]:
        """Collect trend breakpoints if requested."""
        if not include_breakpoints:
            return []
        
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
        
        return breakpoints
    
    def _collect_improvement_summary(self, project_path: str, 
                                   start_time: datetime, 
                                   end_time: datetime) -> Optional[ImprovementReport]:
        """Collect improvement summary."""
        period_days = (end_time - start_time).days
        return self.historical_analyzer.generate_improvement_report(project_path, period_days)
    
    def _generate_recommendations(self, trends: List[TrendAnalysis],
                                insights: Optional[InsightReport],
                                forecasts: List[TrendForecast],
                                breakpoints: List[TrendBreakpoint],
                                improvement: Optional[ImprovementReport]) -> List[str]:
        """Generate actionable recommendations."""
        recommendations = []
        
        # Recommendations from trends
        for trend in trends:
            if trend.trend_direction == 'decreasing' and trend.confidence > 0.7:
                recommendations.append(
                    f"Investigate declining trend in {trend.metric_name} "
                    f"(confidence: {trend.confidence:.1f})"
                )
            elif trend.trend_direction == 'increasing' and trend.confidence > 0.7:
                recommendations.append(
                    f"Maintain positive momentum in {trend.metric_name} "
                    f"(confidence: {trend.confidence:.1f})"
                )
        
        # Recommendations from insights
        if insights:
            recommendations.extend(insights.next_actions[:5])  # Top 5 actions
        
        # Recommendations from forecasts
        for forecast in forecasts:
            if forecast.trend_continuation_probability < 0.6:
                recommendations.append(
                    f"Monitor {forecast.metric_name} for trend changes "
                    f"(continuation probability: {forecast.trend_continuation_probability:.1f})"
                )
        
        # Recommendations from breakpoints
        for breakpoint in breakpoints:
            if breakpoint.confidence > 0.8:
                recommendations.append(
                    f"Investigate significant change in {breakpoint.metric_name} "
                    f"at {breakpoint.timestamp.strftime('%Y-%m-%d %H:%M')}"
                )
        
        # Recommendations from improvement report
        if improvement:
            recommendations.extend(improvement.recommendations[:3])  # Top 3 recommendations
        
        # Remove duplicates and limit
        unique_recommendations = list(dict.fromkeys(recommendations))
        return unique_recommendations[:15]  # Limit to top 15
    
    def _export_report(self, report: AnalyticsReport, config: ReportConfig):
        """Export report to specified format and path."""
        try:
            output_path = Path(config.output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            if config.output_format == 'json':
                self._export_json(report, output_path)
            elif config.output_format == 'csv':
                self._export_csv(report, output_path)
            elif config.output_format == 'html':
                self._export_html(report, output_path)
            elif config.output_format == 'markdown':
                self._export_markdown(report, output_path)
            else:
                logger.warning(f"Unsupported output format: {config.output_format}")
                
        except Exception as e:
            logger.error(f"Failed to export report: {e}")
    
    def _export_json(self, report: AnalyticsReport, output_path: Path):
        """Export report as JSON."""
        # Convert dataclasses to dictionaries
        report_dict = asdict(report)
        
        # Handle datetime serialization
        def datetime_converter(obj):
            if isinstance(obj, datetime):
                return obj.isoformat()
            raise TypeError(f"Object of type {type(obj)} is not JSON serializable")
        
        with open(output_path.with_suffix('.json'), 'w') as f:
            json.dump(report_dict, f, indent=2, default=datetime_converter)
        
        logger.info(f"Report exported to {output_path.with_suffix('.json')}")
    
    def _export_csv(self, report: AnalyticsReport, output_path: Path):
        """Export report as CSV."""
        # Create multiple CSV files for different data types
        
        # Metrics summary
        metrics_file = output_path.with_suffix('.metrics.csv')
        with open(metrics_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Metric', 'Count', 'Latest', 'Average', 'Min', 'Max', 'Trend'])
            
            for metric_name, data in report.metrics_summary.items():
                writer.writerow([
                    metric_name,
                    data['count'],
                    data['latest'],
                    data['average'],
                    data['min'],
                    data['max'],
                    data['trend']
                ])
        
        # Trends analysis
        trends_file = output_path.with_suffix('.trends.csv')
        with open(trends_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                'Metric', 'Direction', 'Strength', 'Change Rate', 
                'Volatility', 'Seasonality', 'Confidence'
            ])
            
            for trend in report.trends_analysis:
                writer.writerow([
                    trend.metric_name,
                    trend.trend_direction,
                    trend.trend_strength,
                    trend.change_rate,
                    trend.volatility,
                    trend.seasonality or 'None',
                    trend.confidence
                ])
        
        # Recommendations
        recs_file = output_path.with_suffix('.recommendations.csv')
        with open(recs_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Priority', 'Recommendation'])
            
            for i, rec in enumerate(report.recommendations, 1):
                priority = 'High' if i <= 5 else 'Medium' if i <= 10 else 'Low'
                writer.writerow([priority, rec])
        
        logger.info(f"Report exported to CSV files: {output_path.stem}.*.csv")
    
    def _export_html(self, report: AnalyticsReport, output_path: Path):
        """Export report as HTML."""
        html_content = self._generate_html_content(report)
        
        with open(output_path.with_suffix('.html'), 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        logger.info(f"Report exported to {output_path.with_suffix('.html')}")
    
    def _export_markdown(self, report: AnalyticsReport, output_path: Path):
        """Export report as Markdown."""
        markdown_content = self._generate_markdown_content(report)
        
        with open(output_path.with_suffix('.md'), 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        logger.info(f"Report exported to {output_path.with_suffix('.md')}")
    
    def _generate_html_content(self, report: AnalyticsReport) -> str:
        """Generate HTML content for the report."""
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Analytics Report - {report.project_path}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .header {{ background-color: #f5f5f5; padding: 20px; border-radius: 5px; }}
        .section {{ margin: 20px 0; padding: 15px; border: 1px solid #ddd; border-radius: 5px; }}
        .metric {{ display: inline-block; margin: 10px; padding: 10px; background-color: #f9f9f9; border-radius: 3px; }}
        .trend {{ margin: 10px 0; padding: 10px; background-color: #e8f4f8; border-left: 4px solid #2196F3; }}
        .insight {{ margin: 10px 0; padding: 10px; background-color: #fff3cd; border-left: 4px solid #ffc107; }}
        .recommendation {{ margin: 10px 0; padding: 10px; background-color: #d4edda; border-left: 4px solid #28a745; }}
        .critical {{ border-left-color: #dc3545; background-color: #f8d7da; }}
        .high {{ border-left-color: #fd7e14; background-color: #fff3cd; }}
        .medium {{ border-left-color: #ffc107; background-color: #fff3cd; }}
        .low {{ border-left-color: #28a745; background-color: #d4edda; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Analytics Report</h1>
        <p><strong>Project:</strong> {report.project_path}</p>
        <p><strong>Generated:</strong> {report.generated_at.strftime('%Y-%m-%d %H:%M:%S')}</p>
        <p><strong>Period:</strong> {report.period_start.strftime('%Y-%m-%d')} to {report.period_end.strftime('%Y-%m-%d')}</p>
    </div>
    
    <div class="section">
        <h2>Metrics Summary</h2>
        {self._generate_metrics_html(report.metrics_summary)}
    </div>
    
    <div class="section">
        <h2>Trends Analysis</h2>
        {self._generate_trends_html(report.trends_analysis)}
    </div>
    
    {f'<div class="section"><h2>Insights</h2>{self._generate_insights_html(report.insights)}</div>' if report.insights else ''}
    
    <div class="section">
        <h2>Forecasts</h2>
        {self._generate_forecasts_html(report.forecasts)}
    </div>
    
    <div class="section">
        <h2>Recommendations</h2>
        {self._generate_recommendations_html(report.recommendations)}
    </div>
</body>
</html>
        """
        return html
    
    def _generate_metrics_html(self, metrics_summary: Dict[str, Any]) -> str:
        """Generate HTML for metrics summary."""
        html = ""
        for metric_name, data in metrics_summary.items():
            html += f"""
            <div class="metric">
                <h3>{metric_name}</h3>
                <p><strong>Latest:</strong> {data['latest']:.2f}</p>
                <p><strong>Average:</strong> {data['average']:.2f}</p>
                <p><strong>Trend:</strong> <span class="trend-{data['trend']}">{data['trend']}</span></p>
            </div>
            """
        return html
    
    def _generate_trends_html(self, trends: List[TrendAnalysis]) -> str:
        """Generate HTML for trends analysis."""
        if not trends:
            return "<p>No significant trends detected.</p>"
        
        html = ""
        for trend in trends:
            html += f"""
            <div class="trend">
                <h3>{trend.metric_name}</h3>
                <p><strong>Direction:</strong> {trend.trend_direction}</p>
                <p><strong>Strength:</strong> {trend.trend_strength:.2f}</p>
                <p><strong>Change Rate:</strong> {trend.change_rate:.2f}</p>
                <p><strong>Confidence:</strong> {trend.confidence:.2f}</p>
            </div>
            """
        return html
    
    def _generate_insights_html(self, insights: Optional[InsightReport]) -> str:
        """Generate HTML for insights."""
        if not insights:
            return "<p>No insights generated.</p>"
        
        html = f"<p><strong>Summary:</strong> {insights.summary}</p>"
        
        # Critical insights
        if insights.critical_insights:
            html += "<h3>Critical Insights</h3>"
            for insight in insights.critical_insights:
                html += f"""
                <div class="insight critical">
                    <h4>{insight.title}</h4>
                    <p>{insight.description}</p>
                    <p><strong>Actions:</strong></p>
                    <ul>
                        {''.join(f'<li>{action}</li>' for action in insight.action_items)}
                    </ul>
                </div>
                """
        
        return html
    
    def _generate_forecasts_html(self, forecasts: List[TrendForecast]) -> str:
        """Generate HTML for forecasts."""
        if not forecasts:
            return "<p>No forecasts generated.</p>"
        
        html = ""
        for forecast in forecasts:
            html += f"""
            <div class="trend">
                <h3>{forecast.metric_name}</h3>
                <p><strong>Predicted Value:</strong> {forecast.predicted_value:.2f}</p>
                <p><strong>Confidence Interval:</strong> {forecast.confidence_interval_lower:.2f} - {forecast.confidence_interval_upper:.2f}</p>
                <p><strong>Method:</strong> {forecast.forecast_method}</p>
            </div>
            """
        return html
    
    def _generate_recommendations_html(self, recommendations: List[str]) -> str:
        """Generate HTML for recommendations."""
        if not recommendations:
            return "<p>No recommendations generated.</p>"
        
        html = "<ul>"
        for i, rec in enumerate(recommendations, 1):
            priority_class = 'critical' if i <= 3 else 'high' if i <= 6 else 'medium' if i <= 10 else 'low'
            html += f'<li class="recommendation {priority_class}">{rec}</li>'
        html += "</ul>"
        
        return html
    
    def _generate_markdown_content(self, report: AnalyticsReport) -> str:
        """Generate Markdown content for the report."""
        markdown = f"""# Analytics Report

**Project:** {report.project_path}  
**Generated:** {report.generated_at.strftime('%Y-%m-%d %H:%M:%S')}  
**Period:** {report.period_start.strftime('%Y-%m-%d')} to {report.period_end.strftime('%Y-%m-%d')}

## Metrics Summary

"""
        
        # Metrics summary
        for metric_name, data in report.metrics_summary.items():
            markdown += f"""### {metric_name}
- **Latest:** {data['latest']:.2f}
- **Average:** {data['average']:.2f}
- **Min:** {data['min']:.2f}
- **Max:** {data['max']:.2f}
- **Trend:** {data['trend']}

"""
        
        # Trends analysis
        markdown += "## Trends Analysis\n\n"
        if report.trends_analysis:
            for trend in report.trends_analysis:
                markdown += f"""### {trend.metric_name}
- **Direction:** {trend.trend_direction}
- **Strength:** {trend.trend_strength:.2f}
- **Change Rate:** {trend.change_rate:.2f}
- **Confidence:** {trend.confidence:.2f}

"""
        else:
            markdown += "No significant trends detected.\n\n"
        
        # Insights
        if report.insights:
            markdown += f"## Insights\n\n{report.insights.summary}\n\n"
            
            if report.insights.critical_insights:
                markdown += "### Critical Insights\n\n"
                for insight in report.insights.critical_insights:
                    markdown += f"""**{insight.title}**  
{insight.description}

**Actions:**
"""
                    for action in insight.action_items:
                        markdown += f"- {action}\n"
                    markdown += "\n"
        
        # Recommendations
        markdown += "## Recommendations\n\n"
        for i, rec in enumerate(report.recommendations, 1):
            priority = "🔴" if i <= 3 else "🟠" if i <= 6 else "🟡" if i <= 10 else "🟢"
            markdown += f"{priority} **{i}.** {rec}\n"
        
        return markdown
