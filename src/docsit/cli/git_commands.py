"""
Git-related CLI commands for docsIT.
"""

import click
from pathlib import Path
from typing import Optional

from ..git.detector import GitRepositoryDetector
from ..git.analyzer import GitAnalyzer
from ..git.providers.gitlab import GitLabProvider


@click.group()
def git():
    """Git integration commands."""
    pass


@git.command()
@click.option("--path", "-p", default=".", help="Path to check for Git repositories")
@click.option("--recursive", "-r", is_flag=True, help="Search recursively for repositories")
def detect(path: str, recursive: bool):
    """Detect Git repositories in a directory."""
    check_path = Path(path).resolve()
    
    if not check_path.exists():
        click.echo(f"Error: Path {check_path} does not exist")
        return
    
    detector = GitRepositoryDetector(check_path)
    
    if recursive:
        click.echo(f"Searching for Git repositories in {check_path} (recursive)...")
        repositories = detector.find_repositories()
        
        if repositories:
            click.echo(f"Found {len(repositories)} repositories:")
            for repo in repositories:
                click.echo(f"  - {repo.path}")
                if repo.remote_url:
                    click.echo(f"    Remote: {repo.remote_url}")
                if repo.provider:
                    click.echo(f"    Provider: {repo.provider}")
                if repo.current_branch:
                    click.echo(f"    Branch: {repo.current_branch}")
                click.echo()
        else:
            click.echo("No Git repositories found.")
    else:
        click.echo(f"Checking if {check_path} is a Git repository...")
        repo_info = detector.detect_repository(check_path)
        
        if repo_info.is_git_repo:
            click.echo("✓ This is a Git repository")
            if repo_info.remote_url:
                click.echo(f"  Remote: {repo_info.remote_url}")
            if repo_info.provider:
                click.echo(f"  Provider: {repo_info.provider}")
            if repo_info.current_branch:
                click.echo(f"  Current branch: {repo_info.current_branch}")
            if repo_info.last_commit:
                click.echo(f"  Last commit: {repo_info.last_commit[:8]}")
        else:
            click.echo("✗ This is not a Git repository")


@git.command()
@click.option("--path", "-p", default=".", help="Path to the Git repository")
@click.option("--since", "-s", help="Show commits since this date (e.g., '7 days ago')")
@click.option("--author", "-a", help="Filter commits by author")
@click.option("--max-count", "-n", type=int, help="Maximum number of commits to show")
def history(path: str, since: Optional[str], author: Optional[str], max_count: Optional[int]):
    """Show commit history for a Git repository."""
    repo_path = Path(path).resolve()
    
    if not repo_path.exists():
        click.echo(f"Error: Path {repo_path} does not exist")
        return
    
    try:
        analyzer = GitAnalyzer(repo_path)
        commits = analyzer.get_commit_history(
            since=since,
            author=author,
            max_count=max_count
        )
        
        if commits:
            click.echo(f"Commit history for {repo_path}:")
            click.echo(f"Total commits: {len(commits)}")
            click.echo()
            
            for commit in commits:
                click.echo(f"Commit: {commit.hash[:8]}")
                click.echo(f"Author: {commit.author} <{commit.author_email}>")
                click.echo(f"Date: {commit.date}")
                click.echo(f"Message: {commit.message}")
                click.echo(f"Branch: {commit.branch}")
                click.echo(f"Files changed: {len(commit.files_changed)}")
                click.echo(f"Insertions: {commit.insertions}, Deletions: {commit.deletions}")
                click.echo("-" * 50)
        else:
            click.echo("No commits found.")
            
    except Exception as e:
        click.echo(f"Error analyzing repository: {e}")


@git.command()
@click.option("--path", "-p", default=".", help="Path to the Git repository")
def stats(path: str):
    """Show repository statistics."""
    repo_path = Path(path).resolve()
    
    if not repo_path.exists():
        click.echo(f"Error: Path {repo_path} does not exist")
        return
    
    try:
        analyzer = GitAnalyzer(repo_path)
        stats = analyzer.get_repository_stats()
        
        if stats:
            click.echo(f"Repository statistics for {repo_path}:")
            click.echo(f"Total commits: {stats.get('total_commits', 'N/A')}")
            click.echo(f"Total files: {stats.get('total_files', 'N/A')}")
            click.echo(f"Repository size: {stats.get('repository_size', 'N/A')}")
            click.echo(f"Active branches: {stats.get('active_branches', 'N/A')}")
            click.echo(f"Recent commits (30 days): {stats.get('recent_commits', 'N/A')}")
        else:
            click.echo("Could not retrieve repository statistics.")
            
    except Exception as e:
        click.echo(f"Error getting repository statistics: {e}")


@git.command()
@click.option("--path", "-p", default=".", help="Path to the Git repository")
@click.option("--since", "-s", help="Show documentation changes since this date")
def docs_changes(path: str, since: Optional[str]):
    """Show documentation changes in a Git repository."""
    repo_path = Path(path).resolve()
    
    if not repo_path.exists():
        click.echo(f"Error: Path {repo_path} does not exist")
        return
    
    try:
        analyzer = GitAnalyzer(repo_path)
        commits = analyzer.get_documentation_changes(since=since)
        
        if commits:
            click.echo(f"Documentation changes for {repo_path}:")
            if since:
                click.echo(f"Since: {since}")
            click.echo(f"Total commits: {len(commits)}")
            click.echo()
            
            for commit in commits:
                click.echo(f"Commit: {commit.hash[:8]}")
                click.echo(f"Author: {commit.author}")
                click.echo(f"Date: {commit.date}")
                click.echo(f"Message: {commit.message}")
                click.echo(f"Files changed: {', '.join(commit.files_changed)}")
                click.echo("-" * 50)
        else:
            click.echo("No documentation changes found.")
            
    except Exception as e:
        click.echo(f"Error getting documentation changes: {e}")


@git.command()
@click.option("--url", required=True, help="GitLab instance URL")
@click.option("--token", required=True, help="GitLab personal access token")
@click.option("--api-version", default="v4", help="GitLab API version")
def gitlab_test(url: str, token: str, api_version: str):
    """Test GitLab API connection."""
    config = {
        "url": url,
        "token": token,
        "api_version": api_version,
        "timeout": 30
    }
    
    try:
        provider = GitLabProvider(config)
        click.echo(f"Testing GitLab connection to {url}...")
        
        # Test authentication
        if provider.authenticate():
            click.echo("✓ Authentication successful")
            
            # Get current user
            user = provider.get_user()
            if user:
                click.echo(f"✓ Current user: {user.username}")
                click.echo(f"  Name: {user.name or 'N/A'}")
                click.echo(f"  Email: {user.email or 'N/A'}")
            else:
                click.echo("✗ Could not get current user")
        else:
            click.echo("✗ Authentication failed")
            
    except Exception as e:
        click.echo(f"Error testing GitLab connection: {e}")


@git.command()
@click.option("--path", "-p", default=".", help="Path to the Git repository")
def branches(path: str):
    """Show all branches in a Git repository."""
    repo_path = Path(path).resolve()
    
    if not repo_path.exists():
        click.echo(f"Error: Path {repo_path} does not exist")
        return
    
    try:
        analyzer = GitAnalyzer(repo_path)
        branches = analyzer.get_branches()
        
        if branches:
            click.echo(f"Branches in {repo_path}:")
            click.echo()
            
            for branch in branches:
                status = "✓" if branch.is_current else " "
                click.echo(f"{status} {branch.name}")
                click.echo(f"    Last commit: {branch.last_commit[:8]}")
                click.echo(f"    Last commit date: {branch.last_commit_date}")
                if branch.ahead_count > 0 or branch.behind_count > 0:
                    click.echo(f"    Status: {branch.behind_count} behind, {branch.ahead_count} ahead")
                click.echo()
        else:
            click.echo("No branches found.")
            
    except Exception as e:
        click.echo(f"Error getting branches: {e}")
