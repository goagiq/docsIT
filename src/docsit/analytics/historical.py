"""
Historical Analysis Module

This module provides historical analysis capabilities for tracking
improvements over time and identifying trends in project metrics.
"""

import statistics
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
import logging

from .metrics import MetricPoint, MetricSummary

logger = logging.getLogger(__name__)


@dataclass
class TrendAnalysis:
    """Analysis of trends in a metric over time."""
    metric_name: str
    period_start: datetime
    period_end: datetime
    trend_direction: str  # 'increasing', 'decreasing', 'stable'
    trend_strength: float  # 0.0 to 1.0, how strong the trend is
    change_rate: float  # Rate of change per time unit
    volatility: float  # Standard deviation of values
    seasonality: Optional[str]  # 'daily', 'weekly', 'monthly', None
    anomalies: List[datetime]  # Timestamps of anomalous values
    confidence: float  # Confidence level of the trend (0.0 to 1.0)


@dataclass
class ImprovementReport:
    """Report on improvements over a time period."""
    period_start: datetime
    period_end: datetime
    overall_improvement_score: float  # 0.0 to 100.0
    metrics_improved: List[str]
    metrics_declined: List[str]
    metrics_stable: List[str]
    top_improvements: List[Tuple[str, float]]  # (metric_name, improvement_percentage)
    areas_of_concern: List[Tuple[str, float]]  # (metric_name, decline_percentage)
    recommendations: List[str]


class HistoricalAnalyzer:
    """Analyzes historical metrics to identify trends and improvements."""
    
    def __init__(self, metrics_collector):
        """Initialize the historical analyzer.
        
        Args:
            metrics_collector: MetricsCollector instance
        """
        self.metrics_collector = metrics_collector
    
    def analyze_trend(self, metric_name: str, 
                     start_time: datetime, 
                     end_time: datetime,
                     min_data_points: int = 5) -> Optional[TrendAnalysis]:
        """Analyze trends in a specific metric over time.
        
        Args:
            metric_name: Name of the metric to analyze
            start_time: Start of analysis period
            end_time: End of analysis period
            min_data_points: Minimum data points required for analysis
            
        Returns:
            TrendAnalysis object or None if insufficient data
        """
        try:
            metrics = self.metrics_collector.get_metrics_for_period(
                metric_name, start_time, end_time
            )
            
            if len(metrics) < min_data_points:
                logger.warning(f"Insufficient data points for {metric_name}: {len(metrics)} < {min_data_points}")
                return None
            
            # Extract numeric values and timestamps
            values = []
            timestamps = []
            
            for metric in metrics:
                try:
                    value = float(metric.metric_value)
                    values.append(value)
                    timestamps.append(metric.timestamp)
                except (ValueError, TypeError):
                    continue
            
            if len(values) < min_data_points:
                return None
            
            # Calculate basic statistics
            mean_value = statistics.mean(values)
            std_dev = statistics.stdev(values) if len(values) > 1 else 0.0
            
            # Calculate trend using linear regression
            trend_direction, trend_strength, change_rate = self._calculate_trend(
                timestamps, values
            )
            
            # Detect seasonality
            seasonality = self._detect_seasonality(timestamps, values)
            
            # Detect anomalies
            anomalies = self._detect_anomalies(timestamps, values, mean_value, std_dev)
            
            # Calculate confidence based on data quality and consistency
            confidence = self._calculate_confidence(values, trend_strength, len(values))
            
            return TrendAnalysis(
                metric_name=metric_name,
                period_start=start_time,
                period_end=end_time,
                trend_direction=trend_direction,
                trend_strength=trend_strength,
                change_rate=change_rate,
                volatility=std_dev,
                seasonality=seasonality,
                anomalies=anomalies,
                confidence=confidence
            )
            
        except Exception as e:
            logger.error(f"Failed to analyze trend for {metric_name}: {e}")
            return None
    
    def _calculate_trend(self, timestamps: List[datetime], 
                        values: List[float]) -> Tuple[str, float, float]:
        """Calculate trend direction, strength, and rate of change.
        
        Args:
            timestamps: List of timestamps
            values: List of corresponding values
            
        Returns:
            Tuple of (direction, strength, change_rate)
        """
        if len(values) < 2:
            return 'stable', 0.0, 0.0
        
        # Convert timestamps to numeric values (days since first timestamp)
        first_timestamp = timestamps[0]
        time_deltas = [(ts - first_timestamp).total_seconds() / 86400 for ts in timestamps]
        
        # Simple linear regression
        n = len(values)
        sum_x = sum(time_deltas)
        sum_y = sum(values)
        sum_xy = sum(x * y for x, y in zip(time_deltas, values))
        sum_x2 = sum(x * x for x in time_deltas)
        
        if n * sum_x2 - sum_x * sum_x == 0:
            return 'stable', 0.0, 0.0
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
        
        # Determine direction
        if abs(slope) < 0.001:  # Very small slope
            direction = 'stable'
        elif slope > 0:
            direction = 'increasing'
        else:
            direction = 'decreasing'
        
        # Calculate trend strength (correlation coefficient)
        mean_x = sum_x / n
        mean_y = sum_y / n
        
        numerator = sum((x - mean_x) * (y - mean_y) for x, y in zip(time_deltas, values))
        denominator_x = sum((x - mean_x) ** 2 for x in time_deltas)
        denominator_y = sum((y - mean_y) ** 2 for y in values)
        
        if denominator_x == 0 or denominator_y == 0:
            strength = 0.0
        else:
            strength = abs(numerator / (denominator_x * denominator_y) ** 0.5)
        
        return direction, strength, slope
    
    def _detect_seasonality(self, timestamps: List[datetime], 
                           values: List[float]) -> Optional[str]:
        """Detect seasonal patterns in the data.
        
        Args:
            timestamps: List of timestamps
            values: List of corresponding values
            
        Returns:
            Seasonality type or None if no clear pattern
        """
        if len(values) < 7:  # Need at least a week of data
            return None
        
        # Group by different time periods
        daily_groups = {}
        weekly_groups = {}
        monthly_groups = {}
        
        for ts, value in zip(timestamps, values):
            day_key = ts.strftime('%Y-%m-%d')
            week_key = ts.strftime('%Y-W%U')
            month_key = ts.strftime('%Y-%m')
            
            daily_groups.setdefault(day_key, []).append(value)
            weekly_groups.setdefault(week_key, []).append(value)
            monthly_groups.setdefault(month_key, []).append(value)
        
        # Calculate variance within groups vs between groups
        daily_variance = self._calculate_group_variance(daily_groups)
        weekly_variance = self._calculate_group_variance(weekly_groups)
        monthly_variance = self._calculate_group_variance(monthly_groups)
        
        # Determine which grouping shows the most seasonal pattern
        if monthly_variance > weekly_variance and monthly_variance > daily_variance:
            return 'monthly'
        elif weekly_variance > daily_variance:
            return 'weekly'
        elif daily_variance > 0.1:  # Threshold for daily seasonality
            return 'daily'
        
        return None
    
    def _calculate_group_variance(self, groups: Dict[str, List[float]]) -> float:
        """Calculate variance between groups vs within groups.
        
        Args:
            groups: Dictionary of group names to lists of values
            
        Returns:
            Variance ratio
        """
        if len(groups) < 2:
            return 0.0
        
        all_values = [val for group_values in groups.values() for val in group_values]
        overall_mean = statistics.mean(all_values)
        
        # Between-group variance
        between_group_variance = 0
        for group_values in groups.values():
            if group_values:
                group_mean = statistics.mean(group_values)
                between_group_variance += len(group_values) * (group_mean - overall_mean) ** 2
        
        # Within-group variance
        within_group_variance = 0
        for group_values in groups.values():
            if len(group_values) > 1:
                group_mean = statistics.mean(group_values)
                within_group_variance += sum((val - group_mean) ** 2 for val in group_values)
        
        if within_group_variance == 0:
            return 0.0
        
        return between_group_variance / within_group_variance
    
    def _detect_anomalies(self, timestamps: List[datetime], 
                          values: List[float], 
                          mean_value: float, 
                          std_dev: float) -> List[datetime]:
        """Detect anomalous values using statistical methods.
        
        Args:
            timestamps: List of timestamps
            values: List of corresponding values
            mean_value: Mean of the values
            std_dev: Standard deviation of the values
            
        Returns:
            List of timestamps with anomalous values
        """
        if std_dev == 0:
            return []
        
        anomalies = []
        threshold = 2.0  # Number of standard deviations for anomaly detection
        
        for ts, value in zip(timestamps, values):
            z_score = abs(value - mean_value) / std_dev
            if z_score > threshold:
                anomalies.append(ts)
        
        return anomalies
    
    def _calculate_confidence(self, values: List[float], 
                            trend_strength: float, 
                            data_points: int) -> float:
        """Calculate confidence level of the trend analysis.
        
        Args:
            values: List of values
            trend_strength: Strength of the detected trend
            data_points: Number of data points
            
        Returns:
            Confidence level (0.0 to 1.0)
        """
        # Base confidence on data quality
        data_quality = min(data_points / 20.0, 1.0)  # More data = higher confidence
        
        # Trend consistency
        trend_consistency = trend_strength
        
        # Value consistency (low variance = higher confidence)
        if len(values) > 1:
            variance = statistics.variance(values)
            mean_val = statistics.mean(values)
            if mean_val != 0:
                coefficient_of_variation = (variance ** 0.5) / abs(mean_val)
                value_consistency = max(0, 1 - coefficient_of_variation)
            else:
                value_consistency = 0.5
        else:
            value_consistency = 0.5
        
        # Weighted average of factors
        confidence = (0.4 * data_quality + 
                     0.4 * trend_consistency + 
                     0.2 * value_consistency)
        
        return min(max(confidence, 0.0), 1.0)
    
    def generate_improvement_report(self, project_path: str,
                                  period_days: int = 30) -> Optional[ImprovementReport]:
        """Generate a comprehensive improvement report for a project.
        
        Args:
            project_path: Path to the project
            end_time: End time for the analysis period
            period_days: Number of days to analyze
            
        Returns:
            ImprovementReport object or None if insufficient data
        """
        try:
            end_time = datetime.now()
            start_time = end_time - timedelta(days=period_days)
            
            # Get all metrics for the project
            project_name = project_path.split('/')[-1] if '/' in project_path else project_path
            
            # Analyze key metrics
            key_metrics = [
                'code_quality.overall_score',
                'project_health.overall_score',
                'performance.documentation_generation.duration',
                'performance.code_analysis.duration'
            ]
            
            improvements = []
            declines = []
            stable_metrics = []
            
            for metric_name in key_metrics:
                trend = self.analyze_trend(metric_name, start_time, end_time)
                if trend:
                    if trend.trend_direction == 'increasing':
                        improvements.append((metric_name, trend.change_rate * 100))
                    elif trend.trend_direction == 'decreasing':
                        declines.append((metric_name, abs(trend.change_rate) * 100))
                    else:
                        stable_metrics.append(metric_name)
            
            # Calculate overall improvement score
            if improvements and declines:
                improvement_score = min(100.0, 
                                     sum(imp[1] for imp in improvements) - 
                                     sum(decl[1] for decl in declines))
            elif improvements:
                improvement_score = min(100.0, sum(imp[1] for imp in improvements))
            elif declines:
                improvement_score = max(0.0, 100 - sum(decl[1] for decl in declines))
            else:
                improvement_score = 50.0  # Neutral if no clear trends
            
            # Generate recommendations
            recommendations = self._generate_recommendations(improvements, declines, stable_metrics)
            
            return ImprovementReport(
                period_start=start_time,
                period_end=end_time,
                overall_improvement_score=improvement_score,
                metrics_improved=[imp[0] for imp in improvements],
                metrics_declined=[decl[0] for decl in declines],
                metrics_stable=stable_metrics,
                top_improvements=sorted(improvements, key=lambda x: x[1], reverse=True)[:5],
                areas_of_concern=sorted(declines, key=lambda x: x[1], reverse=True)[:5],
                recommendations=recommendations
            )
            
        except Exception as e:
            logger.error(f"Failed to generate improvement report: {e}")
            return None
    
    def _generate_recommendations(self, improvements: List[Tuple[str, float]],
                                declines: List[Tuple[str, float]],
                                stable_metrics: List[str]) -> List[str]:
        """Generate actionable recommendations based on metric analysis.
        
        Args:
            improvements: List of improving metrics
            declines: List of declining metrics
            stable_metrics: List of stable metrics
            
        Returns:
            List of recommendation strings
        """
        recommendations = []
        
        # Recommendations for declining metrics
        for metric_name, decline_rate in declines:
            if 'code_quality' in metric_name:
                recommendations.append(
                    f"Focus on improving code quality practices. Current decline: {decline_rate:.1f}%"
                )
            elif 'performance' in metric_name:
                recommendations.append(
                    f"Investigate performance bottlenecks in {metric_name}. Performance declined by {decline_rate:.1f}%"
                )
            elif 'project_health' in metric_name:
                recommendations.append(
                    f"Address project health issues. Health score declined by {decline_rate:.1f}%"
                )
        
        # Recommendations for stable metrics
        if len(stable_metrics) > len(improvements):
            recommendations.append(
                "Consider setting more ambitious goals for stable metrics to drive continuous improvement"
            )
        
        # General recommendations
        if improvements:
            recommendations.append(
                f"Maintain momentum on {len(improvements)} improving metrics"
            )
        
        if not recommendations:
            recommendations.append("Continue current practices - all metrics are stable or improving")
        
        return recommendations[:10]  # Limit to top 10 recommendations
