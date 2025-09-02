"""
docsIT - Python documentation generation tool with MCP server capabilities

A comprehensive tool for generating markdown documentation and toolcards
from Python codebases, with built-in MCP server integration.
"""

__version__ = "0.1.0"
__author__ = "docsIT Team"
__email__ = "team@docsit.dev"

from .core import CodeAnalyzer, DocumentationGenerator, ToolcardGenerator

__all__ = [
    "CodeAnalyzer",
    "DocumentationGenerator", 
    "ToolcardGenerator",
    "__version__",
    "__author__",
    "__email__",
]
