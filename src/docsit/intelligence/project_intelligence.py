"""
Project Intelligence Module

Provides intelligent project onboarding, setup recommendations, and best practices
based on project analysis and industry standards.
"""

import logging
import time
from pathlib import Path
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
import json

logger = logging.getLogger(__name__)

@dataclass
class ProjectRecommendation:
    """A recommendation for project improvement."""
    category: str
    title: str
    description: str
    priority: str  # "low", "medium", "high", "critical"
    impact: str    # "low", "medium", "high"
    effort: str    # "low", "medium", "high"
    action_items: List[str]
    resources: List[str]

@dataclass
class ProjectHealth:
    """Overall project health assessment."""
    score: float  # 0.0 - 1.0
    grade: str   # "A", "B", "C", "D", "F"
    strengths: List[str]
    weaknesses: List[str]
    recommendations: List[ProjectRecommendation]
    next_steps: List[str]
    analysis_time: float  # Time taken for analysis in seconds

class ProjectIntelligence:
    """Intelligent project analysis and recommendations."""
    
    def __init__(self, project_path: Path):
        self.project_path = project_path
        self.analysis_cache = {}
        
    def analyze_project_health(self) -> ProjectHealth:
        """Analyze overall project health and provide recommendations."""
        start_time = time.time()
        logger.info(f"🚀 Starting project health analysis for: {self.project_path}")
        
        # Analyze different aspects with progress tracking
        logger.info("🏗️ Analyzing project structure...")
        structure_score = self._analyze_project_structure()
        
        logger.info("📦 Analyzing dependencies...")
        dependency_score = self._analyze_dependencies()
        
        logger.info("📚 Analyzing documentation coverage...")
        documentation_score = self._analyze_documentation_coverage()
        
        logger.info("🧪 Analyzing testing coverage...")
        testing_score = self._analyze_testing_coverage()
        
        logger.info("🔧 Analyzing git health...")
        git_score = self._analyze_git_health()
        
        # Calculate overall score
        overall_score = (
            structure_score * 0.25 +
            dependency_score * 0.20 +
            documentation_score * 0.20 +
            testing_score * 0.20 +
            git_score * 0.15
        )
        
        # Generate grade
        grade = self._calculate_grade(overall_score)
        
        # Generate recommendations
        logger.info("💡 Generating recommendations...")
        recommendations = self._generate_recommendations(
            structure_score, dependency_score, documentation_score, 
            testing_score, git_score
        )
        
        # Identify strengths and weaknesses
        logger.info("📊 Identifying strengths and weaknesses...")
        strengths, weaknesses = self._identify_strengths_weaknesses(
            structure_score, dependency_score, documentation_score,
            testing_score, git_score
        )
        
        # Generate next steps
        logger.info("🎯 Generating next steps...")
        next_steps = self._generate_next_steps(recommendations)
        
        analysis_time = time.time() - start_time
        
        logger.info(f"✅ Project health analysis completed in {analysis_time:.2f} seconds")
        logger.info(f"🎯 Overall Project Health Score: {overall_score:.2f} ({grade})")
        
        return ProjectHealth(
            score=overall_score,
            grade=grade,
            strengths=strengths,
            weaknesses=weaknesses,
            recommendations=recommendations,
            next_steps=next_steps,
            analysis_time=analysis_time
        )
    
    def _analyze_project_structure(self) -> float:
        """Analyze project structure and organization."""
        score = 0.0
        
        # Check for standard Python project structure
        if (self.project_path / "src").exists():
            score += 0.3
        if (self.project_path / "tests").exists():
            score += 0.2
        if (self.project_path / "docs").exists():
            score += 0.2
        if (self.project_path / "README.md").exists():
            score += 0.1
        if (self.project_path / "pyproject.toml").exists():
            score += 0.1
        if (self.project_path / ".gitignore").exists():
            score += 0.1
            
        return min(score, 1.0)
    
    def _analyze_dependencies(self) -> float:
        """Analyze dependency health and security."""
        score = 0.0
        
        # Check for dependency files
        if (self.project_path / "requirements.txt").exists():
            score += 0.2
        if (self.project_path / "pyproject.toml").exists():
            score += 0.2
            
        # Check for virtual environment
        venv_paths = [
            self.project_path / ".venv",
            self.project_path / "venv",
            self.project_path / "env"
        ]
        if any(p.exists() for p in venv_paths):
            score += 0.3
            
        # Check for lock files
        if (self.project_path / "requirements.lock").exists():
            score += 0.2
        if (self.project_path / "poetry.lock").exists():
            score += 0.1
            
        return min(score, 1.0)
    
    def _analyze_documentation_coverage(self) -> float:
        """Analyze documentation coverage and quality."""
        score = 0.0
        
        # Check for various documentation files
        doc_files = [
            "README.md", "CHANGELOG.md", "CONTRIBUTING.md",
            "API.md", "INSTALLATION.md", "USAGE.md"
        ]
        
        found_docs = sum(1 for doc in doc_files 
                        if (self.project_path / doc).exists())
        score += min(found_docs * 0.15, 0.6)
        
        # Check for docstrings in Python files
        python_files = list(self.project_path.rglob("*.py"))
        if python_files:
            # This is a simplified check - in practice would analyze actual content
            score += 0.4
            
        return min(score, 1.0)
    
    def _analyze_testing_coverage(self) -> float:
        """Analyze testing coverage and quality."""
        score = 0.0
        
        # Check for test files
        test_files = list(self.project_path.rglob("test_*.py"))
        test_files.extend(list(self.project_path.rglob("*_test.py")))
        
        if test_files:
            score += 0.4
            
        # Check for test configuration
        if (self.project_path / "pytest.ini").exists():
            score += 0.2
        if (self.project_path / "tox.ini").exists():
            score += 0.2
        if (self.project_path / ".coveragerc").exists():
            score += 0.2
            
        return min(score, 1.0)
    
    def _analyze_git_health(self) -> float:
        """Analyze Git repository health."""
        score = 0.0
        
        if (self.project_path / ".git").exists():
            score += 0.5
            
            # Check for Git hooks
            hooks_path = self.project_path / ".git" / "hooks"
            if hooks_path.exists():
                score += 0.2
                
            # Check for CI/CD files
            ci_files = [".github", ".gitlab-ci.yml", ".travis.yml", "azure-pipelines.yml"]
            if any((self.project_path / f).exists() for f in ci_files):
                score += 0.3
                
        return min(score, 1.0)
    
    def _calculate_grade(self, score: float) -> str:
        """Calculate letter grade from score."""
        if score >= 0.9:
            return "A"
        elif score >= 0.8:
            return "B"
        elif score >= 0.7:
            return "C"
        elif score >= 0.6:
            return "D"
        else:
            return "F"
    
    def _generate_recommendations(self, structure_score: float, 
                                 dependency_score: float, 
                                 documentation_score: float,
                                 testing_score: float, 
                                 git_score: float) -> List[ProjectRecommendation]:
        """Generate intelligent recommendations based on scores."""
        recommendations = []
        
        # Structure recommendations
        if structure_score < 0.7:
            recommendations.append(ProjectRecommendation(
                category="Project Structure",
                title="Improve Project Organization",
                description="Your project could benefit from better organization following Python best practices.",
                priority="high" if structure_score < 0.5 else "medium",
                impact="high",
                effort="medium",
                action_items=[
                    "Create a src/ directory for source code",
                    "Add a tests/ directory for test files",
                    "Create a docs/ directory for documentation",
                    "Add a proper README.md file"
                ],
                resources=[
                    "https://packaging.python.org/en/latest/tutorials/packaging-projects/",
                    "https://docs.python-guide.org/writing/structure/"
                ]
            ))
        
        # Dependency recommendations
        if dependency_score < 0.7:
            recommendations.append(ProjectRecommendation(
                category="Dependencies",
                title="Improve Dependency Management",
                description="Better dependency management will improve project reliability and security.",
                priority="high" if dependency_score < 0.5 else "medium",
                impact="high",
                effort="low",
                action_items=[
                    "Use a virtual environment (.venv)",
                    "Pin dependency versions in requirements.txt",
                    "Consider using pyproject.toml for modern Python packaging"
                ],
                resources=[
                    "https://docs.python.org/3/tutorial/venv.html",
                    "https://pip.pypa.io/en/stable/reference/requirements-file-format/"
                ]
            ))
        
        # Documentation recommendations
        if documentation_score < 0.6:
            recommendations.append(ProjectRecommendation(
                category="Documentation",
                title="Enhance Documentation",
                description="Better documentation will help users and contributors understand your project.",
                priority="medium",
                impact="medium",
                effort="medium",
                action_items=[
                    "Add comprehensive README.md",
                    "Create API documentation",
                    "Add installation and usage instructions",
                    "Include contribution guidelines"
                ],
                resources=[
                    "https://www.makeareadme.com/",
                    "https://docs.readthedocs.io/en/stable/"
                ]
            ))
        
        # Testing recommendations
        if testing_score < 0.5:
            recommendations.append(ProjectRecommendation(
                category="Testing",
                title="Improve Testing Coverage",
                description="Better testing will improve code quality and reduce bugs.",
                priority="high",
                impact="high",
                effort="medium",
                action_items=[
                    "Add unit tests for core functionality",
                    "Configure pytest for testing",
                    "Add test coverage reporting",
                    "Set up CI/CD for automated testing"
                ],
                resources=[
                    "https://docs.pytest.org/en/stable/",
                    "https://coverage.readthedocs.io/"
                ]
            ))
        
        # Git recommendations
        if git_score < 0.5:
            recommendations.append(ProjectRecommendation(
                category="Version Control",
                title="Improve Git Workflow",
                description="Better Git practices will improve collaboration and project management.",
                priority="medium",
                impact="medium",
                effort="low",
                action_items=[
                    "Initialize Git repository if not present",
                    "Add .gitignore file",
                    "Set up branch protection rules",
                    "Configure Git hooks for quality checks"
                ],
                resources=[
                    "https://git-scm.com/book/en/v2",
                    "https://github.com/github/gitignore"
                ]
            ))
        
        return recommendations
    
    def _identify_strengths_weaknesses(self, structure_score: float,
                                      dependency_score: float,
                                      documentation_score: float,
                                      testing_score: float,
                                      git_score: float) -> tuple[List[str], List[str]]:
        """Identify project strengths and weaknesses."""
        strengths = []
        weaknesses = []
        
        if structure_score >= 0.8:
            strengths.append("Well-organized project structure")
        elif structure_score < 0.6:
            weaknesses.append("Project structure needs improvement")
            
        if dependency_score >= 0.8:
            strengths.append("Good dependency management")
        elif dependency_score < 0.6:
            weaknesses.append("Dependency management could be improved")
            
        if documentation_score >= 0.7:
            strengths.append("Good documentation coverage")
        elif documentation_score < 0.5:
            weaknesses.append("Documentation coverage is insufficient")
            
        if testing_score >= 0.7:
            strengths.append("Good testing practices")
        elif testing_score < 0.5:
            weaknesses.append("Testing coverage needs improvement")
            
        if git_score >= 0.7:
            strengths.append("Good version control practices")
        elif git_score < 0.5:
            weaknesses.append("Version control setup could be improved")
            
        return strengths, weaknesses
    
    def _generate_next_steps(self, recommendations: List[ProjectRecommendation]) -> List[str]:
        """Generate actionable next steps from recommendations."""
        next_steps = []
        
        # Sort recommendations by priority and impact
        sorted_recs = sorted(
            recommendations,
            key=lambda r: (self._priority_score(r.priority), self._impact_score(r.impact))
        )
        
        for rec in sorted_recs[:3]:  # Top 3 recommendations
            next_steps.append(f"Address {rec.category}: {rec.title}")
            
        return next_steps
    
    def _priority_score(self, priority: str) -> int:
        """Convert priority string to numeric score for sorting."""
        return {"critical": 4, "high": 3, "medium": 2, "low": 1}.get(priority, 2)
    
    def _impact_score(self, impact: str) -> int:
        """Convert impact string to numeric score for sorting."""
        return {"high": 3, "medium": 2, "low": 1}.get(impact, 2)
    
    def get_project_insights(self) -> Dict[str, Any]:
        """Get comprehensive project insights and recommendations."""
        health = self.analyze_project_health()
        
        return {
            "project_name": self.project_path.name,
            "health_score": health.score,
            "grade": health.grade,
            "strengths": health.strengths,
            "weaknesses": health.weaknesses,
            "recommendations": [
                {
                    "category": rec.category,
                    "title": rec.title,
                    "description": rec.description,
                    "priority": rec.priority,
                    "impact": rec.impact,
                    "effort": rec.effort,
                    "action_items": rec.action_items,
                    "resources": rec.resources
                }
                for rec in health.recommendations
            ],
            "next_steps": health.next_steps,
            "summary": f"Project {self.project_path.name} has a health score of {health.score:.2f} ({health.grade})"
        }
