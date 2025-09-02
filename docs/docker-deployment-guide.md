# docsIT Docker Deployment Guide

## Table of Contents
1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Quick Start](#quick-start)
4. [Local Development](#local-development)
5. [Production Deployment](#production-deployment)
6. [Volume Mappings](#volume-mappings)
7. [Environment Variables](#environment-variables)
8. [Monitoring and Health Checks](#monitoring-and-health-checks)
9. [Troubleshooting](#troubleshooting)
10. [Advanced Configuration](#advanced-configuration)

## Overview

This guide covers deploying docsIT using Docker and Docker Compose. docsIT is containerized with proper volume mappings, health checks, and production-ready configurations.

## Prerequisites

- Docker Engine 20.10+
- Docker Compose 2.0+
- Git
- At least 2GB RAM available
- Port 8400 available (for MCP server)

## Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd docsIT
```

### 2. Build and Run
```bash
# Build the Docker image
docker build -t docsit:latest .

# Run the container
docker run -d \
  --name docsit \
  -p 8400:8400 \
  -v $(pwd)/src:/app/src:ro \
  -v $(pwd)/docs:/app/docs \
  -v $(pwd)/docsit.yaml:/app/docsit.yaml:ro \
  docsit:latest
```

### 3. Verify Deployment
```bash
# Check container status
docker ps

# Test health endpoint
curl http://localhost:8400/health

# Check logs
docker logs docsit
```

## Local Development

### Using Docker Compose

#### 1. Start Development Environment
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f docsit

# Scale docsIT service
docker-compose up -d --scale docsit=3
```

#### 2. Development Workflow
```bash
# Make changes to source code
# Changes are immediately reflected due to volume mapping

# Restart service after major changes
docker-compose restart docsit

# Rebuild image after dependency changes
docker-compose build docsit
docker-compose up -d
```

#### 3. Access Services
- **docsIT MCP Server**: http://localhost:8400
- **Redis**: localhost:6379
- **Prometheus** (monitoring profile): http://localhost:9090
- **Grafana** (monitoring profile): http://localhost:3000

### Volume Mappings

The development setup includes the following volume mappings:

```yaml
volumes:
  # Source code directory for live development
  - ./src:/app/src:ro
  # Output directory for generated documentation
  - ./docs:/app/docs
  # Configuration files
  - ./docsit.yaml:/app/docsit.yaml:ro
  # Logs directory
  - ./logs:/app/logs
  # Templates directory
  - ./templates:/app/templates:ro
  # Cache directory for performance
  - ./cache:/app/cache
```

**Benefits:**
- **Live Code Changes**: Source code changes are immediately reflected
- **Persistent Output**: Generated documentation persists between container restarts
- **Configuration Management**: Easy to modify configuration without rebuilding
- **Log Access**: Logs are accessible from the host system
- **Template Customization**: Templates can be modified without rebuilding

## Production Deployment

### Using Production Docker Compose

#### 1. Prepare Production Environment
```bash
# Create production secrets
mkdir -p secrets
echo "your_secure_password" > secrets/postgres_password.txt
echo "your_grafana_password" > secrets/grafana_password.txt

# Set proper permissions
chmod 600 secrets/*
```

#### 2. Deploy Production Stack
```bash
# Start production services
docker-compose -f docker-compose.prod.yml up -d

# Check service status
docker-compose -f docker-compose.prod.yml ps

# View logs
docker-compose -f docker-compose.prod.yml logs -f
```

#### 3. Production Features
- **Load Balancing**: HAProxy distributes traffic across multiple docsIT instances
- **Auto-scaling**: Up to 3 docsIT instances with automatic failover
- **Monitoring**: Prometheus + Grafana for metrics and alerting
- **Database**: PostgreSQL for persistent data storage
- **Caching**: Redis for performance optimization
- **SSL/TLS**: HTTPS support through HAProxy

### Production Architecture

```
┌─────────────────┐    ┌─────────────────┐
│   HAProxy LB    │    │   HAProxy LB    │
│   Port 80/443   │    │   Port 8400     │
└─────────┬───────┘    └─────────┬───────┘
          │                      │
          ▼                      ▼
┌─────────────────┐    ┌─────────────────┐
│  docsIT App 1   │    │  docsIT App 2   │
│  (Port 8400)    │    │  (Port 8400)    │
└─────────┬───────┘    └─────────┬───────┘
          │                      │
          └──────────────────────┼──────────────────────┘
                                 │
                    ┌─────────────▼─────────────┐
                    │      Shared Storage       │
                    │  (Volumes + PostgreSQL)   │
                    └───────────────────────────┘
```

## Volume Mappings

### Development Volume Mappings

| Host Path | Container Path | Mode | Purpose |
|-----------|----------------|------|---------|
| `./src` | `/app/src` | `ro` | Source code (read-only) |
| `./docs` | `/app/docs` | `rw` | Generated documentation |
| `./docsit.yaml` | `/app/docsit.yaml` | `ro` | Configuration file |
| `./logs` | `/app/logs` | `rw` | Application logs |
| `./templates` | `/app/templates` | `ro` | Documentation templates |
| `./cache` | `/app/cache` | `rw` | Performance cache |

### Production Volume Mappings

| Host Path | Container Path | Mode | Purpose |
|-----------|----------------|------|---------|
| `./src` | `/app/src` | `ro` | Source code (read-only) |
| `docsit-output` | `/app/docs` | `rw` | Persistent documentation storage |
| `./docsit.yaml` | `/app/docsit.yaml` | `ro` | Configuration file |
| `docsit-logs` | `/app/logs` | `rw` | Persistent log storage |
| `./templates` | `/app/templates` | `ro` | Documentation templates |
| `docsit-cache` | `/app/cache` | `rw` | Persistent cache storage |

### Volume Management

#### Create Named Volumes
```bash
# Create production volumes
docker volume create docsit-output
docker volume create docsit-logs
docker volume create docsit-cache

# List volumes
docker volume ls

# Inspect volume
docker volume inspect docsit-output
```

#### Backup Volumes
```bash
# Backup volume data
docker run --rm -v docsit-output:/data -v $(pwd):/backup alpine tar czf /backup/docsit-output-backup.tar.gz -C /data .

# Restore volume data
docker run --rm -v docsit-output:/data -v $(pwd):/backup alpine tar xzf /backup/docsit-output-backup.tar.gz -C /data
```

## Environment Variables

### Core Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DOCSIT_CONFIG_PATH` | `/app/docsit.yaml` | Path to configuration file |
| `DOCSIT_LOG_LEVEL` | `INFO` | Logging level (DEBUG, INFO, WARNING, ERROR) |
| `DOCSIT_OUTPUT_DIR` | `/app/docs` | Output directory for generated docs |
| `DOCSIT_TEMPLATES_DIR` | `/app/templates` | Templates directory |
| `DOCSIT_CACHE_DIR` | `/app/cache` | Cache directory |
| `PYTHONPATH` | `/app/src` | Python path for module imports |

### Production Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `NODE_ENV` | `production` | Environment mode |
| `PYTHONHASHSEED` | `random` | Python hash randomization for security |

### Customizing Environment Variables

#### Option 1: Docker Compose Environment
```yaml
# docker-compose.yml
services:
  docsit:
    environment:
      - DOCSIT_LOG_LEVEL=DEBUG
      - DOCSIT_OUTPUT_DIR=/app/custom-docs
```

#### Option 2: Environment File
```bash
# .env
DOCSIT_LOG_LEVEL=DEBUG
DOCSIT_OUTPUT_DIR=/app/custom-docs
```

```yaml
# docker-compose.yml
services:
  docsit:
    env_file:
      - .env
```

#### Option 3: Runtime Override
```bash
docker run -e DOCSIT_LOG_LEVEL=DEBUG docsit:latest
```

## Monitoring and Health Checks

### Health Check Endpoints

#### Application Health
- **Endpoint**: `http://localhost:8400/health`
- **Response**: JSON with status and timestamp
- **Use Case**: Load balancer health checks

#### Readiness Check
- **Endpoint**: `http://localhost:8400/ready`
- **Response**: Ready for traffic or not
- **Use Case**: Kubernetes readiness probes

### Docker Health Checks

```dockerfile
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8400/health || exit 1
```

**Parameters:**
- `--interval=30s`: Check every 30 seconds
- `--timeout=10s`: Timeout after 10 seconds
- `--start-period=5s`: Wait 5 seconds before first check
- `--retries=3`: Mark unhealthy after 3 failures

### Monitoring Stack

#### Prometheus Configuration
```yaml
# monitoring/prometheus.yml
scrape_configs:
  - job_name: 'docsit'
    static_configs:
      - targets: ['docsit:8400']
    metrics_path: '/metrics'
    scrape_interval: 15s
```

#### Grafana Dashboards
- **docsIT Overview**: General application metrics
- **Performance Metrics**: Response times and throughput
- **Resource Usage**: CPU, memory, and disk usage
- **Error Rates**: Application errors and failures

## Troubleshooting

### Common Issues

#### 1. Port Already in Use
```bash
# Check what's using port 8400
netstat -tulpn | grep :8400

# Kill the process
sudo kill -9 <PID>

# Or use different port
docker run -p 8401:8400 docsit:latest
```

#### 2. Permission Denied
```bash
# Fix volume permissions
sudo chown -R $USER:$USER ./docs ./logs ./cache

# Or run with proper user mapping
docker run -u $(id -u):$(id -g) -v $(pwd)/docs:/app/docs docsit:latest
```

#### 3. Container Won't Start
```bash
# Check container logs
docker logs <container_name>

# Check container status
docker inspect <container_name>

# Run with interactive mode for debugging
docker run -it docsit:latest /bin/bash
```

#### 4. Volume Mount Issues
```bash
# Verify volume paths exist
ls -la ./src ./docs ./templates

# Check volume permissions
ls -la ./docs ./logs ./cache

# Recreate volumes if corrupted
docker volume rm docsit-output docsit-logs docsit-cache
docker volume create docsit-output
docker volume create docsit-logs
docker volume create docsit-cache
```

### Debug Commands

#### Container Debugging
```bash
# Enter running container
docker exec -it docsit-app /bin/bash

# View container processes
docker exec docsit-app ps aux

# Check container resources
docker stats docsit-app

# View container filesystem
docker exec docsit-app ls -la /app
```

#### Network Debugging
```bash
# Check container network
docker network inspect docsit-network

# Test connectivity between containers
docker exec docsit-app ping redis

# Check port bindings
docker port docsit-app
```

#### Log Analysis
```bash
# View real-time logs
docker-compose logs -f docsit

# View logs with timestamps
docker-compose logs -t docsit

# Filter logs by service
docker-compose logs docsit | grep ERROR
```

## Advanced Configuration

### Custom Dockerfile

#### Development Dockerfile
```dockerfile
FROM python:3.12-slim

# Install development dependencies
RUN apt-get update && apt-get install -y \
    vim \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy application
COPY . /app
WORKDIR /app

# Install in development mode
RUN pip install -e .

EXPOSE 8400
CMD ["python", "-m", "docsit", "serve", "--host", "0.0.0.0", "--port", "8400", "--reload"]
```

#### Multi-architecture Build
```bash
# Build for multiple architectures
docker buildx build --platform linux/amd64,linux/arm64 -t docsit:latest .

# Push to registry
docker buildx build --platform linux/amd64,linux/arm64 -t docsit:latest --push .
```

### Docker Compose Overrides

#### Development Override
```yaml
# docker-compose.override.yml
version: '3.8'
services:
  docsit:
    environment:
      - DOCSIT_LOG_LEVEL=DEBUG
    volumes:
      - ./tests:/app/tests:ro
    command: ["python", "-m", "docsit", "serve", "--host", "0.0.0.0", "--port", "8400", "--reload"]
```

#### Production Override
```yaml
# docker-compose.prod.override.yml
version: '3.8'
services:
  docsit:
    environment:
      - DOCSIT_LOG_LEVEL=WARNING
    deploy:
      replicas: 5
      resources:
        limits:
          cpus: '4.0'
          memory: 4G
```

### Security Hardening

#### Non-root User
```dockerfile
# Create non-root user
RUN groupadd -r docsit && useradd -r -g docsit -s /bin/bash docsit

# Switch to non-root user
USER docsit
```

#### Security Scanning
```bash
# Install security scanner
RUN pip install safety

# Scan dependencies
RUN safety check

# Or use Trivy
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
    aquasec/trivy image docsit:latest
```

#### Resource Limits
```yaml
# docker-compose.yml
services:
  docsit:
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 2G
        reservations:
          cpus: '0.5'
          memory: 512M
```

---

This Docker deployment guide provides comprehensive instructions for deploying docsIT in both development and production environments using Docker and Docker Compose.
