"""
ML Models Module

This module provides model definitions, training infrastructure,
and model registry for the machine learning system.
"""

import logging
from typing import Dict, List, Any, Optional, Union
from dataclasses import dataclass
from pathlib import Path
import json
import pickle
from datetime import datetime

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.preprocessing import StandardScaler
import joblib

logger = logging.getLogger(__name__)


@dataclass
class ModelMetadata:
    """Metadata for a trained model."""
    name: str
    version: str
    model_type: str
    created_at: datetime
    training_samples: int
    accuracy: float
    features: List[str]
    hyperparameters: Dict[str, Any]
    file_path: str


@dataclass
class TrainingResult:
    """Results from model training."""
    model: Any
    accuracy: float
    precision: float
    recall: float
    f1_score: float
    confusion_matrix: np.ndarray
    feature_importance: Optional[Dict[str, float]] = None
    training_time: Optional[float] = None


class MLModelRegistry:
    """Registry for managing ML models."""
    
    def __init__(self, models_dir: str = "models"):
        """Initialize the model registry."""
        self.models_dir = Path(models_dir)
        self.models_dir.mkdir(exist_ok=True)
        self.metadata_file = self.models_dir / "metadata.json"
        self.models: Dict[str, ModelMetadata] = {}
        self._load_metadata()
    
    def _load_metadata(self):
        """Load model metadata from file."""
        if self.metadata_file.exists():
            try:
                with open(self.metadata_file, 'r') as f:
                    data = json.load(f)
                    for model_data in data.values():
                        model_data['created_at'] = datetime.fromisoformat(model_data['created_at'])
                        self.models[model_data['name']] = ModelMetadata(**model_data)
            except Exception as e:
                logger.error(f"Error loading model metadata: {e}")
    
    def _save_metadata(self):
        """Save model metadata to file."""
        try:
            data = {}
            for name, model in self.models.items():
                model_dict = {
                    'name': model.name,
                    'version': model.version,
                    'model_type': model.model_type,
                    'created_at': model.created_at.isoformat(),
                    'training_samples': model.training_samples,
                    'accuracy': model.accuracy,
                    'features': model.features,
                    'hyperparameters': model.hyperparameters,
                    'file_path': model.file_path
                }
                data[name] = model_dict
            
            with open(self.metadata_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving model metadata: {e}")
    
    def register_model(self, name: str, model: Any, metadata: ModelMetadata):
        """Register a trained model."""
        # Save the model
        model_path = self.models_dir / f"{name}.joblib"
        joblib.dump(model, model_path)
        
        # Update metadata
        metadata.file_path = str(model_path)
        self.models[name] = metadata
        
        # Save metadata
        self._save_metadata()
        logger.info(f"Registered model: {name}")
    
    def get_model(self, name: str) -> Optional[Any]:
        """Get a registered model."""
        if name not in self.models:
            return None
        
        try:
            model_path = self.models[name].file_path
            return joblib.load(model_path)
        except Exception as e:
            logger.error(f"Error loading model {name}: {e}")
            return None
    
    def list_models(self) -> List[str]:
        """List all registered models."""
        return list(self.models.keys())
    
    def get_model_info(self, name: str) -> Optional[ModelMetadata]:
        """Get metadata for a model."""
        return self.models.get(name)
    
    def delete_model(self, name: str) -> bool:
        """Delete a registered model."""
        if name not in self.models:
            return False
        
        try:
            # Delete model file
            model_path = Path(self.models[name].file_path)
            if model_path.exists():
                model_path.unlink()
            
            # Remove from registry
            del self.models[name]
            self._save_metadata()
            
            logger.info(f"Deleted model: {name}")
            return True
        except Exception as e:
            logger.error(f"Error deleting model {name}: {e}")
            return False


class ModelTrainer:
    """Trainer for ML models."""
    
    def __init__(self, registry: MLModelRegistry):
        """Initialize the model trainer."""
        self.registry = registry
        self.available_models = {
            'random_forest': RandomForestClassifier,
            'gradient_boosting': GradientBoostingClassifier,
            'logistic_regression': LogisticRegression,
            'svm': SVC,
            'neural_network': MLPClassifier
        }
    
    def train_model(self, 
                   name: str,
                   X: np.ndarray,
                   y: np.ndarray,
                   model_type: str = 'random_forest',
                   hyperparameters: Optional[Dict[str, Any]] = None,
                   test_size: float = 0.2,
                   random_state: int = 42) -> TrainingResult:
        """Train a model and register it."""
        
        if model_type not in self.available_models:
            raise ValueError(f"Unknown model type: {model_type}")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state
        )
        
        # Initialize model
        model_class = self.available_models[model_type]
        default_params = self._get_default_hyperparameters(model_type)
        
        if hyperparameters:
            default_params.update(hyperparameters)
        
        model = model_class(**default_params)
        
        # Train model
        import time
        start_time = time.time()
        model.fit(X_train, y_train)
        training_time = time.time() - start_time
        
        # Evaluate model
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        # Calculate metrics
        from sklearn.metrics import precision_recall_fscore_support
        precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='weighted')
        cm = confusion_matrix(y_test, y_pred)
        
        # Get feature importance if available
        feature_importance = None
        if hasattr(model, 'feature_importances_'):
            feature_importance = dict(zip(range(X.shape[1]), model.feature_importances_))
        
        # Create training result
        result = TrainingResult(
            model=model,
            accuracy=accuracy,
            precision=precision,
            recall=recall,
            f1_score=f1,
            confusion_matrix=cm,
            feature_importance=feature_importance,
            training_time=training_time
        )
        
        # Register model
        metadata = ModelMetadata(
            name=name,
            version="1.0.0",
            model_type=model_type,
            created_at=datetime.now(),
            training_samples=len(X),
            accuracy=accuracy,
            features=[f"feature_{i}" for i in range(X.shape[1])],
            hyperparameters=default_params,
            file_path=""
        )
        
        self.registry.register_model(name, model, metadata)
        
        logger.info(f"Trained model {name} with accuracy: {accuracy:.3f}")
        return result
    
    def _get_default_hyperparameters(self, model_type: str) -> Dict[str, Any]:
        """Get default hyperparameters for a model type."""
        defaults = {
            'random_forest': {
                'n_estimators': 100,
                'max_depth': 10,
                'random_state': 42
            },
            'gradient_boosting': {
                'n_estimators': 100,
                'max_depth': 3,
                'random_state': 42
            },
            'logistic_regression': {
                'random_state': 42,
                'max_iter': 1000
            },
            'svm': {
                'random_state': 42,
                'probability': True
            },
            'neural_network': {
                'hidden_layer_sizes': (100, 50),
                'max_iter': 1000,
                'random_state': 42
            }
        }
        return defaults.get(model_type, {})
    
    def cross_validate(self, 
                      X: np.ndarray,
                      y: np.ndarray,
                      model_type: str = 'random_forest',
                      cv: int = 5) -> Dict[str, float]:
        """Perform cross-validation on a model."""
        if model_type not in self.available_models:
            raise ValueError(f"Unknown model type: {model_type}")
        
        model_class = self.available_models[model_type]
        default_params = self._get_default_hyperparameters(model_type)
        model = model_class(**default_params)
        
        # Perform cross-validation
        scores = cross_val_score(model, X, y, cv=cv, scoring='accuracy')
        
        return {
            'mean_accuracy': scores.mean(),
            'std_accuracy': scores.std(),
            'min_accuracy': scores.min(),
            'max_accuracy': scores.max()
        }
    
    def hyperparameter_tuning(self,
                            X: np.ndarray,
                            y: np.ndarray,
                            model_type: str = 'random_forest',
                            param_grid: Optional[Dict[str, List[Any]]] = None) -> Dict[str, Any]:
        """Perform hyperparameter tuning using grid search."""
        from sklearn.model_selection import GridSearchCV
        
        if model_type not in self.available_models:
            raise ValueError(f"Unknown model type: {model_type}")
        
        model_class = self.available_models[model_type]
        default_params = self._get_default_hyperparameters(model_type)
        
        # Use default param grid if none provided
        if param_grid is None:
            param_grid = self._get_default_param_grid(model_type)
        
        model = model_class(**default_params)
        
        # Perform grid search
        grid_search = GridSearchCV(
            model, param_grid, cv=5, scoring='accuracy', n_jobs=-1
        )
        grid_search.fit(X, y)
        
        return {
            'best_params': grid_search.best_params_,
            'best_score': grid_search.best_score_,
            'best_model': grid_search.best_estimator_
        }
    
    def _get_default_param_grid(self, model_type: str) -> Dict[str, List[Any]]:
        """Get default parameter grid for hyperparameter tuning."""
        grids = {
            'random_forest': {
                'n_estimators': [50, 100, 200],
                'max_depth': [5, 10, 15, None],
                'min_samples_split': [2, 5, 10]
            },
            'gradient_boosting': {
                'n_estimators': [50, 100, 200],
                'max_depth': [3, 5, 7],
                'learning_rate': [0.01, 0.1, 0.2]
            },
            'logistic_regression': {
                'C': [0.1, 1, 10, 100],
                'penalty': ['l1', 'l2']
            },
            'svm': {
                'C': [0.1, 1, 10],
                'kernel': ['rbf', 'linear']
            },
            'neural_network': {
                'hidden_layer_sizes': [(50,), (100,), (50, 25)],
                'alpha': [0.0001, 0.001, 0.01]
            }
        }
        return grids.get(model_type, {})
