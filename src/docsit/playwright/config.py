"""
Configuration management for Playwright MCP integration.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from pathlib import Path


@dataclass
class ViewportSize:
    """Viewport size configuration."""
    width: int
    height: int
    
    def __str__(self) -> str:
        return f"{self.width}x{self.height}"


@dataclass
class PlaywrightConfig:
    """Configuration for Playwright MCP integration."""
    
    # Basic settings
    enabled: bool = True
    mcp_server_command: str = "npx"
    mcp_server_args: List[str] = field(default_factory=lambda: ["@playwright/mcp@latest"])
    config_file: Optional[Path] = None
    
    # Testing configuration
    viewport_sizes: List[ViewportSize] = field(default_factory=lambda: [
        ViewportSize(1920, 1080),  # Desktop
        ViewportSize(768, 1024),   # Tablet
        ViewportSize(375, 667),    # Mobile
    ])
    
    browsers: List[str] = field(default_factory=lambda: ["chromium"])
    headless: bool = True
    timeout: int = 30
    
    # Accessibility settings
    accessibility_enabled: bool = True
    accessibility_standards: List[str] = field(default_factory=lambda: ["WCAG2.1", "WCAG2.2"])
    
    # Screenshot settings
    screenshots_enabled: bool = True
    screenshot_formats: List[str] = field(default_factory=lambda: ["png", "webp"])
    screenshot_quality: int = 90
    screenshot_output_dir: Optional[Path] = None
    
    # Link validation settings
    link_validation_enabled: bool = True
    link_validation_timeout: int = 30
    link_validation_retry_count: int = 3
    check_external_links: bool = True
    check_internal_links: bool = True
    
    # Output settings
    output_dir: Optional[Path] = None
    save_session: bool = False
    save_trace: bool = False
    
    # Advanced settings
    ignore_https_errors: bool = False
    isolated: bool = False
    user_agent: Optional[str] = None
    proxy_server: Optional[str] = None
    
    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> "PlaywrightConfig":
        """Create PlaywrightConfig from dictionary."""
        config = cls()
        
        if "enabled" in config_dict:
            config.enabled = config_dict["enabled"]
        
        if "mcp_server" in config_dict:
            mcp_server = config_dict["mcp_server"]
            config.mcp_server_command = mcp_server.get("command", "npx")
            config.mcp_server_args = mcp_server.get("args", ["@playwright/mcp@latest"])
            if "config_file" in mcp_server:
                config.config_file = Path(mcp_server["config_file"])
        
        if "testing" in config_dict:
            testing = config_dict["testing"]
            
            if "viewport_sizes" in testing:
                config.viewport_sizes = [
                    ViewportSize(size[0], size[1]) 
                    for size in testing["viewport_sizes"]
                ]
            
            if "browsers" in testing:
                config.browsers = testing["browsers"]
            
            if "headless" in testing:
                config.headless = testing["headless"]
            
            if "timeout" in testing:
                config.timeout = testing["timeout"]
        
        if "accessibility" in config_dict:
            accessibility = config_dict["accessibility"]
            config.accessibility_enabled = accessibility.get("enabled", True)
            config.accessibility_standards = accessibility.get("standards", ["WCAG2.1", "WCAG2.2"])
        
        if "screenshots" in config_dict:
            screenshots = config_dict["screenshots"]
            config.screenshots_enabled = screenshots.get("enabled", True)
            config.screenshot_formats = screenshots.get("formats", ["png", "webp"])
            config.screenshot_quality = screenshots.get("quality", 90)
            if "output_dir" in screenshots:
                config.screenshot_output_dir = Path(screenshots["output_dir"])
        
        if "link_validation" in config_dict:
            link_validation = config_dict["link_validation"]
            config.link_validation_enabled = link_validation.get("enabled", True)
            config.link_validation_timeout = link_validation.get("timeout", 30)
            config.link_validation_retry_count = link_validation.get("retry_count", 3)
            config.check_external_links = link_validation.get("check_external", True)
            config.check_internal_links = link_validation.get("check_internal", True)
        
        if "output_dir" in config_dict:
            config.output_dir = Path(config_dict["output_dir"])
        
        if "save_session" in config_dict:
            config.save_session = config_dict["save_session"]
        
        if "save_trace" in config_dict:
            config.save_trace = config_dict["save_trace"]
        
        return config
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert PlaywrightConfig to dictionary."""
        return {
            "enabled": self.enabled,
            "mcp_server": {
                "command": self.mcp_server_command,
                "args": self.mcp_server_args,
                "config_file": str(self.config_file) if self.config_file else None,
            },
            "testing": {
                "viewport_sizes": [[size.width, size.height] for size in self.viewport_sizes],
                "browsers": self.browsers,
                "headless": self.headless,
                "timeout": self.timeout,
            },
            "accessibility": {
                "enabled": self.accessibility_enabled,
                "standards": self.accessibility_standards,
            },
            "screenshots": {
                "enabled": self.screenshots_enabled,
                "formats": self.screenshot_formats,
                "quality": self.screenshot_quality,
                "output_dir": str(self.screenshot_output_dir) if self.screenshot_output_dir else None,
            },
            "link_validation": {
                "enabled": self.link_validation_enabled,
                "timeout": self.link_validation_timeout,
                "retry_count": self.link_validation_retry_count,
                "check_external": self.check_external_links,
                "check_internal": self.check_internal_links,
            },
            "output_dir": str(self.output_dir) if self.output_dir else None,
            "save_session": self.save_session,
            "save_trace": self.save_trace,
        }
