"""
Comment management system for discussing findings and recommendations.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from uuid import UUID

from .models import Comment, User, Workspace


class CommentManager:
    """Manages comments and discussions in workspaces."""
    
    def __init__(self, data_dir: str = ".docsit"):
        """Initialize the comment manager."""
        self.data_dir = Path(data_dir)
        self.comments_file = self.data_dir / "comments.json"
        self.comments: Dict[UUID, Comment] = {}
        self._load_comments()
    
    def _load_comments(self) -> None:
        """Load comments from storage."""
        if self.comments_file.exists():
            try:
                with open(self.comments_file, 'r') as f:
                    data = json.load(f)
                    for comment_id, comment_data in data.items():
                        comment = self._deserialize_comment(comment_data)
                        self.comments[comment.id] = comment
            except Exception as e:
                print(f"Warning: Could not load comments: {e}")
    
    def _save_comments(self) -> None:
        """Save comments to storage."""
        self.data_dir.mkdir(exist_ok=True)
        data = {}
        for comment_id, comment in self.comments.items():
            data[str(comment_id)] = self._serialize_comment(comment)
        
        with open(self.comments_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _serialize_comment(self, comment: Comment) -> dict:
        """Serialize comment to dictionary."""
        return {
            "id": str(comment.id),
            "content": comment.content,
            "author_id": str(comment.author_id),
            "workspace_id": str(comment.workspace_id),
            "parent_id": str(comment.parent_id) if comment.parent_id else None,
            "created_at": comment.created_at.isoformat(),
            "updated_at": comment.updated_at.isoformat(),
            "is_resolved": comment.is_resolved
        }
    
    def _deserialize_comment(self, data: dict) -> Comment:
        """Deserialize comment from dictionary."""
        comment = Comment()
        comment.id = UUID(data["id"])
        comment.content = data["content"]
        comment.author_id = UUID(data["author_id"])
        comment.workspace_id = UUID(data["workspace_id"])
        comment.parent_id = UUID(data["parent_id"]) if data["parent_id"] else None
        comment.created_at = datetime.fromisoformat(data["created_at"])
        comment.updated_at = datetime.fromisoformat(data["updated_at"])
        comment.is_resolved = data["is_resolved"]
        return comment
    
    def create_comment(self, content: str, author_id: UUID, 
                      workspace_id: UUID, 
                      parent_id: Optional[UUID] = None) -> Comment:
        """Create a new comment."""
        comment = Comment()
        comment.content = content
        comment.author_id = author_id
        comment.workspace_id = workspace_id
        comment.parent_id = parent_id
        
        self.comments[comment.id] = comment
        self._save_comments()
        return comment
    
    def get_comment(self, comment_id: UUID) -> Optional[Comment]:
        """Get comment by ID."""
        return self.comments.get(comment_id)
    
    def update_comment(self, comment_id: UUID, content: str) -> Optional[Comment]:
        """Update comment content."""
        comment = self.get_comment(comment_id)
        if not comment:
            return None
        
        comment.content = content
        comment.updated_at = datetime.utcnow()
        self._save_comments()
        return comment
    
    def delete_comment(self, comment_id: UUID) -> bool:
        """Delete a comment."""
        if comment_id in self.comments:
            del self.comments[comment_id]
            self._save_comments()
            return True
        return False
    
    def get_workspace_comments(self, workspace_id: UUID) -> List[Comment]:
        """Get all comments for a workspace."""
        workspace_comments = []
        for comment in self.comments.values():
            if comment.workspace_id == workspace_id:
                workspace_comments.append(comment)
        return sorted(workspace_comments, key=lambda x: x.created_at)
    
    def get_thread_comments(self, parent_id: UUID) -> List[Comment]:
        """Get all replies to a comment."""
        thread_comments = []
        for comment in self.comments.values():
            if comment.parent_id == parent_id:
                thread_comments.append(comment)
        return sorted(thread_comments, key=lambda x: x.created_at)
    
    def get_user_comments(self, user_id: UUID) -> List[Comment]:
        """Get all comments by a user."""
        user_comments = []
        for comment in self.comments.values():
            if comment.author_id == user_id:
                user_comments.append(comment)
        return sorted(user_comments, key=lambda x: x.created_at, reverse=True)
    
    def resolve_comment(self, comment_id: UUID) -> bool:
        """Mark a comment as resolved."""
        comment = self.get_comment(comment_id)
        if not comment:
            return False
        
        comment.is_resolved = True
        comment.updated_at = datetime.utcnow()
        self._save_comments()
        return True
    
    def unresolve_comment(self, comment_id: UUID) -> bool:
        """Mark a comment as unresolved."""
        comment = self.get_comment(comment_id)
        if not comment:
            return False
        
        comment.is_resolved = False
        comment.updated_at = datetime.utcnow()
        self._save_comments()
        return True
    
    def get_unresolved_comments(self, workspace_id: UUID) -> List[Comment]:
        """Get all unresolved comments for a workspace."""
        unresolved = []
        for comment in self.comments.values():
            if (comment.workspace_id == workspace_id and 
                not comment.is_resolved):
                unresolved.append(comment)
        return sorted(unresolved, key=lambda x: x.created_at)
    
    def search_comments(self, workspace_id: UUID, 
                       search_term: str) -> List[Comment]:
        """Search comments in a workspace."""
        matching = []
        search_lower = search_term.lower()
        
        for comment in self.comments.values():
            if (comment.workspace_id == workspace_id and
                search_lower in comment.content.lower()):
                matching.append(comment)
        
        return sorted(matching, key=lambda x: x.created_at, reverse=True)
