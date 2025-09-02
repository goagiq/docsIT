"""
Task management system for assigning improvement tasks to team members.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from uuid import UUID

from .models import Task, User, Workspace


class TaskManager:
    """Manages tasks and task assignments in workspaces."""
    
    def __init__(self, data_dir: str = ".docsit"):
        """Initialize the task manager."""
        self.data_dir = Path(data_dir)
        self.tasks_file = self.data_dir / "tasks.json"
        self.tasks: Dict[UUID, Task] = {}
        self._load_tasks()
    
    def _load_tasks(self) -> None:
        """Load tasks from storage."""
        if self.tasks_file.exists():
            try:
                with open(self.tasks_file, 'r') as f:
                    data = json.load(f)
                    for task_id, task_data in data.items():
                        task = self._deserialize_task(task_data)
                        self.tasks[task.id] = task
            except Exception as e:
                print(f"Warning: Could not load tasks: {e}")
    
    def _save_tasks(self) -> None:
        """Save tasks to storage."""
        self.data_dir.mkdir(exist_ok=True)
        data = {}
        for task_id, task in self.tasks.items():
            data[str(task_id)] = self._serialize_task(task)
        
        with open(self.tasks_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _serialize_task(self, task: Task) -> dict:
        """Serialize task to dictionary."""
        return {
            "id": str(task.id),
            "title": task.title,
            "description": task.description,
            "assigned_to": str(task.assigned_to) if task.assigned_to else None,
            "created_by": str(task.created_by),
            "workspace_id": str(task.workspace_id),
            "priority": task.priority,
            "status": task.status,
            "due_date": task.due_date.isoformat() if task.due_date else None,
            "created_at": task.created_at.isoformat(),
            "updated_at": task.updated_at.isoformat()
        }
    
    def _deserialize_task(self, data: dict) -> Task:
        """Deserialize task from dictionary."""
        task = Task()
        task.id = UUID(data["id"])
        task.title = data["title"]
        task.description = data["description"]
        task.assigned_to = UUID(data["assigned_to"]) if data["assigned_to"] else None
        task.created_by = UUID(data["created_by"])
        task.workspace_id = UUID(data["workspace_id"])
        task.priority = data["priority"]
        task.status = data["status"]
        task.due_date = (datetime.fromisoformat(data["due_date"]) 
                        if data["due_date"] else None)
        task.created_at = datetime.fromisoformat(data["created_at"])
        task.updated_at = datetime.fromisoformat(data["updated_at"])
        return task
    
    def create_task(self, title: str, description: str, 
                   created_by: UUID, workspace_id: UUID,
                   assigned_to: Optional[UUID] = None,
                   priority: str = "medium",
                   due_date: Optional[datetime] = None) -> Task:
        """Create a new task."""
        task = Task()
        task.title = title
        task.description = description
        task.created_by = created_by
        task.workspace_id = workspace_id
        task.assigned_to = assigned_to
        task.priority = priority
        task.due_date = due_date
        
        self.tasks[task.id] = task
        self._save_tasks()
        return task
    
    def get_task(self, task_id: UUID) -> Optional[Task]:
        """Get task by ID."""
        return self.tasks.get(task_id)
    
    def update_task(self, task_id: UUID, **kwargs) -> Optional[Task]:
        """Update task information."""
        task = self.get_task(task_id)
        if not task:
            return None
        
        for key, value in kwargs.items():
            if hasattr(task, key):
                setattr(task, key, value)
        
        task.updated_at = datetime.utcnow()
        self._save_tasks()
        return task
    
    def delete_task(self, task_id: UUID) -> bool:
        """Delete a task."""
        if task_id in self.tasks:
            del self.tasks[task_id]
            self._save_tasks()
            return True
        return False
    
    def assign_task(self, task_id: UUID, user_id: UUID) -> bool:
        """Assign a task to a user."""
        task = self.get_task(task_id)
        if not task:
            return False
        
        task.assigned_to = user_id
        task.updated_at = datetime.utcnow()
        self._save_tasks()
        return True
    
    def unassign_task(self, task_id: UUID) -> bool:
        """Unassign a task from its current assignee."""
        task = self.get_task(task_id)
        if not task:
            return False
        
        task.assigned_to = None
        task.updated_at = datetime.utcnow()
        self._save_tasks()
        return True
    
    def update_task_status(self, task_id: UUID, status: str) -> bool:
        """Update task status."""
        valid_statuses = ["open", "in_progress", "completed", "cancelled"]
        if status not in valid_statuses:
            return False
        
        task = self.get_task(task_id)
        if not task:
            return False
        
        task.status = status
        task.updated_at = datetime.utcnow()
        self._save_tasks()
        return True
    
    def get_workspace_tasks(self, workspace_id: UUID) -> List[Task]:
        """Get all tasks for a workspace."""
        workspace_tasks = []
        for task in self.tasks.values():
            if task.workspace_id == workspace_id:
                workspace_tasks.append(task)
        return sorted(workspace_tasks, key=lambda x: x.created_at, reverse=True)
    
    def get_user_tasks(self, user_id: UUID) -> List[Task]:
        """Get all tasks assigned to a user."""
        user_tasks = []
        for task in self.tasks.values():
            if task.assigned_to == user_id:
                user_tasks.append(task)
        return sorted(user_tasks, key=lambda x: x.created_at, reverse=True)
    
    def get_tasks_by_status(self, workspace_id: UUID, status: str) -> List[Task]:
        """Get tasks by status in a workspace."""
        status_tasks = []
        for task in self.tasks.values():
            if (task.workspace_id == workspace_id and 
                task.status == status):
                status_tasks.append(task)
        return sorted(status_tasks, key=lambda x: x.created_at, reverse=True)
    
    def get_tasks_by_priority(self, workspace_id: UUID, priority: str) -> List[Task]:
        """Get tasks by priority in a workspace."""
        priority_tasks = []
        for task in self.tasks.values():
            if (task.workspace_id == workspace_id and 
                task.priority == priority):
                priority_tasks.append(task)
        return sorted(priority_tasks, key=lambda x: x.created_at, reverse=True)
    
    def get_overdue_tasks(self, workspace_id: UUID) -> List[Task]:
        """Get overdue tasks in a workspace."""
        overdue_tasks = []
        now = datetime.utcnow()
        
        for task in self.tasks.values():
            if (task.workspace_id == workspace_id and 
                task.due_date and task.due_date < now and
                task.status not in ["completed", "cancelled"]):
                overdue_tasks.append(task)
        
        return sorted(overdue_tasks, key=lambda x: x.due_date)
    
    def search_tasks(self, workspace_id: UUID, 
                    search_term: str) -> List[Task]:
        """Search tasks in a workspace."""
        matching = []
        search_lower = search_term.lower()
        
        for task in self.tasks.values():
            if (task.workspace_id == workspace_id and
                (search_lower in task.title.lower() or
                 search_lower in task.description.lower())):
                matching.append(task)
        
        return sorted(matching, key=lambda x: x.created_at, reverse=True)
    
    def get_task_statistics(self, workspace_id: UUID) -> dict:
        """Get task statistics for a workspace."""
        total_tasks = 0
        completed_tasks = 0
        in_progress_tasks = 0
        open_tasks = 0
        overdue_tasks = 0
        
        for task in self.tasks.values():
            if task.workspace_id == workspace_id:
                total_tasks += 1
                if task.status == "completed":
                    completed_tasks += 1
                elif task.status == "in_progress":
                    in_progress_tasks += 1
                elif task.status == "open":
                    open_tasks += 1
                
                if (task.due_date and task.due_date < datetime.utcnow() and
                    task.status not in ["completed", "cancelled"]):
                    overdue_tasks += 1
        
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        
        return {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "in_progress_tasks": in_progress_tasks,
            "open_tasks": open_tasks,
            "overdue_tasks": overdue_tasks,
            "completion_rate": round(completion_rate, 2)
        }
