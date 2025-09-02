"""
Git repository analysis module for docsIT.

This module provides functionality to analyze Git repositories,
extract commit history, and track documentation changes.
"""

import subprocess
import logging
from pathlib import Path
from typing import Optional, List, Dict, Any, Tuple
from dataclasses import dataclass
from datetime import datetime
import json

logger = logging.getLogger(__name__)


@dataclass
class CommitInfo:
    """Information about a Git commit."""
    
    hash: str
    author: str
    author_email: str
    date: datetime
    message: str
    files_changed: List[str]
    insertions: int
    deletions: int
    branch: str


@dataclass
class FileChange:
    """Information about a file change in a commit."""
    
    file_path: str
    change_type: str  # 'added', 'modified', 'deleted', 'renamed'
    insertions: int
    deletions: int
    old_path: Optional[str] = None


@dataclass
class BranchInfo:
    """Information about a Git branch."""
    
    name: str
    is_current: bool
    last_commit: str
    last_commit_date: datetime
    ahead_count: int
    behind_count: int


class GitAnalyzer:
    """Analyzes Git repositories and provides detailed information."""
    
    def __init__(self, repo_path: Path):
        """Initialize the analyzer.
        
        Args:
            repo_path: Path to the Git repository to analyze.
        """
        self.repo_path = repo_path
        self._git_path = self._find_git_executable()
        
        if not self._git_path:
            raise RuntimeError("Git executable not found")
        
        if not self._is_git_repository():
            raise ValueError(f"{repo_path} is not a Git repository")
    
    def _find_git_executable(self) -> Optional[str]:
        """Find the Git executable path."""
        try:
            result = subprocess.run(
                ["git", "--version"], 
                capture_output=True, 
                text=True, 
                check=True
            )
            if result.returncode == 0:
                return "git"
        except (subprocess.CalledProcessError, FileNotFoundError):
            pass
        
        # Try common Git installation paths on Windows
        git_paths = [
            r"C:\Program Files\Git\bin\git.exe",
            r"C:\Program Files (x86)\Git\bin\git.exe",
        ]
        
        for path in git_paths:
            if Path(path).exists():
                return path
        
        return None
    
    def _is_git_repository(self) -> bool:
        """Check if the path is a Git repository."""
        git_dir = self.repo_path / ".git"
        return git_dir.exists() and git_dir.is_dir()
    
    def get_commit_history(self, 
                          since: Optional[str] = None,
                          until: Optional[str] = None,
                          author: Optional[str] = None,
                          max_count: Optional[int] = None) -> List[CommitInfo]:
        """Get commit history for the repository.
        
        Args:
            since: Start date for commit range (ISO format or relative)
            until: End date for commit range (ISO format or relative)
            author: Filter commits by author
            max_count: Maximum number of commits to return
            
        Returns:
            List of CommitInfo objects.
        """
        cmd = [self._git_path, "log", "--pretty=format:%H|%an|%ae|%ad|%s", "--date=iso"]
        
        if since:
            cmd.extend(["--since", since])
        if until:
            cmd.extend(["--until", until])
        if author:
            cmd.extend(["--author", author])
        if max_count:
            cmd.extend(["--max-count", str(max_count)])
        
        try:
            result = subprocess.run(
                cmd,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            commits = []
            for line in result.stdout.strip().split('\n'):
                if line.strip():
                    commit = self._parse_commit_line(line)
                    if commit:
                        commits.append(commit)
            
            return commits
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error getting commit history: {e}")
            return []
    
    def _parse_commit_line(self, line: str) -> Optional[CommitInfo]:
        """Parse a commit log line."""
        try:
            parts = line.split('|')
            if len(parts) >= 5:
                commit_hash = parts[0]
                author = parts[1]
                author_email = parts[2]
                date_str = parts[3]
                message = parts[4]
                
                # Parse date
                try:
                    date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                except ValueError:
                    date = datetime.now()
                
                # Get additional commit information
                files_changed = self._get_commit_files(commit_hash)
                insertions, deletions = self._get_commit_stats(commit_hash)
                branch = self._get_commit_branch(commit_hash)
                
                return CommitInfo(
                    hash=commit_hash,
                    author=author,
                    author_email=author_email,
                    date=date,
                    message=message,
                    files_changed=files_changed,
                    insertions=insertions,
                    deletions=deletions,
                    branch=branch
                )
        except Exception as e:
            logger.error(f"Error parsing commit line '{line}': {e}")
        
        return None
    
    def _get_commit_files(self, commit_hash: str) -> List[str]:
        """Get files changed in a specific commit."""
        try:
            result = subprocess.run(
                [self._git_path, "show", "--name-only", "--format=", commit_hash],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            files = []
            for line in result.stdout.strip().split('\n'):
                if line.strip() and not line.startswith('commit'):
                    files.append(line.strip())
            
            return files
            
        except subprocess.CalledProcessError:
            return []
    
    def _get_commit_stats(self, commit_hash: str) -> Tuple[int, int]:
        """Get insertion and deletion statistics for a commit."""
        try:
            result = subprocess.run(
                [self._git_path, "show", "--stat", "--format=", commit_hash],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            insertions = 0
            deletions = 0
            
            for line in result.stdout.strip().split('\n'):
                if 'insertions' in line and 'deletions' in line:
                    # Parse stats line like " 2 files changed, 15 insertions(+), 3 deletions(-)"
                    parts = line.split(',')
                    for part in parts:
                        if 'insertions' in part:
                            try:
                                insertions = int(part.strip().split()[0])
                            except (ValueError, IndexError):
                                pass
                        elif 'deletions' in part:
                            try:
                                deletions = int(part.strip().split()[0])
                            except (ValueError, IndexError):
                                pass
                    break
            
            return insertions, deletions
            
        except subprocess.CalledProcessError:
            return 0, 0
    
    def _get_commit_branch(self, commit_hash: str) -> str:
        """Get the branch name for a commit."""
        try:
            result = subprocess.run(
                [self._git_path, "name-rev", "--name-only", commit_hash],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            branch = result.stdout.strip()
            if branch == "undefined":
                return "unknown"
            return branch
            
        except subprocess.CalledProcessError:
            return "unknown"
    
    def get_file_history(self, file_path: str, max_count: Optional[int] = None) -> List[CommitInfo]:
        """Get commit history for a specific file.
        
        Args:
            file_path: Path to the file relative to repository root
            max_count: Maximum number of commits to return
            
        Returns:
            List of CommitInfo objects for the file.
        """
        cmd = [self._git_path, "log", "--pretty=format:%H|%an|%ae|%ad|%s", "--date=iso", "--follow"]
        
        if max_count:
            cmd.extend(["--max-count", str(max_count)])
        
        cmd.append(file_path)
        
        try:
            result = subprocess.run(
                cmd,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            commits = []
            for line in result.stdout.strip().split('\n'):
                if line.strip():
                    commit = self._parse_commit_line(line)
                    if commit:
                        commits.append(commit)
            
            return commits
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error getting file history for {file_path}: {e}")
            return []
    
    def get_diff(self, commit_hash: str, file_path: Optional[str] = None) -> str:
        """Get the diff for a specific commit.
        
        Args:
            commit_hash: Commit hash to get diff for
            file_path: Optional specific file to get diff for
            
        Returns:
            Diff output as string.
        """
        cmd = [self._git_path, "show", commit_hash]
        
        if file_path:
            cmd.append(file_path)
        
        try:
            result = subprocess.run(
                cmd,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            return result.stdout
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error getting diff for commit {commit_hash}: {e}")
            return ""
    
    def get_branches(self) -> List[BranchInfo]:
        """Get information about all branches."""
        try:
            # Get all branches
            result = subprocess.run(
                [self._git_path, "branch", "-a", "--format=%(refname:short)|%(objectname)|%(committerdate:iso)"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            branches = []
            current_branch = self._get_current_branch()
            
            for line in result.stdout.strip().split('\n'):
                if line.strip():
                    parts = line.split('|')
                    if len(parts) >= 3:
                        name = parts[0]
                        last_commit = parts[1]
                        date_str = parts[2]
                        
                        try:
                            date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                        except ValueError:
                            date = datetime.now()
                        
                        is_current = name == current_branch
                        ahead_count, behind_count = self._get_branch_status(name)
                        
                        branches.append(BranchInfo(
                            name=name,
                            is_current=is_current,
                            last_commit=last_commit,
                            last_commit_date=date,
                            ahead_count=ahead_count,
                            behind_count=behind_count
                        ))
            
            return branches
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error getting branches: {e}")
            return []
    
    def _get_current_branch(self) -> str:
        """Get the current branch name."""
        try:
            result = subprocess.run(
                [self._git_path, "branch", "--show-current"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError:
            return "unknown"
    
    def _get_branch_status(self, branch_name: str) -> Tuple[int, int]:
        """Get ahead/behind status for a branch relative to upstream."""
        try:
            result = subprocess.run(
                [self._git_path, "rev-list", "--count", "--left-right", f"origin/{branch_name}...{branch_name}"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            parts = result.stdout.strip().split('\t')
            if len(parts) == 2:
                behind_count = int(parts[0])
                ahead_count = int(parts[1])
                return ahead_count, behind_count
            
        except (subprocess.CalledProcessError, ValueError):
            pass
        
        return 0, 0
    
    def get_repository_stats(self) -> Dict[str, Any]:
        """Get overall repository statistics."""
        try:
            stats = {}
            
            # Total commits
            result = subprocess.run(
                [self._git_path, "rev-list", "--count", "HEAD"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            stats["total_commits"] = int(result.stdout.strip())
            
            # Total files
            result = subprocess.run(
                [self._git_path, "ls-files"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            stats["total_files"] = len([f for f in result.stdout.strip().split('\n') if f.strip()])
            
            # Repository size
            result = subprocess.run(
                [self._git_path, "count-objects", "-vH"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            for line in result.stdout.strip().split('\n'):
                if 'size-pack:' in line:
                    stats["repository_size"] = line.split(':')[1].strip()
                    break
            
            # Active branches
            stats["active_branches"] = len(self.get_branches())
            
            # Recent activity (commits in last 30 days)
            recent_commits = self.get_commit_history(since="30 days ago")
            stats["recent_commits"] = len(recent_commits)
            
            return stats
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error getting repository stats: {e}")
            return {}
    
    def get_documentation_changes(self, 
                                 since: Optional[str] = None,
                                 file_patterns: Optional[List[str]] = None) -> List[CommitInfo]:
        """Get commits that changed documentation files.
        
        Args:
            since: Start date for commit range
            file_patterns: List of file patterns to match (e.g., ['*.md', 'docs/*'])
            
        Returns:
            List of commits that changed documentation.
        """
        if not file_patterns:
            file_patterns = ['*.md', 'docs/*', '*.rst', '*.txt']
        
        cmd = [self._git_path, "log", "--pretty=format:%H|%an|%ae|%ad|%s", "--date=iso"]
        
        if since:
            cmd.extend(["--since", since])
        
        # Add file patterns
        for pattern in file_patterns:
            cmd.append(pattern)
        
        try:
            result = subprocess.run(
                cmd,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            
            commits = []
            seen_hashes = set()
            
            for line in result.stdout.strip().split('\n'):
                if line.strip():
                    commit = self._parse_commit_line(line)
                    if commit and commit.hash not in seen_hashes:
                        commits.append(commit)
                        seen_hashes.add(commit.hash)
            
            return commits
            
        except subprocess.CalledProcessError as e:
            logger.error(f"Error getting documentation changes: {e}")
            return []
