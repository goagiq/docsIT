"""
docsIT Collaboration Module

This module provides team collaboration features including user management,
role-based access control, project sharing, and collaborative workflows.
"""

from .models import User, Role, Permission, ProjectMember, ProjectInvitation
from .auth import AuthManager, JWTManager, PasswordManager
from .permissions import PermissionManager, RoleManager
from .projects import ProjectCollaborationManager
from .workflows import WorkflowManager, TaskAssignment, ReviewProcess
from .notifications import NotificationManager, NotificationChannel
from .manager import CollaborationManager

__all__ = [
    'User',
    'Role', 
    'Permission',
    'ProjectMember',
    'ProjectInvitation',
    'AuthManager',
    'JWTManager',
    'PasswordManager',
    'PermissionManager',
    'RoleManager',
    'ProjectCollaborationManager',
    'WorkflowManager',
    'TaskAssignment',
    'ReviewProcess',
    'NotificationManager',
    'NotificationChannel',
    'CollaborationManager'
]
