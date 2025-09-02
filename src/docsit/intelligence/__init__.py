"""
Intelligence Module for docsIT

This module provides AI-powered intelligent processes that enhance developer productivity:
- Project onboarding and setup intelligence
- Code quality analysis and recommendations
- Documentation gap analysis
- MCP server optimization
- Git workflow intelligence
- Testing strategy optimization
- Predictive maintenance
- Smart template optimization
"""

from .project_intelligence import ProjectIntelligence
from .code_quality_intelligence import CodeQualityIntelligence
from .documentation_intelligence import DocumentationIntelligence
from .mcp_intelligence import MCPIntelligence
from .git_intelligence import GitIntelligence
from .testing_intelligence import TestingIntelligence
from .maintenance_intelligence import MaintenanceIntelligence
from .ui_intelligence import UIIntelligence
from .rmf_intelligence import RMFIntelligence
from .manager import IntelligenceManager, IntelligenceReport

__all__ = [
    "ProjectIntelligence",
    "CodeQualityIntelligence", 
    "DocumentationIntelligence",
    "MCPIntelligence",
    "GitIntelligence",
    "TestingIntelligence",
    "MaintenanceIntelligence",
    "UIIntelligence",
    "RMFIntelligence",
    "IntelligenceManager",
    "IntelligenceReport"
]
