#!/usr/bin/env python3
"""
Test script for team collaboration features.
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from docsit.collaboration.collaboration_manager import CollaborationManager
from docsit.collaboration.models import UserRole


def test_collaboration_features():
    """Test the collaboration features."""
    print("🚀 Testing Team Collaboration Features")
    print("=" * 50)
    
    try:
        # Initialize collaboration manager
        manager = CollaborationManager()
        print("✅ Collaboration manager initialized")
        
        # Test user creation
        print("\n👥 Testing User Management:")
        user1 = manager.create_user("alice", "alice@example.com", "Alice Developer", UserRole.DEVELOPER)
        user2 = manager.create_user("bob", "bob@example.com", "Bob Manager", UserRole.MANAGER)
        user3 = manager.create_user("charlie", "charlie@example.com", "Charlie Admin", UserRole.ADMIN)
        print(f"   Created users: {user1.username}, {user2.username}, {user3.username}")
        
        # Test team creation
        print("\n👥 Testing Team Management:")
        team = manager.create_team("backend-team", "Backend Development Team", "bob")
        print(f"   Created team: {team.name}")
        
        # Add users to team
        manager.add_user_to_team("backend-team", "alice")
        manager.add_user_to_team("backend-team", "charlie")
        print("   Added users to team")
        
        # Test workspace creation
        print("\n🏢 Testing Workspace Management:")
        workspace = manager.create_workspace(
            "api-project", 
            "API Documentation Project", 
            "/path/to/api/project", 
            "bob", 
            "backend-team"
        )
        print(f"   Created workspace: {workspace.name}")
        
        # Add users to workspace
        manager.add_user_to_workspace("api-project", "alice")
        manager.add_user_to_workspace("api-project", "charlie")
        print("   Added users to workspace")
        
        # Test task creation
        print("\n📋 Testing Task Management:")
        task1 = manager.create_task(
            "Update API documentation", 
            "Update the API documentation with new endpoints", 
            "bob", 
            "api-project", 
            "alice", 
            "high"
        )
        task2 = manager.create_task(
            "Review code quality", 
            "Review the code quality and suggest improvements", 
            "bob", 
            "api-project", 
            "charlie", 
            "medium"
        )
        print(f"   Created tasks: {task1.title}, {task2.title}")
        
        # Test comment creation
        print("\n💬 Testing Comment Management:")
        comment1 = manager.create_comment(
            "This task looks good, I'll start working on it tomorrow.", 
            "alice", 
            "api-project"
        )
        comment2 = manager.create_comment(
            "Great! Let me know if you need any clarification.", 
            "bob", 
            "api-project", 
            str(comment1.id)
        )
        print("   Created comments and replies")
        
        # Test analytics
        print("\n📊 Testing Analytics:")
        team_perf = manager.get_team_performance("backend-team")
        workspace_insights = manager.get_workspace_insights("api-project")
        
        print(f"   Team Performance:")
        print(f"     Members: {team_perf['total_members']}")
        print(f"     Workspaces: {team_perf['total_workspaces']}")
        print(f"     Total Tasks: {team_perf['total_tasks']}")
        print(f"     Completion Rate: {team_perf['completion_rate']}%")
        
        print(f"   Workspace Insights:")
        print(f"     Members: {workspace_insights['total_members']}")
        print(f"     Total Tasks: {workspace_insights['task_statistics']['total_tasks']}")
        print(f"     Total Comments: {workspace_insights['total_comments']}")
        
        # Test listing
        print("\n📋 Testing List Operations:")
        users = manager.list_users()
        teams = manager.list_teams()
        workspaces = manager.list_workspaces()
        tasks = manager.get_workspace_tasks("api-project")
        comments = manager.get_workspace_comments("api-project")
        
        print(f"   Users: {len(users)}")
        print(f"   Teams: {len(teams)}")
        print(f"   Workspaces: {len(workspaces)}")
        print(f"   Tasks: {len(tasks)}")
        print(f"   Comments: {len(comments)}")
        
        print("\n✅ All collaboration features tested successfully!")
        
    except Exception as e:
        print(f"❌ Error testing collaboration features: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    test_collaboration_features()
