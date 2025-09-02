"""
Git integration module for docsIT.

This module provides Git repository detection, commit history tracking,
diff analysis, and integration with various Git providers.
"""

from .detector import GitRepositoryDetector
from .analyzer import GitAnalyzer
from .providers.gitlab import GitLabProvider
from .providers.github import GitHubProvider
from .providers.bitbucket import BitbucketProvider

__all__ = [
    "GitRepositoryDetector",
    "GitAnalyzer",
    "GitLabProvider",
    "GitHubProvider",
    "BitbucketProvider",
]
