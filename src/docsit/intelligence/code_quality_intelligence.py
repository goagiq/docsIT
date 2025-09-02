"""
Code Quality Intelligence Module

Provides intelligent code quality analysis, best practices recommendations,
and automated code improvement suggestions.
"""

import logging
import time
from pathlib import Path
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
import ast
import re
from tqdm import tqdm

logger = logging.getLogger(__name__)

@dataclass
class CodeIssue:
    """A code quality issue found during analysis."""
    file_path: str
    line_number: int
    issue_type: str
    severity: str  # "low", "medium", "high", "critical"
    message: str
    suggestion: str
    category: str  # "style", "complexity", "security", "performance", "maintainability"

@dataclass
class CodeQualityReport:
    """Comprehensive code quality analysis report."""
    overall_score: float  # 0.0 - 1.0
    grade: str  # "A", "B", "C", "D", "F"
    total_issues: int
    issues_by_severity: Dict[str, int]
    issues_by_category: Dict[str, int]
    issues: List[CodeIssue]
    recommendations: List[str]
    complexity_metrics: Dict[str, Any]
    maintainability_index: float
    analysis_time: float  # Time taken for analysis in seconds
    files_analyzed: int   # Number of files actually analyzed

class CodeQualityIntelligence:
    """Intelligent code quality analysis and recommendations."""
    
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
        logger.info(f"✅ Selected {len(analyzable_files)} files for analysis")
        
        # Log some examples of excluded files
        excluded_files = [f for f in all_python_files if not self._should_analyze_file(f)]
        if excluded_files:
            logger.info(f"🚫 Excluded {len(excluded_files)} files (virtual env, cache, etc.)")
            if len(excluded_files) <= 5:
                for f in excluded_files:
                    logger.debug(f"   Excluded: {f}")
            else:
                logger.debug(f"   Excluded: {len(excluded_files)} files (virtual env, cache, etc.)")
        
        return analyzable_files
        
    def analyze_code_quality(self) -> CodeQualityReport:
        """Analyze overall code quality and provide recommendations."""
        start_time = time.time()
        logger.info(f"🚀 Starting code quality analysis for: {self.project_path}")
        
        # Get files to analyze
        python_files = self._get_analyzable_files()
        if not python_files:
            logger.info("📝 No Python files found to analyze")
            return self._create_empty_report()
        
        # Analyze each file with progress tracking
        all_issues = []
        complexity_metrics = {}
        total_lines = 0
        files_analyzed = 0
        
        logger.info(f"🔍 Analyzing {len(python_files)} Python files...")
        
        # Create progress bar
        with tqdm(total=len(python_files), desc="Code Quality Analysis", 
                 unit="file", ncols=100, colour="green") as pbar:
            
            for i, file_path in enumerate(python_files):
                # Update progress bar description
                pbar.set_description(f"Analyzing: {file_path.name}")
                
                try:
                    # Log current file being processed
                    logger.debug(f"📄 Processing file {i+1}/{len(python_files)}: {file_path.name}")
                    
                    file_issues, file_metrics, lines = self._analyze_file(file_path)
                    all_issues.extend(file_issues)
                    complexity_metrics[file_path.name] = file_metrics
                    total_lines += lines
                    files_analyzed += 1
                    
                    # Update progress with current status
                    pbar.set_postfix({
                        'Issues': len(all_issues),
                        'Files': f"{i+1}/{len(python_files)}",
                        'Current': file_path.name[:20] + "..." if len(file_path.name) > 20 else file_path.name
                    })
                    
                except Exception as e:
                    logger.warning(f"⚠️ Error analyzing {file_path}: {e}")
                    continue
                finally:
                    pbar.update(1)
        
        analysis_time = time.time() - start_time
        
        logger.info(f"✅ Code quality analysis completed in {analysis_time:.2f} seconds")
        logger.info(f"📊 Analyzed {files_analyzed} files, found {len(all_issues)} issues")
        
        # Calculate overall metrics
        logger.info("🧮 Calculating quality metrics...")
        overall_score = self._calculate_quality_score(all_issues, total_lines)
        grade = self._calculate_grade(overall_score)
        
        # Categorize issues
        logger.info("📋 Categorizing issues...")
        issues_by_severity = self._categorize_issues_by_severity(all_issues)
        issues_by_category = self._categorize_issues_by_category(all_issues)
        
        # Generate recommendations
        logger.info("💡 Generating recommendations...")
        recommendations = self._generate_quality_recommendations(all_issues, complexity_metrics)
        
        # Calculate maintainability index
        logger.info("📈 Calculating maintainability index...")
        maintainability_index = self._calculate_maintainability_index(complexity_metrics, all_issues)
        
        logger.info(f"🎯 Overall Quality Score: {overall_score:.2f} ({grade})")
        
        return CodeQualityReport(
            overall_score=overall_score,
            grade=grade,
            total_issues=len(all_issues),
            issues_by_severity=issues_by_severity,
            issues_by_category=issues_by_category,
            issues=all_issues,
            recommendations=recommendations,
            complexity_metrics=complexity_metrics,
            maintainability_index=maintainability_index,
            analysis_time=analysis_time,
            files_analyzed=files_analyzed
        )
    
    def _analyze_file(self, file_path: Path) -> tuple[List[CodeIssue], Dict[str, Any], int]:
        """Analyze a single Python file for quality issues."""
        issues = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                lines = content.splitlines()
                
            # Parse AST
            tree = ast.parse(content)
            
            # Analyze various aspects
            issues.extend(self._check_complexity(tree, file_path, lines))
            issues.extend(self._check_naming_conventions(tree, file_path, lines))
            issues.extend(self._check_code_structure(tree, file_path, lines))
            issues.extend(self._check_security_issues(tree, file_path, lines))
            issues.extend(self._check_performance_issues(tree, file_path, lines))
            
            # Calculate complexity metrics
            metrics = self._calculate_file_metrics(tree, len(lines))
            
            return issues, metrics, len(lines)
            
        except Exception as e:
            logger.warning(f"Error parsing {file_path}: {e}")
            return [], {}, 0
    
    def _check_complexity(self, tree: ast.AST, file_path: Path, lines: List[str]) -> List[CodeIssue]:
        """Check for code complexity issues."""
        issues = []
        
        # Check cyclomatic complexity
        complexity = self._calculate_cyclomatic_complexity(tree)
        if complexity > 10:
            issues.append(CodeIssue(
                file_path=str(file_path),
                line_number=1,  # Approximate
                issue_type="high_complexity",
                severity="high" if complexity > 15 else "medium",
                message=f"Function has high cyclomatic complexity ({complexity})",
                suggestion="Consider breaking down complex functions into smaller, focused functions",
                category="complexity"
            ))
        
        # Check function length
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if len(node.body) > 20:
                    issues.append(CodeIssue(
                        file_path=str(file_path),
                        line_number=node.lineno,
                        issue_type="long_function",
                        severity="medium",
                        message=f"Function '{node.name}' is too long ({len(node.body)} lines)",
                        suggestion="Consider breaking down long functions into smaller, focused functions",
                        category="complexity"
                    ))
        
        return issues
    
    def _check_naming_conventions(self, tree: ast.AST, file_path: Path, lines: List[str]) -> List[CodeIssue]:
        """Check for naming convention violations."""
        issues = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # Check function naming (should be snake_case)
                if not re.match(r'^[a-z_][a-z0-9_]*$', node.name):
                    issues.append(CodeIssue(
                        file_path=str(file_path),
                        line_number=node.lineno,
                        issue_type="naming_convention",
                        severity="low",
                        message=f"Function '{node.name}' should follow snake_case convention",
                        suggestion="Rename function to follow Python naming conventions",
                        category="style"
                    ))
            
            elif isinstance(node, ast.ClassDef):
                # Check class naming (should be PascalCase)
                if not re.match(r'^[A-Z][a-zA-Z0-9]*$', node.name):
                    issues.append(CodeIssue(
                        file_path=str(file_path),
                        line_number=node.lineno,
                        issue_type="naming_convention",
                        severity="low",
                        message=f"Class '{node.name}' should follow PascalCase convention",
                        suggestion="Rename class to follow Python naming conventions",
                        category="style"
                    ))
        
        return issues
    
    def _check_code_structure(self, tree: ast.AST, file_path: Path, lines: List[str]) -> List[CodeIssue]:
        """Check for code structure issues."""
        issues = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                # Check for wildcard imports
                for alias in node.names:
                    if alias.name == '*':
                        issues.append(CodeIssue(
                            file_path=str(file_path),
                            line_number=node.lineno,
                            issue_type="wildcard_import",
                            severity="medium",
                            message="Wildcard import detected",
                            suggestion="Use specific imports instead of wildcard imports",
                            category="style"
                        ))
            
            elif isinstance(node, ast.Try):
                # Check for bare except clauses
                for handler in node.handlers:
                    if handler.type is None:
                        issues.append(CodeIssue(
                            file_path=str(file_path),
                            line_number=handler.lineno,
                            issue_type="bare_except",
                            severity="high",
                            message="Bare except clause detected",
                            suggestion="Specify exception types to catch",
                            category="style"
                        ))
        
        return issues
    
    def _check_security_issues(self, tree: ast.AST, file_path: Path, lines: List[str]) -> List[CodeIssue]:
        """Check for potential security issues."""
        issues = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    # Check for dangerous functions
                    dangerous_funcs = ['eval', 'exec', 'input']
                    if node.func.id in dangerous_funcs:
                        issues.append(CodeIssue(
                            file_path=str(file_path),
                            line_number=node.lineno,
                            issue_type="security_risk",
                            severity="critical",
                            message=f"Use of potentially dangerous function '{node.func.id}'",
                            suggestion="Avoid using eval/exec/input in production code",
                            category="security"
                        ))
        
        return issues
    
    def _check_performance_issues(self, tree: ast.AST, file_path: Path, lines: List[str]) -> List[CodeIssue]:
        """Check for potential performance issues."""
        issues = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.ListComp):
                # Check for nested list comprehensions
                if any(isinstance(n, ast.ListComp) for n in ast.walk(node)):
                    issues.append(CodeIssue(
                        file_path=str(file_path),
                        line_number=node.lineno,
                        issue_type="nested_comprehension",
                        severity="low",
                        message="Nested list comprehension detected",
                        suggestion="Consider using generator expressions for better performance",
                        category="performance"
                    ))
        
        return issues
    
    def _calculate_file_metrics(self, tree: ast.AST, total_lines: int) -> Dict[str, Any]:
        """Calculate complexity metrics for a file."""
        functions = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
        classes = [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]
        
        return {
            "total_lines": total_lines,
            "function_count": len(functions),
            "class_count": len(classes),
            "cyclomatic_complexity": self._calculate_cyclomatic_complexity(tree),
            "average_function_length": total_lines / max(len(functions), 1),
            "average_class_length": total_lines / max(len(classes), 1)
        }
    
    def _calculate_cyclomatic_complexity(self, tree: ast.AST) -> int:
        """Calculate cyclomatic complexity of an AST."""
        complexity = 1  # Base complexity
        
        for node in ast.walk(tree):
            if isinstance(node, (ast.If, ast.While, ast.For, ast.AsyncFor)):
                complexity += 1
            elif isinstance(node, ast.ExceptHandler):
                complexity += 1
            elif isinstance(node, ast.With):
                complexity += 1
            elif isinstance(node, ast.Assert):
                complexity += 1
            elif isinstance(node, ast.Return):
                complexity += 1
            elif isinstance(node, ast.Raise):
                complexity += 1
        
        return complexity
    
    def _calculate_quality_score(self, issues: List[CodeIssue], total_lines: int) -> float:
        """Calculate overall quality score based on issues and code size."""
        if total_lines == 0:
            return 1.0
        
        # Weight issues by severity
        severity_weights = {
            "critical": 10,
            "high": 5,
            "medium": 2,
            "low": 1
        }
        
        total_weight = sum(severity_weights[issue.severity] for issue in issues)
        
        # Normalize by code size (more lines = more tolerance for issues)
        normalized_weight = total_weight / (total_lines / 100)  # Issues per 100 lines
        
        # Convert to score (0.0 - 1.0)
        score = max(0.0, 1.0 - (normalized_weight / 100))
        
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
    
    def _categorize_issues_by_severity(self, issues: List[CodeIssue]) -> Dict[str, int]:
        """Categorize issues by severity level."""
        categories = {"critical": 0, "high": 0, "medium": 0, "low": 0}
        for issue in issues:
            categories[issue.severity] += 1
        return categories
    
    def _categorize_issues_by_category(self, issues: List[CodeIssue]) -> Dict[str, int]:
        """Categorize issues by category."""
        categories = {}
        for issue in issues:
            categories[issue.category] = categories.get(issue.category, 0) + 1
        return categories
    
    def _generate_quality_recommendations(self, issues: List[CodeIssue], 
                                        complexity_metrics: Dict[str, Any]) -> List[str]:
        """Generate intelligent recommendations based on quality issues."""
        recommendations = []
        
        # Count issues by category
        category_counts = self._categorize_issues_by_category(issues)
        
        if category_counts.get("complexity", 0) > 0:
            recommendations.append("Consider refactoring complex functions to improve readability")
        
        if category_counts.get("security", 0) > 0:
            recommendations.append("Review and fix security-related issues immediately")
        
        if category_counts.get("style", 0) > 0:
            recommendations.append("Use a code formatter like Black or autopep8")
        
        if category_counts.get("performance", 0) > 0:
            recommendations.append("Optimize performance-critical sections")
        
        # Add general recommendations
        if len(issues) > 10:
            recommendations.append("Consider implementing automated code quality checks")
        
        if not recommendations:
            recommendations.append("Code quality is good! Keep up the good practices")
        
        return recommendations
    
    def _calculate_maintainability_index(self, complexity_metrics: Dict[str, Any], 
                                       issues: List[CodeIssue]) -> float:
        """Calculate maintainability index (0.0 - 1.0)."""
        if not complexity_metrics:
            return 1.0
        
        # Calculate average complexity
        avg_complexity = sum(metrics.get("cyclomatic_complexity", 0) 
                           for metrics in complexity_metrics.values())
        avg_complexity /= max(len(complexity_metrics), 1)
        
        # Calculate issue density
        total_lines = sum(metrics.get("total_lines", 0) 
                         for metrics in complexity_metrics.values())
        issue_density = len(issues) / max(total_lines, 1)
        
        # Calculate maintainability index
        mi = 1.0
        mi -= min(avg_complexity / 20, 0.5)  # Complexity penalty
        mi -= min(issue_density * 100, 0.5)  # Issue density penalty
        
        return max(mi, 0.0)
    
    def _create_empty_report(self) -> CodeQualityReport:
        """Create an empty report when no Python files are found."""
        return CodeQualityReport(
            overall_score=1.0,
            grade="A",
            total_issues=0,
            issues_by_severity={"critical": 0, "high": 0, "medium": 0, "low": 0},
            issues_by_category={},
            issues=[],
            recommendations=["No Python files found to analyze"],
            complexity_metrics={},
            maintainability_index=1.0,
            analysis_time=0.0,
            files_analyzed=0
        )
    
    def get_quality_insights(self) -> Dict[str, Any]:
        """Get comprehensive code quality insights and recommendations."""
        report = self.analyze_code_quality()
        
        return {
            "overall_score": report.overall_score,
            "grade": report.grade,
            "total_issues": report.total_issues,
            "issues_by_severity": report.issues_by_severity,
            "issues_by_category": report.issues_by_category,
            "maintainability_index": report.maintainability_index,
            "recommendations": report.recommendations,
            "summary": f"Code quality score: {report.overall_score:.2f} ({report.grade}) with {report.total_issues} issues"
        }
