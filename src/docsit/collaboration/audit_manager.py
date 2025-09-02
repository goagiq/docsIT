"""
Audit logging system for tracking user actions and changes.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from uuid import UUID

from .models import AuditLog, User


class AuditManager:
    """Manages audit logging for user actions and system changes."""
    
    def __init__(self, data_dir: str = ".docsit"):
        """Initialize the audit manager."""
        self.data_dir = Path(data_dir)
        self.audit_file = self.data_dir / "audit.log"
        self.max_log_size = 10000  # Maximum number of log entries to keep
        self._load_audit_logs()
    
    def _load_audit_logs(self) -> None:
        """Load audit logs from storage."""
        # Audit logs are typically append-only, so we don't need to load all
        # Just ensure the directory exists
        self.data_dir.mkdir(exist_ok=True)
    
    def log_action(self, user_id: UUID, action: str, 
                  resource_type: str, resource_id: Optional[UUID] = None,
                  details: Optional[Dict[str, str]] = None,
                  ip_address: Optional[str] = None,
                  user_agent: Optional[str] = None) -> AuditLog:
        """Log a user action."""
        audit_entry = AuditLog()
        audit_entry.user_id = user_id
        audit_entry.action = action
        audit_entry.resource_type = resource_type
        audit_entry.resource_id = resource_id
        audit_entry.details = details or {}
        audit_entry.ip_address = ip_address
        audit_entry.user_agent = user_agent
        
        # Write to log file
        self._write_log_entry(audit_entry)
        
        return audit_entry
    
    def _write_log_entry(self, audit_entry: AuditLog) -> None:
        """Write a log entry to the audit file."""
        log_data = {
            "timestamp": audit_entry.timestamp.isoformat(),
            "user_id": str(audit_entry.user_id),
            "action": audit_entry.action,
            "resource_type": audit_entry.resource_type,
            "resource_id": str(audit_entry.resource_id) if audit_entry.resource_id else None,
            "details": audit_entry.details,
            "ip_address": audit_entry.ip_address,
            "user_agent": audit_entry.user_agent
        }
        
        with open(self.audit_file, 'a') as f:
            f.write(json.dumps(log_data) + '\n')
    
    def get_user_actions(self, user_id: UUID, 
                        limit: Optional[int] = None) -> List[AuditLog]:
        """Get audit logs for a specific user."""
        return self._filter_logs(user_id=user_id, limit=limit)
    
    def get_resource_actions(self, resource_type: str, 
                           resource_id: Optional[UUID] = None,
                           limit: Optional[int] = None) -> List[AuditLog]:
        """Get audit logs for a specific resource."""
        return self._filter_logs(resource_type=resource_type, 
                               resource_id=resource_id, limit=limit)
    
    def get_action_logs(self, action: str, 
                       limit: Optional[int] = None) -> List[AuditLog]:
        """Get audit logs for a specific action."""
        return self._filter_logs(action=action, limit=limit)
    
    def get_recent_logs(self, limit: int = 100) -> List[AuditLog]:
        """Get recent audit logs."""
        return self._filter_logs(limit=limit)
    
    def _filter_logs(self, user_id: Optional[UUID] = None,
                    resource_type: Optional[str] = None,
                    resource_id: Optional[UUID] = None,
                    action: Optional[str] = None,
                    limit: Optional[int] = None) -> List[AuditLog]:
        """Filter audit logs based on criteria."""
        if not self.audit_file.exists():
            return []
        
        logs = []
        try:
            with open(self.audit_file, 'r') as f:
                for line in f:
                    if line.strip():
                        try:
                            log_data = json.loads(line.strip())
                            
                            # Apply filters
                            if user_id and log_data["user_id"] != str(user_id):
                                continue
                            if resource_type and log_data["resource_type"] != resource_type:
                                continue
                            if resource_id and log_data["resource_id"] != str(resource_id):
                                continue
                            if action and log_data["action"] != action:
                                continue
                            
                            # Create audit log entry
                            audit_entry = AuditLog()
                            audit_entry.timestamp = datetime.fromisoformat(log_data["timestamp"])
                            audit_entry.user_id = UUID(log_data["user_id"])
                            audit_entry.action = log_data["action"]
                            audit_entry.resource_type = log_data["resource_type"]
                            audit_entry.resource_id = (UUID(log_data["resource_id"]) 
                                                     if log_data["resource_id"] else None)
                            audit_entry.details = log_data["details"]
                            audit_entry.ip_address = log_data["ip_address"]
                            audit_entry.user_agent = log_data["user_agent"]
                            
                            logs.append(audit_entry)
                            
                        except (json.JSONDecodeError, KeyError, ValueError):
                            # Skip malformed log entries
                            continue
        except Exception as e:
            print(f"Warning: Could not read audit logs: {e}")
            return []
        
        # Sort by timestamp (newest first)
        logs.sort(key=lambda x: x.timestamp, reverse=True)
        
        # Apply limit
        if limit:
            logs = logs[:limit]
        
        return logs
    
    def search_logs(self, search_term: str, 
                   limit: Optional[int] = None) -> List[AuditLog]:
        """Search audit logs for a specific term."""
        if not self.audit_file.exists():
            return []
        
        logs = []
        search_lower = search_term.lower()
        
        try:
            with open(self.audit_file, 'r') as f:
                for line in f:
                    if line.strip():
                        try:
                            log_data = json.loads(line.strip())
                            
                            # Search in action, resource_type, and details
                            if (search_lower in log_data["action"].lower() or
                                search_lower in log_data["resource_type"].lower() or
                                any(search_lower in str(v).lower() 
                                    for v in log_data["details"].values())):
                                
                                audit_entry = AuditLog()
                                audit_entry.timestamp = datetime.fromisoformat(log_data["timestamp"])
                                audit_entry.user_id = UUID(log_data["user_id"])
                                audit_entry.action = log_data["action"]
                                audit_entry.resource_type = log_data["resource_type"]
                                audit_entry.resource_id = (UUID(log_data["resource_id"]) 
                                                         if log_data["resource_id"] else None)
                                audit_entry.details = log_data["details"]
                                audit_entry.ip_address = log_data["ip_address"]
                                audit_entry.user_agent = log_data["user_agent"]
                                
                                logs.append(audit_entry)
                                
                        except (json.JSONDecodeError, KeyError, ValueError):
                            continue
        except Exception as e:
            print(f"Warning: Could not search audit logs: {e}")
            return []
        
        # Sort by timestamp (newest first)
        logs.sort(key=lambda x: x.timestamp, reverse=True)
        
        # Apply limit
        if limit:
            logs = logs[:limit]
        
        return logs
    
    def get_audit_summary(self, days: int = 30) -> dict:
        """Get audit summary for the last N days."""
        if not self.audit_file.exists():
            return {}
        
        cutoff_date = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        cutoff_date = cutoff_date.replace(day=cutoff_date.day - days)
        
        action_counts = {}
        user_counts = {}
        resource_counts = {}
        total_actions = 0
        
        try:
            with open(self.audit_file, 'r') as f:
                for line in f:
                    if line.strip():
                        try:
                            log_data = json.loads(line.strip())
                            log_timestamp = datetime.fromisoformat(log_data["timestamp"])
                            
                            if log_timestamp >= cutoff_date:
                                action = log_data["action"]
                                user_id = log_data["user_id"]
                                resource_type = log_data["resource_type"]
                                
                                action_counts[action] = action_counts.get(action, 0) + 1
                                user_counts[user_id] = user_counts.get(user_id, 0) + 1
                                resource_counts[resource_type] = resource_counts.get(resource_type, 0) + 1
                                total_actions += 1
                                
                        except (json.JSONDecodeError, KeyError, ValueError):
                            continue
        except Exception as e:
            print(f"Warning: Could not generate audit summary: {e}")
            return {}
        
        return {
            "period_days": days,
            "total_actions": total_actions,
            "action_breakdown": action_counts,
            "user_breakdown": user_counts,
            "resource_breakdown": resource_counts
        }
    
    def cleanup_old_logs(self, max_age_days: int = 90) -> int:
        """Clean up old audit logs to prevent excessive disk usage."""
        if not self.audit_file.exists():
            return 0
        
        cutoff_date = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        cutoff_date = cutoff_date.replace(day=cutoff_date.day - max_age_days)
        
        temp_file = self.audit_file.with_suffix('.tmp')
        removed_count = 0
        
        try:
            with open(self.audit_file, 'r') as infile, open(temp_file, 'w') as outfile:
                for line in infile:
                    if line.strip():
                        try:
                            log_data = json.loads(line.strip())
                            log_timestamp = datetime.fromisoformat(log_data["timestamp"])
                            
                            if log_timestamp >= cutoff_date:
                                outfile.write(line)
                            else:
                                removed_count += 1
                                
                        except (json.JSONDecodeError, KeyError, ValueError):
                            # Keep malformed entries
                            outfile.write(line)
            
            # Replace original file with cleaned version
            temp_file.replace(self.audit_file)
            
        except Exception as e:
            print(f"Warning: Could not cleanup audit logs: {e}")
            if temp_file.exists():
                temp_file.unlink()
            return 0
        
        return removed_count
