# ARMS Deployment Guide
## Advanced Requirement Management System with RMF Integration

**Version**: 1.0.0  
**Date**: December 2024  
**Classification**: Unclassified  
**System**: docsIT ARMS with RMF Integration

---

## Table of Contents

1. [System Overview](#system-overview)
2. [Prerequisites](#prerequisites)
3. [Installation](#installation)
4. [Configuration](#configuration)
5. [Security Setup](#security-setup)
6. [Database Setup](#database-setup)
7. [Testing](#testing)
8. [Deployment](#deployment)
9. [Monitoring](#monitoring)
10. [Troubleshooting](#troubleshooting)
11. [Maintenance](#maintenance)

---

## System Overview

The Advanced Requirement Management System (ARMS) with RMF Integration is a comprehensive solution that provides:

- **Real-time Requirement Management**: Dynamic requirement tracking with security validation
- **Knowledge Graph Engine**: Neo4j-based relationship mapping and conflict detection
- **RMF Security Integration**: NIST SP 800-53 controls, DoDAF/NAF compliance
- **Predictive Risk Monitoring**: ML-based risk assessment and early warning systems
- **Authorization Boundaries**: Comprehensive access control and boundary management
- **Automated Testing**: Integration with docsIT and Playwright MCP for validation

### System Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   docsIT Core  │    │   ARMS Engine   │    │   Neo4j Graph   │
│                 │◄──►│                 │◄──►│   Database      │
│ • Document      │    │ • Requirements  │    │                 │
│ • Analysis     │    │ • Security      │    │ • Nodes         │
│ • Templates    │    │ • Risk Mgmt     │    │ • Relationships │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ Playwright MCP  │    │   RMF Engine    │    │   Monitoring    │
│                 │    │                 │    │                 │
│ • Test          │    │ • Controls      │    │ • Alerts        │
│ • Validation    │    │ • Compliance    │    │ • Dashboards    │
│ • Automation    │    │ • Authorization │    │ • Reports       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

---

## Prerequisites

### System Requirements

- **Operating System**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **Python**: 3.9+ (recommended: 3.11+)
- **Memory**: Minimum 8GB RAM, recommended 16GB+
- **Storage**: Minimum 20GB free space
- **Network**: Access to Neo4j database (local or remote)

### Software Dependencies

- **Python Package Manager**: `uv` (recommended) or `pip`
- **Database**: Neo4j 5.0+ (Community or Enterprise)
- **Container Runtime**: Docker and Docker Compose (optional)
- **Version Control**: Git

### Required Python Packages

```toml
# Core dependencies
neo4j = "^5.0.0"
pydantic = "^2.0.0"
numpy = "^1.24.0"
fastapi = "^0.100.0"
uvicorn = "^0.20.0"

# Security and monitoring
cryptography = "^41.0.0"
python-jose = "^3.3.0"
passlib = "^1.7.4"

# Testing and validation
pytest = "^7.0.0"
playwright = "^1.40.0"
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd docsIT
```

### 2. Install Python Dependencies

Using `uv` (recommended):
```bash
# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync
```

Using `pip`:
```bash
pip install -r requirements.txt
```

### 3. Install Neo4j

#### Option A: Docker (Recommended for Development)

```bash
# Create docker-compose.yml
cat > docker-compose.yml << EOF
version: '3.8'
services:
  neo4j:
    image: neo4j:5.15-community
    ports:
      - "7474:7474"  # HTTP
      - "7687:7687"  # Bolt
    environment:
      - NEO4J_AUTH=neo4j/your-secure-password
      - NEO4J_PLUGINS=["apoc"]
      - NEO4J_dbms_security_procedures_unrestricted=apoc.*
    volumes:
      - neo4j_data:/data
      - neo4j_logs:/logs
      - neo4j_import:/var/lib/neo4j/import
      - neo4j_plugins:/plugins
    healthcheck:
      test: ["CMD", "wget", "--no-verbose", "--tries=1", "--spider", "http://localhost:7474/browser/"]
      interval: 30s
      timeout: 10s
      retries: 3

volumes:
  neo4j_data:
  neo4j_logs:
  neo4j_import:
  neo4j_plugins:
EOF

# Start Neo4j
docker-compose up -d

# Wait for Neo4j to be ready
docker-compose logs -f neo4j
```

#### Option B: Native Installation

**Windows:**
1. Download Neo4j Desktop from https://neo4j.com/download/
2. Install and create a new project
3. Start the database service

**macOS:**
```bash
brew install neo4j
brew services start neo4j
```

**Linux (Ubuntu):**
```bash
# Add Neo4j repository
wget -O - https://debian.neo4j.com/neotechnology.gpg.key | sudo apt-key add -
echo 'deb https://debian.neo4j.com stable 5' | sudo tee /etc/apt/sources.list.d/neo4j.list

# Install Neo4j
sudo apt update
sudo apt install neo4j

# Start service
sudo systemctl start neo4j
sudo systemctl enable neo4j
```

### 4. Verify Installation

```bash
# Test Python installation
python --version
uv --version

# Test Neo4j connection
python -c "
from neo4j import GraphDatabase
driver = GraphDatabase.driver('neo4j://localhost:7687', auth=('neo4j', 'your-secure-password'))
try:
    driver.verify_connectivity()
    print('✅ Neo4j connection successful')
    driver.close()
except Exception as e:
    print(f'❌ Neo4j connection failed: {e}')
"
```

---

## Configuration

### 1. Environment Variables

Create `.env` file in the project root:

```bash
# Neo4j Configuration
NEO4J_URI=neo4j://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your-secure-password

# Security Configuration
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Classification Levels
MAX_CLASSIFICATION_LEVEL=TOP_SECRET
DEFAULT_CLASSIFICATION=UNCLASSIFIED

# RMF Configuration
RMF_FRAMEWORK_VERSION=NIST_SP_800_53_R5
COMPLIANCE_STANDARDS=DODAF,NAF

# Monitoring Configuration
RISK_ALERT_THRESHOLD=0.7
ANOMALY_DETECTION_SENSITIVITY=0.8
```

### 2. Neo4j Configuration

Access Neo4j browser at `http://localhost:7474` and configure:

```cypher
// Create constraints for data integrity
CREATE CONSTRAINT requirement_id IF NOT EXISTS FOR (r:Requirement) REQUIRE r.id IS UNIQUE;
CREATE CONSTRAINT security_control_id IF NOT EXISTS FOR (sc:SecurityControl) REQUIRE sc.control_id IS UNIQUE;
CREATE CONSTRAINT stakeholder_id IF NOT EXISTS FOR (s:Stakeholder) REQUIRE s.id IS UNIQUE;

// Create indexes for performance
CREATE INDEX requirement_title IF NOT EXISTS FOR (r:Requirement) ON (r.title);
CREATE INDEX requirement_classification IF NOT EXISTS FOR (r:Requirement) ON (r.classification);
CREATE INDEX security_control_type IF NOT EXISTS FOR (sc:SecurityControl) ON (sc.control_type);
```

### 3. Security Configuration

```python
# src/docsit/rmf/config/security.py
from enum import Enum

class SecurityLevel(Enum):
    UNCLASSIFIED = "unclassified"
    SECRET = "secret"
    TOP_SECRET = "top_secret"

class AccessLevel(Enum):
    NO_ACCESS = "no_access"
    READ_ONLY = "read_only"
    LIMITED_WRITE = "limited_write"
    FULL_ACCESS = "full_access"
    ADMINISTRATIVE = "administrative"

# Configure default security policies
DEFAULT_SECURITY_POLICIES = {
    "unclassified": {
        "max_access_level": "full_access",
        "audit_required": False
    },
    "secret": {
        "max_access_level": "limited_write",
        "audit_required": True
    },
    "top_secret": {
        "max_access_level": "read_only",
        "audit_required": True
    }
}
```

---

## Security Setup

### 1. Authentication and Authorization

```python
# src/docsit/rmf/auth/security_manager.py
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

class SecurityManager:
    def __init__(self):
        self.pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        self.secret_key = os.getenv("SECRET_KEY")
        self.algorithm = os.getenv("ALGORITHM", "HS256")
    
    def create_access_token(self, data: dict, expires_delta: timedelta = None):
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=15)
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt
    
    def verify_token(self, token: str):
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except JWTError:
            return None
```

### 2. Classification Level Handling

```python
# src/docsit/rmf/security/classification_manager.py
class ClassificationManager:
    def __init__(self):
        self.classification_levels = {
            "unclassified": 0,
            "secret": 1,
            "top_secret": 2
        }
    
    def can_access(self, user_clearance: str, data_classification: str) -> bool:
        user_level = self.classification_levels.get(user_clearance.lower(), -1)
        data_level = self.classification_levels.get(data_classification.lower(), 999)
        return user_level >= data_level
    
    def sanitize_data(self, data: dict, user_clearance: str) -> dict:
        """Remove data that user cannot access based on classification"""
        sanitized = {}
        for key, value in data.items():
            if hasattr(value, 'classification'):
                if self.can_access(user_clearance, value.classification):
                    sanitized[key] = value
            else:
                sanitized[key] = value
        return sanitized
```

### 3. RMF Security Controls

```python
# src/docsit/rmf/security/rmf_controls.py
class RMFControlManager:
    def __init__(self):
        self.controls = {
            "AC-1": "Access Control Policy and Procedures",
            "AC-2": "Account Management",
            "AC-3": "Access Enforcement",
            "AC-4": "Information Flow Enforcement",
            "AC-5": "Separation of Duties",
            # ... more controls
        }
    
    def validate_control_implementation(self, control_id: str, implementation: dict) -> bool:
        """Validate that a security control is properly implemented"""
        if control_id not in self.controls:
            return False
        
        # Check required implementation elements
        required_elements = self.get_required_elements(control_id)
        for element in required_elements:
            if element not in implementation:
                return False
        
        return True
```

---

## Database Setup

### 1. Initialize Knowledge Graph Schema

```python
# src/docsit/rmf/database/schema_manager.py
class SchemaManager:
    def __init__(self, kg_engine):
        self.kg_engine = kg_engine
    
    def initialize_schema(self):
        """Initialize the complete knowledge graph schema"""
        self._create_node_labels()
        self._create_relationships()
        self._create_constraints()
        self._create_indexes()
        self._create_triggers()
    
    def _create_node_labels(self):
        """Create all node labels"""
        labels = [
            "Requirement", "Stakeholder", "System", "SecurityControl",
            "Risk", "AuthorizationBoundary", "AccessControlPolicy",
            "RiskAlert", "RiskTrend", "AnomalyDetection"
        ]
        
        for label in labels:
            self.kg_engine.create_label(label)
    
    def _create_relationships(self):
        """Create all relationship types"""
        relationships = [
            "DEPENDS_ON", "CONFLICTS_WITH", "IMPLEMENTS", "REQUIRES",
            "ENHANCES", "REPLACES", "EXTENDS", "MITIGATES",
            "TRIGGERS", "ESCALATES", "ISOLATES", "FEEDBACK"
        ]
        
        for rel_type in relationships:
            self.kg_engine.create_relationship_type(rel_type)
```

### 2. Sample Data Population

```python
# scripts/populate_sample_data.py
def populate_sample_data():
    """Populate the database with sample data for testing"""
    
    # Create sample requirements
    requirements = [
        {
            "id": "REQ-001",
            "title": "User Authentication System",
            "description": "Implement secure user authentication",
            "classification": "secret",
            "priority": "high",
            "status": "active"
        },
        {
            "id": "REQ-002", 
            "title": "Data Encryption",
            "description": "Encrypt all sensitive data at rest",
            "classification": "top_secret",
            "priority": "critical",
            "status": "active"
        }
    ]
    
    # Create sample stakeholders
    stakeholders = [
        {
            "id": "STK-001",
            "name": "Security Team",
            "role": "security_officer",
            "clearance_level": "top_secret"
        },
        {
            "id": "STK-002",
            "name": "Development Team",
            "role": "developer",
            "clearance_level": "secret"
        }
    ]
    
    # Create relationships
    relationships = [
        ("REQ-001", "DEPENDS_ON", "REQ-002"),
        ("STK-001", "APPROVES", "REQ-002"),
        ("STK-002", "IMPLEMENTS", "REQ-001")
    ]
    
    return requirements, stakeholders, relationships
```

---

## Testing

### 1. Unit Tests

```bash
# Run all unit tests
uv run pytest tests/ -v

# Run specific test modules
uv run pytest tests/test_rmf/ -v
uv run pytest tests/test_authorization_boundaries.py -v
uv run pytest tests/test_predictive_monitoring.py -v
uv run pytest tests/test_integration_testing.py -v
```

### 2. Integration Tests

```bash
# Run integration tests with Neo4j
uv run python tests/test_integration_testing.py

# Run specific integration tests
uv run python tests/test_rmf_integration.py
```

### 3. Performance Tests

```bash
# Run performance benchmarks
uv run python tests/performance/benchmark_requirements.py
uv run python tests/performance/benchmark_relationships.py
uv run python tests/performance/benchmark_risk_calculations.py
```

### 4. Security Tests

```bash
# Run security validation tests
uv run python tests/security/test_access_control.py
uv run python tests/security/test_classification.py
uv run python tests/security/test_rmf_compliance.py
```

---

## Deployment

### 1. Production Environment Setup

```bash
# Create production configuration
cp .env.example .env.production

# Edit production settings
nano .env.production

# Set production values
NEO4J_URI=neo4j://production-neo4j:7687
NEO4J_USER=arms_prod_user
NEO4J_PASSWORD=super-secure-production-password
SECRET_KEY=production-secret-key-here
DEBUG=false
LOG_LEVEL=INFO
```

### 2. Docker Production Deployment

```yaml
# docker-compose.production.yml
version: '3.8'
services:
  arms-api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - NODE_ENV=production
      - NEO4J_URI=${NEO4J_URI}
      - NEO4J_USER=${NEO4J_USER}
      - NEO4J_PASSWORD=${NEO4J_PASSWORD}
    depends_on:
      - neo4j
    restart: unless-stopped
    
  neo4j:
    image: neo4j:5.15-enterprise
    ports:
      - "7474:7474"
      - "7687:7687"
    environment:
      - NEO4J_AUTH=${NEO4J_USER}/${NEO4J_PASSWORD}
      - NEO4J_ACCEPT_LICENSE_AGREEMENT=yes
      - NEO4J_PLUGINS=["apoc", "graph-data-science"]
    volumes:
      - neo4j_data:/data
      - neo4j_logs:/logs
    restart: unless-stopped
    
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - arms-api
    restart: unless-stopped

volumes:
  neo4j_data:
  neo4j_logs:
```

### 3. Kubernetes Deployment

```yaml
# k8s/arms-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: arms-api
  namespace: arms
spec:
  replicas: 3
  selector:
    matchLabels:
      app: arms-api
  template:
    metadata:
      labels:
        app: arms-api
    spec:
      containers:
      - name: arms-api
        image: arms-api:latest
        ports:
        - containerPort: 8000
        env:
        - name: NEO4J_URI
          valueFrom:
            secretKeyRef:
              name: arms-secrets
              key: neo4j-uri
        - name: NEO4J_USER
          valueFrom:
            secretKeyRef:
              name: arms-secrets
              key: neo4j-user
        - name: NEO4J_PASSWORD
          valueFrom:
            secretKeyRef:
              name: arms-secrets
              key: neo4j-password
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
```

### 4. Deployment Verification

```bash
# Check service health
curl http://localhost:8000/health
curl http://localhost:8000/ready

# Verify database connection
curl http://localhost:8000/api/v1/health/database

# Check RMF compliance status
curl http://localhost:8000/api/v1/rmf/compliance/status

# Verify security controls
curl http://localhost:8000/api/v1/security/controls/status
```

---

## Monitoring

### 1. Health Checks

```python
# src/docsit/rmf/monitoring/health_monitor.py
class HealthMonitor:
    def __init__(self):
        self.checks = {
            "database": self._check_database,
            "security": self._check_security,
            "rmf": self._check_rmf_compliance,
            "performance": self._check_performance
        }
    
    def run_health_check(self) -> dict:
        """Run all health checks"""
        results = {}
        overall_status = "healthy"
        
        for check_name, check_func in self.checks.items():
            try:
                result = check_func()
                results[check_name] = result
                if result["status"] != "healthy":
                    overall_status = "unhealthy"
            except Exception as e:
                results[check_name] = {
                    "status": "error",
                    "message": str(e),
                    "timestamp": datetime.utcnow().isoformat()
                }
                overall_status = "unhealthy"
        
        return {
            "overall_status": overall_status,
            "timestamp": datetime.utcnow().isoformat(),
            "checks": results
        }
```

### 2. Performance Monitoring

```python
# src/docsit/rmf/monitoring/performance_monitor.py
class PerformanceMonitor:
    def __init__(self):
        self.metrics = {}
    
    def track_operation(self, operation: str, duration: float):
        """Track operation performance"""
        if operation not in self.metrics:
            self.metrics[operation] = []
        
        self.metrics[operation].append({
            "duration": duration,
            "timestamp": datetime.utcnow().isoformat()
        })
        
        # Keep only last 1000 measurements
        if len(self.metrics[operation]) > 1000:
            self.metrics[operation] = self.metrics[operation][-1000:]
    
    def get_performance_summary(self) -> dict:
        """Get performance summary for all operations"""
        summary = {}
        
        for operation, measurements in self.metrics.items():
            if measurements:
                durations = [m["duration"] for m in measurements]
                summary[operation] = {
                    "count": len(durations),
                    "avg_duration": sum(durations) / len(durations),
                    "min_duration": min(durations),
                    "max_duration": max(durations),
                    "p95_duration": sorted(durations)[int(len(durations) * 0.95)]
                }
        
        return summary
```

### 3. Security Monitoring

```python
# src/docsit/rmf/monitoring/security_monitor.py
class SecurityMonitor:
    def __init__(self):
        self.security_events = []
        self.alert_thresholds = {
            "failed_login_attempts": 5,
            "unauthorized_access_attempts": 3,
            "classification_violations": 1
        }
    
    def log_security_event(self, event_type: str, details: dict):
        """Log a security event"""
        event = {
            "event_type": event_type,
            "details": details,
            "timestamp": datetime.utcnow().isoformat(),
            "severity": self._calculate_severity(event_type, details)
        }
        
        self.security_events.append(event)
        
        # Check if alert should be triggered
        if self._should_trigger_alert(event_type):
            self._trigger_security_alert(event)
    
    def _calculate_severity(self, event_type: str, details: dict) -> str:
        """Calculate event severity"""
        if event_type in ["classification_violation", "unauthorized_access"]:
            return "critical"
        elif event_type in ["failed_login", "suspicious_activity"]:
            return "high"
        else:
            return "medium"
```

---

## Troubleshooting

### Common Issues and Solutions

#### 1. Neo4j Connection Issues

**Problem**: Cannot connect to Neo4j database
```
Error: Failed to establish connection to Neo4j
```

**Solutions**:
```bash
# Check if Neo4j is running
docker ps | grep neo4j

# Check Neo4j logs
docker logs <neo4j-container-id>

# Verify port accessibility
netstat -an | grep 7687

# Test connection manually
python -c "
from neo4j import GraphDatabase
driver = GraphDatabase.driver('neo4j://localhost:7687', auth=('neo4j', 'password'))
driver.verify_connectivity()
"
```

#### 2. Authentication Errors

**Problem**: JWT token validation failures
```
Error: Invalid token or expired token
```

**Solutions**:
```bash
# Check SECRET_KEY in environment
echo $SECRET_KEY

# Verify token expiration settings
grep ACCESS_TOKEN_EXPIRE_MINUTES .env

# Check system clock synchronization
date
ntpdate -q pool.ntp.org
```

#### 3. Performance Issues

**Problem**: Slow query execution
```
Error: Query timeout or slow performance
```

**Solutions**:
```cypher
// Check query performance
PROFILE MATCH (r:Requirement) RETURN r LIMIT 100;

// Create missing indexes
CREATE INDEX requirement_status IF NOT EXISTS FOR (r:Requirement) ON (r.status);
CREATE INDEX requirement_priority IF NOT EXISTS FOR (r:Requirement) ON (r.priority);

// Analyze query plans
EXPLAIN MATCH (r:Requirement)-[:DEPENDS_ON]->(d:Requirement) RETURN r, d;
```

#### 4. Security Control Validation Failures

**Problem**: RMF compliance checks failing
```
Error: Security control validation failed
```

**Solutions**:
```python
# Check security control implementation
from docsit.rmf.security.rmf_controls import RMFControlManager

rmf_manager = RMFControlManager()
control_status = rmf_manager.validate_control_implementation("AC-1", implementation_data)

# Verify control baseline
baseline = rmf_manager.get_control_baseline("NIST_SP_800_53_R5")
print(f"Required controls: {len(baseline)}")
```

### Debug Mode

Enable debug mode for detailed troubleshooting:

```bash
# Set debug environment variable
export DEBUG=true
export LOG_LEVEL=DEBUG

# Run with verbose logging
uv run python -m docsit.rmf --debug --verbose

# Check detailed logs
tail -f logs/arms.log | grep DEBUG
```

---

## Maintenance

### 1. Regular Maintenance Tasks

#### Daily
- Check system health and performance metrics
- Review security alerts and events
- Monitor database performance and connection status

#### Weekly
- Review and analyze performance trends
- Check security control compliance status
- Update risk assessment scores
- Review and clean up old audit logs

#### Monthly
- Full system health assessment
- Security control effectiveness review
- Performance optimization analysis
- Backup verification and testing

#### Quarterly
- Comprehensive security audit
- RMF compliance validation
- Performance benchmark testing
- Disaster recovery testing

### 2. Backup and Recovery

```bash
# Create database backup
docker exec neo4j neo4j-admin database backup neo4j

# Restore from backup
docker exec neo4j neo4j-admin database restore neo4j --from-path=/backups/neo4j-2024-12-01

# Export data for migration
cypher-shell -u neo4j -p password -d neo4j \
  "CALL apoc.export.csv.all('/exports/full-export.csv', {})"
```

### 3. Performance Optimization

```cypher
// Analyze database statistics
CALL db.stats.retrieve('GRAPH COUNTS');

// Check index usage
CALL db.indexes();

// Optimize database
CALL db.optimize();

// Clear query cache if needed
CALL db.clearQueryCaches();
```

### 4. Security Updates

```bash
# Update security controls
python -m docsit.rmf.security.update_controls

# Refresh compliance baseline
python -m docsit.rmf.compliance.refresh_baseline

# Update classification policies
python -m docsit.rmf.security.update_policies

# Rotate encryption keys
python -m docsit.rmf.security.rotate_keys
```

---

## Support and Resources

### Documentation
- **User Manual**: `docs/user_manual.md`
- **API Reference**: `docs/api_reference.md`
- **RMF Integration Guide**: `docs/rmf_integration.md`
- **Security Guide**: `docs/security_guide.md`

### Contact Information
- **Technical Support**: support@docsit.com
- **Security Issues**: security@docsit.com
- **Documentation**: docs@docsit.com

### Training Resources
- **Online Training**: https://training.docsit.com/arms
- **Video Tutorials**: https://docsit.com/tutorials
- **Best Practices**: https://docsit.com/best-practices

---

## Appendix

### A. Configuration Files

#### Environment Variables Reference
```bash
# Required Variables
NEO4J_URI=neo4j://host:port
NEO4J_USER=username
NEO4J_PASSWORD=password
SECRET_KEY=secret-key

# Optional Variables
DEBUG=false
LOG_LEVEL=INFO
RISK_ALERT_THRESHOLD=0.7
ANOMALY_DETECTION_SENSITIVITY=0.8
```

#### Neo4j Configuration
```properties
# neo4j.conf
dbms.security.auth_enabled=true
dbms.security.procedures.unrestricted=apoc.*
dbms.memory.heap.initial_size=1G
dbms.memory.heap.max_size=2G
dbms.memory.pagecache.size=1G
```

### B. API Endpoints

#### Health and Status
- `GET /health` - System health check
- `GET /ready` - Readiness check
- `GET /api/v1/status` - Detailed status

#### Requirements Management
- `GET /api/v1/requirements` - List requirements
- `POST /api/v1/requirements` - Create requirement
- `PUT /api/v1/requirements/{id}` - Update requirement
- `DELETE /api/v1/requirements/{id}` - Delete requirement

#### Security and RMF
- `GET /api/v1/security/controls` - List security controls
- `POST /api/v1/security/controls` - Create security control
- `GET /api/v1/rmf/compliance/status` - Compliance status
- `POST /api/v1/rmf/risk/assessment` - Risk assessment

### C. Troubleshooting Commands

```bash
# Check system status
uv run python -m docsit.rmf status

# Test database connection
uv run python -m docsit.rmf test-db

# Validate security configuration
uv run python -m docsit.rmf validate-security

# Run diagnostics
uv run python -m docsit.rmf diagnose

# Reset system (development only)
uv run python -m docsit.rmf reset --dev-only
```

---

**Document Version**: 1.0.0  
**Last Updated**: December 2024  
**Next Review**: March 2025  
**Classification**: Unclassified
