"""
Trend Analysis Module

This module provides advanced trend analysis and forecasting capabilities
for understanding long-term patterns and predicting future trends.
"""

import math
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
import logging

from .metrics import MetricPoint

logger = logging.getLogger(__name__)


@dataclass
class TrendForecast:
    """Forecast for a metric trend."""
    metric_name: str
    forecast_date: datetime
    predicted_value: float
    confidence_interval_lower: float
    confidence_interval_upper: float
    confidence_level: float  # 0.0 to 1.0
    forecast_method: str  # 'linear', 'exponential', 'seasonal'
    trend_continuation_probability: float  # 0.0 to 1.0


@dataclass
class SeasonalPattern:
    """Identified seasonal pattern in metrics."""
    metric_name: str
    pattern_type: str  # 'daily', 'weekly', 'monthly', 'yearly'
    strength: float  # 0.0 to 1.0
    cycle_length: int  # Number of time units in cycle
    peak_values: List[float]
    trough_values: List[float]
    seasonality_score: float  # Overall seasonality strength


@dataclass
class TrendBreakpoint:
    """Point where a trend changes significantly."""
    metric_name: str
    timestamp: datetime
    breakpoint_type: str  # 'trend_change', 'level_shift', 'variance_change'
    confidence: float
    before_trend: str  # 'increasing', 'decreasing', 'stable'
    after_trend: str
    magnitude: float  # Size of the change


class TrendAnalyzer:
    """Advanced trend analysis and forecasting."""
    
    def __init__(self, metrics_collector):
        """Initialize the trend analyzer.
        
        Args:
            metrics_collector: MetricsCollector instance
        """
        self.metrics_collector = metrics_collector
    
    def detect_trend_breakpoints(self, metric_name: str, 
                                start_time: datetime, 
                                end_time: datetime,
                                min_data_points: int = 20) -> List[TrendBreakpoint]:
        """Detect breakpoints where trends change significantly.
        
        Args:
            metric_name: Name of the metric to analyze
            start_time: Start of analysis period
            end_time: End of analysis period
            min_data_points: Minimum data points required
            
        Returns:
            List of TrendBreakpoint objects
        """
        try:
            metrics = self.metrics_collector.get_metrics_for_period(
                metric_name, start_time, end_time
            )
            
            if len(metrics) < min_data_points:
                return []
            
            # Extract values and timestamps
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
                return []
            
            # Use CUSUM (Cumulative Sum) method to detect breakpoints
            breakpoints = self._cusum_breakpoint_detection(values, timestamps)
            
            # Use Chow test for structural breaks
            chow_breakpoints = self._chow_test_breakpoints(values, timestamps)
            
            # Combine and deduplicate breakpoints
            all_breakpoints = breakpoints + chow_breakpoints
            unique_breakpoints = self._deduplicate_breakpoints(all_breakpoints)
            
            return unique_breakpoints
            
        except Exception as e:
            logger.error(f"Failed to detect trend breakpoints for {metric_name}: {e}")
            return []
    
    def _cusum_breakpoint_detection(self, values: List[float], 
                                   timestamps: List[datetime]) -> List[TrendBreakpoint]:
        """Detect breakpoints using CUSUM method."""
        breakpoints = []
        
        if len(values) < 10:
            return breakpoints
        
        # Calculate moving average and standard deviation
        window_size = min(10, len(values) // 4)
        moving_avg = []
        moving_std = []
        
        for i in range(len(values)):
            start_idx = max(0, i - window_size // 2)
            end_idx = min(len(values), i + window_size // 2 + 1)
            window_values = values[start_idx:end_idx]
            
            if window_values:
                moving_avg.append(sum(window_values) / len(window_values))
                if len(window_values) > 1:
                    variance = sum((x - moving_avg[-1]) ** 2 for x in window_values) / (len(window_values) - 1)
                    moving_std.append(math.sqrt(variance))
                else:
                    moving_std.append(0.0)
            else:
                moving_avg.append(values[i])
                moving_std.append(0.0)
        
        # Calculate CUSUM
        cusum_positive = [0.0]
        cusum_negative = [0.0]
        
        for i in range(1, len(values)):
            if moving_std[i] > 0:
                normalized_deviation = (values[i] - moving_avg[i]) / moving_std[i]
                cusum_positive.append(max(0, cusum_positive[-1] + normalized_deviation))
                cusum_negative.append(max(0, cusum_negative[-1] - normalized_deviation))
            else:
                cusum_positive.append(0.0)
                cusum_negative.append(0.0)
        
        # Detect breakpoints where CUSUM exceeds threshold
        threshold = 2.0  # Adjustable threshold
        
        for i in range(1, len(values)):
            if cusum_positive[i] > threshold or cusum_negative[i] > threshold:
                # Determine trend change
                before_trend = self._determine_trend(values[max(0, i-5):i])
                after_trend = self._determine_trend(values[i:min(len(values), i+5)])
                
                if before_trend != after_trend:
                    breakpoint = TrendBreakpoint(
                        metric_name="",  # Will be set by caller
                        timestamp=timestamps[i],
                        breakpoint_type="trend_change",
                        confidence=min(0.9, (cusum_positive[i] + cusum_negative[i]) / (2 * threshold)),
                        before_trend=before_trend,
                        after_trend=after_trend,
                        magnitude=abs(values[i] - moving_avg[i])
                    )
                    breakpoints.append(breakpoint)
        
        return breakpoints
    
    def _chow_test_breakpoints(self, values: List[float], 
                               timestamps: List[datetime]) -> List[TrendBreakpoint]:
        """Detect breakpoints using Chow test for structural breaks."""
        breakpoints = []
        
        if len(values) < 20:
            return breakpoints
        
        # Test for structural breaks at different points
        for i in range(10, len(values) - 10):
            # Split data into two segments
            segment1 = values[:i]
            segment2 = values[i:]
            
            if len(segment1) < 5 or len(segment2) < 5:
                continue
            
            # Calculate F-statistic for structural break
            f_stat = self._calculate_chow_f_statistic(segment1, segment2)
            
            # Critical F-value (simplified - in practice, use proper F-distribution)
            critical_f = 3.0  # Approximate critical value for 5% significance
            
            if f_stat > critical_f:
                # Determine trends before and after
                before_trend = self._determine_trend(segment1)
                after_trend = self._determine_trend(segment2)
                
                if before_trend != after_trend:
                    breakpoint = TrendBreakpoint(
                        metric_name="",  # Will be set by caller
                        timestamp=timestamps[i],
                        breakpoint_type="structural_break",
                        confidence=min(0.9, f_stat / (f_stat + critical_f)),
                        before_trend=before_trend,
                        after_trend=after_trend,
                        magnitude=abs(sum(segment2) / len(segment2) - sum(segment1) / len(segment1))
                    )
                    breakpoints.append(breakpoint)
        
        return breakpoints
    
    def _calculate_chow_f_statistic(self, segment1: List[float], 
                                   segment2: List[float]) -> float:
        """Calculate F-statistic for Chow test."""
        if len(segment1) < 3 or len(segment2) < 3:
            return 0.0
        
        # Calculate RSS for combined data
        all_values = segment1 + segment2
        combined_mean = sum(all_values) / len(all_values)
        rss_combined = sum((x - combined_mean) ** 2 for x in all_values)
        
        # Calculate RSS for separate segments
        mean1 = sum(segment1) / len(segment1)
        mean2 = sum(segment2) / len(segment2)
        rss1 = sum((x - mean1) ** 2 for x in segment1)
        rss2 = sum((x - mean2) ** 2 for x in segment2)
        rss_separate = rss1 + rss2
        
        # Calculate F-statistic
        if rss_separate == 0:
            return 0.0
        
        n = len(all_values)
        k = 2  # Number of parameters (means for each segment)
        
        f_stat = ((rss_combined - rss_separate) / k) / (rss_separate / (n - 2 * k))
        
        return f_stat
    
    def _determine_trend(self, values: List[float]) -> str:
        """Determine trend direction for a segment of values."""
        if len(values) < 2:
            return 'stable'
        
        # Simple linear trend
        x_values = list(range(len(values)))
        n = len(values)
        
        sum_x = sum(x_values)
        sum_y = sum(values)
        sum_xy = sum(x * y for x, y in zip(x_values, values))
        sum_x2 = sum(x * x for x in x_values)
        
        if n * sum_x2 - sum_x * sum_x == 0:
            return 'stable'
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
        
        if abs(slope) < 0.01:
            return 'stable'
        elif slope > 0:
            return 'increasing'
        else:
            return 'decreasing'
    
    def _deduplicate_breakpoints(self, breakpoints: List[TrendBreakpoint]) -> List[TrendBreakpoint]:
        """Remove duplicate breakpoints that are close in time."""
        if not breakpoints:
            return []
        
        # Sort by timestamp
        sorted_breakpoints = sorted(breakpoints, key=lambda x: x.timestamp)
        unique_breakpoints = []
        
        for breakpoint in sorted_breakpoints:
            # Check if this breakpoint is too close to the previous one
            if not unique_breakpoints:
                unique_breakpoints.append(breakpoint)
            else:
                time_diff = (breakpoint.timestamp - unique_breakpoints[-1].timestamp).total_seconds()
                if time_diff > 3600:  # 1 hour minimum separation
                    unique_breakpoints.append(breakpoint)
                else:
                    # Keep the one with higher confidence
                    if breakpoint.confidence > unique_breakpoints[-1].confidence:
                        unique_breakpoints[-1] = breakpoint
        
        return unique_breakpoints
    
    def forecast_trend(self, metric_name: str, 
                      forecast_days: int = 30,
                      confidence_level: float = 0.95) -> Optional[TrendForecast]:
        """Forecast future values for a metric.
        
        Args:
            metric_name: Name of the metric to forecast
            forecast_days: Number of days to forecast into the future
            confidence_level: Confidence level for the forecast (0.0 to 1.0)
            
        Returns:
            TrendForecast object or None if forecasting fails
        """
        try:
            end_time = datetime.now()
            start_time = end_time - timedelta(days=90)  # Use 90 days of data
            
            metrics = self.metrics_collector.get_metrics_for_period(
                metric_name, start_time, end_time
            )
            
            if len(metrics) < 20:
                return None
            
            # Extract values and timestamps
            values = []
            timestamps = []
            
            for metric in metrics:
                try:
                    value = float(metric.metric_value)
                    values.append(value)
                    timestamps.append(metric.timestamp)
                except (ValueError, TypeError):
                    continue
            
            if len(values) < 20:
                return None
            
            # Choose forecasting method based on data characteristics
            forecast_method = self._select_forecast_method(values, timestamps)
            
            if forecast_method == 'linear':
                forecast = self._linear_forecast(values, timestamps, forecast_days, confidence_level)
            elif forecast_method == 'exponential':
                forecast = self._exponential_forecast(values, timestamps, forecast_days, confidence_level)
            else:
                forecast = self._seasonal_forecast(values, timestamps, forecast_days, confidence_level)
            
            if forecast:
                forecast.metric_name = metric_name
                forecast.forecast_date = end_time + timedelta(days=forecast_days)
            
            return forecast
            
        except Exception as e:
            logger.error(f"Failed to forecast trend for {metric_name}: {e}")
            return None
    
    def _select_forecast_method(self, values: List[float], 
                               timestamps: List[datetime]) -> str:
        """Select the best forecasting method based on data characteristics."""
        if len(values) < 10:
            return 'linear'
        
        # Check for seasonality
        seasonality_score = self._calculate_seasonality_score(values, timestamps)
        
        # Check for exponential growth/decay
        exponential_score = self._calculate_exponential_score(values)
        
        if seasonality_score > 0.7:
            return 'seasonal'
        elif exponential_score > 0.6:
            return 'exponential'
        else:
            return 'linear'
    
    def _linear_forecast(self, values: List[float], 
                         timestamps: List[datetime], 
                         forecast_days: int,
                         confidence_level: float) -> Optional[TrendForecast]:
        """Linear trend forecasting."""
        if len(values) < 2:
            return None
        
        # Convert timestamps to days since first timestamp
        first_timestamp = timestamps[0]
        time_deltas = [(ts - first_timestamp).total_seconds() / 86400 for ts in timestamps]
        
        # Linear regression
        n = len(values)
        sum_x = sum(time_deltas)
        sum_y = sum(values)
        sum_xy = sum(x * y for x, y in zip(time_deltas, values))
        sum_x2 = sum(x * x for x in time_deltas)
        
        if n * sum_x2 - sum_x * sum_x == 0:
            return None
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x * sum_x)
        intercept = (sum_y - slope * sum_x) / n
        
        # Forecast value
        forecast_time_delta = (timestamps[-1] - first_timestamp).total_seconds() / 86400 + forecast_days
        predicted_value = slope * forecast_time_delta + intercept
        
        # Calculate confidence interval
        residuals = [y - (slope * x + intercept) for x, y in zip(time_deltas, values)]
        residual_std = math.sqrt(sum(r * r for r in residuals) / (n - 2)) if n > 2 else 0
        
        # Standard error of prediction
        prediction_se = residual_std * math.sqrt(1 + 1/n + (forecast_time_delta - sum_x/n)**2 / sum((x - sum_x/n)**2 for x in time_deltas))
        
        # Confidence interval
        z_score = 1.96  # 95% confidence level
        margin_of_error = z_score * prediction_se
        
        return TrendForecast(
            metric_name="",  # Will be set by caller
            forecast_date=datetime.now(),  # Will be set by caller
            predicted_value=predicted_value,
            confidence_interval_lower=predicted_value - margin_of_error,
            confidence_interval_upper=predicted_value + margin_of_error,
            confidence_level=confidence_level,
            forecast_method="linear",
            trend_continuation_probability=0.8 if abs(slope) > 0.01 else 0.5
        )
    
    def _exponential_forecast(self, values: List[float], 
                             timestamps: List[datetime], 
                             forecast_days: int,
                             confidence_level: float) -> Optional[TrendForecast]:
        """Exponential trend forecasting."""
        if len(values) < 3:
            return None
        
        # Convert to log scale for linear regression
        log_values = [math.log(max(v, 0.001)) for v in values]
        
        # Use linear forecasting on log values
        forecast = self._linear_forecast(log_values, timestamps, forecast_days, confidence_level)
        
        if forecast:
            # Convert back from log scale
            forecast.predicted_value = math.exp(forecast.predicted_value)
            forecast.confidence_interval_lower = math.exp(forecast.confidence_interval_lower)
            forecast.confidence_interval_upper = math.exp(forecast.confidence_interval_upper)
            forecast.forecast_method = "exponential"
        
        return forecast
    
    def _seasonal_forecast(self, values: List[float], 
                          timestamps: List[datetime], 
                          forecast_days: int,
                          confidence_level: float) -> Optional[TrendForecast]:
        """Seasonal trend forecasting."""
        # Simplified seasonal forecasting - use linear as fallback
        return self._linear_forecast(values, timestamps, forecast_days, confidence_level)
    
    def _calculate_seasonality_score(self, values: List[float], 
                                   timestamps: List[datetime]) -> float:
        """Calculate a score indicating how seasonal the data is."""
        if len(values) < 7:
            return 0.0
        
        # Group by day of week
        daily_groups = {}
        for i, ts in enumerate(timestamps):
            day_key = ts.strftime('%A')
            daily_groups.setdefault(day_key, []).append(values[i])
        
        if len(daily_groups) < 2:
            return 0.0
        
        # Calculate variance between days vs within days
        all_values = [val for group_values in daily_groups.values() for val in group_values]
        overall_mean = sum(all_values) / len(all_values)
        
        between_group_variance = 0
        within_group_variance = 0
        
        for group_values in daily_groups.values():
            if group_values:
                group_mean = sum(group_values) / len(group_values)
                between_group_variance += len(group_values) * (group_mean - overall_mean) ** 2
                within_group_variance += sum((val - group_mean) ** 2 for val in group_values)
        
        if within_group_variance == 0:
            return 0.0
        
        seasonality_score = between_group_variance / within_group_variance
        return min(1.0, seasonality_score / 10.0)  # Normalize to 0-1
    
    def _calculate_exponential_score(self, values: List[float]) -> float:
        """Calculate a score indicating how exponential the growth/decay is."""
        if len(values) < 3:
            return 0.0
        
        # Check if values are consistently increasing/decreasing exponentially
        ratios = []
        for i in range(1, len(values)):
            if values[i-1] != 0:
                ratio = values[i] / values[i-1]
                ratios.append(ratio)
        
        if not ratios:
            return 0.0
        
        # Calculate consistency of ratios
        mean_ratio = sum(ratios) / len(ratios)
        ratio_variance = sum((r - mean_ratio) ** 2 for r in ratios) / len(ratios)
        
        # Lower variance = more exponential
        exponential_score = 1.0 / (1.0 + ratio_variance)
        return exponential_score
