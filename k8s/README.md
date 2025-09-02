# docsIT Kubernetes Deployment

This directory contains Kubernetes manifests and deployment scripts for running docsIT in a Kubernetes cluster.

## 📋 Prerequisites

### Required Tools
- **kubectl** - Kubernetes command-line tool
- **Docker** - Container runtime
- **Kubernetes Cluster** - Local (minikube/kind) or cloud cluster

### Cluster Requirements
- **Kubernetes Version**: 1.20+
- **Storage**: Persistent volume support
- **Ingress**: NGINX Ingress Controller (optional)
- **Resources**: Minimum 2GB RAM, 2 CPU cores

## 🚀 Quick Start

### 1. Build Docker Image
```bash
# Build the docsIT image
docker build -t docsit:latest ..

# For production, tag with registry
docker tag docsit:latest your-registry/docsit:v1.0.0
docker push your-registry/docsit:v1.0.0
```

### 2. Deploy to Kubernetes
```bash
# Make deployment script executable
chmod +x deploy.sh

# Deploy docsIT
./deploy.sh deploy
```

### 3. Verify Deployment
```bash
# Check deployment status
./deploy.sh status

# View logs
./deploy.sh logs
```

## 📁 File Structure

```
k8s/
├── README.md                 # This file
├── deploy.sh                 # Deployment script
├── namespace.yaml            # Namespace and RBAC
├── configmap.yaml            # Application configuration
├── persistent-volume.yaml    # Storage configuration
├── deployment.yaml           # Application deployment
├── service.yaml              # Service definitions
└── ingress.yaml              # Ingress configuration
```

## 🔧 Configuration

### Environment Variables
The deployment uses the following environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `HOST` | `0.0.0.0` | Server host binding |
| `PORT` | `8400` | Server port |
| `LOG_LEVEL` | `INFO` | Logging level |

### Configuration Map
The `configmap.yaml` contains the main application configuration:

- **Server Settings**: Host, port, workers, timeout
- **Documentation**: Templates, output formats, parsing options
- **Analysis**: Quality rules, complexity thresholds
- **MCP**: Tool configuration, transport settings
- **Git**: Provider settings, authentication
- **Ollama**: Model configuration, timeout settings
- **Intelligence**: Module enablement
- **Security**: CORS, authentication settings
- **Monitoring**: Health checks, metrics

## 🌐 Access Methods

### NodePort Access
```bash
# Get NodePort
kubectl get service docsit-nodeport -n docsit

# Access via NodePort
curl http://<node-ip>:<nodeport>/health
```

### ClusterIP Access
```bash
# Port forward to local machine
kubectl port-forward service/docsit-service 8400:80 -n docsit

# Access locally
curl http://localhost:8400/health
```

### Ingress Access
```bash
# Add to /etc/hosts for local development
echo "127.0.0.1 docsit.local docsit-api.local" >> /etc/hosts

# Access via ingress
curl http://docsit.local/health
curl http://docsit-api.local/api/docs
```

## 📊 Monitoring

### Health Checks
```bash
# Application health
curl http://docsit.local/health

# Readiness check
curl http://docsit.local/ready

# Kubernetes health
kubectl get pods -n docsit
```

### Logs
```bash
# View application logs
./deploy.sh logs

# Or directly with kubectl
kubectl logs -f deployment/docsit -n docsit
```

### Metrics
```bash
# Port forward metrics endpoint
kubectl port-forward service/docsit-service 9090:9090 -n docsit

# Access metrics
curl http://localhost:9090/metrics
```

## 🔄 Operations

### Scaling
```bash
# Scale to 5 replicas
./deploy.sh scale 5

# Check scaling status
kubectl get pods -n docsit
```

### Updates
```bash
# Rolling update
./deploy.sh update

# Check rollout status
kubectl rollout status deployment/docsit -n docsit
```

### Backup and Restore
```bash
# Backup configuration
kubectl get configmap docsit-config -n docsit -o yaml > backup-config.yaml

# Backup persistent data
kubectl exec -it <pod-name> -n docsit -- tar czf /tmp/backup.tar.gz /app/data

# Restore configuration
kubectl apply -f backup-config.yaml
```

## 🛠️ Troubleshooting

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

# Test service connectivity
kubectl run test-pod --image=busybox --rm -it --restart=Never -- wget -O- docsit-service:80/health
```

#### Storage Issues
```bash
# Check persistent volume
kubectl get pv,pvc -n docsit

# Check storage class
kubectl get storageclass
```

#### Ingress Issues
```bash
# Check ingress status
kubectl describe ingress -n docsit

# Check ingress controller
kubectl get pods -n ingress-nginx
```

### Debug Commands
```bash
# Get detailed pod information
kubectl describe pod <pod-name> -n docsit

# Execute commands in pod
kubectl exec -it <pod-name> -n docsit -- /bin/bash

# View pod logs with timestamps
kubectl logs <pod-name> -n docsit --timestamps

# Check resource usage
kubectl top pods -n docsit
```

## 🔒 Security

### Network Policies
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: docsit-network-policy
  namespace: docsit
spec:
  podSelector:
    matchLabels:
      app: docsit
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          name: ingress-nginx
    ports:
    - protocol: TCP
      port: 8400
  egress:
  - to:
    - namespaceSelector:
        matchLabels:
          name: kube-system
    ports:
    - protocol: TCP
      port: 53
```

### RBAC
The deployment includes RBAC configuration:
- **ServiceAccount**: `docsit-serviceaccount`
- **Role**: `docsit-role` with necessary permissions
- **RoleBinding**: `docsit-rolebinding` binding role to service account

### Secrets Management
```bash
# Create secret for sensitive data
kubectl create secret generic docsit-secrets \
  --from-literal=jwt-secret=your-secret-key \
  --from-literal=git-token=your-git-token \
  -n docsit
```

## 📈 Performance Tuning

### Resource Limits
The deployment includes resource requests and limits:
- **CPU**: 250m request, 500m limit
- **Memory**: 256Mi request, 512Mi limit

### Horizontal Pod Autoscaler
```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: docsit-hpa
  namespace: docsit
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
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

## 🧹 Cleanup

### Remove Deployment
```bash
# Remove all resources
./deploy.sh cleanup

# Or manually
kubectl delete namespace docsit
```

### Persistent Data
```bash
# Remove persistent volume (data will be lost)
kubectl delete pv docsit-pv

# Backup data before deletion
kubectl exec -it <pod-name> -n docsit -- tar czf /tmp/backup.tar.gz /app/data
```

## 🔗 Integration

### CI/CD Pipeline
```yaml
# GitHub Actions example
- name: Deploy to Kubernetes
  run: |
    kubectl set image deployment/docsit docsit=your-registry/docsit:${{ github.sha }} -n docsit
    kubectl rollout status deployment/docsit -n docsit
```

### Monitoring Integration
```yaml
# Prometheus ServiceMonitor
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: docsit-monitor
  namespace: docsit
spec:
  selector:
    matchLabels:
      app: docsit
  endpoints:
  - port: http
    path: /metrics
    interval: 30s
```

## 📚 Additional Resources

- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [NGINX Ingress Controller](https://kubernetes.github.io/ingress-nginx/)
- [Prometheus Monitoring](https://prometheus.io/docs/)
- [docsIT Documentation](../README.md)

## 🤝 Support

For issues and questions:
1. Check the troubleshooting section above
2. Review Kubernetes logs and events
3. Consult the main docsIT documentation
4. Open an issue in the project repository
