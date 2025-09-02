"""
Main collaboration manager that coordinates all team collaboration features.
"""

from typing import Dict, List, Optional
from uuid import UUID

from .models import User, Team, Workspace, Comment, Task, AuditLog, UserRole, Permission
from .user_manager import UserManager
from .team_manager import TeamManager
from .workspace_manager import WorkspaceManager
from .comment_manager import CommentManager
from .task_manager import TaskManager
from .audit_manager import AuditManager


class CollaborationManager:
    """Main manager for all collaboration features."""
    
    def __init__(self, data_dir: str = ".docsit"):
        """Initialize the collaboration manager."""
        self.user_manager = UserManager(data_dir)
        self.team_manager = TeamManager(data_dir)
        self.workspace_manager = WorkspaceManager(data_dir)
        self.comment_manager = CommentManager(data_dir)
        self.task_manager = TaskManager(data_dir)
        self.audit_manager = AuditManager(data_dir)
    
    # User Management
    def create_user(self, username: str, email: str, full_name: str,
                   role: UserRole = UserRole.DEVELOPER) -> User:
        """Create a new user."""
        user = self.user_manager.create_user(username, email, full_name, role)
        self.audit_manager.log_action(
            user_id=user.id,
            action="user_created",
            resource_type="user",
            resource_id=user.id,
            details={"username": username, "role": role.value}
        )
        return user
    
    def get_user(self, username: str) -> Optional[User]:
        """Get user by username."""
        return self.user_manager.get_user(username)
    
    def list_users(self) -> List[User]:
        """List all users."""
        return self.user_manager.list_users()
    
    # Team Management
    def create_team(self, name: str, description: str, owner_username: str) -> Optional[Team]:
        """Create a new team."""
        owner = self.user_manager.get_user(owner_username)
        if not owner:
            return None
        
        team = self.team_manager.create_team(name, description, owner.id)
        self.audit_manager.log_action(
            user_id=owner.id,
            action="team_created",
            resource_type="team",
            resource_id=team.id,
            details={"team_name": name}
        )
        return team
    
    def add_user_to_team(self, team_name: str, username: str) -> bool:
        """Add a user to a team."""
        user = self.user_manager.get_user(username)
        if not user:
            return False
        
        success = self.team_manager.add_member(team_name, user.id)
        if success:
            self.audit_manager.log_action(
                user_id=user.id,
                action="team_member_added",
                resource_type="team",
                details={"team_name": team_name, "username": username}
            )
        return success
    
    def list_teams(self) -> List[Team]:
        """List all teams."""
        return self.team_manager.list_teams()
    
    # Workspace Management
    def create_workspace(self, name: str, description: str, 
                        project_path: str, owner_username: str,
                        team_name: Optional[str] = None) -> Optional[Workspace]:
        """Create a new workspace."""
        owner = self.user_manager.get_user(owner_username)
        if not owner:
            return None
        
        team_id = None
        if team_name:
            team = self.team_manager.get_team(team_name)
            if team:
                team_id = team.id
        
        workspace = self.workspace_manager.create_workspace(
            name, description, project_path, owner.id, team_id
        )
        
        self.audit_manager.log_action(
            user_id=owner.id,
            action="workspace_created",
            resource_type="workspace",
            resource_id=workspace.id,
            details={"workspace_name": name, "project_path": project_path}
        )
        return workspace
    
    def add_user_to_workspace(self, workspace_name: str, username: str) -> bool:
        """Add a user to a workspace."""
        user = self.user_manager.get_user(username)
        if not user:
            return False
        
        success = self.workspace_manager.add_member(workspace_name, user.id)
        if success:
            self.audit_manager.log_action(
                user_id=user.id,
                action="workspace_member_added",
                resource_type="workspace",
                details={"workspace_name": workspace_name, "username": username}
            )
        return success
    
    def list_workspaces(self) -> List[Workspace]:
        """List all workspaces."""
        return self.workspace_manager.list_workspaces()
    
    def get_user_workspaces(self, username: str) -> List[Workspace]:
        """Get workspaces accessible to a user."""
        user = self.user_manager.get_user(username)
        if not user:
            return []
        return self.workspace_manager.get_user_workspaces(user.id)
    
    # Comment Management
    def create_comment(self, content: str, author_username: str,
                      workspace_name: str, parent_comment_id: Optional[UUID] = None) -> Optional[Comment]:
        """Create a new comment."""
        author = self.user_manager.get_user(author_username)
        if not author:
            return None
        
        workspace = self.workspace_manager.get_workspace(workspace_name)
        if not workspace:
            return None
        
        comment = self.comment_manager.create_comment(
            content, author.id, workspace.id, parent_comment_id
        )
        
        self.audit_manager.log_action(
            user_id=author.id,
            action="comment_created",
            resource_type="comment",
            resource_id=comment.id,
            details={"workspace_name": workspace_name}
        )
        return comment
    
    def get_workspace_comments(self, workspace_name: str) -> List[Comment]:
        """Get all comments for a workspace."""
        workspace = self.workspace_manager.get_workspace(workspace_name)
        if not workspace:
            return []
        return self.comment_manager.get_workspace_comments(workspace.id)
    
    # Task Management
    def create_task(self, title: str, description: str, 
                   created_by_username: str, workspace_name: str,
                   assigned_to_username: Optional[str] = None,
                   priority: str = "medium") -> Optional[Task]:
        """Create a new task."""
        creator = self.user_manager.get_user(created_by_username)
        if not creator:
            return None
        
        workspace = self.workspace_manager.get_workspace(workspace_name)
        if not workspace:
            return None
        
        assigned_to_id = None
        if assigned_to_username:
            assignee = self.user_manager.get_user(assigned_to_username)
            if assignee:
                assigned_to_id = assignee.id
        
        task = self.task_manager.create_task(
            title, description, creator.id, workspace.id, assigned_to_id, priority
        )
        
        self.audit_manager.log_action(
            user_id=creator.id,
            action="task_created",
            resource_type="task",
            resource_id=task.id,
            details={"workspace_name": workspace_name, "title": title}
        )
        return task
    
    def assign_task(self, task_id: UUID, username: str) -> bool:
        """Assign a task to a user."""
        user = self.user_manager.get_user(username)
        if not user:
            return False
        
        success = self.task_manager.assign_task(task_id, user.id)
        if success:
            self.audit_manager.log_action(
                user_id=user.id,
                action="task_assigned",
                resource_type="task",
                resource_id=task_id
            )
        return success
    
    def get_workspace_tasks(self, workspace_name: str) -> List[Task]:
        """Get all tasks for a workspace."""
        workspace = self.workspace_manager.get_workspace(workspace_name)
        if not workspace:
            return []
        return self.task_manager.get_workspace_tasks(workspace.id)
    
    def get_user_tasks(self, username: str) -> List[Task]:
        """Get all tasks assigned to a user."""
        user = self.user_manager.get_user(username)
        if not user:
            return []
        return self.task_manager.get_user_tasks(user.id)
    
    # Audit and Analytics
    def get_user_activity(self, username: str, limit: int = 50) -> List[AuditLog]:
        """Get recent activity for a user."""
        user = self.user_manager.get_user(username)
        if not user:
            return []
        return self.audit_manager.get_user_actions(user.id, limit)
    
    def get_workspace_activity(self, workspace_name: str, limit: int = 50) -> List[AuditLog]:
        """Get recent activity for a workspace."""
        workspace = self.workspace_manager.get_workspace(workspace_name)
        if not workspace:
            return []
        return self.audit_manager.get_resource_actions("workspace", workspace.id, limit)
    
    def get_audit_summary(self, days: int = 30) -> dict:
        """Get audit summary for the last N days."""
        return self.audit_manager.get_audit_summary(days)
    
    # Team Analytics
    def get_team_performance(self, team_name: str) -> dict:
        """Get performance metrics for a team."""
        team = self.team_manager.get_team(team_name)
        if not team:
            return {}
        
        # Get team workspaces
        team_workspaces = []
        for workspace in self.workspace_manager.list_workspaces():
            if workspace.team_id == team.id:
                team_workspaces.append(workspace)
        
        # Calculate metrics
        total_workspaces = len(team_workspaces)
        total_tasks = 0
        completed_tasks = 0
        total_comments = 0
        
        for workspace in team_workspaces:
            workspace_tasks = self.task_manager.get_workspace_tasks(workspace.name)
            total_tasks += len(workspace_tasks)
            completed_tasks += len([t for t in workspace_tasks if t.status == "completed"])
            
            workspace_comments = self.comment_manager.get_workspace_comments(workspace.name)
            total_comments += len(workspace_comments)
        
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        
        return {
            "team_name": team_name,
            "total_members": len(team.members),
            "total_workspaces": total_workspaces,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "completion_rate": round(completion_rate, 2),
            "total_comments": total_comments,
            "avg_tasks_per_workspace": round(total_tasks / total_workspaces, 2) if total_workspaces > 0 else 0
        }
    
    def get_workspace_insights(self, workspace_name: str) -> dict:
        """Get insights for a specific workspace."""
        workspace = self.workspace_manager.get_workspace(workspace_name)
        if not workspace:
            return {}
        
        tasks = self.task_manager.get_workspace_tasks(workspace_name)
        comments = self.comment_manager.get_workspace_comments(workspace_name)
        unresolved_comments = self.comment_manager.get_unresolved_comments(workspace.id)
        
        task_stats = self.task_manager.get_task_statistics(workspace.id)
        
        return {
            "workspace_name": workspace_name,
            "total_members": len(workspace.members),
            "task_statistics": task_stats,
            "total_comments": len(comments),
            "unresolved_comments": len(unresolved_comments),
            "comment_resolution_rate": round(
                (len(comments) - len(unresolved_comments)) / len(comments) * 100, 2
            ) if comments else 0
        }
