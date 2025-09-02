"""
Custom exceptions for Playwright MCP integration.
"""


class PlaywrightMCPError(Exception):
    """Base exception for Playwright MCP integration errors."""
    pass


class PlaywrightMCPConnectionError(PlaywrightMCPError):
    """Raised when unable to connect to Playwright MCP server."""
    pass


class PlaywrightMCPTimeoutError(PlaywrightMCPError):
    """Raised when Playwright MCP operations timeout."""
    pass


class PlaywrightMCPNotAvailableError(PlaywrightMCPError):
    """Raised when Playwright MCP server is not available or not installed."""
    pass


class PlaywrightMCPConfigurationError(PlaywrightMCPError):
    """Raised when Playwright MCP configuration is invalid."""
    pass


class PlaywrightMCPTestError(PlaywrightMCPError):
    """Raised when Playwright MCP testing operations fail."""
    pass
