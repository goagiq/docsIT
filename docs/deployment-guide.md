# docsIT Deployment Guide

This guide provides comprehensive instructions for deploying docsIT in various environments, from local development to production Kubernetes clusters.

## 🏗️ Deployment Options

### 1. Local Development
- **Docker Compose**: Quick setup with all dependencies
- **Direct Python**: For development and testing

### 2. Production
- **Kubernetes**: Scalable, production-ready deployment
- **Docker**: Simple containerized deployment
- **Cloud Platforms**: AWS, GCP, Azure integration

## 🚀 Quick Start

### Local Development with Docker Compose

```bash
# Clone the repository
git clone <repository-url>
cd docsIT

# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f docsit
```

**Access Points:**
- **docsIT API**: http://localhost:8400
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090

### Direct Python Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python main.py

# Or use the CLI
python -m docsit serve --host 0.0.0.0 --port 8400
```

## 🐳 Docker Deployment

### Build Image

```bash
# Build the image
docker build -t docsit:latest .

# Run container
docker run -d \
  --name docsit \
  -p 8400:8400 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  docsit:latest
```

### Docker Compose Production

```bash
# Create production compose file
cp docker-compose.yml docker-compose.prod.yml

# Edit for production settings
# - Remove development volumes
# - Add production environment variables
# - Configure SSL certificates

# Deploy
docker-compose -f docker-compose.prod.yml up -d
```

## ☸️ Kubernetes Deployment

### Prerequisites

1. **Kubernetes Cluster** (1.20+)
2. **kubectl** configured
3. **Docker** for building images
4. **NGINX Ingress Controller** (optional)

### Step-by-Step Deployment

#### 1. Build and Push Image

```bash
# Build image
docker build -t docsit:latest .

# Tag for registry
docker tag docsit:latest your-registry/docsit:v1.0.0

# Push to registry
docker push your-registry/docsit:v1.0.0
```

#### 2. Deploy to Kubernetes

```bash
# Navigate to k8s directory
cd k8s

# Make deployment script executable
chmod +x deploy.sh

# Deploy docsIT
./deploy.sh deploy
```

#### 3. Verify Deployment

```bash
# Check deployment status
./deploy.sh status

# View logs
./deploy.sh logs

# Test health endpoint
curl http://localhost:8400/health
```

### Kubernetes Configuration

#### Namespace and RBAC
```yaml
# namespace.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: docsit
```

#### Application Deployment
```yaml
# deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: docsit
spec:
  replicas: 3
  selector:
    matchLabels:
      app: docsit
  template:
    spec:
      containers:
      - name: docsit
        image: docsit:latest
        ports:
        - containerPort: 8400
```

#### Services and Ingress
```yaml
# service.yaml
apiVersion: v1
kind: Service
metadata:
  name: docsit-service
spec:
  selector:
    app: docsit
  ports:
  - port: 80
    targetPort: 8400
```

### Scaling and Updates

```bash
# Scale deployment
./deploy.sh scale 5

# Update deployment
./deploy.sh update

# Check rollout status
kubectl rollout status deployment/docsit -n docsit
```

## 🔧 Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `HOST` | `0.0.0.0` | Server host binding |
| `PORT` | `8400` | Server port |
| `LOG_LEVEL` | `INFO` | Logging level |
| `PYTHONPATH` | `/app/src` | Python path |

### Configuration File

```yaml
# docsit.yaml
server:
  host: "0.0.0.0"
  port: 8400
  workers: 4
  timeout: 300

logging:
  level: "INFO"
  format: "json"
  file: "/app/logs/docsit.log"

documentation:
  templates:
    default: "detailed"
  output_formats:
    default: "markdown"

mcp:
  enabled: true
  transport: "http"
  endpoint: "/mcp"
```

## 📊 Monitoring

### Health Checks

```bash
# Application health
curl http://localhost:8400/health

# Readiness check
curl http://localhost:8400/ready

# Kubernetes health
kubectl get pods -n docsit
```

### Metrics and Monitoring

#### Prometheus Configuration
```yaml
# prometheus.yml
scrape_configs:
  - job_name: 'docsit'
    static_configs:
      - targets: ['docsit:8400']
    metrics_path: '/metrics'
```

#### Grafana Dashboard
- **URL**: http://localhost:3000
- **Username**: admin
- **Password**: admin
- **Dashboard**: docsIT Dashboard

### Logging

```bash
# View application logs
docker-compose logs -f docsit

# Kubernetes logs
kubectl logs -f deployment/docsit -n docsit

# Log aggregation (ELK Stack)
# Configure log forwarding to Elasticsearch
```

## 🔒 Security

### Network Security

#### Kubernetes Network Policies
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: docsit-network-policy
spec:
  podSelector:
    matchLabels:
      app: docsit
  policyTypes:
  - Ingress
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          name: ingress-nginx
    ports:
    - protocol: TCP
      port: 8400
```

#### SSL/TLS Configuration
```yaml
# ingress.yaml with TLS
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  annotations:
    cert-manager.io/cluster-issuer: "letsencrypt-prod"
spec:
  tls:
  - hosts:
    - docsit.example.com
    secretName: docsit-tls
```

### Authentication

```bash
# Create JWT secret
kubectl create secret generic docsit-secrets \
  --from-literal=jwt-secret=your-secret-key \
  -n docsit

# Configure authentication in docsit.yaml
security:
  authentication:
    enabled: true
    jwt_secret_env: "JWT_SECRET"
```

## 📈 Performance Tuning

### Resource Limits

```yaml
# Kubernetes resource limits
resources:
  requests:
    memory: "256Mi"
    cpu: "250m"
  limits:
    memory: "512Mi"
    cpu: "500m"
```

### Horizontal Pod Autoscaler

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: docsit-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: docsit
  minReplicas: 3
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

### Caching

```yaml
# Redis configuration
redis:
  enabled: true
  url: "redis://redis:6379"
  ttl: 3600
```

## 🔄 Backup and Recovery

### Data Backup

```bash
# Backup configuration
kubectl get configmap docsit-config -n docsit -o yaml > backup-config.yaml

# Backup persistent data
kubectl exec -it <pod-name> -n docsit -- tar czf /tmp/backup.tar.gz /app/data

# Backup to external storage
aws s3 cp backup.tar.gz s3://your-bucket/docsit-backup/
```

### Disaster Recovery

```bash
# Restore from backup
kubectl apply -f backup-config.yaml

# Restore data
kubectl cp backup.tar.gz <pod-name>:/tmp/ -n docsit
kubectl exec -it <pod-name> -n docsit -- tar xzf /tmp/backup.tar.gz -C /
```

## 🧹 Maintenance

### Regular Maintenance Tasks

1. **Log Rotation**
   ```bash
   # Configure log rotation
   kubectl exec -it <pod-name> -n docsit -- logrotate /etc/logrotate.conf
   ```

2. **Database Cleanup**
   ```bash
   # Clean old data
   kubectl exec -it <pod-name> -n docsit -- python -m docsit cleanup --older-than 30d
   ```

3. **Security Updates**
   ```bash
   # Update base images
   docker pull python:3.12-slim
   docker build --no-cache -t docsit:latest .
   ```

### Monitoring and Alerts

```yaml
# Prometheus alerting rules
groups:
- name: docsit
  rules:
  - alert: docsITDown
    expr: up{job="docsit"} == 0
    for: 1m
    labels:
      severity: critical
    annotations:
      summary: "docsIT is down"
```

## 🚨 Troubleshooting

### Common Issues

#### Pod Not Starting
```bash
# Check pod status
kubectl describe pod <pod-name> -n docsit

# Check events
kubectl get events -n docsit --sort-by='.lastTimestamp'
```

#### Service Not Accessible
```bash
# Check service endpoints
kubectl get endpoints -n docsit

# Test connectivity
kubectl run test-pod --image=busybox --rm -it --restart=Never -- wget -O- docsit-service:80/health
```

#### Performance Issues
```bash
# Check resource usage
kubectl top pods -n docsit

# Check logs for errors
kubectl logs <pod-name> -n docsit --tail=100
```

### Debug Commands

```bash
# Get detailed pod information
kubectl describe pod <pod-name> -n docsit

# Execute commands in pod
kubectl exec -it <pod-name> -n docsit -- /bin/bash

# View pod logs with timestamps
kubectl logs <pod-name> -n docsit --timestamps

# Check network connectivity
kubectl run debug-pod --image=busybox --rm -it --restart=Never -- wget -O- docsit-service:80/health
```

## 🔗 Integration

### CI/CD Pipeline

#### GitHub Actions
```yaml
name: Deploy to Kubernetes
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Build and push image
      run: |
        docker build -t docsit:${{ github.sha }} .
        docker push docsit:${{ github.sha }}
    - name: Deploy to Kubernetes
      run: |
        kubectl set image deployment/docsit docsit=docsit:${{ github.sha }} -n docsit
        kubectl rollout status deployment/docsit -n docsit
```

### External Integrations

#### GitLab CI/CD
```yaml
deploy:
  stage: deploy
  script:
    - docker build -t $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA .
    - docker push $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA
    - kubectl set image deployment/docsit docsit=$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA -n docsit
    - kubectl rollout status deployment/docsit -n docsit
```

## 📚 Additional Resources

- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [Docker Documentation](https://docs.docker.com/)
- [Prometheus Documentation](https://prometheus.io/docs/)
- [Grafana Documentation](https://grafana.com/docs/)

## 🤝 Support

For deployment issues:
1. Check the troubleshooting section
2. Review logs and events
3. Consult the main documentation
4. Open an issue in the repository
