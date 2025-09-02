"""
Analytics CLI Commands

This module provides Click CLI commands for the analytics system,
enabling command-line access to analytics functionality.
"""

import json
import click
from pathlib import Path
from typing import Optional
import logging

from ..analytics.manager import AnalyticsManager

logger = logging.getLogger(__name__)


@click.group()
def analytics():
    """Analytics and reporting commands for docsIT."""
    pass


@analytics.command()
@click.option('--project-path', '-p', required=True, help='Path to the project to analyze')
@click.option('--period', default='30d', type=click.Choice(['7d', '30d', '90d', '1y']), help='Time period to analyze')
@click.option('--output-format', '-f', default='html', type=click.Choice(['json', 'csv', 'html', 'markdown']), help='Output format')
@click.option('--output-path', '-o', help='Path to save the report')
@click.option('--include-insights/--no-insights', default=True, help='Include insights in the report')
@click.option('--include-forecasts/--no-forecasts', default=True, help='Include forecasts in the report')
@click.option('--include-breakpoints/--no-breakpoints', default=True, help='Include trend breakpoints in the report')
@click.option('--verbose', '-v', is_flag=True, help='Verbose output')
def report(project_path, period, output_format, output_path, include_insights, include_forecasts, include_breakpoints, verbose):
    """Generate a comprehensive analytics report for a project."""
    try:
        if verbose:
            click.echo(f"Initializing analytics manager...")
        
        manager = AnalyticsManager()
        
        if verbose:
            click.echo(f"Generating comprehensive report for {project_path}")
            click.echo(f"Period: {period}")
            click.echo(f"Output format: {output_format}")
            click.echo(f"Include insights: {include_insights}")
            click.echo(f"Include forecasts: {include_forecasts}")
            click.echo(f"Include breakpoints: {include_breakpoints}")
        
        # Generate report
        report = manager.generate_comprehensive_report(
            project_path=project_path,
            output_format=output_format,
            time_period=period,
            output_path=output_path,
            include_insights=include_insights,
            include_forecasts=include_forecasts,
            include_breakpoints=include_breakpoints
        )
        
        if report:
            click.echo(f"✅ Report generated successfully!")
            click.echo(f"Report ID: {report.report_id}")
            click.echo(f"Generated at: {report.generated_at}")
            click.echo(f"Period: {report.period_start} to {report.period_end}")
            click.echo(f"Total insights: {report.insights.total_insights if report.insights else 0}")
            click.echo(f"Total recommendations: {len(report.recommendations)}")
            
            if output_path:
                click.echo(f"Report saved to: {output_path}")
            
            # Show top recommendations
            if report.recommendations:
                click.echo("\n🔴 Top Recommendations:")
                for i, rec in enumerate(report.recommendations[:5], 1):
                    priority = "🔴" if i <= 3 else "🟠" if i <= 5 else "🟡"
                    click.echo(f"  {priority} {rec}")
        else:
            click.echo("❌ Failed to generate report")
            click.echo("Check logs for more details")
            
    except Exception as e:
        click.echo(f"❌ Error generating report: {e}")
        if verbose:
            logger.exception("Report generation failed")


@analytics.command()
@click.option('--project-path', '-p', required=True, help='Path to the project to analyze')
@click.option('--period', default='30d', type=click.Choice(['7d', '30d', '90d', '1y']), help='Time period to analyze')
@click.option('--output-format', '-f', default='json', type=click.Choice(['json', 'text']), help='Output format')
def trends(project_path, period, output_format):
    """Analyze trends for a project over time."""
    try:
        click.echo(f"Analyzing trends for {project_path} over {period}...")
        
        manager = AnalyticsManager()
        trends = manager.analyze_project_trends(project_path, period_days=int(period[:-1]))
        
        if trends:
            click.echo(f"✅ Found {len(trends)} trends")
            
            if output_format == 'json':
                # Convert to JSON-serializable format
                trends_data = []
                for trend in trends:
                    trend_data = {
                        'metric_name': trend.metric_name,
                        'trend_direction': trend.trend_direction,
                        'trend_strength': trend.trend_strength,
                        'change_rate': trend.change_rate,
                        'volatility': trend.volatility,
                        'seasonality': trend.seasonality,
                        'confidence': trend.confidence,
                        'period_start': trend.period_start.isoformat(),
                        'period_end': trend.period_end.isoformat()
                    }
                    trends_data.append(trend_data)
                
                click.echo(json.dumps(trends_data, indent=2))
            else:
                for trend in trends:
                    click.echo(f"\n📊 {trend.metric_name}")
                    click.echo(f"  Direction: {trend.trend_direction}")
                    click.echo(f"  Strength: {trend.trend_strength:.2f}")
                    click.echo(f"  Change Rate: {trend.change_rate:.2f}")
                    click.echo(f"  Confidence: {trend.confidence:.2f}")
                    if trend.seasonality:
                        click.echo(f"  Seasonality: {trend.seasonality}")
        else:
            click.echo("ℹ️ No significant trends detected")
            
    except Exception as e:
        click.echo(f"❌ Error analyzing trends: {e}")


@analytics.command()
@click.option('--project-path', '-p', required=True, help='Path to the project to analyze')
@click.option('--period', default='30d', type=click.Choice(['7d', '30d', '90d', '1y']), help='Time period to analyze')
@click.option('--output-format', '-f', default='json', type=click.Choice(['json', 'text']), help='Output format')
def insights(project_path, period, output_format):
    """Generate insights for a project."""
    try:
        click.echo(f"Generating insights for {project_path} over {period}...")
        
        manager = AnalyticsManager()
        insights_report = manager.generate_project_insights(project_path, period_days=int(period[:-1]))
        
        if insights_report:
            click.echo(f"✅ Generated {insights_report.total_insights} insights")
            
            if output_format == 'json':
                # Convert to JSON-serializable format
                insights_data = {
                    'report_id': insights_report.report_id,
                    'total_insights': insights_report.total_insights,
                    'summary': insights_report.summary,
                    'next_actions': insights_report.next_actions,
                    'insights_by_severity': insights_report.insights_by_severity,
                    'critical_insights': [
                        {
                            'title': insight.title,
                            'description': insight.description,
                            'action_items': insight.action_items
                        }
                        for insight in insights_report.critical_insights
                    ],
                    'high_priority_insights': [
                        {
                            'title': insight.title,
                            'description': insight.description,
                            'action_items': insight.action_items
                        }
                        for insight in insights_report.high_priority_insights
                    ]
                }
                
                click.echo(json.dumps(insights_data, indent=2))
            else:
                click.echo(f"\n📋 Summary: {insights_report.summary}")
                
                if insights_report.critical_insights:
                    click.echo(f"\n🔴 Critical Insights ({len(insights_report.critical_insights)}):")
                    for insight in insights_report.critical_insights:
                        click.echo(f"  • {insight.title}")
                        click.echo(f"    {insight.description}")
                
                if insights_report.high_priority_insights:
                    click.echo(f"\n🟠 High Priority Insights ({len(insights_report.high_priority_insights)}):")
                    for insight in insights_report.high_priority_insights:
                        click.echo(f"  • {insight.title}")
                        click.echo(f"    {insight.description}")
                
                if insights_report.next_actions:
                    click.echo(f"\n✅ Next Actions:")
                    for action in insights_report.next_actions[:5]:
                        click.echo(f"  • {action}")
        else:
            click.echo("ℹ️ No insights generated")
            
    except Exception as e:
        click.echo(f"❌ Error generating insights: {e}")


@analytics.command()
@click.option('--project-path', '-p', required=True, help='Path to the project to analyze')
@click.option('--forecast-days', default=30, help='Number of days to forecast')
@click.option('--output-format', '-f', default='json', type=click.Choice(['json', 'text']), help='Output format')
def forecast(project_path, forecast_days, output_format):
    """Generate forecasts for project metrics."""
    try:
        click.echo(f"Generating {forecast_days}-day forecasts for {project_path}...")
        
        manager = AnalyticsManager()
        forecasts = manager.forecast_project_metrics(project_path, forecast_days=forecast_days)
        
        if forecasts:
            click.echo(f"✅ Generated {len(forecasts)} forecasts")
            
            if output_format == 'json':
                # Convert to JSON-serializable format
                forecasts_data = []
                for forecast in forecasts:
                    forecast_data = {
                        'metric_name': forecast.metric_name,
                        'predicted_value': forecast.predicted_value,
                        'confidence_interval_lower': forecast.confidence_interval_lower,
                        'confidence_interval_upper': forecast.confidence_interval_upper,
                        'confidence_level': forecast.confidence_level,
                        'forecast_method': forecast.forecast_method,
                        'trend_continuation_probability': forecast.trend_continuation_probability,
                        'forecast_date': forecast.forecast_date.isoformat()
                    }
                    forecasts_data.append(forecast_data)
                
                click.echo(json.dumps(forecasts_data, indent=2))
            else:
                for forecast in forecasts:
                    click.echo(f"\n🔮 {forecast.metric_name}")
                    click.echo(f"  Predicted Value: {forecast.predicted_value:.2f}")
                    click.echo(f"  Confidence Interval: {forecast.confidence_interval_lower:.2f} - {forecast.confidence_interval_upper:.2f}")
                    click.echo(f"  Method: {forecast.forecast_method}")
                    click.echo(f"  Trend Continuation: {forecast.trend_continuation_probability:.1%}")
        else:
            click.echo("ℹ️ No forecasts generated")
            
    except Exception as e:
        click.echo(f"❌ Error generating forecasts: {e}")


@analytics.command()
@click.option('--project-path', '-p', required=True, help='Path to the project to analyze')
@click.option('--period', default='90d', type=click.Choice(['30d', '90d', '180d', '1y']), help='Time period to analyze')
@click.option('--output-format', '-f', default='json', type=click.Choice(['json', 'text']), help='Output format')
def breakpoints(project_path, period, output_format):
    """Detect trend breakpoints for a project."""
    try:
        click.echo(f"Detecting trend breakpoints for {project_path} over {period}...")
        
        manager = AnalyticsManager()
        breakpoints = manager.detect_trend_breakpoints(project_path, period_days=int(period[:-1]))
        
        if breakpoints:
            click.echo(f"✅ Detected {len(breakpoints)} breakpoints")
            
            if output_format == 'json':
                # Convert to JSON-serializable format
                breakpoints_data = []
                for bp in breakpoints:
                    bp_data = {
                        'metric_name': bp.metric_name,
                        'timestamp': bp.timestamp.isoformat(),
                        'breakpoint_type': bp.breakpoint_type,
                        'confidence': bp.confidence,
                        'before_trend': bp.before_trend,
                        'after_trend': bp.after_trend,
                        'magnitude': bp.magnitude
                    }
                    breakpoints_data.append(bp_data)
                
                click.echo(json.dumps(breakpoints_data, indent=2))
            else:
                for bp in breakpoints:
                    click.echo(f"\n⚠️ {bp.metric_name} at {bp.timestamp.strftime('%Y-%m-%d %H:%M')}")
                    click.echo(f"  Type: {bp.breakpoint_type}")
                    click.echo(f"  Confidence: {bp.confidence:.2f}")
                    click.echo(f"  Trend Change: {bp.before_trend} → {bp.after_trend}")
                    click.echo(f"  Magnitude: {bp.magnitude:.2f}")
        else:
            click.echo("ℹ️ No trend breakpoints detected")
            
    except Exception as e:
        click.echo(f"❌ Error detecting breakpoints: {e}")


@analytics.command()
@click.option('--project-path', '-p', required=True, help='Path to the project to analyze')
@click.option('--period', default='30d', type=click.Choice(['7d', '30d', '90d', '1y']), help='Time period to analyze')
@click.option('--output-format', '-f', default='json', type=click.Choice(['json', 'text']), help='Output format')
def improvement(project_path, period, output_format):
    """Generate improvement report for a project."""
    try:
        click.echo(f"Generating improvement report for {project_path} over {period}...")
        
        manager = AnalyticsManager()
        improvement_report = manager.generate_improvement_report(project_path, period_days=int(period[:-1]))
        
        if improvement_report:
            click.echo(f"✅ Improvement report generated")
            
            if output_format == 'json':
                # Convert to JSON-serializable format
                improvement_data = {
                    'overall_improvement_score': improvement_report.overall_improvement_score,
                    'period_start': improvement_report.period_start.isoformat(),
                    'period_end': improvement_report.period_end.isoformat(),
                    'metrics_improved': improvement_report.metrics_improved,
                    'metrics_declined': improvement_report.metrics_declined,
                    'metrics_stable': improvement_report.metrics_stable,
                    'top_improvements': improvement_report.top_improvements,
                    'areas_of_concern': improvement_report.areas_of_concern,
                    'recommendations': improvement_report.recommendations
                }
                
                click.echo(json.dumps(improvement_data, indent=2))
            else:
                click.echo(f"\n📊 Overall Improvement Score: {improvement_report.overall_improvement_score:.1f}/100")
                click.echo(f"Period: {improvement_report.period_start.strftime('%Y-%m-%d')} to {improvement_report.period_end.strftime('%Y-%m-%d')}")
                
                if improvement_report.metrics_improved:
                    click.echo(f"\n✅ Metrics Improved ({len(improvement_report.metrics_improved)}):")
                    for metric in improvement_report.metrics_improved:
                        click.echo(f"  • {metric}")
                
                if improvement_report.areas_of_concern:
                    click.echo(f"\n⚠️ Areas of Concern ({len(improvement_report.areas_of_concern)}):")
                    for metric, decline_rate in improvement_report.areas_of_concern:
                        click.echo(f"  • {metric}: {decline_rate:.1f}% decline")
                
                if improvement_report.recommendations:
                    click.echo(f"\n💡 Recommendations:")
                    for rec in improvement_report.recommendations[:5]:
                        click.echo(f"  • {rec}")
        else:
            click.echo("ℹ️ No improvement report generated")
            
    except Exception as e:
        click.echo(f"❌ Error generating improvement report: {e}")


@analytics.command()
@click.option('--project-path', '-p', required=True, help='Path to the project to analyze')
@click.option('--period', default='30d', type=click.Choice(['7d', '30d', '90d', '1y']), help='Time period to analyze')
@click.option('--output-format', '-f', default='json', type=click.Choice(['json', 'text']), help='Output format')
def metrics(project_path, period, output_format):
    """Get metrics summary for a project."""
    try:
        click.echo(f"Getting metrics summary for {project_path} over {period}...")
        
        manager = AnalyticsManager()
        metrics_summary = manager.get_metrics_summary(project_path, period_days=int(period[:-1]))
        
        if metrics_summary:
            click.echo(f"✅ Retrieved metrics for {len(metrics_summary)} metrics")
            
            if output_format == 'json':
                click.echo(json.dumps(metrics_summary, indent=2))
            else:
                for metric_name, data in metrics_summary.items():
                    click.echo(f"\n📈 {metric_name}")
                    click.echo(f"  Latest: {data['latest']:.2f}")
                    click.echo(f"  Average: {data['average']:.2f}")
                    click.echo(f"  Min: {data['min']:.2f}")
                    click.echo(f"  Max: {data['max']:.2f}")
                    click.echo(f"  Trend: {data['trend']}")
        else:
            click.echo("ℹ️ No metrics found")
            
    except Exception as e:
        click.echo(f"❌ Error getting metrics: {e}")


@analytics.command()
@click.option('--days', default=365, help='Number of days of metrics to keep')
def cleanup(days):
    """Clean up old metrics data."""
    try:
        click.echo(f"Cleaning up metrics older than {days} days...")
        
        manager = AnalyticsManager()
        deleted_count = manager.cleanup_old_metrics(days_to_keep=days)
        
        click.echo(f"✅ Cleaned up {deleted_count} old metrics")
        
    except Exception as e:
        click.echo(f"❌ Error cleaning up metrics: {e}")


@analytics.command()
def status():
    """Get the status of the analytics system."""
    try:
        click.echo("Checking analytics system status...")
        
        manager = AnalyticsManager()
        status = manager.get_analytics_status()
        
        if status.get('system_health') == 'healthy':
            click.echo("✅ Analytics system is healthy")
        else:
            click.echo("❌ Analytics system has issues")
        
        if status.get('error'):
            click.echo(f"Error: {status['error']}")
        else:
            click.echo(f"Database: {status['database_path']}")
            click.echo(f"Total metrics: {status['total_metrics']}")
            click.echo(f"Components: {', '.join([k for k, v in status.items() if v == 'active'])}")
        
    except Exception as e:
        click.echo(f"❌ Error checking status: {e}")


@analytics.command()
@click.option('--project-path', '-p', required=True, help='Path to the project')
@click.option('--code-quality', help='Code quality score (0-100)')
@click.option('--project-health', help='Project health score (0-100)')
@click.option('--performance', help='Performance score (0-100)')
def collect(project_path, code_quality, project_health, performance):
    """Collect metrics for a project."""
    try:
        click.echo(f"Collecting metrics for {project_path}...")
        
        manager = AnalyticsManager()
        
        # Prepare metrics data
        code_quality_metrics = {}
        project_health_metrics = {}
        performance_metrics = {}
        
        if code_quality:
            code_quality_metrics['overall_score'] = float(code_quality)
        
        if project_health:
            project_health_metrics['overall_score'] = float(project_health)
        
        if performance:
            performance_metrics['overall_performance'] = float(performance)
        
        # Collect metrics
        success = manager.collect_project_metrics(
            project_path=project_path,
            code_quality_metrics=code_quality_metrics if code_quality_metrics else None,
            project_health_metrics=project_health_metrics if project_health_metrics else None,
            performance_metrics=performance_metrics if performance_metrics else None
        )
        
        if success:
            click.echo("✅ Metrics collected successfully")
        else:
            click.echo("⚠️ Some metrics collection failed")
            
    except Exception as e:
        click.echo(f"❌ Error collecting metrics: {e}")
