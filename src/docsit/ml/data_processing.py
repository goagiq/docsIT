"""
Data Processing Module

This module provides data preprocessing utilities for machine learning
applications in code analysis.
"""

import logging
from typing import Dict, List, Any, Optional, Tuple, Union
from dataclasses import dataclass
from pathlib import Path
import json
import csv
import pickle
from datetime import datetime

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder
from sklearn.feature_selection import SelectKBest, f_classif, RFE
from sklearn.decomposition import PCA
from sklearn.impute import SimpleImputer

logger = logging.getLogger(__name__)


@dataclass
class DataConfig:
    """Configuration for data processing."""
    # Feature selection
    feature_selection_method: str = 'kbest'  # 'kbest', 'rfe', 'pca', 'none'
    n_features: int = 20
    
    # Scaling
    scaling_method: str = 'standard'  # 'standard', 'minmax', 'none'
    
    # Missing values
    missing_value_strategy: str = 'mean'  # 'mean', 'median', 'most_frequent', 'constant'
    missing_value_constant: Any = 0
    
    # Encoding
    encoding_method: str = 'label'  # 'label', 'onehot', 'none'
    
    # Data splitting
    test_size: float = 0.2
    validation_size: float = 0.1
    random_state: int = 42


@dataclass
class ProcessedData:
    """Processed data for machine learning."""
    X_train: np.ndarray
    X_test: np.ndarray
    X_val: Optional[np.ndarray] = None
    y_train: np.ndarray
    y_test: np.ndarray
    y_val: Optional[np.ndarray] = None
    feature_names: List[str] = None
    scaler: Optional[Any] = None
    encoder: Optional[Any] = None
    selector: Optional[Any] = None


class DataProcessor:
    """Data processor for machine learning applications."""
    
    def __init__(self, config: Optional[DataConfig] = None):
        """Initialize the data processor."""
        self.config = config or DataConfig()
        self.scaler = None
        self.encoder = None
        self.selector = None
        self.imputer = None
        self.feature_names = None
    
    def process_data(self, 
                    data: Union[pd.DataFrame, np.ndarray, List[Dict]],
                    target_column: Optional[str] = None,
                    target_values: Optional[List] = None) -> ProcessedData:
        """Process data for machine learning."""
        
        # Convert to DataFrame if needed
        if isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, np.ndarray):
            df = pd.DataFrame(data)
        else:
            df = data.copy()
        
        # Handle target variable
        if target_column and target_column in df.columns:
            X = df.drop(columns=[target_column])
            y = df[target_column]
        elif target_values is not None:
            X = df
            y = np.array(target_values)
        else:
            raise ValueError("Either target_column or target_values must be provided")
        
        # Store feature names
        self.feature_names = list(X.columns) if hasattr(X, 'columns') else [f"feature_{i}" for i in range(X.shape[1])]
        
        # Convert to numpy arrays
        X = np.array(X)
        y = np.array(y)
        
        # Handle missing values
        X = self._handle_missing_values(X)
        
        # Encode categorical variables
        X, y = self._encode_categorical(X, y)
        
        # Scale features
        X = self._scale_features(X)
        
        # Select features
        X = self._select_features(X, y)
        
        # Split data
        X_train, X_test, y_train, y_test = self._split_data(X, y)
        
        # Create validation set if needed
        X_val, y_val = None, None
        if self.config.validation_size > 0:
            X_train, X_val, y_train, y_val = self._split_data(
                X_train, y_train, test_size=self.config.validation_size
            )
        
        return ProcessedData(
            X_train=X_train,
            X_test=X_test,
            X_val=X_val,
            y_train=y_train,
            y_test=y_test,
            y_val=y_val,
            feature_names=self.feature_names,
            scaler=self.scaler,
            encoder=self.encoder,
            selector=self.selector
        )
    
    def _handle_missing_values(self, X: np.ndarray) -> np.ndarray:
        """Handle missing values in the data."""
        if self.config.missing_value_strategy == 'none':
            return X
        
        if self.imputer is None:
            if self.config.missing_value_strategy == 'constant':
                self.imputer = SimpleImputer(
                    strategy='constant',
                    fill_value=self.config.missing_value_constant
                )
            else:
                self.imputer = SimpleImputer(strategy=self.config.missing_value_strategy)
            self.imputer.fit(X)
        
        return self.imputer.transform(X)
    
    def _encode_categorical(self, X: np.ndarray, y: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Encode categorical variables."""
        if self.config.encoding_method == 'none':
            return X, y
        
        # Encode target variable if it's categorical
        if self.config.encoding_method == 'label':
            if self.encoder is None:
                self.encoder = LabelEncoder()
                self.encoder.fit(y)
            y = self.encoder.transform(y)
        
        # For features, we assume they're already numerical
        # In a real implementation, you'd detect and encode categorical features
        return X, y
    
    def _scale_features(self, X: np.ndarray) -> np.ndarray:
        """Scale features."""
        if self.config.scaling_method == 'none':
            return X
        
        if self.scaler is None:
            if self.config.scaling_method == 'standard':
                self.scaler = StandardScaler()
            elif self.config.scaling_method == 'minmax':
                self.scaler = MinMaxScaler()
            else:
                raise ValueError(f"Unknown scaling method: {self.config.scaling_method}")
            
            self.scaler.fit(X)
        
        return self.scaler.transform(X)
    
    def _select_features(self, X: np.ndarray, y: np.ndarray) -> np.ndarray:
        """Select features for training."""
        if self.config.feature_selection_method == 'none':
            return X
        
        if self.selector is None:
            if self.config.feature_selection_method == 'kbest':
                self.selector = SelectKBest(score_func=f_classif, k=self.config.n_features)
            elif self.config.feature_selection_method == 'rfe':
                from sklearn.ensemble import RandomForestClassifier
                estimator = RandomForestClassifier(n_estimators=10, random_state=42)
                self.selector = RFE(estimator=estimator, n_features_to_select=self.config.n_features)
            elif self.config.feature_selection_method == 'pca':
                self.selector = PCA(n_components=self.config.n_features)
            else:
                raise ValueError(f"Unknown feature selection method: {self.config.feature_selection_method}")
            
            self.selector.fit(X, y)
        
        return self.selector.transform(X)
    
    def _split_data(self, X: np.ndarray, y: np.ndarray, test_size: Optional[float] = None) -> Tuple[np.ndarray, np.ndarray]:
        """Split data into train and test sets."""
        from sklearn.model_selection import train_test_split
        
        if test_size is None:
            test_size = self.config.test_size
        
        return train_test_split(
            X, y, 
            test_size=test_size, 
            random_state=self.config.random_state,
            stratify=y if len(np.unique(y)) > 1 else None
        )
    
    def transform_new_data(self, X: np.ndarray) -> np.ndarray:
        """Transform new data using fitted preprocessors."""
        if self.imputer:
            X = self.imputer.transform(X)
        
        if self.scaler:
            X = self.scaler.transform(X)
        
        if self.selector:
            X = self.selector.transform(X)
        
        return X
    
    def save_preprocessors(self, file_path: str):
        """Save fitted preprocessors."""
        preprocessors = {
            'scaler': self.scaler,
            'encoder': self.encoder,
            'selector': self.selector,
            'imputer': self.imputer,
            'feature_names': self.feature_names,
            'config': self.config
        }
        
        with open(file_path, 'wb') as f:
            pickle.dump(preprocessors, f)
        
        logger.info(f"Saved preprocessors to {file_path}")
    
    def load_preprocessors(self, file_path: str):
        """Load fitted preprocessors."""
        with open(file_path, 'rb') as f:
            preprocessors = pickle.load(f)
        
        self.scaler = preprocessors['scaler']
        self.encoder = preprocessors['encoder']
        self.selector = preprocessors['selector']
        self.imputer = preprocessors['imputer']
        self.feature_names = preprocessors['feature_names']
        self.config = preprocessors['config']
        
        logger.info(f"Loaded preprocessors from {file_path}")


class DataLoader:
    """Data loader for various file formats."""
    
    @staticmethod
    def load_csv(file_path: str, **kwargs) -> pd.DataFrame:
        """Load data from CSV file."""
        try:
            return pd.read_csv(file_path, **kwargs)
        except Exception as e:
            logger.error(f"Error loading CSV file {file_path}: {e}")
            raise
    
    @staticmethod
    def load_json(file_path: str, **kwargs) -> pd.DataFrame:
        """Load data from JSON file."""
        try:
            return pd.read_json(file_path, **kwargs)
        except Exception as e:
            logger.error(f"Error loading JSON file {file_path}: {e}")
            raise
    
    @staticmethod
    def load_pickle(file_path: str) -> Any:
        """Load data from pickle file."""
        try:
            with open(file_path, 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            logger.error(f"Error loading pickle file {file_path}: {e}")
            raise
    
    @staticmethod
    def save_csv(data: pd.DataFrame, file_path: str, **kwargs):
        """Save data to CSV file."""
        try:
            data.to_csv(file_path, **kwargs)
            logger.info(f"Saved data to {file_path}")
        except Exception as e:
            logger.error(f"Error saving CSV file {file_path}: {e}")
            raise
    
    @staticmethod
    def save_json(data: Any, file_path: str, **kwargs):
        """Save data to JSON file."""
        try:
            if isinstance(data, pd.DataFrame):
                data.to_json(file_path, **kwargs)
            else:
                with open(file_path, 'w') as f:
                    json.dump(data, f, **kwargs)
            logger.info(f"Saved data to {file_path}")
        except Exception as e:
            logger.error(f"Error saving JSON file {file_path}: {e}")
            raise
    
    @staticmethod
    def save_pickle(data: Any, file_path: str):
        """Save data to pickle file."""
        try:
            with open(file_path, 'wb') as f:
                pickle.dump(data, f)
            logger.info(f"Saved data to {file_path}")
        except Exception as e:
            logger.error(f"Error saving pickle file {file_path}: {e}")
            raise


class DataValidator:
    """Data validator for quality checks."""
    
    @staticmethod
    def validate_features(X: np.ndarray, expected_features: Optional[int] = None) -> bool:
        """Validate feature matrix."""
        if X.ndim != 2:
            logger.error("Feature matrix must be 2-dimensional")
            return False
        
        if expected_features and X.shape[1] != expected_features:
            logger.error(f"Expected {expected_features} features, got {X.shape[1]}")
            return False
        
        if np.isnan(X).any():
            logger.warning("Feature matrix contains NaN values")
        
        if np.isinf(X).any():
            logger.warning("Feature matrix contains infinite values")
        
        return True
    
    @staticmethod
    def validate_targets(y: np.ndarray, expected_classes: Optional[int] = None) -> bool:
        """Validate target vector."""
        if y.ndim != 1:
            logger.error("Target vector must be 1-dimensional")
            return False
        
        unique_classes = np.unique(y)
        
        if expected_classes and len(unique_classes) != expected_classes:
            logger.error(f"Expected {expected_classes} classes, got {len(unique_classes)}")
            return False
        
        if len(unique_classes) < 2:
            logger.error("Target vector must contain at least 2 classes")
            return False
        
        return True
    
    @staticmethod
    def check_class_balance(y: np.ndarray) -> Dict[str, Any]:
        """Check class balance in target vector."""
        unique, counts = np.unique(y, return_counts=True)
        total = len(y)
        
        balance_info = {
            'classes': unique.tolist(),
            'counts': counts.tolist(),
            'percentages': (counts / total * 100).tolist(),
            'is_balanced': len(unique) == 2 and abs(counts[0] - counts[1]) / total < 0.1
        }
        
        return balance_info
    
    @staticmethod
    def generate_data_report(X: np.ndarray, y: np.ndarray, feature_names: Optional[List[str]] = None) -> Dict[str, Any]:
        """Generate a comprehensive data report."""
        report = {
            'data_shape': {
                'samples': X.shape[0],
                'features': X.shape[1]
            },
            'feature_statistics': {
                'mean': np.mean(X, axis=0).tolist(),
                'std': np.std(X, axis=0).tolist(),
                'min': np.min(X, axis=0).tolist(),
                'max': np.max(X, axis=0).tolist()
            },
            'missing_values': {
                'nan_count': int(np.isnan(X).sum()),
                'inf_count': int(np.isinf(X).sum())
            },
            'target_statistics': {
                'unique_classes': int(len(np.unique(y))),
                'class_balance': DataValidator.check_class_balance(y)
            }
        }
        
        if feature_names:
            report['feature_names'] = feature_names
        
        return report
