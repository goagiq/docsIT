"""
Template system for docsIT.

This module provides the core components for managing and rendering
documentation templates using Jinja2.
"""

from .base import BaseTemplate, TemplateContext
from .markdown import MarkdownTemplate
from .html import HTMLTemplate
from .pdf import PDFTemplate
from .registry import TemplateRegistry
from .loader import TemplateLoader

__all__ = [
    "BaseTemplate",
    "TemplateContext",
    "MarkdownTemplate",
    "HTMLTemplate",
    "PDFTemplate",
    "TemplateRegistry",
    "TemplateLoader",
]