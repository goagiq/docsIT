"""
User management system for team collaboration.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Set
from uuid import UUID

from .models import User, UserRole, Permission


class UserManager:
    """Manages user accounts, authentication, and permissions."""
    
    def __init__(self, data_dir: str = ".docsit"):
        """Initialize the user manager."""
        self.data_dir = Path(data_dir)
        self.users_file = self.data_dir / "users.json"
        self.users: Dict[str, User] = {}
        self._load_users()
    
    def _load_users(self) -> None:
        """Load users from storage."""
        if self.users_file.exists():
            try:
                with open(self.users_file, 'r') as f:
                    data = json.load(f)
                    for username, user_data in data.items():
                        user = self._deserialize_user(user_data)
                        self.users[username] = user
            except Exception as e:
                print(f"Warning: Could not load users: {e}")
                self._create_default_admin()
        else:
            self._create_default_admin()
    
    def _save_users(self) -> None:
        """Save users to storage."""
        self.data_dir.mkdir(exist_ok=True)
        data = {}
        for username, user in self.users.items():
            data[username] = self._serialize_user(user)
        
        with open(self.users_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _serialize_user(self, user: User) -> dict:
        """Serialize user to dictionary."""
        return {
            "id": str(user.id),
            "username": user.username,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role.value,
            "permissions": [p.value for p in user.permissions],
            "created_at": user.created_at.isoformat(),
            "updated_at": user.updated_at.isoformat(),
            "last_login": user.last_login.isoformat() if user.last_login else None,
            "is_active": user.is_active
        }
    
    def _deserialize_user(self, data: dict) -> User:
        """Deserialize user from dictionary."""
        from datetime import datetime
        
        user = User()
        user.id = UUID(data["id"])
        user.username = data["username"]
        user.email = data["email"]
        user.full_name = data["full_name"]
        user.role = UserRole(data["role"])
        user.permissions = {Permission(p) for p in data["permissions"]}
        user.created_at = datetime.fromisoformat(data["created_at"])
        user.updated_at = datetime.fromisoformat(data["updated_at"])
        user.last_login = datetime.fromisoformat(data["last_login"]) if data["last_login"] else None
        user.is_active = data["is_active"]
        return user
    
    def _create_default_admin(self) -> None:
        """Create default admin user."""
        admin = User()
        admin.username = "admin"
        admin.email = "admin@docsit.local"
        admin.full_name = "System Administrator"
        admin.role = UserRole.ADMIN
        admin.permissions = {p for p in Permission}
        self.users["admin"] = admin
        self._save_users()
    
    def create_user(self, username: str, email: str, full_name: str, 
                   role: UserRole = UserRole.DEVELOPER, 
                   password: Optional[str] = None) -> User:
        """Create a new user."""
        if username in self.users:
            raise ValueError(f"User '{username}' already exists")
        
        user = User()
        user.username = username
        user.email = email
        user.full_name = full_name
        user.role = role
        
        # Set default permissions based on role
        if role == UserRole.ADMIN:
            user.permissions = {p for p in Permission}
        elif role == UserRole.MANAGER:
            user.permissions = {
                Permission.READ_PROJECTS,
                Permission.WRITE_PROJECTS,
                Permission.READ_ANALYTICS,
                Permission.WRITE_ANALYTICS,
                Permission.MANAGE_USERS,
                Permission.MANAGE_TEAMS,
                Permission.MANAGE_WORKSPACES
            }
        elif role == UserRole.DEVELOPER:
            user.permissions = {
                Permission.READ_PROJECTS,
                Permission.WRITE_PROJECTS,
                Permission.READ_ANALYTICS
            }
        else:  # VIEWER
            user.permissions = {
                Permission.READ_PROJECTS,
                Permission.READ_ANALYTICS
            }
        
        self.users[username] = user
        self._save_users()
        return user
    
    def get_user(self, username: str) -> Optional[User]:
        """Get user by username."""
        return self.users.get(username)
    
    def get_user_by_id(self, user_id: UUID) -> Optional[User]:
        """Get user by ID."""
        for user in self.users.values():
            if user.id == user_id:
                return user
        return None
    
    def update_user(self, username: str, **kwargs) -> Optional[User]:
        """Update user information."""
        user = self.get_user(username)
        if not user:
            return None
        
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        
        user.updated_at = datetime.utcnow()
        self._save_users()
        return user
    
    def delete_user(self, username: str) -> bool:
        """Delete a user."""
        if username == "admin":
            raise ValueError("Cannot delete admin user")
        
        if username in self.users:
            del self.users[username]
            self._save_users()
            return True
        return False
    
    def list_users(self) -> List[User]:
        """List all users."""
        return list(self.users.values())
    
    def authenticate(self, username: str, password: str) -> Optional[User]:
        """Authenticate user (basic implementation)."""
        # TODO: Implement proper password hashing and verification
        user = self.get_user(username)
        if user and user.is_active:
            user.last_login = datetime.utcnow()
            self._save_users()
            return user
        return None
    
    def check_permission(self, username: str, permission: Permission) -> bool:
        """Check if user has a specific permission."""
        user = self.get_user(username)
        if not user or not user.is_active:
            return False
        return user.has_permission(permission)
    
    def grant_permission(self, username: str, permission: Permission) -> bool:
        """Grant a permission to a user."""
        user = self.get_user(username)
        if not user:
            return False
        
        user.permissions.add(permission)
        user.updated_at = datetime.utcnow()
        self._save_users()
        return True
    
    def revoke_permission(self, username: str, permission: Permission) -> bool:
        """Revoke a permission from a user."""
        user = self.get_user(username)
        if not user or user.role == UserRole.ADMIN:
            return False
        
        user.permissions.discard(permission)
        user.updated_at = datetime.utcnow()
        self._save_users()
        return True
