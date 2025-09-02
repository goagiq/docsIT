"""
CLI commands for team collaboration features.
"""

import click
from typing import Optional
from uuid import UUID

from ..collaboration.collaboration_manager import CollaborationManager
from ..collaboration.models import UserRole


@click.group()
def collaboration():
    """Team collaboration commands."""
    pass


@collaboration.group()
def users():
    """User management commands."""
    pass


@users.command()
@click.option('--username', required=True, help='Username for the new user')
@click.option('--email', required=True, help='Email address for the new user')
@click.option('--full-name', required=True, help='Full name of the user')
@click.option('--role', type=click.Choice(['admin', 'manager', 'developer', 'viewer']), 
              default='developer', help='User role')
def create(username: str, email: str, full_name: str, role: str):
    """Create a new user."""
    try:
        manager = CollaborationManager()
        user_role = UserRole(role)
        user = manager.create_user(username, email, full_name, user_role)
        
        click.echo(f"✅ User '{username}' created successfully!")
        click.echo(f"   ID: {user.id}")
        click.echo(f"   Role: {user.role.value}")
        click.echo(f"   Email: {user.email}")
        
    except Exception as e:
        click.echo(f"❌ Error creating user: {e}", err=True)


@users.command()
def list():
    """List all users."""
    try:
        manager = CollaborationManager()
        users = manager.list_users()
        
        if not users:
            click.echo("No users found.")
            return
        
        click.echo("📋 Users:")
        for user in users:
            status = "🟢 Active" if user.is_active else "🔴 Inactive"
            click.echo(f"   {user.username} ({user.full_name}) - {user.role.value} - {status}")
            
    except Exception as e:
        click.echo(f"❌ Error listing users: {e}", err=True)


@collaboration.group()
def teams():
    """Team management commands."""
    pass


@teams.command()
@click.option('--name', required=True, help='Team name')
@click.option('--description', required=True, help='Team description')
@click.option('--owner', required=True, help='Username of team owner')
def create(name: str, description: str, owner: str):
    """Create a new team."""
    try:
        manager = CollaborationManager()
        team = manager.create_team(name, description, owner)
        
        if team:
            click.echo(f"✅ Team '{name}' created successfully!")
            click.echo(f"   ID: {team.id}")
            click.echo(f"   Owner: {owner}")
        else:
            click.echo(f"❌ Error: Owner '{owner}' not found.", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error creating team: {e}", err=True)


@teams.command()
@click.option('--team', required=True, help='Team name')
@click.option('--username', required=True, help='Username to add to team')
def add_member(team: str, username: str):
    """Add a user to a team."""
    try:
        manager = CollaborationManager()
        success = manager.add_user_to_team(team, username)
        
        if success:
            click.echo(f"✅ User '{username}' added to team '{team}' successfully!")
        else:
            click.echo(f"❌ Error: Could not add user '{username}' to team '{team}'.", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error adding team member: {e}", err=True)


@teams.command()
def list():
    """List all teams."""
    try:
        manager = CollaborationManager()
        teams = manager.list_teams()
        
        if not teams:
            click.echo("No teams found.")
            return
        
        click.echo("📋 Teams:")
        for team in teams:
            click.echo(f"   {team.name} - {team.description}")
            click.echo(f"     Members: {len(team.members)}")
            
    except Exception as e:
        click.echo(f"❌ Error listing teams: {e}", err=True)


@collaboration.group()
def workspaces():
    """Workspace management commands."""
    pass


@workspaces.command()
@click.option('--name', required=True, help='Workspace name')
@click.option('--description', required=True, help='Workspace description')
@click.option('--project-path', required=True, help='Path to the project')
@click.option('--owner', required=True, help='Username of workspace owner')
@click.option('--team', help='Team name to link workspace to')
def create(name: str, description: str, project_path: str, owner: str, team: Optional[str]):
    """Create a new workspace."""
    try:
        manager = CollaborationManager()
        workspace = manager.create_workspace(name, description, project_path, owner, team)
        
        if workspace:
            click.echo(f"✅ Workspace '{name}' created successfully!")
            click.echo(f"   ID: {workspace.id}")
            click.echo(f"   Project Path: {workspace.project_path}")
            click.echo(f"   Owner: {owner}")
            if team:
                click.echo(f"   Team: {team}")
        else:
            click.echo(f"❌ Error: Owner '{owner}' not found.", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error creating workspace: {e}", err=True)


@workspaces.command()
@click.option('--workspace', required=True, help='Workspace name')
@click.option('--username', required=True, help='Username to add to workspace')
def add_member(workspace: str, username: str):
    """Add a user to a workspace."""
    try:
        manager = CollaborationManager()
        success = manager.add_user_to_workspace(workspace, username)
        
        if success:
            click.echo(f"✅ User '{username}' added to workspace '{workspace}' successfully!")
        else:
            click.echo(f"❌ Error: Could not add user '{username}' to workspace '{workspace}'.", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error adding workspace member: {e}", err=True)


@workspaces.command()
def list():
    """List all workspaces."""
    try:
        manager = CollaborationManager()
        workspaces = manager.list_workspaces()
        
        if not workspaces:
            click.echo("No workspaces found.")
            return
        
        click.echo("📋 Workspaces:")
        for workspace in workspaces:
            click.echo(f"   {workspace.name} - {workspace.description}")
            click.echo(f"     Project: {workspace.project_path}")
            click.echo(f"     Members: {len(workspace.members)}")
            
    except Exception as e:
        click.echo(f"❌ Error listing workspaces: {e}", err=True)


@collaboration.group()
def tasks():
    """Task management commands."""
    pass


@tasks.command()
@click.option('--title', required=True, help='Task title')
@click.option('--description', required=True, help='Task description')
@click.option('--workspace', required=True, help='Workspace name')
@click.option('--created-by', required=True, help='Username of task creator')
@click.option('--assigned-to', help='Username to assign task to')
@click.option('--priority', type=click.Choice(['low', 'medium', 'high', 'critical']), 
              default='medium', help='Task priority')
def create(title: str, description: str, workspace: str, created_by: str, 
          assigned_to: Optional[str], priority: str):
    """Create a new task."""
    try:
        manager = CollaborationManager()
        task = manager.create_task(title, description, created_by, workspace, assigned_to, priority)
        
        if task:
            click.echo(f"✅ Task '{title}' created successfully!")
            click.echo(f"   ID: {task.id}")
            click.echo(f"   Workspace: {workspace}")
            click.echo(f"   Priority: {task.priority}")
            if assigned_to:
                click.echo(f"   Assigned to: {assigned_to}")
        else:
            click.echo(f"❌ Error: Could not create task.", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error creating task: {e}", err=True)


@tasks.command()
@click.option('--task-id', required=True, help='Task ID')
@click.option('--username', required=True, help='Username to assign task to')
def assign(task_id: str, username: str):
    """Assign a task to a user."""
    try:
        manager = CollaborationManager()
        task_uuid = UUID(task_id)
        success = manager.assign_task(task_uuid, username)
        
        if success:
            click.echo(f"✅ Task {task_id} assigned to '{username}' successfully!")
        else:
            click.echo(f"❌ Error: Could not assign task {task_id} to '{username}'.", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error assigning task: {e}", err=True)


@tasks.command()
@click.option('--workspace', required=True, help='Workspace name')
def list(workspace: str):
    """List tasks in a workspace."""
    try:
        manager = CollaborationManager()
        tasks = manager.get_workspace_tasks(workspace)
        
        if not tasks:
            click.echo(f"No tasks found in workspace '{workspace}'.")
            return
        
        click.echo(f"📋 Tasks in workspace '{workspace}':")
        for task in tasks:
            status_emoji = {
                "open": "🔴",
                "in_progress": "🟡", 
                "completed": "🟢",
                "cancelled": "⚫"
            }.get(task.status, "❓")
            
            assignee = f" (assigned to: {task.assigned_to})" if task.assigned_to else ""
            click.echo(f"   {status_emoji} {task.title} - {task.priority} priority{assignee}")
            
    except Exception as e:
        click.echo(f"❌ Error listing tasks: {e}", err=True)


@collaboration.group()
def comments():
    """Comment management commands."""
    pass


@comments.command()
@click.option('--content', required=True, help='Comment content')
@click.option('--workspace', required=True, help='Workspace name')
@click.option('--author', required=True, help='Username of comment author')
@click.option('--parent-id', help='Parent comment ID for replies')
def create(content: str, workspace: str, author: str, parent_id: Optional[str]):
    """Create a new comment."""
    try:
        manager = CollaborationManager()
        parent_uuid = UUID(parent_id) if parent_id else None
        comment = manager.create_comment(content, author, workspace, parent_uuid)
        
        if comment:
            click.echo(f"✅ Comment created successfully!")
            click.echo(f"   ID: {comment.id}")
            click.echo(f"   Workspace: {workspace}")
            click.echo(f"   Author: {author}")
        else:
            click.echo(f"❌ Error: Could not create comment.", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error creating comment: {e}", err=True)


@comments.command()
@click.option('--workspace', required=True, help='Workspace name')
def list(workspace: str):
    """List comments in a workspace."""
    try:
        manager = CollaborationManager()
        comments = manager.get_workspace_comments(workspace)
        
        if not comments:
            click.echo(f"No comments found in workspace '{workspace}'.")
            return
        
        click.echo(f"💬 Comments in workspace '{workspace}':")
        for comment in comments:
            resolved = "✅" if comment.is_resolved else "❌"
            click.echo(f"   {resolved} {comment.content[:50]}...")
            click.echo(f"     By: {comment.author_id} at {comment.created_at}")
            
    except Exception as e:
        click.echo(f"❌ Error listing comments: {e}", err=True)


@collaboration.group()
def analytics():
    """Team analytics and insights commands."""
    pass


@analytics.command()
@click.option('--team', required=True, help='Team name')
def team_performance(team: str):
    """Get performance metrics for a team."""
    try:
        manager = CollaborationManager()
        metrics = manager.get_team_performance(team)
        
        if metrics:
            click.echo(f"📊 Team Performance: {team}")
            click.echo(f"   Members: {metrics['total_members']}")
            click.echo(f"   Workspaces: {metrics['total_workspaces']}")
            click.echo(f"   Total Tasks: {metrics['total_tasks']}")
            click.echo(f"   Completed Tasks: {metrics['completed_tasks']}")
            click.echo(f"   Completion Rate: {metrics['completion_rate']}%")
            click.echo(f"   Total Comments: {metrics['total_comments']}")
            click.echo(f"   Avg Tasks per Workspace: {metrics['avg_tasks_per_workspace']}")
        else:
            click.echo(f"❌ Team '{team}' not found.", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error getting team performance: {e}", err=True)


@analytics.command()
@click.option('--workspace', required=True, help='Workspace name')
def workspace_insights(workspace: str):
    """Get insights for a specific workspace."""
    try:
        manager = CollaborationManager()
        insights = manager.get_workspace_insights(workspace)
        
        if insights:
            click.echo(f"📊 Workspace Insights: {workspace}")
            click.echo(f"   Members: {insights['total_members']}")
            click.echo(f"   Total Comments: {insights['total_comments']}")
            click.echo(f"   Unresolved Comments: {insights['unresolved_comments']}")
            click.echo(f"   Comment Resolution Rate: {insights['comment_resolution_rate']}%")
            
            task_stats = insights['task_statistics']
            click.echo(f"   Task Statistics:")
            click.echo(f"     Total: {task_stats['total_tasks']}")
            click.echo(f"     Completed: {task_stats['completed_tasks']}")
            click.echo(f"     In Progress: {task_stats['in_progress_tasks']}")
            click.echo(f"     Open: {task_stats['open_tasks']}")
            click.echo(f"     Overdue: {task_stats['overdue_tasks']}")
            click.echo(f"     Completion Rate: {task_stats['completion_rate']}%")
        else:
            click.echo(f"❌ Workspace '{workspace}' not found.", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error getting workspace insights: {e}", err=True)


@analytics.command()
@click.option('--days', default=30, help='Number of days to analyze')
def audit_summary(days: int):
    """Get audit summary for recent activity."""
    try:
        manager = CollaborationManager()
        summary = manager.get_audit_summary(days)
        
        if summary:
            click.echo(f"📊 Audit Summary (Last {days} days):")
            click.echo(f"   Total Actions: {summary['total_actions']}")
            
            click.echo(f"   Action Breakdown:")
            for action, count in summary['action_breakdown'].items():
                click.echo(f"     {action}: {count}")
                
            click.echo(f"   Resource Breakdown:")
            for resource, count in summary['resource_breakdown'].items():
                click.echo(f"     {resource}: {count}")
        else:
            click.echo("No audit data found.")
            
    except Exception as e:
        click.echo(f"❌ Error getting audit summary: {e}", err=True)
