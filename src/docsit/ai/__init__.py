"""
AI integration module for docsIT.

This module provides integration with Large Language Models (LLMs)
like Ollama for AI-enhanced documentation generation and suggestions.
"""

from .ollama import OllamaClient
from .enhancer import AIEnhancer

__all__ = [
    "OllamaClient",
    "AIEnhancer",
]