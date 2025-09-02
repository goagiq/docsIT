"""
Team management system for organizing users and managing team permissions.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from uuid import UUID

from .models import Team, User, UserRole, Permission


class TeamManager:
    """Manages teams and team membership."""
    
    def __init__(self, data_dir: str = ".docsit"):
        """Initialize the team manager."""
        self.data_dir = Path(data_dir)
        self.teams_file = self.data_dir / "teams.json"
        self.teams: Dict[str, Team] = {}
        self._load_teams()
    
    def _load_teams(self) -> None:
        """Load teams from storage."""
        if self.teams_file.exists():
            try:
                with open(self.teams_file, 'r') as f:
                    data = json.load(f)
                    for team_name, team_data in data.items():
                        team = self._deserialize_team(team_data)
                        self.teams[team_name] = team
            except Exception as e:
                print(f"Warning: Could not load teams: {e}")
    
    def _save_teams(self) -> None:
        """Save teams to storage."""
        self.data_dir.mkdir(exist_ok=True)
        data = {}
        for team_name, team in self.teams.items():
            data[team_name] = self._serialize_team(team)
        
        with open(self.teams_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _serialize_team(self, team: Team) -> dict:
        """Serialize team to dictionary."""
        return {
            "id": str(team.id),
            "name": team.name,
            "description": team.description,
            "members": [str(member_id) for member_id in team.members],
            "owner_id": str(team.owner_id),
            "created_at": team.created_at.isoformat(),
            "updated_at": team.updated_at.isoformat(),
            "is_active": team.is_active
        }
    
    def _deserialize_team(self, data: dict) -> Team:
        """Deserialize team from dictionary."""
        team = Team()
        team.id = UUID(data["id"])
        team.name = data["name"]
        team.description = data["description"]
        team.members = [UUID(member_id) for member_id in data["members"]]
        team.owner_id = UUID(data["owner_id"])
        team.created_at = datetime.fromisoformat(data["created_at"])
        team.updated_at = datetime.fromisoformat(data["updated_at"])
        team.is_active = data["is_active"]
        return team
    
    def create_team(self, name: str, description: str, 
                   owner_id: UUID) -> Team:
        """Create a new team."""
        if name in self.teams:
            raise ValueError(f"Team '{name}' already exists")
        
        team = Team()
        team.name = name
        team.description = description
        team.owner_id = owner_id
        team.members = [owner_id]  # Owner is automatically a member
        
        self.teams[name] = team
        self._save_teams()
        return team
    
    def get_team(self, name: str) -> Optional[Team]:
        """Get team by name."""
        return self.teams.get(name)
    
    def get_team_by_id(self, team_id: UUID) -> Optional[Team]:
        """Get team by ID."""
        for team in self.teams.values():
            if team.id == team_id:
                return team
        return None
    
    def update_team(self, name: str, **kwargs) -> Optional[Team]:
        """Update team information."""
        team = self.get_team(name)
        if not team:
            return None
        
        for key, value in kwargs.items():
            if hasattr(team, key):
                setattr(team, key, value)
        
        team.updated_at = datetime.utcnow()
        self._save_teams()
        return team
    
    def delete_team(self, name: str) -> bool:
        """Delete a team."""
        if name in self.teams:
            del self.teams[name]
            self._save_teams()
            return True
        return False
    
    def list_teams(self) -> List[Team]:
        """List all teams."""
        return list(self.teams.values())
    
    def add_member(self, team_name: str, user_id: UUID) -> bool:
        """Add a user to a team."""
        team = self.get_team(team_name)
        if not team:
            return False
        
        if user_id not in team.members:
            team.members.append(user_id)
            team.updated_at = datetime.utcnow()
            self._save_teams()
            return True
        return False
    
    def remove_member(self, team_name: str, user_id: UUID) -> bool:
        """Remove a user from a team."""
        team = self.get_team(team_name)
        if not team:
            return False
        
        if user_id in team.members and user_id != team.owner_id:
            team.members.remove(user_id)
            team.updated_at = datetime.utcnow()
            self._save_teams()
            return True
        return False
    
    def is_member(self, team_name: str, user_id: UUID) -> bool:
        """Check if a user is a member of a team."""
        team = self.get_team(team_name)
        if not team:
            return False
        return user_id in team.members
    
    def is_owner(self, team_name: str, user_id: UUID) -> bool:
        """Check if a user is the owner of a team."""
        team = self.get_team(team_name)
        if not team:
            return False
        return user_id == team.owner_id
    
    def get_user_teams(self, user_id: UUID) -> List[Team]:
        """Get all teams a user belongs to."""
        user_teams = []
        for team in self.teams.values():
            if user_id in team.members:
                user_teams.append(team)
        return user_teams
    
    def transfer_ownership(self, team_name: str, 
                          new_owner_id: UUID) -> bool:
        """Transfer team ownership to another user."""
        team = self.get_team(team_name)
        if not team:
            return False
        
        if new_owner_id not in team.members:
            return False
        
        team.owner_id = new_owner_id
        team.updated_at = datetime.utcnow()
        self._save_teams()
        return True
