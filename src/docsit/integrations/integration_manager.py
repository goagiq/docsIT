"""
Integration Manager

Main coordinator for all external system integrations, providing a unified
interface for managing CI/CD, project management, and external API integrations.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional, List, Type
from datetime import datetime
import logging

from .base import BaseIntegration, IntegrationConfig
from .ci_cd import (
    CICDIntegration, GitHubActionsIntegration, GitLabCICDIntegration,
    JenkinsIntegration, AzureDevOpsIntegration
)
from .project_management import (
    ProjectManagementIntegration, JiraIntegration, TrelloIntegration,
    AsanaIntegration, SlackIntegration
)
from .external_apis import ExternalAPIIntegration


class IntegrationManager:
    """
    Main integration manager that coordinates all external system integrations.
    
    Provides a unified interface for managing CI/CD systems, project management
    tools, and external APIs with configuration persistence and monitoring.
    """
    
    def __init__(self, config_dir: str = ".docsit"):
        self.config_dir = Path(config_dir)
        self.config_dir.mkdir(exist_ok=True)
        
        # Initialize managers
        self.ci_cd_manager = CICDIntegration()
        self.project_mgmt_manager = ProjectManagementIntegration()
        self.external_api_manager = None
        
        # Setup logging
        self.logger = self._setup_logging()
        
        # Load configurations
        self.configs: Dict[str, IntegrationConfig] = {}
        self.integrations: Dict[str, BaseIntegration] = {}
        
        self._load_configurations()
        self._initialize_integrations()
    
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for the integration manager."""
        logger = logging.getLogger("docsit.integrations")
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger
    
    def _load_configurations(self):
        """Load integration configurations from disk."""
        config_file = self.config_dir / "integrations.json"
        
        if config_file.exists():
            try:
                with open(config_file, 'r') as f:
                    configs_data = json.load(f)
                
                for name, config_data in configs_data.items():
                    config = IntegrationConfig(**config_data)
                    self.configs[name] = config
                    
            except Exception as e:
                self.logger.error(f"Failed to load integration configs: {e}")
    
    def _save_configurations(self):
        """Save integration configurations to disk."""
        config_file = self.config_dir / "integrations.json"
        
        try:
            configs_data = {}
            for name, config in self.configs.items():
                configs_data[name] = config.__dict__.copy()
                # Convert datetime objects to ISO strings
                configs_data[name]['created_at'] = config.created_at.isoformat()
                configs_data[name]['updated_at'] = config.updated_at.isoformat()
            
            with open(config_file, 'w') as f:
                json.dump(configs_data, f, indent=2)
                
        except Exception as e:
            self.logger.error(f"Failed to save integration configs: {e}")
    
    def _initialize_integrations(self):
        """Initialize integrations based on loaded configurations."""
        for name, config in self.configs.items():
            if config.enabled:
                self._create_integration(name, config)
    
    def _create_integration(self, name: str, config: IntegrationConfig) -> bool:
        """Create and register an integration instance."""
        try:
            integration = self._instantiate_integration(name, config)
            if integration:
                self.integrations[name] = integration
                integration.logger = self.logger
                
                # Register with appropriate manager
                self._register_with_manager(name, integration)
                
                self.logger.info(f"Integration '{name}' initialized successfully")
                return True
                
        except Exception as e:
            self.logger.error(f"Failed to create integration '{name}': {e}")
        
        return False
    
    def _instantiate_integration(self, name: str, config: IntegrationConfig) -> Optional[BaseIntegration]:
        """Instantiate the appropriate integration class based on name."""
        integration_map = {
            # CI/CD integrations
            "github_actions": GitHubActionsIntegration,
            "gitlab_ci": GitLabCICDIntegration,
            "jenkins": JenkinsIntegration,
            "azure_devops": AzureDevOpsIntegration,
            
            # Project management integrations
            "jira": JiraIntegration,
            "trello": TrelloIntegration,
            "asana": AsanaIntegration,
            "slack": SlackIntegration,
            
            # External API integration
            "external_api": ExternalAPIIntegration,
        }
        
        # Extract base type from name (e.g., "github_actions" -> "github")
        base_type = name.split('_')[0]
        
        if name in integration_map:
            return integration_map[name](config)
        elif base_type in ["github", "gitlab", "jenkins", "azure"]:
            # Handle CI/CD integrations
            if base_type == "github":
                return GitHubActionsIntegration(config)
            elif base_type == "gitlab":
                return GitLabCICDIntegration(config)
            elif base_type == "jenkins":
                return JenkinsIntegration(config)
            elif base_type == "azure":
                return AzureDevOpsIntegration(config)
        elif base_type in ["jira", "trello", "asana", "slack"]:
            # Handle project management integrations
            if base_type == "jira":
                return JiraIntegration(config)
            elif base_type == "trello":
                return TrelloIntegration(config)
            elif base_type == "asana":
                return AsanaIntegration(config)
            elif base_type == "slack":
                return SlackIntegration(config)
        
        self.logger.warning(f"Unknown integration type: {name}")
        return None
    
    def _register_with_manager(self, name: str, integration: BaseIntegration):
        """Register integration with the appropriate manager."""
        if isinstance(integration, (GitHubActionsIntegration, GitLabCICDIntegration, 
                                   JenkinsIntegration, AzureDevOpsIntegration)):
            self.ci_cd_manager.add_integration(name, integration)
        elif isinstance(integration, (JiraIntegration, TrelloIntegration, 
                                     AsanaIntegration, SlackIntegration)):
            self.project_mgmt_manager.add_integration(name, integration)
        elif isinstance(integration, ExternalAPIIntegration):
            self.external_api_manager = integration
    
    def add_integration(self, name: str, integration_type: str, **config_kwargs) -> bool:
        """Add a new integration."""
        try:
            # Create configuration
            config = IntegrationConfig(name=name, **config_kwargs)
            self.configs[name] = config
            
            # Create and initialize integration
            if self._create_integration(name, config):
                self._save_configurations()
                return True
                
        except Exception as e:
            self.logger.error(f"Failed to add integration '{name}': {e}")
        
        return False
    
    def remove_integration(self, name: str) -> bool:
        """Remove an integration."""
        try:
            if name in self.integrations:
                del self.integrations[name]
            
            if name in self.configs:
                del self.configs[name]
            
            self._save_configurations()
            self.logger.info(f"Integration '{name}' removed successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to remove integration '{name}': {e}")
            return False
    
    def get_integration(self, name: str) -> Optional[BaseIntegration]:
        """Get a specific integration by name."""
        return self.integrations.get(name)
    
    def list_integrations(self) -> List[str]:
        """List all available integrations."""
        return list(self.integrations.keys())
    
    def get_integration_status(self, name: str) -> Optional[Dict[str, Any]]:
        """Get status of a specific integration."""
        integration = self.get_integration(name)
        if integration:
            return integration.get_status()
        return None
    
    def get_all_statuses(self) -> Dict[str, Dict[str, Any]]:
        """Get status of all integrations."""
        statuses = {}
        for name, integration in self.integrations.items():
            statuses[name] = integration.get_status()
        return statuses
    
    def test_integration(self, name: str) -> bool:
        """Test connection for a specific integration."""
        integration = self.get_integration(name)
        if integration:
            return integration.test_connection()
        return False
    
    def test_all_integrations(self) -> Dict[str, bool]:
        """Test connections for all integrations."""
        results = {}
        for name, integration in self.integrations.items():
            if integration.config.enabled:
                results[name] = integration.test_connection()
            else:
                results[name] = False
        return results
    
    def enable_integration(self, name: str) -> bool:
        """Enable an integration."""
        integration = self.get_integration(name)
        if integration:
            if integration.enable():
                self.configs[name].enabled = True
                self._save_configurations()
                return True
        return False
    
    def disable_integration(self, name: str) -> bool:
        """Disable an integration."""
        integration = self.get_integration(name)
        if integration:
            if integration.disable():
                self.configs[name].enabled = False
                self._save_configurations()
                return True
        return False
    
    def update_integration_config(self, name: str, **kwargs) -> bool:
        """Update configuration for an integration."""
        integration = self.get_integration(name)
        if integration:
            if integration.update_config(**kwargs):
                # Update local config
                for key, value in kwargs.items():
                    if hasattr(self.configs[name], key):
                        setattr(self.configs[name], key, value)
                
                self._save_configurations()
                return True
        return False
    
    def get_ci_cd_manager(self) -> CICDIntegration:
        """Get the CI/CD integration manager."""
        return self.ci_cd_manager
    
    def get_project_mgmt_manager(self) -> ProjectManagementIntegration:
        """Get the project management integration manager."""
        return self.project_mgmt_manager
    
    def get_external_api_manager(self) -> Optional[ExternalAPIIntegration]:
        """Get the external API integration manager."""
        return self.external_api_manager
    
    def get_integration_summary(self) -> Dict[str, Any]:
        """Get a summary of all integrations."""
        summary = {
            "total_integrations": len(self.integrations),
            "enabled_integrations": len([i for i in self.integrations.values() if i.config.enabled]),
            "disabled_integrations": len([i for i in self.integrations.values() if not i.config.enabled]),
            "ci_cd_integrations": len(self.ci_cd_manager.integrations),
            "project_mgmt_integrations": len(self.project_mgmt_manager.integrations),
            "external_api_available": self.external_api_manager is not None,
            "last_updated": datetime.now().isoformat()
        }
        
        # Add status breakdown
        statuses = self.get_all_statuses()
        status_counts = {}
        for status in statuses.values():
            status_type = status.get("status", "unknown")
            status_counts[status_type] = status_counts.get(status_type, 0) + 1
        
        summary["status_breakdown"] = status_counts
        
        return summary
