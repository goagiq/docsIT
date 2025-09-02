"""
docsIT Analytics Module

This module provides advanced analytics and reporting capabilities for
tracking improvements over time, generating insights, and creating
comprehensive reports.
"""

from .manager import AnalyticsManager
from .metrics import MetricsCollector
from .historical import HistoricalAnalyzer
from .insights import InsightsGenerator
from .reporting import ReportGenerator
from .trends import TrendAnalyzer
from .rmf_collector import RMFAnalyticsCollector

__all__ = [
    'AnalyticsManager',
    'MetricsCollector', 
    'HistoricalAnalyzer',
    'InsightsGenerator',
    'ReportGenerator',
    'TrendAnalyzer',
    'RMFAnalyticsCollector'
]
