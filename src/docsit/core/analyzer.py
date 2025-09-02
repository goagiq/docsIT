"""
Code analysis engine for docsIT.

This module provides comprehensive Python code analysis capabilities
including AST parsing, module discovery, and dependency mapping.
"""

import ast
import logging
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple, Union

import pathspec

logger = logging.getLogger(__name__)


class CodeAnalyzer:
    """Main code analyzer for Python codebases."""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the code analyzer with configuration."""
        self.config = config or {}
        self.include_patterns = self.config.get('include_patterns', ['**/*.py'])
        self.exclude_patterns = self.config.get('exclude_patterns', [
            '**/__pycache__/**',
            '**/*.pyc',
            '**/.venv/**',
            '**/tests/**',
            '**/test_*.py',
            '**/*_test.py',
            '**/.git/**',
            '**/node_modules/**',
            '**/build/**',
            '**/dist/**'
        ])
        self.include_private = self.config.get('include_private', False)
        self.parse_docstrings = self.config.get('parse_docstrings', True)
        self.parse_type_hints = self.config.get('parse_type_hints', True)
        self.parse_comments = self.config.get('parse_comments', True)
        self.max_import_depth = self.config.get('max_import_depth', 5)
        
        # Initialize pathspec for file filtering
        self.include_spec = pathspec.PathSpec.from_lines('gitwildmatch', self.include_patterns)
        self.exclude_spec = pathspec.PathSpec.from_lines('gitwildmatch', self.exclude_patterns)
        
        # Analysis results storage
        self.modules: Dict[str, Dict[str, Any]] = {}
        self.dependencies: Dict[str, Set[str]] = {}
        self.imports: Dict[str, List[Dict[str, Any]]] = {}
        
    def analyze_path(self, path: Union[str, Path]) -> Dict[str, Any]:
        """
        Analyze a Python codebase at the given path.
        
        Args:
            path: Path to the codebase (file or directory)
            
        Returns:
            Dictionary containing analysis results
        """
        path = Path(path)
        
        if path.is_file():
            return self._analyze_file(path)
        elif path.is_dir():
            return self._analyze_directory(path)
        else:
            raise ValueError(f"Path does not exist: {path}")
    
    def _analyze_directory(self, directory: Path) -> Dict[str, Any]:
        """Analyze all Python files in a directory."""
        logger.info(f"Analyzing directory: {directory}")
        
        python_files = self._find_python_files(directory)
        logger.info(f"Found {len(python_files)} Python files")
        
        results = {
            'type': 'directory',
            'path': str(directory),
            'total_files': len(python_files),
            'modules': {},
            'dependencies': {},
            'imports': {},
            'summary': {
                'total_modules': 0,
                'total_functions': 0,
                'total_classes': 0,
                'total_imports': 0
            }
        }
        
        for file_path in python_files:
            try:
                file_analysis = self._analyze_file(file_path)
                relative_path = file_path.relative_to(directory)
                module_name = str(relative_path).replace('/', '.').replace('\\', '.').replace('.py', '')
                
                results['modules'][module_name] = file_analysis
                results['dependencies'][module_name] = file_analysis.get('imports', [])
                results['imports'][module_name] = file_analysis.get('imports', [])
                
                # Update summary
                results['summary']['total_modules'] += 1
                results['summary']['total_functions'] += len(file_analysis.get('functions', []))
                results['summary']['total_classes'] += len(file_analysis.get('classes', []))
                results['summary']['total_imports'] += len(file_analysis.get('imports', []))
                
            except Exception as e:
                logger.error(f"Error analyzing file {file_path}: {e}")
                continue
        
        return results
    
    def _analyze_file(self, file_path: Path) -> Dict[str, Any]:
        """Analyze a single Python file."""
        logger.debug(f"Analyzing file: {file_path}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            logger.error(f"Error reading file {file_path}: {e}")
            return {'error': str(e)}
        
        try:
            tree = ast.parse(content, filename=str(file_path))
        except SyntaxError as e:
            logger.error(f"Syntax error in {file_path}: {e}")
            return {'error': f'Syntax error: {e}'}
        
        analyzer = FileAnalyzer(
            file_path=file_path,
            content=content,
            tree=tree,
            config=self.config
        )
        
        return analyzer.analyze()
    
    def _find_python_files(self, directory: Path) -> List[Path]:
        """Find all Python files in a directory matching include/exclude patterns."""
        python_files = []
        
        for root, dirs, files in os.walk(directory):
            root_path = Path(root)
            
            # Filter directories based on exclude patterns
            dirs[:] = [d for d in dirs if not self.exclude_spec.match_file(str(root_path / d))]
            
            for file in files:
                if file.endswith('.py'):
                    file_path = root_path / file
                    relative_path = file_path.relative_to(directory)
                    
                    # Check include/exclude patterns
                    if (self.include_spec.match_file(str(relative_path)) and 
                        not self.exclude_spec.match_file(str(relative_path))):
                        python_files.append(file_path)
        
        return sorted(python_files)


class FileAnalyzer:
    """Analyzer for individual Python files."""
    
    def __init__(self, file_path: Path, content: str, tree: ast.AST, config: Dict[str, Any]):
        """Initialize file analyzer."""
        self.file_path = file_path
        self.content = content
        self.tree = tree
        self.config = config
        self.lines = content.splitlines()
        
        # Analysis results
        self.functions: List[Dict[str, Any]] = []
        self.classes: List[Dict[str, Any]] = []
        self.imports: List[Dict[str, Any]] = []
        self.constants: List[Dict[str, Any]] = []
        self.docstring: Optional[str] = None
        
    def analyze(self) -> Dict[str, Any]:
        """Perform comprehensive analysis of the file."""
        # Extract module docstring
        self.docstring = ast.get_docstring(self.tree)
        
        # Visit all nodes in the AST
        visitor = CodeVisitor(self)
        visitor.visit(self.tree)
        
        return {
            'type': 'file',
            'path': str(self.file_path),
            'docstring': self.docstring,
            'functions': self.functions,
            'classes': self.classes,
            'imports': self.imports,
            'constants': self.constants,
            'line_count': len(self.lines),
            'complexity': self._calculate_complexity()
        }
    
    def _calculate_complexity(self) -> int:
        """Calculate basic cyclomatic complexity."""
        complexity = 1  # Base complexity
        
        for node in ast.walk(self.tree):
            if isinstance(node, (ast.If, ast.While, ast.For, ast.AsyncFor, 
                               ast.ExceptHandler, ast.With, ast.AsyncWith)):
                complexity += 1
            elif isinstance(node, ast.BoolOp):
                complexity += len(node.values) - 1
        
        return complexity


class CodeVisitor(ast.NodeVisitor):
    """AST visitor for extracting code information."""
    
    def __init__(self, analyzer: FileAnalyzer):
        """Initialize visitor with analyzer reference."""
        self.analyzer = analyzer
        self.current_class: Optional[str] = None
    
    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        """Visit function definitions."""
        self._analyze_function(node, is_async=False)
        self.generic_visit(node)
    
    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        """Visit async function definitions."""
        self._analyze_function(node, is_async=True)
        self.generic_visit(node)
    
    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        """Visit class definitions."""
        self._analyze_class(node)
        self.generic_visit(node)
    
    def visit_Import(self, node: ast.Import) -> None:
        """Visit import statements."""
        for alias in node.names:
            self.analyzer.imports.append({
                'type': 'import',
                'module': alias.name,
                'alias': alias.asname,
                'line': node.lineno,
                'level': 0
            })
        self.generic_visit(node)
    
    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        """Visit from-import statements."""
        module = node.module or ''
        for alias in node.names:
            self.analyzer.imports.append({
                'type': 'from_import',
                'module': module,
                'name': alias.name,
                'alias': alias.asname,
                'line': node.lineno,
                'level': node.level
            })
        self.generic_visit(node)
    
    def visit_Assign(self, node: ast.Assign) -> None:
        """Visit assignment statements (for constants)."""
        # Only consider module-level assignments as constants
        if not self.current_class and len(node.targets) == 1:
            target = node.targets[0]
            if isinstance(target, ast.Name):
                value = self._get_constant_value(node.value)
                if value is not None:
                    self.analyzer.constants.append({
                        'name': target.id,
                        'value': value,
                        'line': node.lineno,
                        'type': type(value).__name__
                    })
        self.generic_visit(node)
    
    def _analyze_function(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef], is_async: bool) -> None:
        """Analyze function definition."""
        # Skip private functions if not included
        if not self.analyzer.config.get('include_private', False) and node.name.startswith('_'):
            return
        
        # Extract function information
        docstring = ast.get_docstring(node)
        parameters = self._extract_parameters(node.args)
        returns = self._extract_return_annotation(node.returns)
        
        function_info = {
            'name': node.name,
            'docstring': docstring,
            'parameters': parameters,
            'returns': returns,
            'line': node.lineno,
            'is_async': is_async,
            'is_private': node.name.startswith('_'),
            'decorators': [self._get_decorator_name(dec) for dec in node.decorator_list],
            'signature': self._build_signature(node, parameters, returns, is_async)
        }
        
        # Add class context if inside a class
        if self.current_class:
            function_info['class'] = self.current_class
            function_info['is_method'] = True
        else:
            function_info['is_method'] = False
        
        self.analyzer.functions.append(function_info)
    
    def _analyze_class(self, node: ast.ClassDef) -> None:
        """Analyze class definition."""
        # Skip private classes if not included
        if not self.analyzer.config.get('include_private', False) and node.name.startswith('_'):
            return
        
        docstring = ast.get_docstring(node)
        bases = [self._get_base_name(base) for base in node.bases]
        
        class_info = {
            'name': node.name,
            'docstring': docstring,
            'bases': bases,
            'line': node.lineno,
            'is_private': node.name.startswith('_'),
            'decorators': [self._get_decorator_name(dec) for dec in node.decorator_list],
            'methods': [],
            'attributes': []
        }
        
        # Store current class context
        old_class = self.current_class
        self.current_class = node.name
        
        # Visit class body to find methods and attributes
        self.generic_visit(node)
        
        # Restore previous class context
        self.current_class = old_class
        
        # Collect methods and attributes from the class
        for func in self.analyzer.functions:
            if func.get('class') == node.name:
                class_info['methods'].append(func)
        
        self.analyzer.classes.append(class_info)
    
    def _extract_parameters(self, args: ast.arguments) -> List[Dict[str, Any]]:
        """Extract parameter information from function arguments."""
        parameters = []
        
        # Regular arguments
        for i, arg in enumerate(args.args):
            param_info = {
                'name': arg.arg,
                'type': self._get_annotation_name(arg.annotation),
                'default': None,
                'position': i,
                'kind': 'positional'
            }
            
            # Check for default value
            default_start = len(args.args) - len(args.defaults)
            if i >= default_start:
                default_idx = i - default_start
                param_info['default'] = self._get_constant_value(args.defaults[default_idx])
                param_info['kind'] = 'optional'
            
            parameters.append(param_info)
        
        # *args
        if args.vararg:
            parameters.append({
                'name': args.vararg.arg,
                'type': self._get_annotation_name(args.vararg.annotation),
                'default': None,
                'position': len(parameters),
                'kind': 'vararg'
            })
        
        # Keyword-only arguments
        for i, arg in enumerate(args.kwonlyargs):
            param_info = {
                'name': arg.arg,
                'type': self._get_annotation_name(arg.annotation),
                'default': self._get_constant_value(args.kw_defaults[i]) if args.kw_defaults[i] else None,
                'position': len(parameters),
                'kind': 'keyword_only'
            }
            parameters.append(param_info)
        
        # **kwargs
        if args.kwarg:
            parameters.append({
                'name': args.kwarg.arg,
                'type': self._get_annotation_name(args.kwarg.annotation),
                'default': None,
                'position': len(parameters),
                'kind': 'kwargs'
            })
        
        return parameters
    
    def _extract_return_annotation(self, annotation: Optional[ast.expr]) -> Optional[str]:
        """Extract return type annotation."""
        return self._get_annotation_name(annotation)
    
    def _get_annotation_name(self, annotation: Optional[ast.expr]) -> Optional[str]:
        """Get string representation of type annotation."""
        if annotation is None:
            return None
        
        try:
            return ast.unparse(annotation)
        except Exception:
            # Fallback for complex annotations
            return str(annotation)
    
    def _get_constant_value(self, node: ast.expr) -> Any:
        """Extract constant value from AST node."""
        if isinstance(node, ast.Constant):
            return node.value
        elif isinstance(node, ast.Num):  # Python < 3.8
            return node.n
        elif isinstance(node, ast.Str):  # Python < 3.8
            return node.s
        elif isinstance(node, ast.NameConstant):  # Python < 3.8
            return node.value
        elif isinstance(node, (ast.List, ast.Tuple, ast.Dict)):
            # For complex literals, return a string representation
            try:
                return ast.unparse(node)
            except Exception:
                return str(node)
        else:
            return None
    
    def _get_decorator_name(self, decorator: ast.expr) -> str:
        """Get decorator name."""
        if isinstance(decorator, ast.Name):
            return decorator.id
        elif isinstance(decorator, ast.Attribute):
            return ast.unparse(decorator)
        else:
            return str(decorator)
    
    def _get_base_name(self, base: ast.expr) -> str:
        """Get base class name."""
        if isinstance(base, ast.Name):
            return base.id
        elif isinstance(base, ast.Attribute):
            return ast.unparse(base)
        else:
            return str(base)
    
    def _build_signature(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef], 
                        parameters: List[Dict[str, Any]], 
                        returns: Optional[str], is_async: bool) -> str:
        """Build function signature string."""
        parts = []
        
        if is_async:
            parts.append('async')
        
        parts.append('def')
        parts.append(node.name)
        
        # Build parameter list
        param_parts = []
        for param in parameters:
            param_str = param['name']
            if param['type']:
                param_str += f": {param['type']}"
            if param['default'] is not None:
                param_str += f" = {param['default']}"
            param_parts.append(param_str)
        
        parts.append(f"({', '.join(param_parts)})")
        
        if returns:
            parts.append(f" -> {returns}")
        
        return ' '.join(parts)
