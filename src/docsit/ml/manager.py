"""
ML Manager Module

This module provides a centralized manager for coordinating all
machine learning components and operations.
"""

import logging
from typing import Dict, List, Any, Optional, Union
from dataclasses import dataclass
from pathlib import Path
import json
from datetime import datetime

import numpy as np
import pandas as pd

from .pattern_recognition import PatternRecognition, PatternMatch
from .models import MLModelRegistry, ModelTrainer, TrainingResult
from .features import FeatureExtractor, CodeFeatures
from .data_processing import DataProcessor, DataConfig, ProcessedData

logger = logging.getLogger(__name__)


@dataclass
class MLConfig:
    """Configuration for the ML system."""
    # Model settings
    default_model_type: str = 'random_forest'
    model_registry_path: str = 'models'
    
    # Feature extraction
    supported_languages: List[str] = None
    
    # Data processing
    data_config: DataConfig = None
    
    # Pattern recognition
    pattern_detection_threshold: float = 0.3
    enable_heuristic_fallback: bool = True
    
    # Training
    auto_save_models: bool = True
    model_versioning: bool = True
    
    def __post_init__(self):
        if self.supported_languages is None:
            self.supported_languages = ['.py', '.js', '.ts', '.java', '.cpp', '.c', '.cs', '.go', '.rs', '.php']
        if self.data_config is None:
            self.data_config = DataConfig()


@dataclass
class MLReport:
    """Report from ML analysis."""
    timestamp: datetime
    patterns_detected: List[PatternMatch]
    code_features: Optional[CodeFeatures] = None
    model_predictions: Optional[Dict[str, Any]] = None
    recommendations: List[str] = None
    confidence_scores: Dict[str, float] = None


class MLManager:
    """Central manager for machine learning operations."""
    
    def __init__(self, config: Optional[MLConfig] = None):
        """Initialize the ML manager."""
        self.config = config or MLConfig()
        
        # Initialize components
        self.registry = MLModelRegistry(self.config.model_registry_path)
        self.trainer = ModelTrainer(self.registry)
        self.feature_extractor = FeatureExtractor()
        self.data_processor = DataProcessor(self.config.data_config)
        self.pattern_recognition = PatternRecognition()
        
        logger.info("ML Manager initialized")
    
    def analyze_code(self, file_path: str) -> MLReport:
        """Analyze a single code file."""
        try:
            # Extract features
            features = self.feature_extractor.extract_features(file_path)
            if not features:
                logger.warning(f"Could not extract features from {file_path}")
                return self._create_empty_report(file_path)
            
            # Detect patterns
            with open(file_path, 'r', encoding='utf-8') as f:
                code_content = f.read()
            
            patterns = self.pattern_recognition.detect_patterns(code_content, file_path)
            
            # Generate recommendations
            recommendations = self._generate_recommendations(features, patterns)
            
            # Calculate confidence scores
            confidence_scores = self._calculate_confidence_scores(features, patterns)
            
            return MLReport(
                timestamp=datetime.now(),
                patterns_detected=patterns,
                code_features=features,
                recommendations=recommendations,
                confidence_scores=confidence_scores
            )
            
        except Exception as e:
            logger.error(f"Error analyzing code file {file_path}: {e}")
            return self._create_empty_report(file_path)
    
    def analyze_project(self, project_path: str) -> Dict[str, MLReport]:
        """Analyze an entire project."""
        project_path = Path(project_path)
        if not project_path.exists():
            raise ValueError(f"Project path does not exist: {project_path}")
        
        reports = {}
        
        # Find all code files
        code_files = self._find_code_files(project_path)
        
        for file_path in code_files:
            try:
                report = self.analyze_code(str(file_path))
                reports[str(file_path)] = report
            except Exception as e:
                logger.error(f"Error analyzing {file_path}: {e}")
        
        logger.info(f"Analyzed {len(reports)} files in project {project_path}")
        return reports
    
    def train_pattern_model(self, 
                          training_data: List[Dict[str, Any]],
                          model_name: str = "pattern_detection",
                          model_type: str = None) -> TrainingResult:
        """Train a pattern detection model."""
        if not training_data:
            raise ValueError("Training data cannot be empty")
        
        # Prepare training data
        X_data = []
        y_data = []
        
        for item in training_data:
            features = item.get('features', {})
            pattern_type = item.get('pattern_type', 'none')
            
            # Convert features to vector
            feature_vector = self._features_to_vector(features)
            X_data.append(feature_vector)
            y_data.append(pattern_type)
        
        X = np.array(X_data)
        y = np.array(y_data)
        
        # Process data
        processed_data = self.data_processor.process_data(X, target_values=y)
        
        # Train model
        model_type = model_type or self.config.default_model_type
        result = self.trainer.train_model(
            name=model_name,
            X=processed_data.X_train,
            y=processed_data.y_train,
            model_type=model_type
        )
        
        logger.info(f"Trained pattern detection model: {model_name}")
        return result
    
    def predict_patterns(self, 
                        code_features: CodeFeatures,
                        model_name: str = "pattern_detection") -> Dict[str, float]:
        """Predict patterns using a trained model."""
        model = self.registry.get_model(model_name)
        if not model:
            logger.warning(f"Model {model_name} not found, using heuristic detection")
            return {}
        
        # Convert features to vector
        feature_vector = self._code_features_to_vector(code_features)
        
        # Transform features
        processed_vector = self.data_processor.transform_new_data([feature_vector])
        
        # Make prediction
        try:
            if hasattr(model, 'predict_proba'):
                probabilities = model.predict_proba(processed_vector)[0]
                classes = model.classes_
                predictions = dict(zip(classes, probabilities))
            else:
                prediction = model.predict(processed_vector)[0]
                predictions = {prediction: 1.0}
            
            return predictions
            
        except Exception as e:
            logger.error(f"Error making prediction: {e}")
            return {}
    
    def get_model_info(self, model_name: str) -> Optional[Dict[str, Any]]:
        """Get information about a trained model."""
        metadata = self.registry.get_model_info(model_name)
        if not metadata:
            return None
        
        return {
            'name': metadata.name,
            'version': metadata.version,
            'model_type': metadata.model_type,
            'created_at': metadata.created_at.isoformat(),
            'training_samples': metadata.training_samples,
            'accuracy': metadata.accuracy,
            'features': metadata.features,
            'hyperparameters': metadata.hyperparameters
        }
    
    def list_models(self) -> List[str]:
        """List all available models."""
        return self.registry.list_models()
    
    def delete_model(self, model_name: str) -> bool:
        """Delete a trained model."""
        return self.registry.delete_model(model_name)
    
    def export_analysis_report(self, 
                             reports: Dict[str, MLReport],
                             output_path: str,
                             format: str = 'json') -> str:
        """Export analysis reports to file."""
        output_path = Path(output_path)
        
        # Prepare data for export
        export_data = {
            'timestamp': datetime.now().isoformat(),
            'total_files': len(reports),
            'reports': {}
        }
        
        for file_path, report in reports.items():
            export_data['reports'][file_path] = {
                'timestamp': report.timestamp.isoformat(),
                'patterns_detected': [
                    {
                        'pattern_type': p.pattern_type,
                        'confidence': p.confidence,
                        'severity': p.severity,
                        'description': p.description,
                        'suggestions': p.suggestions
                    }
                    for p in report.patterns_detected
                ],
                'recommendations': report.recommendations,
                'confidence_scores': report.confidence_scores
            }
            
            if report.code_features:
                export_data['reports'][file_path]['code_features'] = {
                    'lines_of_code': report.code_features.lines_of_code,
                    'function_count': report.code_features.function_count,
                    'class_count': report.code_features.class_count,
                    'cyclomatic_complexity': report.code_features.cyclomatic_complexity,
                    'documentation_score': report.code_features.documentation_score
                }
        
        # Export based on format
        if format.lower() == 'json':
            with open(output_path, 'w') as f:
                json.dump(export_data, f, indent=2)
        elif format.lower() == 'csv':
            self._export_to_csv(export_data, output_path)
        else:
            raise ValueError(f"Unsupported export format: {format}")
        
        logger.info(f"Exported analysis report to {output_path}")
        return str(output_path)
    
    def _find_code_files(self, project_path: Path) -> List[Path]:
        """Find all code files in a project."""
        code_files = []
        
        for ext in self.config.supported_languages:
            code_files.extend(project_path.rglob(f"*{ext}"))
        
        # Filter out common directories to ignore
        ignored_dirs = {'.git', '__pycache__', 'node_modules', '.venv', 'venv', 'build', 'dist'}
        filtered_files = []
        
        for file_path in code_files:
            if not any(ignored_dir in file_path.parts for ignored_dir in ignored_dirs):
                filtered_files.append(file_path)
        
        return filtered_files
    
    def _features_to_vector(self, features: Dict[str, Any]) -> List[float]:
        """Convert features dictionary to vector."""
        # This is a simplified version - in practice, you'd have a more sophisticated mapping
        feature_mapping = [
            'lines_of_code', 'function_count', 'class_count', 'cyclomatic_complexity',
            'avg_function_length', 'avg_class_length', 'documentation_score',
            'naming_convention_score', 'indentation_consistency'
        ]
        
        vector = []
        for feature in feature_mapping:
            vector.append(features.get(feature, 0.0))
        
        return vector
    
    def _code_features_to_vector(self, features: CodeFeatures) -> List[float]:
        """Convert CodeFeatures to vector."""
        return [
            features.lines_of_code,
            features.function_count,
            features.class_count,
            features.cyclomatic_complexity,
            features.avg_function_length,
            features.avg_class_length,
            features.documentation_score,
            features.naming_convention_score,
            features.indentation_consistency
        ]
    
    def _generate_recommendations(self, 
                                features: CodeFeatures,
                                patterns: List[PatternMatch]) -> List[str]:
        """Generate recommendations based on features and patterns."""
        recommendations = []
        
        # Code quality recommendations
        if features.cyclomatic_complexity > 10:
            recommendations.append("Consider reducing cyclomatic complexity by breaking down complex functions")
        
        if features.avg_function_length > 30:
            recommendations.append("Functions are quite long - consider extracting smaller, focused functions")
        
        if features.documentation_score < 0.3:
            recommendations.append("Low documentation coverage - consider adding more comments and docstrings")
        
        if features.naming_convention_score < 0.7:
            recommendations.append("Some naming conventions could be improved for better code readability")
        
        # Pattern-specific recommendations
        for pattern in patterns:
            recommendations.extend(pattern.suggestions)
        
        return list(set(recommendations))  # Remove duplicates
    
    def _calculate_confidence_scores(self,
                                   features: CodeFeatures,
                                   patterns: List[PatternMatch]) -> Dict[str, float]:
        """Calculate confidence scores for different aspects."""
        scores = {}
        
        # Code quality score
        quality_score = (
            (1.0 - min(features.cyclomatic_complexity / 20, 1.0)) * 0.3 +
            (1.0 - min(features.avg_function_length / 50, 1.0)) * 0.2 +
            features.documentation_score * 0.2 +
            features.naming_convention_score * 0.2 +
            features.indentation_consistency * 0.1
        )
        scores['code_quality'] = quality_score
        
        # Pattern detection confidence
        if patterns:
            scores['pattern_detection'] = np.mean([p.confidence for p in patterns])
        else:
            scores['pattern_detection'] = 0.0
        
        # Overall confidence
        scores['overall'] = (quality_score + scores['pattern_detection']) / 2
        
        return scores
    
    def _create_empty_report(self, file_path: str) -> MLReport:
        """Create an empty report for failed analysis."""
        return MLReport(
            timestamp=datetime.now(),
            patterns_detected=[],
            recommendations=["Analysis failed - check file format and syntax"],
            confidence_scores={'overall': 0.0, 'code_quality': 0.0, 'pattern_detection': 0.0}
        )
    
    def _export_to_csv(self, data: Dict[str, Any], output_path: Path):
        """Export data to CSV format."""
        import csv
        
        # Flatten the data for CSV export
        rows = []
        for file_path, report_data in data['reports'].items():
            row = {
                'file_path': file_path,
                'timestamp': report_data['timestamp'],
                'pattern_count': len(report_data['patterns_detected']),
                'recommendation_count': len(report_data['recommendations']),
                'overall_confidence': report_data['confidence_scores'].get('overall', 0.0),
                'code_quality_score': report_data['confidence_scores'].get('code_quality', 0.0)
            }
            
            # Add code features if available
            if 'code_features' in report_data:
                features = report_data['code_features']
                row.update({
                    'lines_of_code': features.get('lines_of_code', 0),
                    'function_count': features.get('function_count', 0),
                    'class_count': features.get('class_count', 0),
                    'cyclomatic_complexity': features.get('cyclomatic_complexity', 0),
                    'documentation_score': features.get('documentation_score', 0.0)
                })
            
            rows.append(row)
        
        # Write to CSV
        if rows:
            fieldnames = rows[0].keys()
            with open(output_path, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(rows)
