"""
Unit tests for Playwright MCP integration.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

import pytest
from unittest.mock import Mock, patch, AsyncMock
import asyncio

from docsit.playwright import (
    PlaywrightMCPClient,
    DocumentationTester,
    PlaywrightConfig,
    PlaywrightMCPNotAvailableError,
    PlaywrightMCPConnectionError
)
from docsit.playwright.config import ViewportSize


class TestPlaywrightConfig:
    """Test Playwright configuration."""
    
    def test_default_config(self):
        """Test default configuration values."""
        config = PlaywrightConfig()
        
        assert config.enabled is True
        assert config.mcp_server_command == "npx"
        assert config.mcp_server_args == ["@playwright/mcp@latest"]
        assert config.headless is True
        assert config.timeout == 30
        assert config.accessibility_enabled is True
        assert config.screenshots_enabled is True
        assert config.link_validation_enabled is True
    
    def test_viewport_sizes(self):
        """Test viewport size configuration."""
        config = PlaywrightConfig()
        
        assert len(config.viewport_sizes) == 3
        assert config.viewport_sizes[0].width == 1920
        assert config.viewport_sizes[0].height == 1080
        assert str(config.viewport_sizes[0]) == "1920x1080"
    
    def test_from_dict(self):
        """Test creating config from dictionary."""
        config_dict = {
            "enabled": False,
            "mcp_server": {
                "command": "node",
                "args": ["custom-mcp"]
            },
            "testing": {
                "viewport_sizes": [[800, 600], [1024, 768]],
                "browsers": ["firefox"],
                "headless": False,
                "timeout": 60
            },
            "accessibility": {
                "enabled": False,
                "standards": ["WCAG2.0"]
            },
            "screenshots": {
                "enabled": False,
                "formats": ["jpg"],
                "quality": 80
            },
            "link_validation": {
                "enabled": False,
                "timeout": 45,
                "retry_count": 5,
                "check_external": False,
                "check_internal": True
            }
        }
        
        config = PlaywrightConfig.from_dict(config_dict)
        
        assert config.enabled is False
        assert config.mcp_server_command == "node"
        assert config.mcp_server_args == ["custom-mcp"]
        assert len(config.viewport_sizes) == 2
        assert config.viewport_sizes[0].width == 800
        assert config.viewport_sizes[0].height == 600
        assert config.browsers == ["firefox"]
        assert config.headless is False
        assert config.timeout == 60
        assert config.accessibility_enabled is False
        assert config.accessibility_standards == ["WCAG2.0"]
        assert config.screenshots_enabled is False
        assert config.screenshot_formats == ["jpg"]
        assert config.screenshot_quality == 80
        assert config.link_validation_enabled is False
        assert config.link_validation_timeout == 45
        assert config.link_validation_retry_count == 5
        assert config.check_external_links is False
        assert config.check_internal_links is True
    
    def test_to_dict(self):
        """Test converting config to dictionary."""
        config = PlaywrightConfig()
        config_dict = config.to_dict()
        
        assert config_dict["enabled"] is True
        assert config_dict["mcp_server"]["command"] == "npx"
        assert config_dict["mcp_server"]["args"] == ["@playwright/mcp@latest"]
        assert config_dict["testing"]["viewport_sizes"] == [[1920, 1080], [768, 1024], [375, 667]]
        assert config_dict["testing"]["browsers"] == ["chromium"]
        assert config_dict["testing"]["headless"] is True
        assert config_dict["testing"]["timeout"] == 30
        assert config_dict["accessibility"]["enabled"] is True
        assert config_dict["accessibility"]["standards"] == ["WCAG2.1", "WCAG2.2"]
        assert config_dict["screenshots"]["enabled"] is True
        assert config_dict["screenshots"]["formats"] == ["png", "webp"]
        assert config_dict["screenshots"]["quality"] == 90
        assert config_dict["link_validation"]["enabled"] is True
        assert config_dict["link_validation"]["timeout"] == 30
        assert config_dict["link_validation"]["retry_count"] == 3
        assert config_dict["link_validation"]["check_external"] is True
        assert config_dict["link_validation"]["check_internal"] is True


class TestPlaywrightMCPClient:
    """Test Playwright MCP client."""
    
    def test_client_initialization(self):
        """Test client initialization."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        
        assert client.config == config
        assert client.connected is False
        assert client._process is None
        assert client._session_id is None
    
    @pytest.mark.asyncio
    async def test_connect_disabled(self):
        """Test connection when Playwright is disabled."""
        config = PlaywrightConfig()
        config.enabled = False
        client = PlaywrightMCPClient(config)
        
        result = await client.connect()
        assert result is False
        assert client.connected is False
    
    @pytest.mark.asyncio
    async def test_connect_not_available(self):
        """Test connection when Playwright MCP is not available."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        
        with patch.object(client, '_check_playwright_availability', return_value=False):
            with pytest.raises(PlaywrightMCPNotAvailableError):
                await client.connect()
    
    @pytest.mark.asyncio
    async def test_connect_success(self):
        """Test successful connection."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        
        with patch.object(client, '_check_playwright_availability', return_value=True):
            with patch.object(client, '_start_playwright_server'):
                with patch.object(client, '_wait_for_server_ready'):
                    result = await client.connect()
                    assert result is True
                    assert client.connected is True
    
    @pytest.mark.asyncio
    async def test_disconnect(self):
        """Test disconnection."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        client.connected = True
        
        # Mock process
        mock_process = Mock()
        mock_process.poll.return_value = None
        client._process = mock_process
        
        await client.disconnect()
        
        assert client.connected is False
        assert client._process is None
        mock_process.terminate.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_navigate_to_documentation_not_connected(self):
        """Test navigation when not connected."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        
        with pytest.raises(PlaywrightMCPConnectionError):
            await client.navigate_to_documentation("http://example.com")
    
    @pytest.mark.asyncio
    async def test_navigate_to_documentation_success(self):
        """Test successful navigation."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        client.connected = True
        
        result = await client.navigate_to_documentation("http://example.com")
        assert result is True
    
    @pytest.mark.asyncio
    async def test_test_documentation_links_not_connected(self):
        """Test link testing when not connected."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        
        with pytest.raises(PlaywrightMCPConnectionError):
            await client.test_documentation_links("http://example.com")
    
    @pytest.mark.asyncio
    async def test_test_documentation_links_success(self):
        """Test successful link testing."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        client.connected = True
        
        results = await client.test_documentation_links("http://example.com")
        assert len(results) == 2
        assert all(result.success for result in results)
    
    @pytest.mark.asyncio
    async def test_capture_screenshots_not_connected(self):
        """Test screenshot capture when not connected."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        
        with pytest.raises(PlaywrightMCPConnectionError):
            await client.capture_screenshots(["h1", "nav"])
    
    @pytest.mark.asyncio
    async def test_capture_screenshots_success(self):
        """Test successful screenshot capture."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        client.connected = True
        
        screenshots = await client.capture_screenshots(["h1", "nav"])
        assert len(screenshots) == 2
        assert all(screenshot.format == "png" for screenshot in screenshots)
    
    @pytest.mark.asyncio
    async def test_test_accessibility_not_connected(self):
        """Test accessibility testing when not connected."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        
        with pytest.raises(PlaywrightMCPConnectionError):
            await client.test_accessibility("http://example.com")
    
    @pytest.mark.asyncio
    async def test_test_accessibility_success(self):
        """Test successful accessibility testing."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        client.connected = True
        
        report = await client.test_accessibility("http://example.com")
        assert report.url == "http://example.com"
        assert report.score == 95.0
        assert len(report.passes) == 2
        assert len(report.violations) == 0


class TestDocumentationTester:
    """Test documentation tester."""
    
    def test_tester_initialization(self):
        """Test tester initialization."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        tester = DocumentationTester(client)
        
        assert tester.client == client
        assert tester.config == config
    
    @pytest.mark.asyncio
    async def test_test_generated_docs_nonexistent_path(self):
        """Test testing documentation with nonexistent path."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        tester = DocumentationTester(client)
        
        with pytest.raises(Exception):  # Should raise PlaywrightMCPError
            await tester.test_generated_docs("/nonexistent/path")
    
    @pytest.mark.asyncio
    async def test_validate_links_empty_path(self):
        """Test link validation with empty path."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        tester = DocumentationTester(client)
        
        # Create temporary directory
        import tempfile
        with tempfile.TemporaryDirectory() as temp_dir:
            results = await tester.validate_links(temp_dir)
            assert results == []
    
    @pytest.mark.asyncio
    async def test_capture_documentation_screenshots_empty_path(self):
        """Test screenshot capture with empty path."""
        config = PlaywrightConfig()
        client = PlaywrightMCPClient(config)
        tester = DocumentationTester(client)
        
        # Create temporary directory
        import tempfile
        with tempfile.TemporaryDirectory() as temp_dir:
            screenshots = await tester.capture_documentation_screenshots(temp_dir)
            assert screenshots == []
