"""
Feature Extraction Module

This module provides feature extraction capabilities for code analysis
and machine learning applications.
"""

import logging
from typing import Dict, List, Any, Optional, Union
from dataclasses import dataclass
import re
import ast
from pathlib import Path
import numpy as np
from collections import Counter

logger = logging.getLogger(__name__)


@dataclass
class CodeFeatures:
    """Extracted features from code."""
    # Basic metrics
    lines_of_code: int
    comment_lines: int
    blank_lines: int
    code_lines: int
    
    # Complexity metrics
    cyclomatic_complexity: int
    cognitive_complexity: int
    nesting_depth: int
    
    # Structure metrics
    function_count: int
    class_count: int
    method_count: int
    variable_count: int
    import_count: int
    
    # Quality metrics
    avg_function_length: float
    avg_class_length: float
    avg_method_length: float
    max_function_length: int
    max_class_length: int
    
    # Naming metrics
    avg_name_length: float
    descriptive_names_ratio: float
    naming_convention_score: float
    
    # Documentation metrics
    docstring_ratio: float
    comment_ratio: float
    documentation_score: float
    
    # Code style metrics
    line_length_violations: int
    indentation_consistency: float
    whitespace_consistency: float
    
    # Language-specific features
    language_features: Dict[str, Any]


class FeatureExtractor:
    """Feature extractor for code analysis."""
    
    def __init__(self):
        """Initialize the feature extractor."""
        self.supported_languages = {
            '.py': self._extract_python_features,
            '.js': self._extract_javascript_features,
            '.ts': self._extract_typescript_features,
            '.java': self._extract_java_features,
            '.cpp': self._extract_cpp_features,
            '.c': self._extract_c_features,
            '.cs': self._extract_csharp_features,
            '.go': self._extract_go_features,
            '.rs': self._extract_rust_features,
            '.php': self._extract_php_features
        }
    
    def extract_features(self, file_path: str) -> Optional[CodeFeatures]:
        """Extract features from a code file."""
        try:
            path = Path(file_path)
            if not path.exists():
                logger.error(f"File not found: {file_path}")
                return None
            
            # Determine language from extension
            extension = path.suffix.lower()
            if extension not in self.supported_languages:
                logger.warning(f"Unsupported language: {extension}")
                return self._extract_generic_features(file_path)
            
            # Extract language-specific features
            extractor_func = self.supported_languages[extension]
            return extractor_func(file_path)
            
        except Exception as e:
            logger.error(f"Error extracting features from {file_path}: {e}")
            return None
    
    def _extract_python_features(self, file_path: str) -> CodeFeatures:
        """Extract features from Python code."""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Basic metrics
        lines = content.split('\n')
        lines_of_code = len(lines)
        comment_lines = sum(1 for line in lines if line.strip().startswith('#'))
        blank_lines = sum(1 for line in lines if not line.strip())
        code_lines = lines_of_code - comment_lines - blank_lines
        
        # AST analysis
        try:
            tree = ast.parse(content)
            visitor = _PythonASTVisitor()
            visitor.visit(tree)
            
            # Calculate averages
            avg_function_length = np.mean(visitor.function_lengths) if visitor.function_lengths else 0
            avg_class_length = np.mean(visitor.class_lengths) if visitor.class_lengths else 0
            avg_method_length = np.mean(visitor.method_lengths) if visitor.method_lengths else 0
            avg_name_length = np.mean(visitor.name_lengths) if visitor.name_lengths else 0
            
            # Naming conventions
            naming_convention_score = self._calculate_python_naming_score(visitor.names)
            descriptive_names_ratio = self._calculate_descriptive_names_ratio(visitor.names)
            
            # Documentation
            docstring_lines = self._count_python_docstrings(tree)
            docstring_ratio = docstring_lines / lines_of_code if lines_of_code > 0 else 0
            comment_ratio = comment_lines / lines_of_code if lines_of_code > 0 else 0
            documentation_score = (docstring_ratio + comment_ratio) / 2
            
            # Code style
            line_length_violations = sum(1 for line in lines if len(line) > 79)
            indentation_consistency = self._calculate_indentation_consistency(lines)
            whitespace_consistency = self._calculate_whitespace_consistency(lines)
            
            # Language-specific features
            language_features = {
                'decorators': visitor.decorator_count,
                'generators': visitor.generator_count,
                'async_functions': visitor.async_function_count,
                'type_hints': visitor.type_hint_count,
                'list_comprehensions': visitor.list_comp_count,
                'dict_comprehensions': visitor.dict_comp_count,
                'set_comprehensions': visitor.set_comp_count,
                'lambda_functions': visitor.lambda_count,
                'context_managers': visitor.context_manager_count
            }
            
            return CodeFeatures(
                lines_of_code=lines_of_code,
                comment_lines=comment_lines,
                blank_lines=blank_lines,
                code_lines=code_lines,
                cyclomatic_complexity=visitor.cyclomatic_complexity,
                cognitive_complexity=visitor.cognitive_complexity,
                nesting_depth=visitor.max_nesting_depth,
                function_count=visitor.function_count,
                class_count=visitor.class_count,
                method_count=visitor.method_count,
                variable_count=visitor.variable_count,
                import_count=visitor.import_count,
                avg_function_length=avg_function_length,
                avg_class_length=avg_class_length,
                avg_method_length=avg_method_length,
                max_function_length=max(visitor.function_lengths) if visitor.function_lengths else 0,
                max_class_length=max(visitor.class_lengths) if visitor.class_lengths else 0,
                avg_name_length=avg_name_length,
                descriptive_names_ratio=descriptive_names_ratio,
                naming_convention_score=naming_convention_score,
                docstring_ratio=docstring_ratio,
                comment_ratio=comment_ratio,
                documentation_score=documentation_score,
                line_length_violations=line_length_violations,
                indentation_consistency=indentation_consistency,
                whitespace_consistency=whitespace_consistency,
                language_features=language_features
            )
            
        except SyntaxError as e:
            logger.warning(f"Syntax error in {file_path}: {e}")
            return self._extract_basic_features(content)
    
    def _extract_generic_features(self, file_path: str) -> CodeFeatures:
        """Extract basic features for unsupported languages."""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return self._extract_basic_features(content)
    
    def _extract_basic_features(self, content: str) -> CodeFeatures:
        """Extract basic features from content."""
        lines = content.split('\n')
        lines_of_code = len(lines)
        comment_lines = 0
        blank_lines = sum(1 for line in lines if not line.strip())
        code_lines = lines_of_code - comment_lines - blank_lines
        
        # Simple pattern matching for comments
        for line in lines:
            stripped = line.strip()
            if stripped.startswith('//') or stripped.startswith('/*') or stripped.startswith('#'):
                comment_lines += 1
        
        return CodeFeatures(
            lines_of_code=lines_of_code,
            comment_lines=comment_lines,
            blank_lines=blank_lines,
            code_lines=code_lines,
            cyclomatic_complexity=0,
            cognitive_complexity=0,
            nesting_depth=0,
            function_count=0,
            class_count=0,
            method_count=0,
            variable_count=0,
            import_count=0,
            avg_function_length=0.0,
            avg_class_length=0.0,
            avg_method_length=0.0,
            max_function_length=0,
            max_class_length=0,
            avg_name_length=0.0,
            descriptive_names_ratio=0.0,
            naming_convention_score=0.0,
            docstring_ratio=0.0,
            comment_ratio=comment_lines / lines_of_code if lines_of_code > 0 else 0.0,
            documentation_score=0.0,
            line_length_violations=0,
            indentation_consistency=0.0,
            whitespace_consistency=0.0,
            language_features={}
        )
    
    def _calculate_python_naming_score(self, names: List[str]) -> float:
        """Calculate Python naming convention compliance score."""
        if not names:
            return 0.0
        
        score = 0.0
        total = len(names)
        
        for name in names:
            # Check snake_case for functions and variables
            if re.match(r'^[a-z][a-z0-9_]*$', name):
                score += 1
            # Check PascalCase for classes
            elif re.match(r'^[A-Z][a-zA-Z0-9]*$', name):
                score += 1
            # Check UPPER_CASE for constants
            elif re.match(r'^[A-Z][A-Z0-9_]*$', name):
                score += 1
            # Check dunder methods
            elif re.match(r'^__[a-z_]+__$', name):
                score += 1
        
        return score / total
    
    def _calculate_descriptive_names_ratio(self, names: List[str]) -> float:
        """Calculate ratio of descriptive names."""
        if not names:
            return 0.0
        
        descriptive = sum(1 for name in names if len(name) > 3)
        return descriptive / len(names)
    
    def _count_python_docstrings(self, tree: ast.AST) -> int:
        """Count docstring lines in Python AST."""
        visitor = _DocstringVisitor()
        visitor.visit(tree)
        return visitor.docstring_lines
    
    def _calculate_indentation_consistency(self, lines: List[str]) -> float:
        """Calculate indentation consistency score."""
        if not lines:
            return 0.0
        
        indentations = []
        for line in lines:
            if line.strip():  # Non-empty line
                indent = len(line) - len(line.lstrip())
                indentations.append(indent)
        
        if not indentations:
            return 1.0
        
        # Check if all indentations are multiples of 4
        consistent = sum(1 for indent in indentations if indent % 4 == 0)
        return consistent / len(indentations)
    
    def _calculate_whitespace_consistency(self, lines: List[str]) -> float:
        """Calculate whitespace consistency score."""
        if not lines:
            return 0.0
        
        violations = 0
        total_lines = len(lines)
        
        for line in lines:
            # Check for trailing whitespace
            if line.rstrip() != line:
                violations += 1
            # Check for mixed tabs and spaces
            if '\t' in line and ' ' in line:
                violations += 1
        
        return 1.0 - (violations / total_lines)
    
    # Placeholder methods for other languages
    def _extract_javascript_features(self, file_path: str) -> CodeFeatures:
        """Extract features from JavaScript code."""
        return self._extract_basic_features(Path(file_path).read_text())
    
    def _extract_typescript_features(self, file_path: str) -> CodeFeatures:
        """Extract features from TypeScript code."""
        return self._extract_basic_features(Path(file_path).read_text())
    
    def _extract_java_features(self, file_path: str) -> CodeFeatures:
        """Extract features from Java code."""
        return self._extract_basic_features(Path(file_path).read_text())
    
    def _extract_cpp_features(self, file_path: str) -> CodeFeatures:
        """Extract features from C++ code."""
        return self._extract_basic_features(Path(file_path).read_text())
    
    def _extract_c_features(self, file_path: str) -> CodeFeatures:
        """Extract features from C code."""
        return self._extract_basic_features(Path(file_path).read_text())
    
    def _extract_csharp_features(self, file_path: str) -> CodeFeatures:
        """Extract features from C# code."""
        return self._extract_basic_features(Path(file_path).read_text())
    
    def _extract_go_features(self, file_path: str) -> CodeFeatures:
        """Extract features from Go code."""
        return self._extract_basic_features(Path(file_path).read_text())
    
    def _extract_rust_features(self, file_path: str) -> CodeFeatures:
        """Extract features from Rust code."""
        return self._extract_basic_features(Path(file_path).read_text())
    
    def _extract_php_features(self, file_path: str) -> CodeFeatures:
        """Extract features from PHP code."""
        return self._extract_basic_features(Path(file_path).read_text())


class _PythonASTVisitor(ast.NodeVisitor):
    """AST visitor for Python code analysis."""
    
    def __init__(self):
        self.function_count = 0
        self.class_count = 0
        self.method_count = 0
        self.variable_count = 0
        self.import_count = 0
        self.function_lengths = []
        self.class_lengths = []
        self.method_lengths = []
        self.name_lengths = []
        self.names = []
        self.max_nesting_depth = 0
        self.current_nesting = 0
        self.cyclomatic_complexity = 0
        self.cognitive_complexity = 0
        self.decorator_count = 0
        self.generator_count = 0
        self.async_function_count = 0
        self.type_hint_count = 0
        self.list_comp_count = 0
        self.dict_comp_count = 0
        self.set_comp_count = 0
        self.lambda_count = 0
        self.context_manager_count = 0
    
    def visit_FunctionDef(self, node):
        self.function_count += 1
        self.current_nesting += 1
        self.max_nesting_depth = max(self.max_nesting_depth, self.current_nesting)
        
        # Function length
        if hasattr(node, 'end_lineno') and hasattr(node, 'lineno'):
            length = node.end_lineno - node.lineno + 1
            self.function_lengths.append(length)
        
        # Name analysis
        self.name_lengths.append(len(node.name))
        self.names.append(node.name)
        
        # Check for async functions
        if hasattr(node, 'is_async') and node.is_async:
            self.async_function_count += 1
        
        # Check for type hints
        if node.returns:
            self.type_hint_count += 1
        
        self.generic_visit(node)
        self.current_nesting -= 1
    
    def visit_ClassDef(self, node):
        self.class_count += 1
        
        # Class length
        if hasattr(node, 'end_lineno') and hasattr(node, 'lineno'):
            length = node.end_lineno - node.lineno + 1
            self.class_lengths.append(length)
        
        # Name analysis
        self.name_lengths.append(len(node.name))
        self.names.append(node.name)
        
        # Count decorators
        self.decorator_count += len(node.decorator_list)
        
        self.generic_visit(node)
    
    def visit_Import(self, node):
        self.import_count += 1
        self.generic_visit(node)
    
    def visit_ImportFrom(self, node):
        self.import_count += 1
        self.generic_visit(node)
    
    def visit_Assign(self, node):
        self.variable_count += len(node.targets)
        self.generic_visit(node)
    
    def visit_If(self, node):
        self.cyclomatic_complexity += 1
        self.cognitive_complexity += 1
        self.generic_visit(node)
    
    def visit_While(self, node):
        self.cyclomatic_complexity += 1
        self.cognitive_complexity += 1
        self.generic_visit(node)
    
    def visit_For(self, node):
        self.cyclomatic_complexity += 1
        self.cognitive_complexity += 1
        self.generic_visit(node)
    
    def visit_ListComp(self, node):
        self.list_comp_count += 1
        self.generic_visit(node)
    
    def visit_DictComp(self, node):
        self.dict_comp_count += 1
        self.generic_visit(node)
    
    def visit_SetComp(self, node):
        self.set_comp_count += 1
        self.generic_visit(node)
    
    def visit_Lambda(self, node):
        self.lambda_count += 1
        self.generic_visit(node)
    
    def visit_With(self, node):
        self.context_manager_count += 1
        self.generic_visit(node)


class _DocstringVisitor(ast.NodeVisitor):
    """AST visitor for counting docstring lines."""
    
    def __init__(self):
        self.docstring_lines = 0
    
    def visit_Expr(self, node):
        if isinstance(node.value, ast.Str):
            self.docstring_lines += len(node.value.s.split('\n'))
        self.generic_visit(node)
