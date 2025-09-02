"""
Git provider integrations for docsIT.

This module provides integrations with various Git hosting providers
including GitLab, GitHub, and Bitbucket.
"""

from .base import BaseGitProvider
from .gitlab import GitLabProvider
from .github import GitHubProvider
from .bitbucket import BitbucketProvider

__all__ = [
    "BaseGitProvider",
    "GitLabProvider",
    "GitHubProvider",
    "BitbucketProvider",
]
