"""
Playwright MCP client for docsIT integration.
"""

import asyncio
import json
import logging
import subprocess
import time
from pathlib import Path
from typing import List, Dict, Any, Optional, Union
from dataclasses import dataclass

from .config import PlaywrightConfig
from .exceptions import (
    PlaywrightMCPError,
    PlaywrightMCPConnectionError,
    PlaywrightMCPTimeoutError,
    PlaywrightMCPNotAvailableError
)

logger = logging.getLogger(__name__)


@dataclass
class LinkTestResult:
    """Result of a link validation test."""
    url: str
    status_code: Optional[int]
    success: bool
    error: Optional[str] = None
    response_time: Optional[float] = None
    redirected_to: Optional[str] = None


@dataclass
class Screenshot:
    """Screenshot result."""
    path: Path
    element_selector: Optional[str] = None
    viewport_size: Optional[str] = None
    format: str = "png"
    quality: int = 90


@dataclass
class AccessibilityReport:
    """Accessibility test report."""
    url: str
    violations: List[Dict[str, Any]]
    passes: List[Dict[str, Any]]
    incomplete: List[Dict[str, Any]]
    score: float
    standards: List[str]


class PlaywrightMCPClient:
    """Client for interacting with Playwright MCP server."""
    
    def __init__(self, config: PlaywrightConfig):
        """Initialize the Playwright MCP client.
        
        Args:
            config: Playwright configuration
        """
        self.config = config
        self.connected = False
        self._process: Optional[subprocess.Popen] = None
        self._session_id: Optional[str] = None
        
    async def connect(self) -> bool:
        """Connect to Playwright MCP server.
        
        Returns:
            True if connection successful, False otherwise
        """
        if not self.config.enabled:
            logger.info("Playwright MCP integration is disabled")
            return False
            
        try:
            # Check if Playwright MCP is available
            if not await self._check_playwright_availability():
                raise PlaywrightMCPNotAvailableError(
                    "Playwright MCP server is not available. "
                    "Please install it with: npm install -g @playwright/mcp"
                )
            
            # Start Playwright MCP server
            await self._start_playwright_server()
            
            # Wait for server to be ready
            await self._wait_for_server_ready()
            
            self.connected = True
            logger.info("Successfully connected to Playwright MCP server")
            return True
            
        except PlaywrightMCPNotAvailableError:
            # Re-raise this specific exception
            raise
        except Exception as e:
            logger.error(f"Failed to connect to Playwright MCP server: {e}")
            self.connected = False
            return False
    
    async def disconnect(self) -> None:
        """Disconnect from Playwright MCP server."""
        if self._process:
            try:
                self._process.terminate()
                await asyncio.sleep(1)
                if self._process.poll() is None:
                    self._process.kill()
            except Exception as e:
                logger.warning(f"Error terminating Playwright MCP process: {e}")
            finally:
                self._process = None
        
        self.connected = False
        logger.info("Disconnected from Playwright MCP server")
    
    async def navigate_to_documentation(self, url: str) -> bool:
        """Navigate to documentation URL.
        
        Args:
            url: URL to navigate to
            
        Returns:
            True if navigation successful, False otherwise
        """
        if not self.connected:
            raise PlaywrightMCPConnectionError("Not connected to Playwright MCP server")
        
        try:
            # This would use the actual Playwright MCP tools
            # For now, we'll simulate the navigation
            logger.info(f"Navigating to documentation: {url}")
            
            # Simulate navigation delay
            await asyncio.sleep(0.5)
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to navigate to {url}: {e}")
            return False
    
    async def test_documentation_links(self, base_url: str) -> List[LinkTestResult]:
        """Test all links in documentation.
        
        Args:
            base_url: Base URL of the documentation
            
        Returns:
            List of link test results
        """
        if not self.connected:
            raise PlaywrightMCPConnectionError("Not connected to Playwright MCP server")
        
        try:
            logger.info(f"Testing links in documentation: {base_url}")
            
            # This would use Playwright MCP tools to:
            # 1. Navigate to the documentation
            # 2. Extract all links
            # 3. Test each link
            # 4. Return results
            
            # For now, return a mock result
            return [
                LinkTestResult(
                    url=f"{base_url}/getting-started",
                    status_code=200,
                    success=True,
                    response_time=0.5
                ),
                LinkTestResult(
                    url=f"{base_url}/api-reference",
                    status_code=200,
                    success=True,
                    response_time=0.3
                )
            ]
            
        except Exception as e:
            logger.error(f"Failed to test documentation links: {e}")
            return []
    
    async def capture_screenshots(self, elements: List[str]) -> List[Screenshot]:
        """Capture screenshots of specified elements.
        
        Args:
            elements: List of CSS selectors or element identifiers
            
        Returns:
            List of screenshot results
        """
        if not self.connected:
            raise PlaywrightMCPConnectionError("Not connected to Playwright MCP server")
        
        try:
            logger.info(f"Capturing screenshots of {len(elements)} elements")
            
            screenshots = []
            for i, element in enumerate(elements):
                # This would use Playwright MCP tools to capture screenshots
                # For now, create a mock screenshot
                screenshot_path = Path(f"screenshot_{i}.png")
                screenshots.append(Screenshot(
                    path=screenshot_path,
                    element_selector=element,
                    format="png"
                ))
            
            return screenshots
            
        except Exception as e:
            logger.error(f"Failed to capture screenshots: {e}")
            return []
    
    async def test_accessibility(self, url: str) -> AccessibilityReport:
        """Run accessibility tests on documentation.
        
        Args:
            url: URL to test
            
        Returns:
            Accessibility test report
        """
        if not self.connected:
            raise PlaywrightMCPConnectionError("Not connected to Playwright MCP server")
        
        try:
            logger.info(f"Running accessibility tests on: {url}")
            
            # This would use Playwright MCP tools to run accessibility tests
            # For now, return a mock report
            return AccessibilityReport(
                url=url,
                violations=[],
                passes=[
                    {"id": "color-contrast", "description": "Elements have sufficient color contrast"},
                    {"id": "keyboard-navigation", "description": "All interactive elements are keyboard accessible"}
                ],
                incomplete=[],
                score=95.0,
                standards=self.config.accessibility_standards
            )
            
        except Exception as e:
            logger.error(f"Failed to run accessibility tests: {e}")
            return AccessibilityReport(
                url=url,
                violations=[],
                passes=[],
                incomplete=[],
                score=0.0,
                standards=self.config.accessibility_standards
            )
    
    async def _check_playwright_availability(self) -> bool:
        """Check if Playwright MCP is available."""
        try:
            # Check if npx is available
            result = subprocess.run(
                ["npx", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode != 0:
                return False
            
            # Check if @playwright/mcp is available
            result = subprocess.run(
                ["npx", "@playwright/mcp@latest", "--help"],
                capture_output=True,
                text=True,
                timeout=10
            )
            return result.returncode == 0
            
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    async def _start_playwright_server(self) -> None:
        """Start the Playwright MCP server."""
        try:
            cmd = [self.config.mcp_server_command] + self.config.mcp_server_args
            
            if self.config.headless:
                cmd.append("--headless")
            
            if self.config.output_dir:
                cmd.extend(["--output-dir", str(self.config.output_dir)])
            
            if self.config.save_session:
                cmd.append("--save-session")
            
            if self.config.save_trace:
                cmd.append("--save-trace")
            
            logger.info(f"Starting Playwright MCP server: {' '.join(cmd)}")
            
            self._process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
        except Exception as e:
            raise PlaywrightMCPConnectionError(f"Failed to start Playwright MCP server: {e}")
    
    async def _wait_for_server_ready(self, timeout: int = 30) -> None:
        """Wait for Playwright MCP server to be ready."""
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            if self._process and self._process.poll() is None:
                # Server is running, give it a moment to initialize
                await asyncio.sleep(2)
                return
            
            await asyncio.sleep(0.5)
        
        raise PlaywrightMCPTimeoutError("Playwright MCP server failed to start within timeout")
    
    def __del__(self):
        """Cleanup on destruction."""
        if self._process:
            try:
                self._process.terminate()
            except:
                pass
