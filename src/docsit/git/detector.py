"""
Git repository detection module for docsIT.

This module provides functionality to detect Git repositories,
determine their type, and extract basic information.
"""

import os
import subprocess
import logging
from pathlib import Path
from typing import Optional, Dict, Any, List
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class GitRepositoryInfo:
    """Information about a Git repository."""
    
    path: Path
    is_git_repo: bool
    remote_url: Optional[str] = None
    current_branch: Optional[str] = None
    provider: Optional[str] = None
    project_name: Optional[str] = None
    namespace: Optional[str] = None
    visibility: Optional[str] = None
    last_commit: Optional[str] = None
    last_commit_date: Optional[str] = None


class GitRepositoryDetector:
    """Detects and analyzes Git repositories."""
    
    def __init__(self, base_path: Optional[Path] = None):
        """Initialize the detector.
        
        Args:
            base_path: Base path to search for Git repositories. 
                      Defaults to current working directory.
        """
        self.base_path = base_path or Path.cwd()
        self._git_path = self._find_git_executable()
    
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
            if os.path.exists(path):
                return path
        
        logger.warning("Git executable not found")
        return None
    
    def detect_repository(self, path: Optional[Path] = None) -> GitRepositoryInfo:
        """Detect if a path contains a Git repository.
        
        Args:
            path: Path to check. Defaults to base_path.
            
        Returns:
            GitRepositoryInfo with repository details.
        """
        check_path = path or self.base_path
        git_dir = check_path / ".git"
        
        if not git_dir.exists() or not git_dir.is_dir():
            return GitRepositoryInfo(
                path=check_path,
                is_git_repo=False
            )
        
        # Extract Git information
        info = GitRepositoryInfo(
            path=check_path,
            is_git_repo=True
        )
        
        try:
            # Get remote URL
            info.remote_url = self._get_remote_url(check_path)
            
            # Get current branch
            info.current_branch = self._get_current_branch(check_path)
            
            # Get last commit info
            info.last_commit, info.last_commit_date = self._get_last_commit(check_path)
            
            # Determine provider and extract project info
            if info.remote_url:
                provider_info = self._analyze_remote_url(info.remote_url)
                info.provider = provider_info.get("provider")
                info.project_name = provider_info.get("project_name")
                info.namespace = provider_info.get("namespace")
                info.visibility = provider_info.get("visibility")
                
        except Exception as e:
            logger.error(f"Error extracting Git information from {check_path}: {e}")
        
        return info
    
    def _get_remote_url(self, repo_path: Path) -> Optional[str]:
        """Get the remote URL for a Git repository."""
        if not self._git_path:
            return None
            
        try:
            result = subprocess.run(
                [self._git_path, "remote", "get-url", "origin"],
                cwd=repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError:
            return None
    
    def _get_current_branch(self, repo_path: Path) -> Optional[str]:
        """Get the current branch name."""
        if not self._git_path:
            return None
            
        try:
            result = subprocess.run(
                [self._git_path, "branch", "--show-current"],
                cwd=repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError:
            return None
    
    def _get_last_commit(self, repo_path: Path) -> tuple[Optional[str], Optional[str]]:
        """Get the last commit hash and date."""
        if not self._git_path:
            return None, None
            
        try:
            # Get commit hash
            hash_result = subprocess.run(
                [self._git_path, "rev-parse", "HEAD"],
                cwd=repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            commit_hash = hash_result.stdout.strip()
            
            # Get commit date
            date_result = subprocess.run(
                [self._git_path, "log", "-1", "--format=%cd", "--date=iso"],
                cwd=repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            commit_date = date_result.stdout.strip()
            
            return commit_hash, commit_date
        except subprocess.CalledProcessError:
            return None, None
    
    def _analyze_remote_url(self, remote_url: str) -> Dict[str, Any]:
        """Analyze remote URL to determine provider and project information."""
        info = {}
        
        # GitLab
        if "gitlab.com" in remote_url or "gitlab." in remote_url:
            info["provider"] = "gitlab"
            info.update(self._parse_gitlab_url(remote_url))
        
        # GitHub
        elif "github.com" in remote_url:
            info["provider"] = "github"
            info.update(self._parse_github_url(remote_url))
        
        # Bitbucket
        elif "bitbucket.org" in remote_url:
            info["provider"] = "bitbucket"
            info.update(self._parse_bitbucket_url(remote_url))
        
        # Generic Git
        else:
            info["provider"] = "generic"
            info.update(self._parse_generic_url(remote_url))
        
        return info
    
    def _parse_gitlab_url(self, url: str) -> Dict[str, Any]:
        """Parse GitLab URL to extract project information."""
        # Handle different GitLab URL formats
        if url.startswith("git@"):
            # SSH format: git@gitlab.com:group/project.git
            parts = url.replace("git@", "").replace(".git", "").split(":")
            if len(parts) == 2:
                domain, path = parts
                path_parts = path.split("/")
                if len(path_parts) >= 2:
                    return {
                        "namespace": "/".join(path_parts[:-1]),
                        "project_name": path_parts[-1]
                    }
        elif url.startswith("https://") or url.startswith("http://"):
            # HTTP format: https://gitlab.com/group/project.git
            parts = url.replace(".git", "").split("/")
            if len(parts) >= 4:
                return {
                    "namespace": "/".join(parts[3:-1]),
                    "project_name": parts[-1]
                }
        
        return {}
    
    def _parse_github_url(self, url: str) -> Dict[str, Any]:
        """Parse GitHub URL to extract project information."""
        # Handle different GitHub URL formats
        if url.startswith("git@"):
            # SSH format: git@github.com:user/repo.git
            parts = url.replace("git@", "").replace(".git", "").split(":")
            if len(parts) == 2:
                path_parts = parts[1].split("/")
                if len(path_parts) >= 2:
                    return {
                        "namespace": path_parts[0],
                        "project_name": path_parts[1]
                    }
        elif url.startswith("https://") or url.startswith("http://"):
            # HTTP format: https://github.com/user/repo.git
            parts = url.replace(".git", "").split("/")
            if len(parts) >= 4:
                return {
                    "namespace": parts[3],
                    "project_name": parts[4]
                }
        
        return {}
    
    def _parse_bitbucket_url(self, url: str) -> Dict[str, Any]:
        """Parse Bitbucket URL to extract project information."""
        # Handle different Bitbucket URL formats
        if url.startswith("git@"):
            # SSH format: git@bitbucket.org:user/repo.git
            parts = url.replace("git@", "").replace(".git", "").split(":")
            if len(parts) == 2:
                path_parts = parts[1].split("/")
                if len(path_parts) >= 2:
                    return {
                        "namespace": path_parts[0],
                        "project_name": path_parts[1]
                    }
        elif url.startswith("https://") or url.startswith("http://"):
            # HTTP format: https://bitbucket.org/user/repo.git
            parts = url.replace(".git", "").split("/")
            if len(parts) >= 4:
                return {
                    "namespace": parts[3],
                    "project_name": parts[4]
                }
        
        return {}
    
    def _parse_generic_url(self, url: str) -> Dict[str, Any]:
        """Parse generic Git URL to extract project information."""
        # Try to extract project name from the end of the URL
        if url.endswith(".git"):
            url = url[:-4]
        
        parts = url.split("/")
        if len(parts) >= 2:
            return {
                "project_name": parts[-1]
            }
        
        return {}
    
    def find_repositories(self, search_path: Optional[Path] = None) -> List[GitRepositoryInfo]:
        """Find all Git repositories in a directory tree.
        
        Args:
            search_path: Path to search. Defaults to base_path.
            
        Returns:
            List of GitRepositoryInfo objects.
        """
        search_path = search_path or self.base_path
        repositories = []
        
        for item in search_path.iterdir():
            if item.is_dir() and not item.name.startswith("."):
                # Check if this directory is a Git repository
                repo_info = self.detect_repository(item)
                if repo_info.is_git_repo:
                    repositories.append(repo_info)
                
                # Recursively search subdirectories (but not .git directories)
                if item.name != ".git":
                    sub_repos = self.find_repositories(item)
                    repositories.extend(sub_repos)
        
        return repositories
