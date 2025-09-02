"""
CI/CD Integration Module

Provides integrations with various CI/CD systems including GitHub Actions,
GitLab CI/CD, Jenkins, and Azure DevOps.
"""

from typing import Dict, Any, Optional, List
from datetime import datetime
import requests
import json
import hmac
import hashlib
from .base import BaseIntegration, IntegrationConfig, IntegrationEvent


class GitHubActionsIntegration(BaseIntegration):
    """Integration with GitHub Actions CI/CD."""
    
    def __init__(self, config: IntegrationConfig):
        super().__init__(config)
        self.api_base = "https://api.github.com"
        self.headers = {
            "Authorization": f"token {config.api_key}",
            "Accept": "application/vnd.github.v3+json"
        }
    
    def test_connection(self) -> bool:
        """Test connection to GitHub API."""
        try:
            response = requests.get(
                f"{self.api_base}/user",
                headers=self.headers,
                timeout=self.config.timeout
            )
            return response.status_code == 200
        except Exception:
            return False
    
    def get_status(self) -> Dict[str, Any]:
        """Get GitHub Actions status."""
        return {
            "integration": "github_actions",
            "status": "connected" if self.test_connection() else "disconnected",
            "timestamp": datetime.now().isoformat()
        }
    
    def get_workflows(self, repo: str) -> List[Dict[str, Any]]:
        """Get workflows for a repository."""
        try:
            response = requests.get(
                f"{self.api_base}/repos/{repo}/actions/workflows",
                headers=self.headers,
                timeout=self.config.timeout
            )
            if response.status_code == 200:
                return response.json().get("workflows", [])
            return []
        except Exception:
            return []
    
    def trigger_workflow(self, repo: str, workflow_id: str, ref: str = "main") -> bool:
        """Trigger a workflow run."""
        try:
            data = {"ref": ref}
            response = requests.post(
                f"{self.api_base}/repos/{repo}/actions/workflows/{workflow_id}/dispatches",
                headers=self.headers,
                json=data,
                timeout=self.config.timeout
            )
            return response.status_code == 204
        except Exception:
            return False
    
    def _validate_webhook_signature(self, payload: Dict[str, Any], headers: Dict[str, str]) -> bool:
        """Validate GitHub webhook signature."""
        if "X-Hub-Signature-256" not in headers:
            return False
        
        signature = headers["X-Hub-Signature-256"]
        expected_signature = f"sha256={hmac.new(self.config.webhook_secret.encode(), json.dumps(payload).encode(), hashlib.sha256).hexdigest()}"
        
        return hmac.compare_digest(signature, expected_signature)


class GitLabCICDIntegration(BaseIntegration):
    """Integration with GitLab CI/CD."""
    
    def __init__(self, config: IntegrationConfig):
        super().__init__(config)
        self.api_base = f"{config.base_url}/api/v4" if config.base_url else "https://gitlab.com/api/v4"
        self.headers = {
            "PRIVATE-TOKEN": config.api_key,
            "Content-Type": "application/json"
        }
    
    def test_connection(self) -> bool:
        """Test connection to GitLab API."""
        try:
            response = requests.get(
                f"{self.api_base}/user",
                headers=self.headers,
                timeout=self.config.timeout
            )
            return response.status_code == 200
        except Exception:
            return False
    
    def get_status(self) -> Dict[str, Any]:
        """Get GitLab CI/CD status."""
        return {
            "integration": "gitlab_ci_cd",
            "status": "connected" if self.test_connection() else "disconnected",
            "timestamp": datetime.now().isoformat()
        }
    
    def get_pipelines(self, project_id: str) -> List[Dict[str, Any]]:
        """Get CI/CD pipelines for a project."""
        try:
            response = requests.get(
                f"{self.api_base}/projects/{project_id}/pipelines",
                headers=self.headers,
                timeout=self.config.timeout
            )
            if response.status_code == 200:
                return response.json()
            return []
        except Exception:
            return []
    
    def trigger_pipeline(self, project_id: str, ref: str = "main", variables: Dict[str, str] = None) -> bool:
        """Trigger a new pipeline."""
        try:
            data = {"ref": ref}
            if variables:
                data["variables"] = [{"key": k, "value": v} for k, v in variables.items()]
            
            response = requests.post(
                f"{self.api_base}/projects/{project_id}/pipeline",
                headers=self.headers,
                json=data,
                timeout=self.config.timeout
            )
            return response.status_code == 201
        except Exception:
            return False


class JenkinsIntegration(BaseIntegration):
    """Integration with Jenkins CI/CD."""
    
    def __init__(self, config: IntegrationConfig):
        super().__init__(config)
        self.api_base = config.base_url.rstrip('/') if config.base_url else "http://localhost:8080"
        self.auth = (config.api_key.split(':')[0], config.api_key.split(':')[1]) if ':' in config.api_key else None
    
    def test_connection(self) -> bool:
        """Test connection to Jenkins API."""
        try:
            response = requests.get(
                f"{self.api_base}/api/json",
                auth=self.auth,
                timeout=self.config.timeout
            )
            return response.status_code == 200
        except Exception:
            return False
    
    def get_status(self) -> Dict[str, Any]:
        """Get Jenkins status."""
        return {
            "integration": "jenkins",
            "status": "connected" if self.test_connection() else "disconnected",
            "timestamp": datetime.now().isoformat()
        }
    
    def get_jobs(self) -> List[Dict[str, Any]]:
        """Get all Jenkins jobs."""
        try:
            response = requests.get(
                f"{self.api_base}/api/json?tree=jobs[name,url,color,lastBuild[number,result,timestamp]]",
                auth=self.auth,
                timeout=self.config.timeout
            )
            if response.status_code == 200:
                return response.json().get("jobs", [])
            return []
        except Exception:
            return []
    
    def trigger_build(self, job_name: str, parameters: Dict[str, str] = None) -> bool:
        """Trigger a Jenkins build."""
        try:
            url = f"{self.api_base}/job/{job_name}/build"
            if parameters:
                url = f"{self.api_base}/job/{job_name}/buildWithParameters"
                response = requests.post(url, auth=self.auth, data=parameters, timeout=self.config.timeout)
            else:
                response = requests.post(url, auth=self.auth, timeout=self.config.timeout)
            
            return response.status_code in [200, 201]
        except Exception:
            return False


class AzureDevOpsIntegration(BaseIntegration):
    """Integration with Azure DevOps."""
    
    def __init__(self, config: IntegrationConfig):
        super().__init__(config)
        self.api_base = f"{config.base_url}/_apis" if config.base_url else "https://dev.azure.com"
        self.headers = {
            "Authorization": f"Basic {config.api_key}",
            "Content-Type": "application/json"
        }
    
    def test_connection(self) -> bool:
        """Test connection to Azure DevOps API."""
        try:
            response = requests.get(
                f"{self.api_base}/_apis/projects",
                headers=self.headers,
                timeout=self.config.timeout
            )
            return response.status_code == 200
        except Exception:
            return False
    
    def get_status(self) -> Dict[str, Any]:
        """Get Azure DevOps status."""
        return {
            "integration": "azure_devops",
            "status": "connected" if self.test_connection() else "disconnected",
            "timestamp": datetime.now().isoformat()
        }
    
    def get_pipelines(self, organization: str, project: str) -> List[Dict[str, Any]]:
        """Get build pipelines for a project."""
        try:
            response = requests.get(
                f"{self.api_base}/{organization}/{project}/_apis/pipelines",
                headers=self.headers,
                timeout=self.config.timeout
            )
            if response.status_code == 200:
                return response.json().get("value", [])
            return []
        except Exception:
            return []
    
    def trigger_pipeline(self, organization: str, project: str, pipeline_id: str, branch: str = "main") -> bool:
        """Trigger a pipeline run."""
        try:
            data = {
                "resources": {
                    "repositories": {
                        "self": {
                            "refName": f"refs/heads/{branch}"
                        }
                    }
                }
            }
            
            response = requests.post(
                f"{self.api_base}/{organization}/{project}/_apis/pipelines/{pipeline_id}/runs",
                headers=self.headers,
                json=data,
                timeout=self.config.timeout
            )
            return response.status_code == 200
        except Exception:
            return False


class CICDIntegration:
    """Main CI/CD integration manager."""
    
    def __init__(self):
        self.integrations = {}
    
    def add_integration(self, name: str, integration: BaseIntegration):
        """Add a CI/CD integration."""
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
