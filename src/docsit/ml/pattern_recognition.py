"""
Pattern Recognition Module

This module provides machine learning-based code pattern detection
using AST analysis and statistical features.
"""

import ast
import logging
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from pathlib import Path
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
import joblib

logger = logging.getLogger(__name__)


@dataclass
class PatternMatch:
    """Represents a detected code pattern."""
    pattern_type: str
    confidence: float
    location: str
    description: str
    severity: str  # 'low', 'medium', 'high', 'critical'
    suggestions: List[str]


@dataclass
class PatternFeatures:
    """Extracted features from code for pattern detection."""
    # Structural features
    function_count: int
    class_count: int
    method_count: int
    import_count: int
    max_function_length: int
    avg_function_length: float
    max_class_length: int
    avg_class_length: float
    
    # Complexity features
    cyclomatic_complexity: float
    nesting_depth: int
    parameter_count: float
    
    # Naming features
    avg_name_length: float
    descriptive_names_ratio: float
    
    # Code quality features
    comment_ratio: float
    docstring_ratio: float
    duplicate_code_ratio: float
    
    # Design pattern indicators
    singleton_indicators: int
    factory_indicators: int
    observer_indicators: int
    decorator_indicators: int
    
    # Anti-pattern indicators
    god_object_indicators: int
    spaghetti_code_indicators: int
    copy_paste_indicators: int


class PatternRecognition:
    """Machine learning-based code pattern recognition system."""
    
    def __init__(self, model_path: Optional[str] = None):
        """Initialize the pattern recognition system."""
        self.model = None
        self.vectorizer = None
        self.pattern_types = [
            'singleton', 'factory', 'observer', 'decorator',
            'god_object', 'spaghetti_code', 'copy_paste',
            'long_method', 'duplicate_code', 'complex_method'
        ]
        
        if model_path and Path(model_path).exists():
            self.load_model(model_path)
        else:
            self._initialize_default_model()
    
    def _initialize_default_model(self):
        """Initialize default ML models."""
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            ngram_range=(1, 3),
            stop_words='english'
        )
    
    def extract_features(self, code: str, file_path: str = "") -> PatternFeatures:
        """Extract features from Python code using AST analysis."""
        try:
            tree = ast.parse(code)
            extractor = _ASTFeatureExtractor()
            return extractor.extract(tree, code, file_path)
        except SyntaxError as e:
            logger.warning(f"Syntax error in {file_path}: {e}")
            return self._get_default_features()
        except Exception as e:
            logger.error(f"Error extracting features from {file_path}: {e}")
            return self._get_default_features()
    
    def _get_default_features(self) -> PatternFeatures:
        """Return default features for invalid code."""
        return PatternFeatures(
            function_count=0, class_count=0, method_count=0, import_count=0,
            max_function_length=0, avg_function_length=0.0,
            max_class_length=0, avg_class_length=0.0,
            cyclomatic_complexity=0.0, nesting_depth=0, parameter_count=0.0,
            avg_name_length=0.0, descriptive_names_ratio=0.0,
            comment_ratio=0.0, docstring_ratio=0.0, duplicate_code_ratio=0.0,
            singleton_indicators=0, factory_indicators=0, observer_indicators=0,
            decorator_indicators=0, god_object_indicators=0,
            spaghetti_code_indicators=0, copy_paste_indicators=0
        )
    
    def detect_patterns(self, code: str, file_path: str = "") -> List[PatternMatch]:
        """Detect patterns in the given code."""
        features = self.extract_features(code, file_path)
        
        if self.model is None:
            return self._detect_patterns_heuristic(features, file_path)
        
        # Convert features to feature vector
        feature_vector = self._features_to_vector(features)
        
        # Predict patterns
        predictions = self.model.predict_proba([feature_vector])[0]
        
        patterns = []
        for i, pattern_type in enumerate(self.pattern_types):
            confidence = predictions[i]
            if confidence > 0.3:  # Threshold for pattern detection
                pattern = self._create_pattern_match(
                    pattern_type, confidence, file_path, features
                )
                patterns.append(pattern)
        
        return sorted(patterns, key=lambda x: x.confidence, reverse=True)
    
    def _detect_patterns_heuristic(self, features: PatternFeatures, file_path: str) -> List[PatternMatch]:
        """Fallback heuristic pattern detection."""
        patterns = []
        
        # Singleton pattern detection
        if features.singleton_indicators > 2:
            patterns.append(PatternMatch(
                pattern_type="singleton",
                confidence=0.7,
                location=file_path,
                description="Potential singleton pattern detected",
                severity="medium",
                suggestions=["Consider if singleton is necessary", "Ensure thread safety"]
            ))
        
        # God object detection
        if features.god_object_indicators > 3:
            patterns.append(PatternMatch(
                pattern_type="god_object",
                confidence=0.8,
                location=file_path,
                description="God object anti-pattern detected",
                severity="high",
                suggestions=["Break down into smaller classes", "Apply single responsibility principle"]
            ))
        
        # Long method detection
        if features.max_function_length > 50:
            patterns.append(PatternMatch(
                pattern_type="long_method",
                confidence=0.6,
                location=file_path,
                description="Long method detected",
                severity="medium",
                suggestions=["Extract smaller methods", "Reduce complexity"]
            ))
        
        return patterns
    
    def _features_to_vector(self, features: PatternFeatures) -> List[float]:
        """Convert PatternFeatures to feature vector."""
        return [
            features.function_count, features.class_count, features.method_count,
            features.import_count, features.max_function_length, features.avg_function_length,
            features.max_class_length, features.avg_class_length, features.cyclomatic_complexity,
            features.nesting_depth, features.parameter_count, features.avg_name_length,
            features.descriptive_names_ratio, features.comment_ratio, features.docstring_ratio,
            features.duplicate_code_ratio, features.singleton_indicators, features.factory_indicators,
            features.observer_indicators, features.decorator_indicators, features.god_object_indicators,
            features.spaghetti_code_indicators, features.copy_paste_indicators
        ]
    
    def _create_pattern_match(self, pattern_type: str, confidence: float, 
                            file_path: str, features: PatternFeatures) -> PatternMatch:
        """Create a PatternMatch object with appropriate metadata."""
        descriptions = {
            'singleton': "Singleton design pattern detected",
            'factory': "Factory design pattern detected", 
            'observer': "Observer design pattern detected",
            'decorator': "Decorator design pattern detected",
            'god_object': "God object anti-pattern detected",
            'spaghetti_code': "Spaghetti code anti-pattern detected",
            'copy_paste': "Copy-paste code detected",
            'long_method': "Long method detected",
            'duplicate_code': "Duplicate code detected",
            'complex_method': "Complex method detected"
        }
        
        suggestions = {
            'singleton': ["Consider dependency injection", "Ensure thread safety"],
            'factory': ["Consider abstract factory", "Use dependency injection"],
            'observer': ["Consider event-driven architecture", "Use weak references"],
            'decorator': ["Consider composition over inheritance", "Keep decorators focused"],
            'god_object': ["Break down into smaller classes", "Apply single responsibility principle"],
            'spaghetti_code': ["Refactor into smaller functions", "Improve code organization"],
            'copy_paste': ["Extract common functionality", "Use inheritance or composition"],
            'long_method': ["Extract smaller methods", "Reduce complexity"],
            'duplicate_code': ["Extract common functionality", "Use inheritance or composition"],
            'complex_method': ["Simplify logic", "Extract helper methods"]
        }
        
        severity = "low" if confidence < 0.5 else "medium" if confidence < 0.7 else "high"
        
        return PatternMatch(
            pattern_type=pattern_type,
            confidence=confidence,
            location=file_path,
            description=descriptions.get(pattern_type, f"{pattern_type} pattern detected"),
            severity=severity,
            suggestions=suggestions.get(pattern_type, ["Review code structure"])
        )
    
    def train(self, training_data: List[Tuple[str, str, str]]):
        """Train the pattern recognition model."""
        # training_data: List of (code, file_path, pattern_type)
        features_list = []
        labels = []
        
        for code, file_path, pattern_type in training_data:
            features = self.extract_features(code, file_path)
            features_list.append(self._features_to_vector(features))
            labels.append(pattern_type)
        
        if features_list:
            self.model.fit(features_list, labels)
            logger.info(f"Trained pattern recognition model with {len(training_data)} samples")
    
    def save_model(self, model_path: str):
        """Save the trained model."""
        if self.model:
            joblib.dump(self.model, model_path)
            logger.info(f"Saved pattern recognition model to {model_path}")
    
    def load_model(self, model_path: str):
        """Load a trained model."""
        try:
            self.model = joblib.load(model_path)
            logger.info(f"Loaded pattern recognition model from {model_path}")
        except Exception as e:
            logger.error(f"Error loading model from {model_path}: {e}")
            self._initialize_default_model()


class _ASTFeatureExtractor:
    """AST-based feature extractor for code analysis."""
    
    def extract(self, tree: ast.AST, code: str, file_path: str) -> PatternFeatures:
        """Extract features from AST."""
        visitor = _ASTVisitor()
        visitor.visit(tree)
        
        # Calculate additional features
        lines = code.split('\n')
        comment_lines = sum(1 for line in lines if line.strip().startswith('#'))
        docstring_lines = self._count_docstring_lines(tree)
        
        return PatternFeatures(
            function_count=visitor.function_count,
            class_count=visitor.class_count,
            method_count=visitor.method_count,
            import_count=visitor.import_count,
            max_function_length=visitor.max_function_length,
            avg_function_length=visitor.avg_function_length,
            max_class_length=visitor.max_class_length,
            avg_class_length=visitor.avg_class_length,
            cyclomatic_complexity=visitor.cyclomatic_complexity,
            nesting_depth=visitor.max_nesting_depth,
            parameter_count=visitor.avg_parameter_count,
            avg_name_length=visitor.avg_name_length,
            descriptive_names_ratio=visitor.descriptive_names_ratio,
            comment_ratio=comment_lines / len(lines) if lines else 0.0,
            docstring_ratio=docstring_lines / len(lines) if lines else 0.0,
            duplicate_code_ratio=0.0,  # Would need more sophisticated analysis
            singleton_indicators=visitor.singleton_indicators,
            factory_indicators=visitor.factory_indicators,
            observer_indicators=visitor.observer_indicators,
            decorator_indicators=visitor.decorator_indicators,
            god_object_indicators=visitor.god_object_indicators,
            spaghetti_code_indicators=visitor.spaghetti_code_indicators,
            copy_paste_indicators=0  # Would need more sophisticated analysis
        )
    
    def _count_docstring_lines(self, tree: ast.AST) -> int:
        """Count docstring lines in the AST."""
        visitor = _DocstringVisitor()
        visitor.visit(tree)
        return visitor.docstring_lines


class _ASTVisitor(ast.NodeVisitor):
    """AST visitor for extracting structural features."""
    
    def __init__(self):
        self.function_count = 0
        self.class_count = 0
        self.method_count = 0
        self.import_count = 0
        self.function_lengths = []
        self.class_lengths = []
        self.parameter_counts = []
        self.name_lengths = []
        self.max_nesting_depth = 0
        self.current_nesting = 0
        self.cyclomatic_complexity = 0
        self.singleton_indicators = 0
        self.factory_indicators = 0
        self.observer_indicators = 0
        self.decorator_indicators = 0
        self.god_object_indicators = 0
        self.spaghetti_code_indicators = 0
    
    @property
    def avg_function_length(self) -> float:
        return np.mean(self.function_lengths) if self.function_lengths else 0.0
    
    @property
    def max_function_length(self) -> int:
        return max(self.function_lengths) if self.function_lengths else 0
    
    @property
    def avg_class_length(self) -> float:
        return np.mean(self.class_lengths) if self.class_lengths else 0.0
    
    @property
    def max_class_length(self) -> int:
        return max(self.class_lengths) if self.class_lengths else 0
    
    @property
    def avg_parameter_count(self) -> float:
        return np.mean(self.parameter_counts) if self.parameter_counts else 0.0
    
    @property
    def avg_name_length(self) -> float:
        return np.mean(self.name_lengths) if self.name_lengths else 0.0
    
    @property
    def descriptive_names_ratio(self) -> float:
        # Simple heuristic: names longer than 5 characters are descriptive
        descriptive = sum(1 for length in self.name_lengths if length > 5)
        return descriptive / len(self.name_lengths) if self.name_lengths else 0.0
    
    def visit_FunctionDef(self, node):
        self.function_count += 1
        self.current_nesting += 1
        self.max_nesting_depth = max(self.max_nesting_depth, self.current_nesting)
        
        # Function length
        if hasattr(node, 'end_lineno') and hasattr(node, 'lineno'):
            length = node.end_lineno - node.lineno + 1
            self.function_lengths.append(length)
        
        # Parameter count
        self.parameter_counts.append(len(node.args.args))
        
        # Name length
        self.name_lengths.append(len(node.name))
        
        # Pattern indicators
        if 'get_instance' in node.name.lower() or 'instance' in node.name.lower():
            self.singleton_indicators += 1
        
        self.generic_visit(node)
        self.current_nesting -= 1
    
    def visit_ClassDef(self, node):
        self.class_count += 1
        
        # Class length
        if hasattr(node, 'end_lineno') and hasattr(node, 'lineno'):
            length = node.end_lineno - node.lineno + 1
            self.class_lengths.append(length)
        
        # Name length
        self.name_lengths.append(len(node.name))
        
        # Pattern indicators
        if 'factory' in node.name.lower():
            self.factory_indicators += 1
        if 'observer' in node.name.lower() or 'listener' in node.name.lower():
            self.observer_indicators += 1
        if len(node.body) > 20:  # Large class might be god object
            self.god_object_indicators += 1
        
        self.generic_visit(node)
    
    def visit_Import(self, node):
        self.import_count += 1
        self.generic_visit(node)
    
    def visit_ImportFrom(self, node):
        self.import_count += 1
        self.generic_visit(node)
    
    def visit_If(self, node):
        self.cyclomatic_complexity += 1
        self.generic_visit(node)
    
    def visit_While(self, node):
        self.cyclomatic_complexity += 1
        self.generic_visit(node)
    
    def visit_For(self, node):
        self.cyclomatic_complexity += 1
        self.generic_visit(node)
    
    def visit_ExceptHandler(self, node):
        self.cyclomatic_complexity += 1
        self.generic_visit(node)
    
    def visit_With(self, node):
        self.cyclomatic_complexity += 1
        self.generic_visit(node)


class _DocstringVisitor(ast.NodeVisitor):
    """AST visitor for counting docstring lines."""
    
    def __init__(self):
        self.docstring_lines = 0
    
    def visit_Expr(self, node):
        if isinstance(node.value, ast.Str):
            self.docstring_lines += len(node.value.s.split('\n'))
        self.generic_visit(node)
