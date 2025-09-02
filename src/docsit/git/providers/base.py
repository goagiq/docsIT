"""
Base Git provider class for docsIT.

This module defines the abstract base class that all Git providers
must implement.
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, List
from pathlib import Path
from dataclasses import dataclass


@dataclass
class RepositoryInfo:
    """Repository information from a Git provider."""
    
    id: str
    name: str
    namespace: str
    full_name: str
    description: Optional[str]
    visibility: str
    url: str
    ssh_url: Optional[str]
    http_url: str
    created_at: str
    updated_at: str
    default_branch: str
    topics: List[str]
    language: Optional[str]
    stars_count: int
    forks_count: int
    open_issues_count: int
    archived: bool
    disabled: bool


@dataclass
class UserInfo:
    """User information from a Git provider."""
    
    id: str
    username: str
    name: Optional[str]
    email: Optional[str]
    avatar_url: Optional[str]
    bio: Optional[str]
    location: Optional[str]
    company: Optional[str]
    website: Optional[str]
    created_at: str
    updated_at: str


@dataclass
class MergeRequestInfo:
    """Merge request information from a Git provider."""
    
    id: str
    title: str
    description: Optional[str]
    state: str
    author: UserInfo
    assignees: List[UserInfo]
    reviewers: List[UserInfo]
    source_branch: str
    target_branch: str
    created_at: str
    updated_at: str
    merged_at: Optional[str]
    closed_at: Optional[str]
    labels: List[str]
    milestone: Optional[str]
    web_url: str


@dataclass
class IssueInfo:
    """Issue information from a Git provider."""
    
    id: str
    title: str
    description: Optional[str]
    state: str
    author: UserInfo
    assignees: List[UserInfo]
    labels: List[str]
    milestone: Optional[str]
    created_at: str
    updated_at: str
    closed_at: Optional[str]
    web_url: str


class BaseGitProvider(ABC):
    """Abstract base class for Git providers."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize the provider with configuration.
        
        Args:
            config: Provider-specific configuration dictionary.
        """
        self.config = config
        self._authenticated = False
    
    @abstractmethod
    def authenticate(self) -> bool:
        """Authenticate with the Git provider.
        
        Returns:
            True if authentication successful, False otherwise.
        """
        pass
    
    @abstractmethod
    def get_repository(self, namespace: str, name: str) -> Optional[RepositoryInfo]:
        """Get repository information.
        
        Args:
            namespace: Repository namespace/owner
            name: Repository name
            
        Returns:
            RepositoryInfo object or None if not found.
        """
        pass
    
    @abstractmethod
    def list_repositories(self, 
                         namespace: Optional[str] = None,
                         visibility: Optional[str] = None,
                         search: Optional[str] = None,
                         page: int = 1,
                         per_page: int = 20) -> List[RepositoryInfo]:
        """List repositories.
        
        Args:
            namespace: Optional namespace to filter by
            visibility: Optional visibility filter (public, private, internal)
            search: Optional search term
            page: Page number for pagination
            per_page: Number of repositories per page
            
        Returns:
            List of RepositoryInfo objects.
        """
        pass
    
    @abstractmethod
    def get_user(self, username: Optional[str] = None) -> Optional[UserInfo]:
        """Get user information.
        
        Args:
            username: Username to get info for. If None, get current user.
            
        Returns:
            UserInfo object or None if not found.
        """
        pass
    
    @abstractmethod
    def list_merge_requests(self, 
                           namespace: str,
                           name: str,
                           state: Optional[str] = None,
                           author: Optional[str] = None,
                           labels: Optional[List[str]] = None,
                           page: int = 1,
                           per_page: int = 20) -> List[MergeRequestInfo]:
        """List merge requests for a repository.
        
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
        pass
    
    @abstractmethod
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
        """List issues for a repository.
        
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
        pass
    
    @abstractmethod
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
        """Create a new merge request.
        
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
        pass
    
    @abstractmethod
    def create_issue(self, 
                     namespace: str,
                     name: str,
                     title: str,
                     description: str,
                     assignees: Optional[List[str]] = None,
                     labels: Optional[List[str]] = None,
                     milestone: Optional[str] = None) -> Optional[IssueInfo]:
        """Create a new issue.
        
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
        pass
    
    @abstractmethod
    def get_file_content(self, 
                         namespace: str,
                         name: str,
                         file_path: str,
                         ref: Optional[str] = None) -> Optional[str]:
        """Get the content of a file from a repository.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            file_path: Path to the file in the repository
            ref: Optional Git reference (branch, tag, commit). Defaults to default branch.
            
        Returns:
            File content as string or None if not found.
        """
        pass
    
    @abstractmethod
    def create_or_update_file(self, 
                             namespace: str,
                             name: str,
                             file_path: str,
                             content: str,
                             message: str,
                             branch: Optional[str] = None,
                             author_name: Optional[str] = None,
                             author_email: Optional[str] = None) -> bool:
        """Create or update a file in a repository.
        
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
        pass
    
    @abstractmethod
    def delete_file(self, 
                    namespace: str,
                    name: str,
                    file_path: str,
                    message: str,
                    branch: Optional[str] = None,
                    author_name: Optional[str] = None,
                    author_email: Optional[str] = None) -> bool:
        """Delete a file from a repository.
        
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
        pass
    
    @abstractmethod
    def get_webhook_url(self, namespace: str, name: str) -> Optional[str]:
        """Get the webhook URL for a repository.
        
        Args:
            namespace: Repository namespace
            name: Repository name
            
        Returns:
            Webhook URL or None if not configured.
        """
        pass
    
    @abstractmethod
    def create_webhook(self, 
                       namespace: str,
                       name: str,
                       url: str,
                       events: List[str],
                       secret: Optional[str] = None,
                       active: bool = True) -> bool:
        """Create a webhook for a repository.
        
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
        pass
    
    def is_authenticated(self) -> bool:
        """Check if the provider is authenticated.
        
        Returns:
            True if authenticated, False otherwise.
        """
        return self._authenticated
    
    def get_provider_name(self) -> str:
        """Get the name of this provider.
        
        Returns:
            Provider name as string.
        """
        return self.__class__.__name__.lower().replace('provider', '')
    
    def get_config_value(self, key: str, default: Any = None) -> Any:
        """Get a configuration value.
        
        Args:
            key: Configuration key
            default: Default value if key not found
            
        Returns:
            Configuration value or default.
        """
        return self.config.get(key, default)
