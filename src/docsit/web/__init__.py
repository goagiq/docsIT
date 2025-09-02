"""
Web interface module for docsIT interactive documentation.

This module provides HTML documentation viewer, search functionality,
and interactive features for the documentation system.
"""

from .interface import WebInterface
from .viewer import DocumentationViewer
from .search import SearchEngine
from .navigation import NavigationManager

__all__ = [
    "WebInterface",
    "DocumentationViewer",
    "SearchEngine",
    "NavigationManager",
]
