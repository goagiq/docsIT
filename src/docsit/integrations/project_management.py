"""
Project Management Integration Module

Provides integrations with various project management tools including Jira,
Trello, Asana, and Slack.
"""

from typing import Dict, Any, Optional, List
from datetime import datetime
import requests
import json
from .base import BaseIntegration, IntegrationConfig, IntegrationEvent


class JiraIntegration(BaseIntegration):
    """Integration with Jira issue tracking."""
    
    def __init__(self, config: IntegrationConfig):
        super().__init__(config)
        self.api_base = f"{config.base_url}/rest/api/3" if config.base_url else "https://your-domain.atlassian.net/rest/api/3"
        self.auth = (config.api_key.split(':')[0], config.api_key.split(':')[1]) if ':' in config.api_key else None
    
    def test_connection(self) -> bool:
        """Test connection to Jira API."""
        try:
            response = requests.get(
                f"{self.api_base}/myself",
                auth=self.auth,
                timeout=self.config.timeout
            )
            return response.status_code == 200
        except Exception:
            return False
    
    def get_status(self) -> Dict[str, Any]:
        """Get Jira integration status."""
        return {
            "integration": "jira",
            "status": "connected" if self.test_connection() else "disconnected",
            "timestamp": datetime.now().isoformat()
        }
    
    def get_projects(self) -> List[Dict[str, Any]]:
        """Get all Jira projects."""
        try:
            response = requests.get(
                f"{self.api_base}/project",
                auth=self.auth,
                timeout=self.config.timeout
            )
            if response.status_code == 200:
                return response.json()
            return []
        except Exception:
            return []
    
    def create_issue(self, project_key: str, summary: str, description: str, issue_type: str = "Task") -> Optional[str]:
        """Create a new Jira issue."""
        try:
            data = {
                "fields": {
                    "project": {"key": project_key},
                    "summary": summary,
                    "description": {"type": "doc", "version": 1, "content": [{"type": "paragraph", "content": [{"type": "text", "text": description}]}]},
                    "issuetype": {"name": issue_type}
                }
            }
            
            response = requests.post(
                f"{self.api_base}/issue",
                auth=self.auth,
                json=data,
                timeout=self.config.timeout
            )
            
            if response.status_code == 201:
                return response.json()["key"]
            return None
        except Exception:
            return None
    
    def get_issue(self, issue_key: str) -> Optional[Dict[str, Any]]:
        """Get a specific Jira issue."""
        try:
            response = requests.get(
                f"{self.api_base}/issue/{issue_key}",
                auth=self.auth,
                timeout=self.config.timeout
            )
            if response.status_code == 200:
                return response.json()
            return None
        except Exception:
            return None


class TrelloIntegration(BaseIntegration):
    """Integration with Trello Kanban boards."""
    
    def __init__(self, config: IntegrationConfig):
        super().__init__(config)
        self.api_base = "https://api.trello.com/1"
        self.params = {"key": config.api_key.split(':')[0], "token": config.api_key.split(':')[1]} if ':' in config.api_key else {}
    
    def test_connection(self) -> bool:
        """Test connection to Trello API."""
        try:
            response = requests.get(
                f"{self.api_base}/members/me",
                params=self.params,
                timeout=self.config.timeout
            )
            return response.status_code == 200
        except Exception:
            return False
    
    def get_status(self) -> Dict[str, Any]:
        """Get Trello integration status."""
        return {
            "integration": "trello",
            "status": "connected" if self.test_connection() else "disconnected",
            "timestamp": datetime.now().isoformat()
        }
    
    def get_boards(self) -> List[Dict[str, Any]]:
        """Get all Trello boards."""
        try:
            response = requests.get(
                f"{self.api_base}/members/me/boards",
                params=self.params,
                timeout=self.config.timeout
            )
            if response.status_code == 200:
                return response.json()
            return []
        except Exception:
            return []
    
    def create_card(self, list_id: str, name: str, description: str = "") -> Optional[str]:
        """Create a new Trello card."""
        try:
            data = {
                "name": name,
                "desc": description,
                "idList": list_id
            }
            
            response = requests.post(
                f"{self.api_base}/cards",
                params=self.params,
                json=data,
                timeout=self.config.timeout
            )
            
            if response.status_code == 200:
                return response.json()["id"]
            return None
        except Exception:
            return None


class AsanaIntegration(BaseIntegration):
    """Integration with Asana project management."""
    
    def __init__(self, config: IntegrationConfig):
        super().__init__(config)
        self.api_base = "https://app.asana.com/api/1.0"
        self.headers = {
            "Authorization": f"Bearer {config.api_key}",
            "Content-Type": "application/json"
        }
    
    def test_connection(self) -> bool:
        """Test connection to Asana API."""
        try:
            response = requests.get(
                f"{self.api_base}/users/me",
                headers=self.headers,
                timeout=self.config.timeout
            )
            return response.status_code == 200
        except Exception:
            return False
    
    def get_status(self) -> Dict[str, Any]:
        """Get Asana integration status."""
        return {
            "integration": "asana",
            "status": "connected" if self.test_connection() else "disconnected",
            "timestamp": datetime.now().isoformat()
        }
    
    def get_projects(self) -> List[Dict[str, Any]]:
        """Get all Asana projects."""
        try:
            response = requests.get(
                f"{self.api_base}/projects",
                headers=self.headers,
                timeout=self.config.timeout
            )
            if response.status_code == 200:
                return response.json().get("data", [])
            return []
        except Exception:
            return []
    
    def create_task(self, project_id: str, name: str, notes: str = "") -> Optional[str]:
        """Create a new Asana task."""
        try:
            data = {
                "data": {
                    "name": name,
                    "notes": notes,
                    "projects": [project_id]
                }
            }
            
            response = requests.post(
                f"{self.api_base}/tasks",
                headers=self.headers,
                json=data,
                timeout=self.config.timeout
            )
            
            if response.status_code == 201:
                return response.json()["data"]["gid"]
            return None
        except Exception:
            return None


class SlackIntegration(BaseIntegration):
    """Integration with Slack team communication."""
    
    def __init__(self, config: IntegrationConfig):
        super().__init__(config)
        self.api_base = "https://slack.com/api"
        self.headers = {
            "Authorization": f"Bearer {config.api_key}",
            "Content-Type": "application/json"
        }
    
    def test_connection(self) -> bool:
        """Test connection to Slack API."""
        try:
            response = requests.get(
                f"{self.api_base}/auth.test",
                headers=self.headers,
                timeout=self.config.timeout
            )
            return response.status_code == 200 and response.json().get("ok", False)
        except Exception:
            return False
    
    def get_status(self) -> Dict[str, Any]:
        """Get Slack integration status."""
        return {
            "integration": "slack",
            "status": "connected" if self.test_connection() else "disconnected",
            "timestamp": datetime.now().isoformat()
        }
    
    def send_message(self, channel: str, text: str, blocks: List[Dict[str, Any]] = None) -> bool:
        """Send a message to a Slack channel."""
        try:
            data = {
                "channel": channel,
                "text": text
            }
            
            if blocks:
                data["blocks"] = blocks
            
            response = requests.post(
                f"{self.api_base}/chat.postMessage",
                headers=self.headers,
                json=data,
                timeout=self.config.timeout
            )
            
            return response.status_code == 200 and response.json().get("ok", False)
        except Exception:
            return False
    
    def get_channels(self) -> List[Dict[str, Any]]:
        """Get all Slack channels."""
        try:
            response = requests.get(
                f"{self.api_base}/conversations.list",
                headers=self.headers,
                timeout=self.config.timeout
            )
            if response.status_code == 200 and response.json().get("ok", False):
                return response.json().get("channels", [])
            return []
        except Exception:
            return []


class ProjectManagementIntegration:
    """Main project management integration manager."""
    
    def __init__(self):
        self.integrations = {}
    
    def add_integration(self, name: str, integration: BaseIntegration):
        """Add a project management integration."""
        self.integrations[name] = integration
    
    def get_integration(self, name: str) -> Optional[BaseIntegration]:
        """Get a specific integration."""
        return self.integrations.get(name)
    
    def list_integrations(self) -> List[str]:
        """List all available integrations."""
        return list(self.integrations.keys())
    
    def test_all_connections(self) -> Dict[str, bool]:
        """Test connections for all integrations."""
        results = {}
        for name, integration in self.integrations.items():
            if integration.config.enabled:
                results[name] = integration.test_connection()
            else:
                results[name] = False
        return results
    
    def get_all_statuses(self) -> Dict[str, Dict[str, Any]]:
        """Get status for all integrations."""
        statuses = {}
        for name, integration in self.integrations.items():
            statuses[name] = integration.get_status()
        return statuses
