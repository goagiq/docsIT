"""
External System Integrations Package

This package provides integrations with various external development tools and services
including CI/CD systems, project management tools, and external APIs.
"""

from .base import BaseIntegration
from .ci_cd import CICDIntegration
from .project_management import ProjectManagementIntegration
from .external_apis import ExternalAPIIntegration
from .integration_manager import IntegrationManager

__all__ = [
    'BaseIntegration',
    'CICDIntegration', 
    'ProjectManagementIntegration',
    'ExternalAPIIntegration',
    'IntegrationManager'
]
