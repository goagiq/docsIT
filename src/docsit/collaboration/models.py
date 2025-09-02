"""
Data models for team collaboration features.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional, Set
from uuid import UUID, uuid4


class UserRole(Enum):
    """User roles in the system."""
    ADMIN = "admin"
    MANAGER = "manager"
    DEVELOPER = "developer"
    VIEWER = "viewer"


class Permission(Enum):
    """System permissions."""
    READ_PROJECTS = "read_projects"
    WRITE_PROJECTS = "write_projects"
    DELETE_PROJECTS = "delete_projects"
    READ_ANALYTICS = "read_analytics"
    WRITE_ANALYTICS = "write_analytics"
    MANAGE_USERS = "manage_users"
    MANAGE_TEAMS = "manage_teams"
    MANAGE_WORKSPACES = "manage_workspaces"


@dataclass
class User:
    """User model for team collaboration."""
    id: UUID = field(default_factory=uuid4)
    username: str = ""
    email: str = ""
    full_name: str = ""
    role: UserRole = UserRole.DEVELOPER
    permissions: Set[Permission] = field(default_factory=set)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None
    is_active: bool = True
    
    def has_permission(self, permission: Permission) -> bool:
        """Check if user has a specific permission."""
        return permission in self.permissions or self.role == UserRole.ADMIN


@dataclass
class Team:
    """Team model for organizing users."""
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    description: str = ""
    members: List[UUID] = field(default_factory=list)  # User IDs
    owner_id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True


@dataclass
class Workspace:
    """Workspace model for collaborative project spaces."""
    id: UUID = field(default_factory=uuid4)
    name: str = ""
    description: str = ""
    project_path: str = ""
    team_id: Optional[UUID] = None
    members: List[UUID] = field(default_factory=list)  # User IDs
    owner_id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True


@dataclass
class Comment:
    """Comment model for discussing findings and recommendations."""
    id: UUID = field(default_factory=uuid4)
    content: str = ""
    author_id: UUID = field(default_factory=uuid4)
    workspace_id: UUID = field(default_factory=uuid4)
    parent_id: Optional[UUID] = None  # For threaded comments
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_resolved: bool = False


@dataclass
class Task:
    """Task model for assigning improvement tasks."""
    id: UUID = field(default_factory=uuid4)
    title: str = ""
    description: str = ""
    assigned_to: Optional[UUID] = None  # User ID
    created_by: UUID = field(default_factory=uuid4)
    workspace_id: UUID = field(default_factory=uuid4)
    priority: str = "medium"  # low, medium, high, critical
    status: str = "open"  # open, in_progress, completed, cancelled
    due_date: Optional[datetime] = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class AuditLog:
    """Audit log entry for tracking user actions."""
    id: UUID = field(default_factory=uuid4)
    user_id: UUID = field(default_factory=uuid4)
    action: str = ""
    resource_type: str = ""
    resource_id: Optional[UUID] = None
    details: Dict[str, str] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.utcnow)
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
