"""
Playwright MCP Integration for docsIT.

This module provides integration with Playwright MCP server for comprehensive
documentation testing, validation, and enhancement capabilities.
"""

from .client import PlaywrightMCPClient
from .config import PlaywrightConfig
from .testing import DocumentationTester
from .exceptions import (
    PlaywrightMCPError,
    PlaywrightMCPConnectionError,
    PlaywrightMCPTimeoutError,
    PlaywrightMCPNotAvailableError
)

__all__ = [
    "PlaywrightMCPClient",
    "PlaywrightConfig", 
    "DocumentationTester",
    "PlaywrightMCPError",
    "PlaywrightMCPConnectionError",
    "PlaywrightMCPTimeoutError",
    "PlaywrightMCPNotAvailableError"
]

__version__ = "0.1.0"
