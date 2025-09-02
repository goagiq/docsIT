"""
Metrics Collection Module

This module provides comprehensive metrics collection for code quality,
performance, and project health tracking over time.
"""

import json
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass, asdict
import logging

logger = logging.getLogger(__name__)


@dataclass
class MetricPoint:
    """A single metric measurement point."""
    timestamp: datetime
    metric_name: str
    metric_value: Union[float, int, str]
    metric_type: str  # 'gauge', 'counter', 'histogram'
    tags: Dict[str, str]
    metadata: Dict[str, Any]


@dataclass
class MetricSummary:
    """Summary statistics for a metric over a time period."""
    metric_name: str
    period_start: datetime
    period_end: datetime
    count: int
    min_value: float
    max_value: float
    mean_value: float
    median_value: float
    std_deviation: float
    trend: str  # 'increasing', 'decreasing', 'stable'
    change_percentage: float


class MetricsCollector:
    """Collects and stores metrics for historical analysis."""
    
    def __init__(self, db_path: str = "analytics.db"):
        """Initialize the metrics collector.
        
        Args:
            db_path: Path to SQLite database for storing metrics
        """
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_database()
    
    def _init_database(self):
        """Initialize the metrics database with required tables."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS metrics (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        timestamp TEXT NOT NULL,
                        metric_name TEXT NOT NULL,
                        metric_value TEXT NOT NULL,
                        metric_type TEXT NOT NULL,
                        tags TEXT NOT NULL,
                        metadata TEXT NOT NULL,
                        created_at TEXT DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                conn.execute("""
                    CREATE INDEX IF NOT EXISTS idx_metrics_timestamp 
                    ON metrics(timestamp)
                """)
                
                conn.execute("""
                    CREATE INDEX IF NOT EXISTS idx_metrics_name 
                    ON metrics(metric_name)
                """)
                
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS metric_summaries (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        metric_name TEXT NOT NULL,
                        period_start TEXT NOT NULL,
                        period_end TEXT NOT NULL,
                        summary_data TEXT NOT NULL,
                        created_at TEXT DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                logger.info(f"Metrics database initialized at {self.db_path}")
                
        except Exception as e:
            logger.error(f"Failed to initialize metrics database: {e}")
            raise
    
    def record_metric(self, metric: MetricPoint) -> bool:
        """Record a single metric point.
        
        Args:
            metric: MetricPoint to record
            
        Returns:
            True if successful, False otherwise
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute("""
                    INSERT INTO metrics 
                    (timestamp, metric_name, metric_value, metric_type, tags, metadata)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    metric.timestamp.isoformat(),
                    metric.metric_name,
                    str(metric.metric_value),
                    metric.metric_type,
                    json.dumps(metric.tags),
                    json.dumps(metric.metadata)
                ))
                return True
                
        except Exception as e:
            logger.error(f"Failed to record metric {metric.metric_name}: {e}")
            return False
    
    def record_code_quality_metrics(self, project_path: str, metrics: Dict[str, Any]) -> bool:
        """Record code quality metrics for a project.
        
        Args:
            project_path: Path to the project
            metrics: Dictionary of code quality metrics
            
        Returns:
            True if successful, False otherwise
        """
        timestamp = datetime.now()
        project_name = Path(project_path).name
        
        success = True
        for metric_name, value in metrics.items():
            metric = MetricPoint(
                timestamp=timestamp,
                metric_name=f"code_quality.{metric_name}",
                metric_value=value,
                metric_type="gauge",
                tags={"project": project_name, "path": project_path},
                metadata={"source": "code_quality_analysis"}
            )
            if not self.record_metric(metric):
                success = False
        
        return success
    
    def record_performance_metrics(self, operation: str, duration: float, 
                                 success: bool, metadata: Dict[str, Any] = None) -> bool:
        """Record performance metrics for operations.
        
        Args:
            operation: Name of the operation
            duration: Duration in seconds
            success: Whether the operation succeeded
            metadata: Additional metadata
            
        Returns:
            True if successful, False otherwise
        """
        if metadata is None:
            metadata = {}
        
        timestamp = datetime.now()
        
        # Record duration
        duration_metric = MetricPoint(
            timestamp=timestamp,
            metric_name=f"performance.{operation}.duration",
            metric_value=duration,
            metric_type="histogram",
            tags={"operation": operation, "success": str(success)},
            metadata=metadata
        )
        
        # Record success rate
        success_metric = MetricPoint(
            timestamp=timestamp,
            metric_name=f"performance.{operation}.success_rate",
            metric_value=1.0 if success else 0.0,
            metric_type="gauge",
            tags={"operation": operation},
            metadata=metadata
        )
        
        return (self.record_metric(duration_metric) and 
                self.record_metric(success_metric))
    
    def record_project_health_metrics(self, project_path: str, 
                                    health_score: float, 
                                    details: Dict[str, Any]) -> bool:
        """Record project health metrics.
        
        Args:
            project_path: Path to the project
            health_score: Overall health score (0-100)
            details: Detailed health metrics
            
        Returns:
            True if successful, False otherwise
        """
        timestamp = datetime.now()
        project_name = Path(project_path).name
        
        # Record overall health score
        health_metric = MetricPoint(
            timestamp=timestamp,
            metric_name="project_health.overall_score",
            metric_value=health_score,
            metric_type="gauge",
            tags={"project": project_name, "path": project_path},
            metadata={"source": "project_health_analysis"}
        )
        
        success = self.record_metric(health_metric)
        
        # Record individual health components
        for component, score in details.items():
            component_metric = MetricPoint(
                timestamp=timestamp,
                metric_name=f"project_health.{component}",
                metric_value=score,
                metric_type="gauge",
                tags={"project": project_name, "path": project_path, "component": component},
                metadata={"source": "project_health_analysis"}
            )
            if not self.record_metric(component_metric):
                success = False
        
        return success
    
    def record_rmf_metrics(self, project_path: str, rmf_data: Dict[str, Any]) -> bool:
        """Record RMF (Risk Management Framework) metrics.
        
        Args:
            project_path: Path to the project
            rmf_data: RMF metrics data dictionary
            
        Returns:
            True if successful, False otherwise
        """
        timestamp = datetime.now()
        project_name = Path(project_path).name
        
        try:
            success = True
            
            # Record overall RMF score
            if 'rmf_score' in rmf_data:
                rmf_score_metric = MetricPoint(
                    timestamp=timestamp,
                    metric_name="rmf.overall_score",
                    metric_value=rmf_data['rmf_score'],
                    metric_type="gauge",
                    tags={"project": project_name, "path": project_path, "component": "rmf"},
                    metadata={"source": "rmf_analysis", "grade": rmf_data.get('rmf_grade', 'F')}
                )
                success &= self.record_metric(rmf_score_metric)
            
            # Record security posture metrics
            if 'security_posture' in rmf_data:
                security = rmf_data['security_posture']
                security_metric = MetricPoint(
                    timestamp=timestamp,
                    metric_name="rmf.security.implementation_rate",
                    metric_value=security.get('implementation_rate', 0),
                    metric_type="gauge",
                    tags={"project": project_name, "path": project_path, "component": "rmf_security"},
                    metadata={"source": "rmf_analysis", "total_controls": security.get('total_controls', 0)}
                )
                success &= self.record_metric(security_metric)
            
            # Record compliance metrics
            if 'compliance_status' in rmf_data:
                compliance = rmf_data['compliance_status']
                compliance_metric = MetricPoint(
                    timestamp=timestamp,
                    metric_name="rmf.compliance.overall_compliance",
                    metric_value=compliance.get('overall_compliance', 0),
                    metric_type="gauge",
                    tags={"project": project_name, "path": project_path, "component": "rmf_compliance"},
                    metadata={"source": "rmf_analysis", "gaps_count": compliance.get('compliance_gaps_count', 0)}
                )
                success &= self.record_metric(compliance_metric)
            
            # Record risk assessment metrics
            if 'risk_assessment' in rmf_data:
                risk = rmf_data['risk_assessment']
                risk_metric = MetricPoint(
                    timestamp=timestamp,
                    metric_name="rmf.risk.overall_risk_score",
                    metric_value=risk.get('overall_risk_score', 0),
                    metric_type="gauge",
                    tags={"project": project_name, "path": project_path, "component": "rmf_risk"},
                    metadata={"source": "rmf_analysis", "risk_level": risk.get('risk_level', 'unknown')}
                )
                success &= self.record_metric(risk_metric)
            
            # Record monitoring metrics
            if 'monitoring_status' in rmf_data:
                monitoring = rmf_data['monitoring_status']
                monitoring_metric = MetricPoint(
                    timestamp=timestamp,
                    metric_name="rmf.monitoring.active_alerts",
                    metric_value=monitoring.get('active_alerts', 0),
                    metric_type="gauge",
                    tags={"project": project_name, "path": project_path, "component": "rmf_monitoring"},
                    metadata={"source": "rmf_analysis", "monitoring_status": monitoring.get('status', 'unknown')}
                )
                success &= self.record_metric(monitoring_metric)
            
            if success:
                logger.info(f"Successfully recorded RMF metrics for project: {project_name}")
            else:
                logger.warning(f"Some RMF metrics failed to record for project: {project_name}")
            
            return success
            
        except Exception as e:
            logger.error(f"Failed to record RMF metrics for project {project_name}: {e}")
            return False
    
    def get_metrics_for_period(self, metric_name: str, 
                              start_time: datetime, 
                              end_time: datetime) -> List[MetricPoint]:
        """Get metrics for a specific period.
        
        Args:
            metric_name: Name of the metric to retrieve
            start_time: Start of the time period
            end_time: End of the time period
            
        Returns:
            List of MetricPoint objects
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute("""
                    SELECT timestamp, metric_name, metric_value, metric_type, tags, metadata
                    FROM metrics
                    WHERE metric_name = ? AND timestamp BETWEEN ? AND ?
                    ORDER BY timestamp
                """, (
                    metric_name,
                    start_time.isoformat(),
                    end_time.isoformat()
                ))
                
                metrics = []
                for row in cursor.fetchall():
                    metric = MetricPoint(
                        timestamp=datetime.fromisoformat(row[0]),
                        metric_name=row[1],
                        metric_value=row[2],
                        metric_type=row[3],
                        tags=json.loads(row[4]),
                        metadata=json.loads(row[5])
                    )
                    metrics.append(metric)
                
                return metrics
                
        except Exception as e:
            logger.error(f"Failed to retrieve metrics for {metric_name}: {e}")
            return []
    
    def get_latest_metric(self, metric_name: str) -> Optional[MetricPoint]:
        """Get the most recent value for a metric.
        
        Args:
            metric_name: Name of the metric
            
        Returns:
            Latest MetricPoint or None if not found
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute("""
                    SELECT timestamp, metric_name, metric_value, metric_type, tags, metadata
                    FROM metrics
                    WHERE metric_name = ?
                    ORDER BY timestamp DESC
                    LIMIT 1
                """, (metric_name,))
                
                row = cursor.fetchone()
                if row:
                    return MetricPoint(
                        timestamp=datetime.fromisoformat(row[0]),
                        metric_name=row[1],
                        metric_value=row[2],
                        metric_type=row[3],
                        tags=json.loads(row[4]),
                        metadata=json.loads(row[5])
                    )
                return None
                
        except Exception as e:
            logger.error(f"Failed to retrieve latest metric {metric_name}: {e}")
            return None
    
    def cleanup_old_metrics(self, days_to_keep: int = 365) -> int:
        """Clean up metrics older than specified days.
        
        Args:
            days_to_keep: Number of days of metrics to keep
            
        Returns:
            Number of records deleted
        """
        try:
            cutoff_date = datetime.now() - timedelta(days=days_to_keep)
            
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.execute("""
                    DELETE FROM metrics 
                    WHERE timestamp < ?
                """, (cutoff_date.isoformat(),))
                
                deleted_count = cursor.rowcount
                logger.info(f"Cleaned up {deleted_count} old metrics")
                return deleted_count
                
        except Exception as e:
            logger.error(f"Failed to cleanup old metrics: {e}")
            return 0
