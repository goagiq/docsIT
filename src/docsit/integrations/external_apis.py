"""
External APIs Integration Module

Provides integration capabilities for external APIs including webhook support,
API gateway functionality, rate limiting, and comprehensive API documentation.
"""

from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta
import requests
import json
import time
import hashlib
import hmac
from dataclasses import dataclass, field
from .base import BaseIntegration, IntegrationConfig, IntegrationEvent


@dataclass
class RateLimitConfig:
    """Configuration for API rate limiting."""
    
    requests_per_minute: int = 60
    requests_per_hour: int = 1000
    burst_limit: int = 10
    window_size: int = 60  # seconds


@dataclass
class WebhookConfig:
    """Configuration for webhook handling."""
    
    endpoint: str
    secret: str
    events: List[str] = field(default_factory=list)
    retry_attempts: int = 3
    timeout: int = 30


class WebhookManager:
    """Manages webhook endpoints and event processing."""
    
    def __init__(self):
        self.webhooks: Dict[str, WebhookConfig] = {}
        self.event_handlers: Dict[str, List[callable]] = {}
        self.event_history: List[IntegrationEvent] = []
    
    def register_webhook(self, name: str, config: WebhookConfig):
        """Register a new webhook endpoint."""
        self.webhooks[name] = config
    
    def add_event_handler(self, event_type: str, handler: callable):
        """Add an event handler for a specific event type."""
        if event_type not in self.event_handlers:
            self.event_handlers[event_type] = []
        self.event_handlers[event_type].append(handler)
    
    def process_webhook(self, name: str, payload: Dict[str, Any], headers: Dict[str, str]) -> bool:
        """Process an incoming webhook."""
        if name not in self.webhooks:
            return False
        
        config = self.webhooks[name]
        
        # Validate webhook signature
        if not self._validate_signature(payload, headers, config.secret):
            return False
        
        # Create event
        event = IntegrationEvent(
            event_type=payload.get("event_type", "unknown"),
            source=name,
            data=payload,
            event_id=payload.get("id"),
            correlation_id=payload.get("correlation_id")
        )
        
        # Store event
        self.event_history.append(event)
        
        # Process event
        return self._process_event(event)
    
    def _validate_signature(self, payload: Dict[str, Any], headers: Dict[str, str], secret: str) -> bool:
        """Validate webhook signature."""
        signature = headers.get("X-Webhook-Signature")
        if not signature:
            return False
        
        expected_signature = hmac.new(
            secret.encode(),
            json.dumps(payload, sort_keys=True).encode(),
            hashlib.sha256
        ).hexdigest()
        
        return hmac.compare_digest(signature, expected_signature)
    
    def _process_event(self, event: IntegrationEvent) -> bool:
        """Process an event using registered handlers."""
        handlers = self.event_handlers.get(event.event_type, [])
        
        success = True
        for handler in handlers:
            try:
                handler(event)
            except Exception:
                success = False
        
        return success
    
    def get_webhook_status(self, name: str) -> Optional[Dict[str, Any]]:
        """Get status of a specific webhook."""
        if name not in self.webhooks:
            return None
        
        config = self.webhooks[name]
        return {
            "name": name,
            "endpoint": config.endpoint,
            "events": config.events,
            "retry_attempts": config.retry_attempts,
            "timeout": config.timeout
        }


class RateLimiter:
    """Implements rate limiting for API requests."""
    
    def __init__(self, config: RateLimitConfig):
        self.config = config
        self.request_times: List[datetime] = []
        self.burst_times: List[datetime] = []
    
    def is_allowed(self) -> bool:
        """Check if a request is allowed under current rate limits."""
        now = datetime.now()
        
        # Clean old timestamps
        self._cleanup_old_timestamps(now)
        
        # Check minute limit
        if len(self.request_times) >= self.config.requests_per_minute:
            return False
        
        # Check hour limit
        hour_ago = now - timedelta(hours=1)
        hour_requests = [t for t in self.request_times if t > hour_ago]
        if len(hour_requests) >= self.config.requests_per_hour:
            return False
        
        # Check burst limit
        if len(self.burst_times) >= self.config.burst_limit:
            return False
        
        # Allow request
        self.request_times.append(now)
        self.burst_times.append(now)
        
        return True
    
    def _cleanup_old_timestamps(self, now: datetime):
        """Remove old timestamps to prevent memory leaks."""
        minute_ago = now - timedelta(minutes=1)
        self.request_times = [t for t in self.request_times if t > minute_ago]
        
        window_ago = now - timedelta(seconds=self.config.window_size)
        self.burst_times = [t for t in self.burst_times if t > window_ago]
    
    def get_status(self) -> Dict[str, Any]:
        """Get current rate limiting status."""
        now = datetime.now()
        minute_ago = now - timedelta(minutes=1)
        hour_ago = now - timedelta(hours=1)
        
        minute_requests = len([t for t in self.request_times if t > minute_ago])
        hour_requests = len([t for t in self.request_times if t > hour_ago])
        burst_requests = len(self.burst_times)
        
        return {
            "minute_requests": minute_requests,
            "minute_limit": self.config.requests_per_minute,
            "hour_requests": hour_requests,
            "hour_limit": self.config.requests_per_hour,
            "burst_requests": burst_requests,
            "burst_limit": self.config.burst_limit,
            "is_allowed": self.is_allowed()
        }


class APIGateway:
    """Centralized API management and routing."""
    
    def __init__(self):
        self.routes: Dict[str, Dict[str, Any]] = {}
        self.middleware: List[callable] = []
        self.rate_limiters: Dict[str, RateLimiter] = {}
    
    def add_route(self, path: str, method: str, handler: callable, rate_limit: Optional[RateLimitConfig] = None):
        """Add a new API route."""
        route_key = f"{method}:{path}"
        self.routes[route_key] = {
            "method": method,
            "path": path,
            "handler": handler,
            "rate_limit": rate_limit
        }
        
        if rate_limit:
            self.rate_limiters[route_key] = RateLimiter(rate_limit)
    
    def add_middleware(self, middleware: callable):
        """Add middleware to the API gateway."""
        self.middleware.append(middleware)
    
    def handle_request(self, method: str, path: str, **kwargs) -> Any:
        """Handle an API request through the gateway."""
        route_key = f"{method}:{path}"
        
        if route_key not in self.routes:
            raise ValueError(f"Route not found: {method} {path}")
        
        route = self.routes[route_key]
        
        # Check rate limiting
        if route_key in self.rate_limiters:
            rate_limiter = self.rate_limiters[route_key]
            if not rate_limiter.is_allowed():
                raise Exception("Rate limit exceeded")
        
        # Apply middleware
        request_data = kwargs
        for middleware_func in self.middleware:
            request_data = middleware_func(request_data)
        
        # Execute handler
        return route["handler"](**request_data)
    
    def get_routes(self) -> List[Dict[str, Any]]:
        """Get all registered routes."""
        routes = []
        for route_key, route in self.routes.items():
            routes.append({
                "method": route["method"],
                "path": route["path"],
                "has_rate_limit": route["rate_limit"] is not None
            })
        return routes


class APIDocumentation:
    """Generates comprehensive API documentation."""
    
    def __init__(self, gateway: APIGateway):
        self.gateway = gateway
    
    def generate_openapi_spec(self) -> Dict[str, Any]:
        """Generate OpenAPI 3.0 specification."""
        spec = {
            "openapi": "3.0.0",
            "info": {
                "title": "docsIT External API",
                "version": "1.0.0",
                "description": "External API for docsIT integrations"
            },
            "paths": {},
            "components": {
                "securitySchemes": {
                    "apiKey": {
                        "type": "apiKey",
                        "in": "header",
                        "name": "X-API-Key"
                    }
                }
            }
        }
        
        # Add paths from gateway routes
        for route_key, route in self.gateway.routes.items():
            path = route["path"]
            method = route["method"].lower()
            
            if path not in spec["paths"]:
                spec["paths"][path] = {}
            
            spec["paths"][path][method] = {
                "summary": f"{method.upper()} {path}",
                "responses": {
                    "200": {
                        "description": "Successful response"
                    },
                    "400": {
                        "description": "Bad request"
                    },
                    "401": {
                        "description": "Unauthorized"
                    },
                    "429": {
                        "description": "Rate limit exceeded"
                    },
                    "500": {
                        "description": "Internal server error"
                    }
                }
            }
        
        return spec
    
    def generate_markdown_docs(self) -> str:
        """Generate markdown documentation."""
        routes = self.gateway.get_routes()
        
        docs = "# docsIT External API Documentation\n\n"
        docs += "This document describes the external API endpoints available for docsIT integrations.\n\n"
        
        docs += "## Endpoints\n\n"
        
        # Group by path
        paths = {}
        for route in routes:
            path = route["path"]
            if path not in paths:
                paths[path] = []
            paths[path].append(route)
        
        for path, path_routes in paths.items():
            docs += f"### {path}\n\n"
            
            for route in path_routes:
                method = route["method"]
                docs += f"**{method.upper()}** {path}\n\n"
                
                if route["has_rate_limit"]:
                    docs += "*Rate limited*\n\n"
                
                docs += "---\n\n"
        
        return docs


class ExternalAPIIntegration(BaseIntegration):
    """Main external API integration manager."""
    
    def __init__(self, config: IntegrationConfig):
        super().__init__(config)
        self.webhook_manager = WebhookManager()
        self.api_gateway = APIGateway()
        self.documentation = APIDocumentation(self.api_gateway)
    
    def test_connection(self) -> bool:
        """Test external API connectivity."""
        return True  # Always available locally
    
    def get_status(self) -> Dict[str, Any]:
        """Get external API integration status."""
        return {
            "integration": "external_api",
            "status": "available",
            "webhooks": len(self.webhook_manager.webhooks),
            "routes": len(self.api_gateway.routes),
            "timestamp": datetime.now().isoformat()
        }
    
    def get_webhook_status(self, name: str) -> Optional[Dict[str, Any]]:
        """Get status of a specific webhook."""
        return self.webhook_manager.get_webhook_status(name)
    
    def get_api_routes(self) -> List[Dict[str, Any]]:
        """Get all registered API routes."""
        return self.api_gateway.get_routes()
    
    def generate_api_docs(self, format: str = "openapi") -> Any:
        """Generate API documentation in specified format."""
        if format == "openapi":
            return self.documentation.generate_openapi_spec()
        elif format == "markdown":
            return self.documentation.generate_markdown_docs()
        else:
            raise ValueError(f"Unsupported format: {format}")
