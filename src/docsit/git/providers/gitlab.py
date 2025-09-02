"""
GitLab provider implementation for docsIT.

This module provides integration with GitLab's API for accessing
repositories, merge requests, issues, and other GitLab features.
"""

import logging
from typing import Optional, Dict, Any, List
from datetime import datetime
import httpx

from .base import (
    BaseGitProvider, RepositoryInfo, UserInfo, 
    MergeRequestInfo, IssueInfo
)

logger = logging.getLogger(__name__)


class GitLabProvider(BaseGitProvider):
    """GitLab API provider implementation."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize the GitLab provider.
        
        Args:
            config: Configuration dictionary with GitLab settings:
                   - url: GitLab instance URL (default: https://gitlab.com)
                   - token: Personal access token or OAuth token
                   - api_version: API version (default: v4)
                   - timeout: Request timeout in seconds (default: 30)
        """
        super().__init__(config)
        
        self.base_url = config.get("url", "https://gitlab.com")
        self.token = config.get("token")
        self.api_version = config.get("api_version", "v4")
        self.timeout = config.get("timeout", 30)
        
        # Remove trailing slash from base URL
        if self.base_url.endswith("/"):
            self.base_url = self.base_url[:-1]
        
        self.api_url = f"{self.base_url}/api/{self.api_version}"
        self._client = None
    
    def _get_client(self) -> httpx.Client:
        """Get or create HTTP client."""
        if self._client is None:
            headers = {}
            if self.token:
                headers["Authorization"] = f"Bearer {self.token}"
            
            self._client = httpx.Client(
                headers=headers,
                timeout=self.timeout
            )
        
        return self._client
    
    def authenticate(self) -> bool:
        """Authenticate with GitLab.
        
        Returns:
            True if authentication successful, False otherwise.
        """
        if not self.token:
            logger.warning("No GitLab token provided")
            return False
        
        try:
            client = self._get_client()
            response = client.get(f"{self.api_url}/user")
            
            if response.status_code == 200:
                self._authenticated = True
                logger.info("Successfully authenticated with GitLab")
                return True
            else:
                logger.error(f"GitLab authentication failed: {response.status_code}")
                return False
                
        except Exception as e:
            logger.error(f"GitLab authentication error: {e}")
            return False
    
    def get_repository(self, namespace: str, name: str) -> Optional[RepositoryInfo]:
        """Get repository information from GitLab.
        
        Args:
            namespace: Repository namespace/group
            name: Repository name
            
        Returns:
            RepositoryInfo object or None if not found.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            response = client.get(f"{self.api_url}/projects/{project_path}")
            
            if response.status_code == 200:
                data = response.json()
                return self._parse_repository_info(data)
            else:
                logger.error(f"Failed to get repository {project_path}: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error getting repository {namespace}/{name}: {e}")
            return None
    
    def list_repositories(self, 
                         namespace: Optional[str] = None,
                         visibility: Optional[str] = None,
                         search: Optional[str] = None,
                         page: int = 1,
                         per_page: int = 20) -> List[RepositoryInfo]:
        """List repositories from GitLab.
        
        Args:
            namespace: Optional namespace to filter by
            visibility: Optional visibility filter (public, private, internal)
            search: Optional search term
            page: Page number for pagination
            per_page: Number of repositories per page
            
        Returns:
            List of RepositoryInfo objects.
        """
        try:
            client = self._get_client()
            params = {
                "page": page,
                "per_page": per_page
            }
            
            if namespace:
                params["group"] = namespace
            if visibility:
                params["visibility"] = visibility
            if search:
                params["search"] = search
            
            if namespace:
                # Get projects from specific group
                response = client.get(f"{self.api_url}/groups/{namespace}/projects", params=params)
            else:
                # Get all accessible projects
                response = client.get(f"{self.api_url}/projects", params=params)
            
            if response.status_code == 200:
                data = response.json()
                return [self._parse_repository_info(repo) for repo in data]
            else:
                logger.error(f"Failed to list repositories: {response.status_code}")
                return []
                
        except Exception as e:
            logger.error(f"Error listing repositories: {e}")
            return []
    
    def get_user(self, username: Optional[str] = None) -> Optional[UserInfo]:
        """Get user information from GitLab.
        
        Args:
            username: Username to get info for. If None, get current user.
            
        Returns:
            UserInfo object or None if not found.
        """
        try:
            client = self._get_client()
            
            if username:
                response = client.get(f"{self.api_url}/users?username={username}")
                if response.status_code == 200:
                    users = response.json()
                    if users:
                        return self._parse_user_info(users[0])
            else:
                response = client.get(f"{self.api_url}/user")
                if response.status_code == 200:
                    return self._parse_user_info(response.json())
            
            return None
            
        except Exception as e:
            logger.error(f"Error getting user info: {e}")
            return None
    
    def list_merge_requests(self, 
                           namespace: str,
                           name: str,
                           state: Optional[str] = None,
                           author: Optional[str] = None,
                           labels: Optional[List[str]] = None,
                           page: int = 1,
                           per_page: int = 20) -> List[MergeRequestInfo]:
        """List merge requests for a GitLab repository.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            state: Optional state filter (opened, closed, merged)
            author: Optional author filter
            labels: Optional labels filter
            page: Page number for pagination
            per_page: Number of merge requests per page
            
        Returns:
            List of MergeRequestInfo objects.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            params = {
                "page": page,
                "per_page": per_page
            }
            
            if state:
                params["state"] = state
            if author:
                params["author_username"] = author
            if labels:
                params["labels"] = ",".join(labels)
            
            response = client.get(f"{self.api_url}/projects/{project_path}/merge_requests", params=params)
            
            if response.status_code == 200:
                data = response.json()
                return [self._parse_merge_request_info(mr) for mr in data]
            else:
                logger.error(f"Failed to list merge requests: {response.status_code}")
                return []
                
        except Exception as e:
            logger.error(f"Error listing merge requests: {e}")
            return []
    
    def list_issues(self, 
                    namespace: str,
                    name: str,
                    state: Optional[str] = None,
                    author: Optional[str] = None,
                    assignee: Optional[str] = None,
                    labels: Optional[List[str]] = None,
                    milestone: Optional[str] = None,
                    page: int = 1,
                    per_page: int = 20) -> List[IssueInfo]:
        """List issues for a GitLab repository.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            state: Optional state filter (opened, closed)
            author: Optional author filter
            assignee: Optional assignee filter
            labels: Optional labels filter
            milestone: Optional milestone filter
            page: Page number for pagination
            per_page: Number of issues per page
            
        Returns:
            List of IssueInfo objects.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            params = {
                "page": page,
                "per_page": per_page
            }
            
            if state:
                params["state"] = state
            if author:
                params["author_username"] = author
            if assignee:
                params["assignee_username"] = assignee
            if labels:
                params["labels"] = ",".join(labels)
            if milestone:
                params["milestone"] = milestone
            
            response = client.get(f"{self.api_url}/projects/{project_path}/issues", params=params)
            
            if response.status_code == 200:
                data = response.json()
                return [self._parse_issue_info(issue) for issue in data]
            else:
                logger.error(f"Failed to list issues: {response.status_code}")
                return []
                
        except Exception as e:
            logger.error(f"Error listing issues: {e}")
            return []
    
    def create_merge_request(self, 
                            namespace: str,
                            name: str,
                            title: str,
                            description: str,
                            source_branch: str,
                            target_branch: str,
                            assignees: Optional[List[str]] = None,
                            reviewers: Optional[List[str]] = None,
                            labels: Optional[List[str]] = None) -> Optional[MergeRequestInfo]:
        """Create a new merge request in GitLab.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            title: Merge request title
            description: Merge request description
            source_branch: Source branch name
            target_branch: Target branch name
            assignees: Optional list of assignee usernames
            reviewers: Optional list of reviewer usernames
            labels: Optional list of labels
            
        Returns:
            MergeRequestInfo object or None if creation failed.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            data = {
                "title": title,
                "description": description,
                "source_branch": source_branch,
                "target_branch": target_branch
            }
            
            if assignees:
                data["assignee_ids"] = self._get_user_ids(project_path, assignees)
            if reviewers:
                data["reviewer_ids"] = self._get_user_ids(project_path, reviewers)
            if labels:
                data["labels"] = ",".join(labels)
            
            response = client.post(f"{self.api_url}/projects/{project_path}/merge_requests", json=data)
            
            if response.status_code == 201:
                return self._parse_merge_request_info(response.json())
            else:
                logger.error(f"Failed to create merge request: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error creating merge request: {e}")
            return None
    
    def create_issue(self, 
                     namespace: str,
                     name: str,
                     title: str,
                     description: str,
                     assignees: Optional[List[str]] = None,
                     labels: Optional[List[str]] = None,
                     milestone: Optional[str] = None) -> Optional[IssueInfo]:
        """Create a new issue in GitLab.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            title: Issue title
            description: Issue description
            assignees: Optional list of assignee usernames
            labels: Optional list of labels
            milestone: Optional milestone name
            
        Returns:
            IssueInfo object or None if creation failed.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            data = {
                "title": title,
                "description": description
            }
            
            if assignees:
                data["assignee_ids"] = self._get_user_ids(project_path, assignees)
            if labels:
                data["labels"] = ",".join(labels)
            if milestone:
                data["milestone_id"] = self._get_milestone_id(project_path, milestone)
            
            response = client.post(f"{self.api_url}/projects/{project_path}/issues", json=data)
            
            if response.status_code == 201:
                return self._parse_issue_info(response.json())
            else:
                logger.error(f"Failed to create issue: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error creating issue: {e}")
            return None
    
    def get_file_content(self, 
                         namespace: str,
                         name: str,
                         file_path: str,
                         ref: Optional[str] = None) -> Optional[str]:
        """Get the content of a file from a GitLab repository.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            file_path: Path to the file in the repository
            ref: Optional Git reference (branch, tag, commit). Defaults to default branch.
            
        Returns:
            File content as string or None if not found.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            params = {"ref": ref} if ref else {}
            
            response = client.get(f"{self.api_url}/projects/{project_path}/repository/files/{file_path}/raw", params=params)
            
            if response.status_code == 200:
                return response.text
            else:
                logger.error(f"Failed to get file content: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error getting file content: {e}")
            return None
    
    def create_or_update_file(self, 
                             namespace: str,
                             name: str,
                             file_path: str,
                             content: str,
                             message: str,
                             branch: Optional[str] = None,
                             author_name: Optional[str] = None,
                             author_email: Optional[str] = None) -> bool:
        """Create or update a file in a GitLab repository.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            file_path: Path to the file in the repository
            content: New file content
            message: Commit message
            branch: Optional branch name. Defaults to default branch.
            author_name: Optional author name for the commit
            author_email: Optional author email for the commit
            
        Returns:
            True if successful, False otherwise.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            data = {
                "file_path": file_path,
                "content": content,
                "commit_message": message
            }
            
            if branch:
                data["branch"] = branch
            if author_name:
                data["author_name"] = author_name
            if author_email:
                data["author_email"] = author_email
            
            response = client.post(f"{self.api_url}/projects/{project_path}/repository/files/{file_path}", json=data)
            
            return response.status_code in [200, 201]
            
        except Exception as e:
            logger.error(f"Error creating/updating file: {e}")
            return False
    
    def delete_file(self, 
                    namespace: str,
                    name: str,
                    file_path: str,
                    message: str,
                    branch: Optional[str] = None,
                    author_name: Optional[str] = None,
                    author_email: Optional[str] = None) -> bool:
        """Delete a file from a GitLab repository.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            file_path: Path to the file in the repository
            message: Commit message
            branch: Optional branch name. Defaults to default branch.
            author_name: Optional author name for the commit
            author_email: Optional author email for the commit
            
        Returns:
            True if successful, False otherwise.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            data = {
                "commit_message": message
            }
            
            if branch:
                data["branch"] = branch
            if author_name:
                data["author_name"] = author_name
            if author_email:
                data["author_email"] = author_email
            
            response = client.delete(f"{self.api_url}/projects/{project_path}/repository/files/{file_path}", json=data)
            
            return response.status_code == 204
            
        except Exception as e:
            logger.error(f"Error deleting file: {e}")
            return False
    
    def get_webhook_url(self, namespace: str, name: str) -> Optional[str]:
        """Get the webhook URL for a GitLab repository.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            
        Returns:
            Webhook URL or None if not configured.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            response = client.get(f"{self.api_url}/projects/{project_path}/hooks")
            
            if response.status_code == 200:
                hooks = response.json()
                if hooks:
                    return hooks[0].get("url")
            
            return None
            
        except Exception as e:
            logger.error(f"Error getting webhook URL: {e}")
            return None
    
    def create_webhook(self, 
                       namespace: str,
                       name: str,
                       url: str,
                       events: List[str],
                       secret: Optional[str] = None,
                       active: bool = True) -> bool:
        """Create a webhook for a GitLab repository.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            url: Webhook URL
            events: List of events to trigger the webhook
            secret: Optional webhook secret for security
            active: Whether the webhook is active
            
        Returns:
            True if successful, False otherwise.
        """
        try:
            client = self._get_client()
            project_path = f"{namespace}/{name}"
            
            # Convert events to GitLab webhook event names
            gitlab_events = []
            for event in events:
                if event == "push":
                    gitlab_events.append("push_events")
                elif event == "merge_request":
                    gitlab_events.append("merge_requests_events")
                elif event == "issue":
                    gitlab_events.append("issues_events")
                elif event == "note":
                    gitlab_events.append("note_events")
                elif event == "pipeline":
                    gitlab_events.append("pipeline_events")
                elif event == "wiki":
                    gitlab_events.append("wiki_page_events")
            
            data = {
                "url": url,
                "active": active
            }
            
            # Set event flags
            for event in gitlab_events:
                data[event] = True
            
            if secret:
                data["token"] = secret
            
            response = client.post(f"{self.api_url}/projects/{project_path}/hooks", json=data)
            
            return response.status_code == 201
            
        except Exception as e:
            logger.error(f"Error creating webhook: {e}")
            return False
    
    def _parse_repository_info(self, data: Dict[str, Any]) -> RepositoryInfo:
        """Parse GitLab repository data into RepositoryInfo."""
        return RepositoryInfo(
            id=str(data["id"]),
            name=data["name"],
            namespace=data["namespace"]["path"] if data.get("namespace") else "",
            full_name=data["path_with_namespace"],
            description=data.get("description"),
            visibility=data.get("visibility", "private"),
            url=data["web_url"],
            ssh_url=data.get("ssh_url_to_repo"),
            http_url=data.get("http_url_to_repo"),
            created_at=data.get("created_at", ""),
            updated_at=data.get("last_activity_at", ""),
            default_branch=data.get("default_branch", "main"),
            topics=data.get("topics", []),
            language=data.get("language"),
            stars_count=data.get("star_count", 0),
            forks_count=data.get("forks_count", 0),
            open_issues_count=data.get("open_issues_count", 0),
            archived=data.get("archived", False),
            disabled=data.get("disabled", False)
        )
    
    def _parse_user_info(self, data: Dict[str, Any]) -> UserInfo:
        """Parse GitLab user data into UserInfo."""
        return UserInfo(
            id=str(data["id"]),
            username=data["username"],
            name=data.get("name"),
            email=data.get("email"),
            avatar_url=data.get("avatar_url"),
            bio=data.get("bio"),
            location=data.get("location"),
            company=data.get("organization"),
            website=data.get("website_url"),
            created_at=data.get("created_at", ""),
            updated_at=data.get("updated_at", "")
        )
    
    def _parse_merge_request_info(self, data: Dict[str, Any]) -> MergeRequestInfo:
        """Parse GitLab merge request data into MergeRequestInfo."""
        return MergeRequestInfo(
            id=str(data["id"]),
            title=data["title"],
            description=data.get("description"),
            state=data["state"],
            author=self._parse_user_info(data["author"]),
            assignees=[self._parse_user_info(assignee) for assignee in data.get("assignees", [])],
            reviewers=[self._parse_user_info(reviewer) for reviewer in data.get("reviewers", [])],
            source_branch=data["source_branch"],
            target_branch=data["target_branch"],
            created_at=data.get("created_at", ""),
            updated_at=data.get("updated_at", ""),
            merged_at=data.get("merged_at"),
            closed_at=data.get("closed_at"),
            labels=data.get("labels", []),
            milestone=data.get("milestone", {}).get("title") if data.get("milestone") else None,
            web_url=data["web_url"]
        )
    
    def _parse_issue_info(self, data: Dict[str, Any]) -> IssueInfo:
        """Parse GitLab issue data into IssueInfo."""
        return IssueInfo(
            id=str(data["id"]),
            title=data["title"],
            description=data.get("description"),
            state=data["state"],
            author=self._parse_user_info(data["author"]),
            assignees=[self._parse_user_info(assignee) for assignee in data.get("assignees", [])],
            labels=data.get("labels", []),
            milestone=data.get("milestone", {}).get("title") if data.get("milestone") else None,
            created_at=data.get("created_at", ""),
            updated_at=data.get("updated_at", ""),
            closed_at=data.get("closed_at"),
            web_url=data["web_url"]
        )
    
    def _get_user_ids(self, project_path: str, usernames: List[str]) -> List[int]:
        """Get user IDs from usernames for a project."""
        try:
            client = self._get_client()
            user_ids = []
            
            for username in usernames:
                response = client.get(f"{self.api_url}/users?username={username}")
                if response.status_code == 200:
                    users = response.json()
                    if users:
                        user_ids.append(users[0]["id"])
            
            return user_ids
            
        except Exception as e:
            logger.error(f"Error getting user IDs: {e}")
            return []
    
    def _get_milestone_id(self, project_path: str, milestone_name: str) -> Optional[int]:
        """Get milestone ID from name for a project."""
        try:
            client = self._get_client()
            response = client.get(f"{self.api_url}/projects/{project_path}/milestones?search={milestone_name}")
            
            if response.status_code == 200:
                milestones = response.json()
                if milestones:
                    return milestones[0]["id"]
            
            return None
            
        except Exception as e:
            logger.error(f"Error getting milestone ID: {e}")
            return None
    
    def __del__(self):
        """Clean up HTTP client."""
        if self._client:
            self._client.close()
