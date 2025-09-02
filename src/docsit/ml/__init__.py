"""
docsIT Machine Learning Module

This module provides machine learning capabilities for code analysis,
pattern recognition, and intelligent recommendations.
"""

from .manager import MLManager
from .pattern_recognition import PatternRecognition
from .models import MLModelRegistry
from .features import FeatureExtractor
from .data_processing import DataProcessor

__all__ = [
    'MLManager',
    'PatternRecognition', 
    'MLModelRegistry',
    'FeatureExtractor',
    'DataProcessor'
]
