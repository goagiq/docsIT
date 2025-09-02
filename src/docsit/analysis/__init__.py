"""
Code analysis module for docsIT.

This module provides tools for defining and applying custom analysis rules
to source code to assess documentation quality, code style, and other metrics.
"""

from .base import BaseAnalysisRule, AnalysisResult
from .rules import DocstringPresenceRule, TypeHintRule, ComplexityRule

__all__ = [
    "BaseAnalysisRule",
    "AnalysisResult",
    "DocstringPresenceRule",
    "TypeHintRule",
    "ComplexityRule",
]