"""
ML CLI Commands

This module provides command-line interface commands for the
machine learning system.
"""

import click
import json
from pathlib import Path
from typing import Optional

from ..ml.manager import MLManager, MLConfig
from ..ml.data_processing import DataConfig


@click.group()
def ml():
    """Machine Learning commands for code analysis."""
    pass


@ml.command()
@click.argument('file_path', type=click.Path(exists=True))
@click.option('--output', '-o', type=click.Path(), help='Output file for results')
@click.option('--format', '-f', type=click.Choice(['json', 'text']), default='json', help='Output format')
def analyze(file_path: str, output: Optional[str], format: str):
    """Analyze a single code file using ML."""
    try:
        # Initialize ML manager
        manager = MLManager()
        
        # Analyze the file
        report = manager.analyze_code(file_path)
        
        # Prepare output
        if format == 'json':
            result = {
                'file_path': file_path,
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
                result['code_features'] = {
                    'lines_of_code': report.code_features.lines_of_code,
                    'function_count': report.code_features.function_count,
                    'class_count': report.code_features.class_count,
                    'cyclomatic_complexity': report.code_features.cyclomatic_complexity,
                    'documentation_score': report.code_features.documentation_score,
                    'naming_convention_score': report.code_features.naming_convention_score
                }
            
            output_text = json.dumps(result, indent=2)
        else:
            # Text format
            output_lines = [
                f"ML Analysis Report for: {file_path}",
                f"Timestamp: {report.timestamp}",
                f"Overall Confidence: {report.confidence_scores['overall']:.2f}",
                "",
                "Patterns Detected:",
            ]
            
            if report.patterns_detected:
                for pattern in report.patterns_detected:
                    output_lines.extend([
                        f"  - {pattern.pattern_type} (confidence: {pattern.confidence:.2f}, severity: {pattern.severity})",
                        f"    Description: {pattern.description}",
                        f"    Suggestions: {', '.join(pattern.suggestions)}",
                        ""
                    ])
            else:
                output_lines.append("  No patterns detected")
            
            if report.recommendations:
                output_lines.extend([
                    "Recommendations:",
                    *[f"  - {rec}" for rec in report.recommendations],
                    ""
                ])
            
            if report.code_features:
                output_lines.extend([
                    "Code Features:",
                    f"  Lines of Code: {report.code_features.lines_of_code}",
                    f"  Functions: {report.code_features.function_count}",
                    f"  Classes: {report.code_features.class_count}",
                    f"  Cyclomatic Complexity: {report.code_features.cyclomatic_complexity}",
                    f"  Documentation Score: {report.code_features.documentation_score:.2f}",
                    f"  Naming Convention Score: {report.code_features.naming_convention_score:.2f}"
                ])
            
            output_text = "\n".join(output_lines)
        
        # Output results
        if output:
            with open(output, 'w') as f:
                f.write(output_text)
            click.echo(f"Analysis results saved to {output}")
        else:
            click.echo(output_text)
            
    except Exception as e:
        click.echo(f"Error analyzing file: {e}", err=True)


@ml.command()
@click.argument('project_path', type=click.Path(exists=True))
@click.option('--output', '-o', type=click.Path(), help='Output file for results')
@click.option('--format', '-f', type=click.Choice(['json', 'csv']), default='json', help='Output format')
def analyze_project(project_path: str, output: Optional[str], format: str):
    """Analyze an entire project using ML."""
    try:
        # Initialize ML manager
        manager = MLManager()
        
        # Analyze the project
        reports = manager.analyze_project(project_path)
        
        if not output:
            output = f"ml_analysis_{Path(project_path).name}.{format}"
        
        # Export results
        output_path = manager.export_analysis_report(reports, output, format)
        
        click.echo(f"Project analysis completed. Results saved to {output_path}")
        click.echo(f"Analyzed {len(reports)} files")
        
        # Summary statistics
        total_patterns = sum(len(report.patterns_detected) for report in reports.values())
        avg_confidence = sum(report.confidence_scores['overall'] for report in reports.values()) / len(reports) if reports else 0
        
        click.echo(f"Total patterns detected: {total_patterns}")
        click.echo(f"Average confidence score: {avg_confidence:.2f}")
        
    except Exception as e:
        click.echo(f"Error analyzing project: {e}", err=True)


@ml.command()
@click.argument('training_data', type=click.Path(exists=True))
@click.option('--model-name', '-n', default='pattern_detection', help='Name for the trained model')
@click.option('--model-type', '-t', type=click.Choice(['random_forest', 'gradient_boosting', 'logistic_regression', 'svm', 'neural_network']), 
              default='random_forest', help='Type of model to train')
@click.option('--output', '-o', type=click.Path(), help='Output file for training results')
def train_model(training_data: str, model_name: str, model_type: str, output: Optional[str]):
    """Train a pattern detection model."""
    try:
        # Load training data
        with open(training_data, 'r') as f:
            data = json.load(f)
        
        if not isinstance(data, list):
            raise ValueError("Training data must be a list of training examples")
        
        # Initialize ML manager
        manager = MLManager()
        
        # Train the model
        result = manager.train_pattern_model(data, model_name, model_type)
        
        # Prepare output
        output_data = {
            'model_name': model_name,
            'model_type': model_type,
            'training_samples': len(data),
            'accuracy': result.accuracy,
            'precision': result.precision,
            'recall': result.recall,
            'f1_score': result.f1_score,
            'training_time': result.training_time
        }
        
        if result.feature_importance:
            output_data['feature_importance'] = result.feature_importance
        
        output_text = json.dumps(output_data, indent=2)
        
        # Output results
        if output:
            with open(output, 'w') as f:
                f.write(output_text)
            click.echo(f"Training results saved to {output}")
        else:
            click.echo(output_text)
        
        click.echo(f"Model '{model_name}' trained successfully!")
        click.echo(f"Accuracy: {result.accuracy:.3f}")
        click.echo(f"Training time: {result.training_time:.2f} seconds")
        
    except Exception as e:
        click.echo(f"Error training model: {e}", err=True)


@ml.command()
def list_models():
    """List all available trained models."""
    try:
        manager = MLManager()
        models = manager.list_models()
        
        if not models:
            click.echo("No trained models found.")
            return
        
        click.echo("Available models:")
        for model_name in models:
            info = manager.get_model_info(model_name)
            if info:
                click.echo(f"  - {model_name} ({info['model_type']}, accuracy: {info['accuracy']:.3f})")
            else:
                click.echo(f"  - {model_name}")
        
    except Exception as e:
        click.echo(f"Error listing models: {e}", err=True)


@ml.command()
@click.argument('model_name')
def model_info(model_name: str):
    """Get detailed information about a trained model."""
    try:
        manager = MLManager()
        info = manager.get_model_info(model_name)
        
        if not info:
            click.echo(f"Model '{model_name}' not found.")
            return
        
        click.echo(f"Model Information for '{model_name}':")
        click.echo(f"  Type: {info['model_type']}")
        click.echo(f"  Version: {info['version']}")
        click.echo(f"  Created: {info['created_at']}")
        click.echo(f"  Training Samples: {info['training_samples']}")
        click.echo(f"  Accuracy: {info['accuracy']:.3f}")
        click.echo(f"  Features: {len(info['features'])}")
        click.echo(f"  Hyperparameters: {json.dumps(info['hyperparameters'], indent=2)}")
        
    except Exception as e:
        click.echo(f"Error getting model info: {e}", err=True)


@ml.command()
@click.argument('model_name')
def delete_model(model_name: str):
    """Delete a trained model."""
    try:
        manager = MLManager()
        
        if manager.delete_model(model_name):
            click.echo(f"Model '{model_name}' deleted successfully.")
        else:
            click.echo(f"Model '{model_name}' not found.")
        
    except Exception as e:
        click.echo(f"Error deleting model: {e}", err=True)


@ml.command()
@click.option('--config-file', '-c', type=click.Path(), help='Configuration file path')
def configure(config_file: Optional[str]):
    """Configure the ML system."""
    try:
        if config_file and Path(config_file).exists():
            with open(config_file, 'r') as f:
                config_data = json.load(f)
            
            # Create configuration
            data_config = DataConfig(**config_data.get('data_processing', {}))
            ml_config = MLConfig(
                default_model_type=config_data.get('default_model_type', 'random_forest'),
                model_registry_path=config_data.get('model_registry_path', 'models'),
                supported_languages=config_data.get('supported_languages'),
                data_config=data_config,
                pattern_detection_threshold=config_data.get('pattern_detection_threshold', 0.3),
                enable_heuristic_fallback=config_data.get('enable_heuristic_fallback', True),
                auto_save_models=config_data.get('auto_save_models', True),
                model_versioning=config_data.get('model_versioning', True)
            )
            
            click.echo(f"Configuration loaded from {config_file}")
        else:
            # Create default configuration
            ml_config = MLConfig()
            click.echo("Using default configuration")
        
        # Display current configuration
        click.echo("\nCurrent ML Configuration:")
        click.echo(f"  Default Model Type: {ml_config.default_model_type}")
        click.echo(f"  Model Registry Path: {ml_config.model_registry_path}")
        click.echo(f"  Supported Languages: {', '.join(ml_config.supported_languages)}")
        click.echo(f"  Pattern Detection Threshold: {ml_config.pattern_detection_threshold}")
        click.echo(f"  Enable Heuristic Fallback: {ml_config.enable_heuristic_fallback}")
        
        click.echo("\nData Processing Configuration:")
        click.echo(f"  Feature Selection Method: {ml_config.data_config.feature_selection_method}")
        click.echo(f"  Number of Features: {ml_config.data_config.n_features}")
        click.echo(f"  Scaling Method: {ml_config.data_config.scaling_method}")
        click.echo(f"  Test Size: {ml_config.data_config.test_size}")
        
    except Exception as e:
        click.echo(f"Error configuring ML system: {e}", err=True)


@ml.command()
@click.argument('file_path', type=click.Path(exists=True))
@click.option('--model-name', '-m', default='pattern_detection', help='Model to use for prediction')
def predict(file_path: str, model_name: str):
    """Predict patterns in a code file using a trained model."""
    try:
        manager = MLManager()
        
        # Extract features
        features = manager.feature_extractor.extract_features(file_path)
        if not features:
            click.echo(f"Could not extract features from {file_path}")
            return
        
        # Make predictions
        predictions = manager.predict_patterns(features, model_name)
        
        if not predictions:
            click.echo(f"No predictions available. Model '{model_name}' may not be trained.")
            return
        
        click.echo(f"Predictions for {file_path} using model '{model_name}':")
        for pattern_type, confidence in sorted(predictions.items(), key=lambda x: x[1], reverse=True):
            click.echo(f"  {pattern_type}: {confidence:.3f}")
        
    except Exception as e:
        click.echo(f"Error making predictions: {e}", err=True)
