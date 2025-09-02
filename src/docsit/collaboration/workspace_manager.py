"""
Workspace management system for collaborative project spaces.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from uuid import UUID

from .models import Workspace, User, Team


class WorkspaceManager:
    """Manages collaborative project workspaces."""
    
    def __init__(self, data_dir: str = ".docsit"):
        """Initialize the workspace manager."""
        self.data_dir = Path(data_dir)
        self.workspaces_file = self.data_dir / "workspaces.json"
        self.workspaces: Dict[str, Workspace] = {}
        self._load_workspaces()
    
    def _load_workspaces(self) -> None:
        """Load workspaces from storage."""
        if self.workspaces_file.exists():
            try:
                with open(self.workspaces_file, 'r') as f:
                    data = json.load(f)
                    for ws_name, ws_data in data.items():
                        workspace = self._deserialize_workspace(ws_data)
                        self.workspaces[ws_name] = workspace
            except Exception as e:
                print(f"Warning: Could not load workspaces: {e}")
    
    def _save_workspaces(self) -> None:
        """Save workspaces to storage."""
        self.data_dir.mkdir(exist_ok=True)
        data = {}
        for ws_name, workspace in self.workspaces.items():
            data[ws_name] = self._serialize_workspace(workspace)
        
        with open(self.workspaces_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _serialize_workspace(self, workspace: Workspace) -> dict:
        """Serialize workspace to dictionary."""
        return {
            "id": str(workspace.id),
            "name": workspace.name,
            "description": workspace.description,
            "project_path": workspace.project_path,
            "team_id": str(workspace.team_id) if workspace.team_id else None,
            "members": [str(member_id) for member_id in workspace.members],
            "owner_id": str(workspace.owner_id),
            "created_at": workspace.created_at.isoformat(),
            "updated_at": workspace.updated_at.isoformat(),
            "is_active": workspace.is_active
        }
    
    def _deserialize_workspace(self, data: dict) -> Workspace:
        """Deserialize workspace from dictionary."""
        workspace = Workspace()
        workspace.id = UUID(data["id"])
        workspace.name = data["name"]
        workspace.description = data["description"]
        workspace.project_path = data["project_path"]
        workspace.team_id = UUID(data["team_id"]) if data["team_id"] else None
        workspace.members = [UUID(member_id) for member_id in data["members"]]
        workspace.owner_id = UUID(data["owner_id"])
        workspace.created_at = datetime.fromisoformat(data["created_at"])
        workspace.updated_at = datetime.fromisoformat(data["updated_at"])
        workspace.is_active = data["is_active"]
        return workspace
    
    def create_workspace(self, name: str, description: str, 
                        project_path: str, owner_id: UUID,
                        team_id: Optional[UUID] = None) -> Workspace:
        """Create a new workspace."""
        if name in self.workspaces:
            raise ValueError(f"Workspace '{name}' already exists")
        
        workspace = Workspace()
        workspace.name = name
        workspace.description = description
        workspace.project_path = project_path
        workspace.owner_id = owner_id
        workspace.team_id = team_id
        workspace.members = [owner_id]  # Owner is automatically a member
        
        self.workspaces[name] = workspace
        self._save_workspaces()
        return workspace
    
    def get_workspace(self, name: str) -> Optional[Workspace]:
        """Get workspace by name."""
        return self.workspaces.get(name)
    
    def get_workspace_by_id(self, workspace_id: UUID) -> Optional[Workspace]:
        """Get workspace by ID."""
        for workspace in self.workspaces.values():
            if workspace.id == workspace_id:
                return workspace
        return None
    
    def get_workspace_by_path(self, project_path: str) -> Optional[Workspace]:
        """Get workspace by project path."""
        for workspace in self.workspaces.values():
            if workspace.project_path == project_path:
                return workspace
        return None
    
    def update_workspace(self, name: str, **kwargs) -> Optional[Workspace]:
        """Update workspace information."""
        workspace = self.get_workspace(name)
        if not workspace:
            return None
        
        for key, value in kwargs.items():
            if hasattr(workspace, key):
                setattr(workspace, key, value)
        
        workspace.updated_at = datetime.utcnow()
        self._save_workspaces()
        return workspace
    
    def delete_workspace(self, name: str) -> bool:
        """Delete a workspace."""
        if name in self.workspaces:
            del self.workspaces[name]
            self._save_workspaces()
            return True
        return False
    
    def list_workspaces(self) -> List[Workspace]:
        """List all workspaces."""
        return list(self.workspaces.values())
    
    def add_member(self, workspace_name: str, user_id: UUID) -> bool:
        """Add a user to a workspace."""
        workspace = self.get_workspace(workspace_name)
        if not workspace:
            return False
        
        if user_id not in workspace.members:
            workspace.members.append(user_id)
            workspace.updated_at = datetime.utcnow()
            self._save_workspaces()
            return True
        return False
    
    def remove_member(self, workspace_name: str, user_id: UUID) -> bool:
        """Remove a user from a workspace."""
        workspace = self.get_workspace(workspace_name)
        if not workspace:
            return False
        
        if user_id in workspace.members and user_id != workspace.owner_id:
            workspace.members.remove(user_id)
            workspace.updated_at = datetime.utcnow()
            self._save_workspaces()
            return True
        return False
    
    def is_member(self, workspace_name: str, user_id: UUID) -> bool:
        """Check if a user is a member of a workspace."""
        workspace = self.get_workspace(workspace_name)
        if not workspace:
            return False
        return user_id in workspace.members
    
    def is_owner(self, workspace_name: str, user_id: UUID) -> bool:
        """Check if a user is the owner of a workspace."""
        workspace = self.get_workspace(workspace_name)
        if not workspace:
            return False
        return user_id == workspace.owner_id
    
    def get_user_workspaces(self, user_id: UUID) -> List[Workspace]:
        """Get all workspaces a user has access to."""
        user_workspaces = []
        for workspace in self.workspaces.values():
            if user_id in workspace.members:
                user_workspaces.append(workspace)
        return user_workspaces
    
    def transfer_ownership(self, workspace_name: str, 
                          new_owner_id: UUID) -> bool:
        """Transfer workspace ownership to another user."""
        workspace = self.get_workspace(workspace_name)
        if not workspace:
            return False
        
        if new_owner_id not in workspace.members:
            return False
        
        workspace.owner_id = new_owner_id
        workspace.updated_at = datetime.utcnow()
        self._save_workspaces()
        return True
    
    def link_to_team(self, workspace_name: str, team_id: UUID) -> bool:
        """Link a workspace to a team."""
        workspace = self.get_workspace(workspace_name)
        if not workspace:
            return False
        
        workspace.team_id = team_id
        workspace.updated_at = datetime.utcnow()
        self._save_workspaces()
        return True
    
    def unlink_from_team(self, workspace_name: str) -> bool:
        """Unlink a workspace from its team."""
        workspace = self.get_workspace(workspace_name)
        if not workspace:
            return False
        
        workspace.team_id = None
        workspace.updated_at = datetime.utcnow()
        self._save_workspaces()
        return True
