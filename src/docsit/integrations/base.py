"""
Base Integration Class

Defines the common interface and functionality for all external system integrations.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field
from datetime import datetime
import json
import os
from pathlib import Path


@dataclass
class IntegrationConfig:
    """Configuration for an external system integration."""
    
    name: str
    enabled: bool = True
    api_key: Optional[str] = None
    base_url: Optional[str] = None
    timeout: int = 30
    retry_attempts: int = 3
    custom_headers: Dict[str, str] = field(default_factory=dict)
    webhook_url: Optional[str] = None
    webhook_secret: Optional[str] = None
    rate_limit: Optional[int] = None
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)


@dataclass
class IntegrationEvent:
    """Event data for integration webhooks and notifications."""
    
    event_type: str
    source: str
    data: Dict[str, Any]
    timestamp: datetime = field(default_factory=datetime.now)
    event_id: Optional[str] = None
    correlation_id: Optional[str] = None


class BaseIntegration(ABC):
    """
    Abstract base class for all external system integrations.
    
    Provides common functionality for configuration management, logging,
    error handling, and webhook processing.
    """
    
    def __init__(self, config: IntegrationConfig):
        self.config = config
        self.logger = None  # Will be set by integration manager
        self._setup_logging()
    
    @abstractmethod
    def test_connection(self) -> bool:
        """Test the connection to the external system."""
        pass
    
    @abstractmethod
    def get_status(self) -> Dict[str, Any]:
        """Get the current status of the integration."""
        pass
    
    def _setup_logging(self):
        """Setup logging for the integration."""
        # This will be implemented by the integration manager
        pass
    
    def _validate_config(self) -> bool:
        """Validate the integration configuration."""
        if not self.config.name:
            return False
        if not self.config.enabled:
            return False
        return True
    
    def _make_request(self, method: str, url: str, **kwargs) -> Dict[str, Any]:
        """Make an HTTP request to the external system."""
        # This will be implemented by specific integrations
        pass
    
    def _handle_webhook(self, payload: Dict[str, Any], headers: Dict[str, str]) -> bool:
        """Handle incoming webhook from external system."""
        if not self.config.webhook_secret:
            return False
        
        # Validate webhook signature
        if not self._validate_webhook_signature(payload, headers):
            return False
        
        # Process webhook
        return self._process_webhook(payload)
    
    def _validate_webhook_signature(self, payload: Dict[str, Any], headers: Dict[str, str]) -> bool:
        """Validate webhook signature for security."""
        # Implementation depends on the external system
        return True
    
    def _process_webhook(self, payload: Dict[str, Any]) -> bool:
        """Process webhook payload."""
        # Implementation depends on the external system
        return True
    
    def _rate_limit_check(self) -> bool:
        """Check if rate limit is exceeded."""
        # Implementation depends on the external system
        return True
    
    def update_config(self, **kwargs) -> bool:
        """Update integration configuration."""
        for key, value in kwargs.items():
            if hasattr(self.config, key):
                setattr(self.config, key, value)
        
        self.config.updated_at = datetime.now()
        return True
    
    def get_config(self) -> Dict[str, Any]:
        """Get current configuration as dictionary."""
        return {
            'name': self.config.name,
            'enabled': self.config.enabled,
            'base_url': self.config.base_url,
            'timeout': self.config.timeout,
            'retry_attempts': self.config.retry_attempts,
            'webhook_url': self.config.webhook_url,
            'rate_limit': self.config.rate_limit,
            'created_at': self.config.created_at.isoformat(),
            'updated_at': self.config.updated_at.isoformat()
        }
    
    def enable(self) -> bool:
        """Enable the integration."""
        self.config.enabled = True
        self.config.updated_at = datetime.now()
        return True
    
    def disable(self) -> bool:
        """Disable the integration."""
        self.config.enabled = False
        self.config.updated_at = datetime.now()
        return True
