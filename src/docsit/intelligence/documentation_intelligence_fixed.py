"""
Documentation Intelligence Module (Fixed Version)

Provides intelligent documentation gap analysis, coverage assessment,
and automated documentation improvement suggestions with proper file filtering.
"""

import logging
import time
from pathlib import Path
from typing import Dict, Any, List
from dataclasses import dataclass
import re
import ast
from tqdm import tqdm

logger = logging.getLogger(__name__)

@dataclass
class DocumentationGap:
    """A documentation gap identified during analysis."""
    file_path: str
    line_number: int
    gap_type: str  # "missing_docstring", "incomplete_docstring", "missing_readme", etc.
    severity: str  # "low", "medium", "high", "critical"
    description: str
    suggestion: str
    category: str  # "api", "user_guide", "developer_guide", "examples"

@dataclass
class DocumentationReport:
    """Comprehensive documentation analysis report."""
    overall_coverage: float  # 0.0 - 1.0
    grade: str  # "A", "B", "C", "D", "F"
    total_gaps: int
    gaps_by_severity: Dict[str, int]
    gaps_by_category: Dict[str, int]
    gaps: List[DocumentationGap]
    recommendations: List[str]
    coverage_metrics: Dict[str, Any]
    documentation_health: float
    analysis_time: float  # Time taken for analysis in seconds
    files_analyzed: int   # Number of files actually analyzed

class DocumentationIntelligence:
    """Intelligent documentation analysis and recommendations."""
    
    def __init__(self, project_path: Path):
        self.project_path = project_path
        self.analysis_cache = {}
        
        # Directories to exclude from analysis
        self.exclude_dirs = {
            '.venv', 'venv', 'env', '__pycache__', '.git', 'node_modules',
            'build', 'dist', 'target', 'bin', 'obj', '.pytest_cache',
            'coverage', '.coverage', 'htmlcov', 'logs', 'tmp', 'temp'
        }
        
        # File patterns to exclude
        self.exclude_patterns = [
            r'\.pyc$', r'\.pyo$', r'\.pyd$', r'\.so$', r'\.dll$',
            r'\.exe$', r'\.bat$', r'\.sh$', r'\.ps1$'
        ]
        
    def _should_analyze_file(self, file_path: Path) -> bool:
        """Determine if a file should be analyzed."""
        # Check if file is in excluded directories
        for part in file_path.parts:
            if part in self.exclude_dirs:
                return False
        
        # Check if file matches excluded patterns
        for pattern in self.exclude_patterns:
            if re.search(pattern, str(file_path)):
                return False
        
        # Only analyze Python files
        if not file_path.suffix == '.py':
            return False
            
        return True
    
    def _get_analyzable_files(self) -> List[Path]:
        """Get list of Python files that should be analyzed."""
        logger.info("🔍 Scanning for Python files to analyze...")
        
        all_python_files = list(self.project_path.rglob("*.py"))
        analyzable_files = [f for f in all_python_files if self._should_analyze_file(f)]
        
        logger.info(f"📁 Found {len(all_python_files)} Python files total")
        logger.info(f"✅ Selected {len(analyzable_files)} files for analysis (excluding virtual env, cache, etc.)")
        
        # Log some examples of excluded files
        excluded_files = [f for f in all_python_files if not self._should_analyze_file(f)]
        if excluded_files:
            logger.info(f"🚫 Excluded {len(excluded_files)} files (virtual env, cache, etc.)")
            if len(excluded_files) <= 5:
                for f in excluded_files[:5]:
                    logger.debug(f"   Excluded: {f}")
            else:
                logger.debug(f"   Excluded: {len(excluded_files)} files (virtual env, cache, etc.)")
        
        return analyzable_files
        
    def _create_empty_report(self) -> DocumentationReport:
        """Create an empty report for cases where no files are found."""
        return DocumentationReport(
            overall_coverage=0.0,
            grade="N/A",
            total_gaps=0,
            gaps_by_severity={"critical": 0, "high": 0, "medium": 0, "low": 0},
            gaps_by_category={},
            gaps=[],
            recommendations=[],
            coverage_metrics={},
            documentation_health=0.0,
            analysis_time=0.0,
            files_analyzed=0
        )
        
    def analyze_documentation(self) -> DocumentationReport:
        """Analyze overall documentation coverage and quality."""
        start_time = time.time()
        logger.info(f"🚀 Starting documentation analysis for: {self.project_path}")
        
        # Get files to analyze
        python_files = self._get_analyzable_files()
        if not python_files:
            logger.info("📝 No Python files found to analyze")
            return self._create_empty_report()
        
        logger.info(f"🔍 Analyzing documentation in {len(python_files)} Python files...")
        
        # Analyze different documentation aspects with progress tracking
        logger.info("📚 Analyzing API documentation coverage...")
        api_coverage = self._analyze_api_documentation()
        
        logger.info("📖 Analyzing user guide coverage...")
        user_guide_coverage = self._analyze_user_guide_coverage()
        
        logger.info("🔧 Analyzing developer guide coverage...")
        developer_guide_coverage = self._analyze_developer_guide_coverage()
        
        logger.info("💡 Analyzing examples coverage...")
        examples_coverage = self._analyze_examples_coverage()
        
        logger.info("📊 Analyzing overall coverage...")
        overall_coverage = self._analyze_overall_coverage()
        
        # Calculate overall score
        overall_score = (
            api_coverage * 0.35 +
            user_guide_coverage * 0.25 +
            developer_guide_coverage * 0.25 +
            examples_coverage * 0.15
        )
        
        # Generate grade
        grade = self._calculate_grade(overall_score)
        
        # Find documentation gaps with progress tracking
        logger.info("🔍 Finding documentation gaps...")
        gaps = self._find_documentation_gaps()
        
        # Categorize gaps
        logger.info("📋 Categorizing gaps...")
        gaps_by_severity = self._categorize_gaps_by_severity(gaps)
        gaps_by_category = self._categorize_gaps_by_category(gaps)
        
        # Generate recommendations
        logger.info("💡 Generating recommendations...")
        recommendations = self._generate_documentation_recommendations(gaps, overall_score)
        
        # Calculate coverage metrics
        coverage_metrics = {
            "api_coverage": api_coverage,
            "user_guide_coverage": user_guide_coverage,
            "developer_guide_coverage": developer_guide_coverage,
            "examples_coverage": examples_coverage,
            "overall_coverage": overall_coverage
        }
        
        # Calculate documentation health
        documentation_health = self._calculate_documentation_health(gaps, overall_score)
        
        analysis_time = time.time() - start_time
        
        logger.info(f"✅ Documentation analysis completed in {analysis_time:.2f} seconds")
        logger.info(f"📊 Analyzed {len(python_files)} files, found {len(gaps)} gaps")
        logger.info(f"🎯 Overall Documentation Score: {overall_score:.2f} ({grade})")
        
        return DocumentationReport(
            overall_coverage=overall_score,
            grade=grade,
            total_gaps=len(gaps),
            gaps_by_severity=gaps_by_severity,
            gaps_by_category=gaps_by_category,
            gaps=gaps,
            recommendations=recommendations,
            coverage_metrics=coverage_metrics,
            documentation_health=documentation_health,
            analysis_time=analysis_time,
            files_analyzed=len(python_files)
        )
    
    def _analyze_api_documentation(self) -> float:
        """Analyze API documentation coverage."""
        score = 0.0
        
        # Check for API documentation files
        api_docs = [
            "API.md", "api.md", "API.rst", "api.rst",
            "docs/api.md", "docs/API.md", "docs/api.rst", "docs/API.rst"
        ]
        
        found_api_docs = sum(1 for doc in api_docs 
                           if (self.project_path / doc).exists())
        score += min(found_api_docs * 0.3, 0.6)
        
        # Check for docstrings in Python files (use filtered list)
        python_files = self._get_analyzable_files()
        if python_files:
            docstring_coverage = self._analyze_docstring_coverage(python_files)
            score += docstring_coverage * 0.4
            
        return min(score, 1.0)
    
    def _analyze_user_guide_coverage(self) -> float:
        """Analyze user guide documentation coverage."""
        score = 0.0
        
        # Check for user guide files
        user_guide_files = [
            "README.md", "USAGE.md", "usage.md", "USER_GUIDE.md",
            "docs/README.md", "docs/USAGE.md", "docs/user-guide.md"
        ]
        
        found_user_guides = sum(1 for doc in user_guide_files 
                              if (self.project_path / doc).exists())
        score += min(found_user_guides * 0.4, 0.8)
        
        # Check for installation instructions
        install_files = [
            "INSTALL.md", "INSTALLATION.md", "SETUP.md",
            "docs/install.md", "docs/setup.md"
        ]
        
        found_install = sum(1 for doc in install_files 
                          if (self.project_path / doc).exists())
        score += min(found_install * 0.2, 0.2)
        
        return min(score, 1.0)
    
    def _analyze_developer_guide_coverage(self) -> float:
        """Analyze developer guide documentation coverage."""
        score = 0.0
        
        # Check for developer documentation
        dev_docs = [
            "CONTRIBUTING.md", "DEVELOPMENT.md", "DEVELOPER.md",
            "docs/contributing.md", "docs/development.md", "docs/developer.md"
        ]
        
        found_dev_docs = sum(1 for doc in dev_docs 
                           if (self.project_path / doc).exists())
        score += min(found_dev_docs * 0.3, 0.6)
        
        # Check for code comments and inline documentation (use filtered list)
        python_files = self._get_analyzable_files()
        if python_files:
            comment_coverage = self._analyze_comment_coverage(python_files)
            score += comment_coverage * 0.4
            
        return min(score, 1.0)
    
    def _analyze_examples_coverage(self) -> float:
        """Analyze examples and tutorials coverage."""
        score = 0.0
        
        # Check for examples directory
        examples_dirs = ["examples", "samples", "tutorials", "demo"]
        if any((self.project_path / d).exists() for d in examples_dirs):
            score += 0.4
            
        # Check for example files
        example_files = list(self.project_path.rglob("example*.py"))
        example_files.extend(list(self.project_path.rglob("demo*.py")))
        example_files.extend(list(self.project_path.rglob("tutorial*.py")))
        
        if example_files:
            score += min(len(example_files) * 0.1, 0.4)
            
        # Check for example documentation
        example_docs = [
            "EXAMPLES.md", "examples.md", "TUTORIALS.md",
            "docs/examples.md", "docs/tutorials.md"
        ]
        
        found_example_docs = sum(1 for doc in example_docs 
                               if (self.project_path / doc).exists())
        score += min(found_example_docs * 0.2, 0.2)
        
        return min(score, 1.0)
    
    def _analyze_overall_coverage(self) -> float:
        """Analyze overall documentation coverage."""
        score = 0.0
        
        # Check for essential documentation files
        essential_docs = [
            "README.md", "CHANGELOG.md", "LICENSE", "LICENSE.txt",
            "docs/README.md", "docs/changelog.md"
        ]
        
        found_essential = sum(1 for doc in essential_docs 
                            if (self.project_path / doc).exists())
        score += min(found_essential * 0.25, 1.0)
        
        return min(score, 1.0)
    
    def _analyze_docstring_coverage(self, python_files: List[Path]) -> float:
        """Analyze docstring coverage in Python files."""
        total_functions = 0
        documented_functions = 0
        
        logger.info(f"📝 Analyzing docstring coverage in {len(python_files)} Python files...")
        
        # Create progress bar for docstring analysis
        with tqdm(total=len(python_files), desc="Docstring Analysis", 
                 unit="file", ncols=100, colour="blue") as pbar:
            
            for i, file_path in enumerate(python_files):
                # Update progress bar description
                pbar.set_description(f"Analyzing: {file_path.name}")
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                    tree = ast.parse(content)
                    
                    for node in ast.walk(tree):
                        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                            total_functions += 1
                            if ast.get_docstring(node):
                                documented_functions += 1
                                
                except Exception as e:
                    logger.warning(f"⚠️ Error analyzing {file_path}: {e}")
                    continue
                finally:
                    # Update progress with current status
                    coverage_pct = (documented_functions/total_functions*100) if total_functions > 0 else 0
                    pbar.set_postfix({
                        'Functions': total_functions,
                        'Documented': documented_functions,
                        'Coverage': f"{coverage_pct:.1f}%",
                        'Current': file_path.name[:20] + "..." if len(file_path.name) > 20 else file_path.name
                    })
                    pbar.update(1)
        
        if total_functions == 0:
            return 1.0
            
        coverage = documented_functions / total_functions
        logger.info(f"📊 Docstring coverage: {documented_functions}/{total_functions} functions documented ({coverage:.1%})")
        return coverage
    
    def _analyze_comment_coverage(self, python_files: List[Path]) -> float:
        """Analyze comment coverage in Python files."""
        total_lines = 0
        comment_lines = 0
        
        logger.info(f"💬 Analyzing comment coverage in {len(python_files)} Python files...")
        
        # Create progress bar for comment analysis
        with tqdm(total=len(python_files), desc="Comment Analysis", 
                 unit="file", ncols=100, colour="cyan") as pbar:
            
            for i, file_path in enumerate(python_files):
                # Update progress bar description
                pbar.set_description(f"Analyzing: {file_path.name}")
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                        
                    total_lines += len(lines)
                    
                    for line in lines:
                        stripped = line.strip()
                        if stripped.startswith('#') or stripped.startswith('"""') or stripped.startswith("'''"):
                            comment_lines += 1
                            
                except Exception as e:
                    logger.warning(f"⚠️ Error analyzing {file_path}: {e}")
                    continue
                finally:
                    # Update progress with current status
                    coverage_pct = (comment_lines/total_lines*100) if total_lines > 0 else 0
                    pbar.set_postfix({
                        'Lines': total_lines,
                        'Comments': comment_lines,
                        'Coverage': f"{coverage_pct:.1f}%",
                        'Current': file_path.name[:20] + "..." if len(file_path.name) > 20 else file_path.name
                    })
                    pbar.update(1)
        
        if total_lines == 0:
            return 1.0
            
        coverage = min(comment_lines / total_lines, 1.0)
        logger.info(f"💬 Comment coverage: {comment_lines}/{total_lines} lines commented ({coverage:.1%})")
        return coverage
    
    def _find_documentation_gaps(self) -> List[DocumentationGap]:
        """Find specific documentation gaps."""
        gaps = []
        
        # Check for missing README
        if not (self.project_path / "README.md").exists():
            gaps.append(DocumentationGap(
                file_path="README.md",
                line_number=1,
                gap_type="missing_readme",
                severity="critical",
                description="Missing README.md file",
                suggestion="Create a comprehensive README.md with project description, installation, and usage",
                category="user_guide"
            ))
        
        # Check for missing API documentation
        api_docs = ["API.md", "api.md", "docs/api.md", "docs/API.md"]
        if not any((self.project_path / doc).exists() for doc in api_docs):
            gaps.append(DocumentationGap(
                file_path="API.md",
                line_number=1,
                gap_type="missing_api_docs",
                severity="high",
                description="Missing API documentation",
                suggestion="Create API.md or docs/api.md with comprehensive API reference",
                category="api"
            ))
        
        # Check for missing contributing guidelines
        contributing_docs = ["CONTRIBUTING.md", "docs/contributing.md"]
        if not any((self.project_path / doc).exists() for doc in contributing_docs):
            gaps.append(DocumentationGap(
                file_path="CONTRIBUTING.md",
                line_number=1,
                gap_type="missing_contributing",
                severity="medium",
                description="Missing contributing guidelines",
                suggestion="Create CONTRIBUTING.md with contribution guidelines and development setup",
                category="developer_guide"
            ))
        
        # Check for missing examples
        examples_dirs = ["examples", "samples", "tutorials"]
        if not any((self.project_path / d).exists() for d in examples_dirs):
            gaps.append(DocumentationGap(
                file_path="examples/",
                line_number=1,
                gap_type="missing_examples",
                severity="medium",
                description="Missing examples and tutorials",
                suggestion="Create examples/ directory with sample code and tutorials",
                category="examples"
            ))
        
        # Check Python files for missing docstrings
        python_files = self._get_analyzable_files()
        for file_path in python_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                tree = ast.parse(content)
                
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        if not ast.get_docstring(node):
                            gaps.append(DocumentationGap(
                                file_path=str(file_path),
                                line_number=node.lineno,
                                gap_type="missing_docstring",
                                severity="medium",
                                description=f"Function '{node.name}' missing docstring",
                                suggestion="Add a comprehensive docstring explaining the function's purpose, parameters, and return value",
                                category="api"
                            ))
                            
            except Exception as e:
                logger.warning(f"Error analyzing {file_path}: {e}")
                continue
        
        return gaps
    
    def _categorize_gaps_by_severity(self, gaps: List[DocumentationGap]) -> Dict[str, int]:
        """Categorize gaps by severity level."""
        categories = {"critical": 0, "high": 0, "medium": 0, "low": 0}
        for gap in gaps:
            categories[gap.severity] += 1
        return categories
    
    def _categorize_gaps_by_category(self, gaps: List[DocumentationGap]) -> Dict[str, int]:
        """Categorize gaps by category."""
        categories = {}
        for gap in gaps:
            categories[gap.category] = categories.get(gap.category, 0) + 1
        return categories
    
    def _generate_documentation_recommendations(self, gaps: List[DocumentationGap], overall_score: float) -> List[str]:
        """Generate actionable recommendations based on gaps and score."""
        recommendations = []
        
        if overall_score < 0.5:
            recommendations.append("Focus on creating essential documentation first (README, API docs)")
        
        if gaps:
            # Group gaps by category and suggest improvements
            gaps_by_category = self._categorize_gaps_by_category(gaps)
            
            if "user_guide" in gaps_by_category:
                recommendations.append("Create comprehensive user documentation and installation guides")
            
            if "api" in gaps_by_category:
                recommendations.append("Document all public APIs with clear examples and usage patterns")
            
            if "developer_guide" in gaps_by_category:
                recommendations.append("Provide development setup and contribution guidelines")
            
            if "examples" in gaps_by_category:
                recommendations.append("Add code examples and tutorials for common use cases")
        
        if not recommendations:
            recommendations.append("Documentation coverage is excellent! Consider adding advanced topics and tutorials.")
        
        return recommendations
    
    def _calculate_documentation_health(self, gaps: List[DocumentationGap], overall_score: float) -> float:
        """Calculate overall documentation health score."""
        # Base health on overall coverage
        health = overall_score
        
        # Penalize for critical and high severity gaps
        critical_gaps = sum(1 for gap in gaps if gap.severity == "critical")
        high_gaps = sum(1 for gap in gaps if gap.severity == "high")
        
        health -= (critical_gaps * 0.1 + high_gaps * 0.05)
        
        return max(0.0, min(1.0, health))
    
    def _calculate_grade(self, score: float) -> str:
        """Calculate letter grade from numerical score."""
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
    
    def get_documentation_insights(self) -> Dict[str, Any]:
        """Get comprehensive documentation insights and recommendations."""
        try:
            report = self.analyze_documentation()
            
            return {
                "overall_coverage": report.overall_coverage,
                "grade": report.grade,
                "total_gaps": report.total_gaps,
                "gaps_by_severity": report.gaps_by_severity,
                "gaps_by_category": report.gaps_by_category,
                "recommendations": report.recommendations,
                "coverage_metrics": report.coverage_metrics,
                "documentation_health": report.documentation_health,
                "analysis_time": report.analysis_time,
                "files_analyzed": report.files_analyzed,
                "summary": f"Documentation coverage: {report.overall_coverage:.2f} ({report.grade}) with {report.total_gaps} gaps"
            }
            
        except Exception as e:
            logger.error(f"Error getting documentation insights: {e}")
            return {
                "status": "Error",
                "error": str(e),
                "overall_coverage": 0.0,
                "grade": "F",
                "total_gaps": 0,
                "gaps_by_severity": {},
                "gaps_by_category": {},
                "recommendations": ["Fix analysis errors and retry"],
                "coverage_metrics": {},
                "documentation_health": 0.0,
                "analysis_time": 0.0,
                "files_analyzed": 0,
                "summary": f"Analysis failed: {str(e)}"
            }
