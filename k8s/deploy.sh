#!/bin/bash

# docsIT Kubernetes Deployment Script
# This script deploys docsIT to a Kubernetes cluster

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
NAMESPACE="docsit"
APP_NAME="docsit"
VERSION="v1.0.0"

echo -e "${BLUE}🚀 Starting docsIT Kubernetes Deployment${NC}"
echo "=========================================="

# Function to check if kubectl is available
check_kubectl() {
    if ! command -v kubectl &> /dev/null; then
        echo -e "${RED}❌ kubectl is not installed or not in PATH${NC}"
        exit 1
    fi
    echo -e "${GREEN}✅ kubectl found${NC}"
}

# Function to check cluster connectivity
check_cluster() {
    echo -e "${BLUE}🔍 Checking cluster connectivity...${NC}"
    if ! kubectl cluster-info &> /dev/null; then
        echo -e "${RED}❌ Cannot connect to Kubernetes cluster${NC}"
        exit 1
    fi
    echo -e "${GREEN}✅ Connected to Kubernetes cluster${NC}"
}

# Function to create namespace
create_namespace() {
    echo -e "${BLUE}📦 Creating namespace...${NC}"
    kubectl apply -f namespace.yaml
    echo -e "${GREEN}✅ Namespace created${NC}"
}

# Function to create storage
create_storage() {
    echo -e "${BLUE}💾 Creating storage...${NC}"
    kubectl apply -f persistent-volume.yaml
    echo -e "${GREEN}✅ Storage created${NC}"
}

# Function to create config
create_config() {
    echo -e "${BLUE}⚙️  Creating configuration...${NC}"
    kubectl apply -f configmap.yaml
    echo -e "${GREEN}✅ Configuration created${NC}"
}

# Function to deploy application
deploy_app() {
    echo -e "${BLUE}🚀 Deploying docsIT...${NC}"
    kubectl apply -f deployment.yaml
    kubectl apply -f service.yaml
    echo -e "${GREEN}✅ Application deployed${NC}"
}

# Function to create ingress
create_ingress() {
    echo -e "${BLUE}🌐 Creating ingress...${NC}"
    kubectl apply -f ingress.yaml
    echo -e "${GREEN}✅ Ingress created${NC}"
}

# Function to wait for deployment
wait_for_deployment() {
    echo -e "${BLUE}⏳ Waiting for deployment to be ready...${NC}"
    kubectl wait --for=condition=available --timeout=300s deployment/${APP_NAME} -n ${NAMESPACE}
    echo -e "${GREEN}✅ Deployment is ready${NC}"
}

# Function to show deployment status
show_status() {
    echo -e "${BLUE}📊 Deployment Status:${NC}"
    echo "=========================================="
    
    echo -e "${YELLOW}Pods:${NC}"
    kubectl get pods -n ${NAMESPACE}
    
    echo -e "\n${YELLOW}Services:${NC}"
    kubectl get services -n ${NAMESPACE}
    
    echo -e "\n${YELLOW}Ingress:${NC}"
    kubectl get ingress -n ${NAMESPACE}
    
    echo -e "\n${YELLOW}Deployment:${NC}"
    kubectl get deployment -n ${NAMESPACE}
}

# Function to show access information
show_access_info() {
    echo -e "${BLUE}🔗 Access Information:${NC}"
    echo "=========================================="
    
    # Get NodePort service
    NODEPORT=$(kubectl get service docsit-nodeport -n ${NAMESPACE} -o jsonpath='{.spec.ports[0].nodePort}')
    
    echo -e "${GREEN}NodePort Access:${NC}"
    echo "  Port: ${NODEPORT}"
    echo "  URL: http://<node-ip>:${NODEPORT}"
    
    echo -e "\n${GREEN}ClusterIP Access:${NC}"
    echo "  Service: docsit-service.${NAMESPACE}.svc.cluster.local"
    echo "  Port: 80 (HTTP), 8400 (MCP)"
    
    echo -e "\n${GREEN}Ingress Access:${NC}"
    echo "  Local: http://docsit.local"
    echo "  API: http://docsit-api.local"
    
    echo -e "\n${GREEN}Health Check:${NC}"
    echo "  kubectl get pods -n ${NAMESPACE}"
    echo "  kubectl logs -f deployment/${APP_NAME} -n ${NAMESPACE}"
}

# Function to cleanup (for undeploy)
cleanup() {
    echo -e "${BLUE}🧹 Cleaning up deployment...${NC}"
    kubectl delete -f ingress.yaml --ignore-not-found=true
    kubectl delete -f service.yaml --ignore-not-found=true
    kubectl delete -f deployment.yaml --ignore-not-found=true
    kubectl delete -f configmap.yaml --ignore-not-found=true
    kubectl delete -f persistent-volume.yaml --ignore-not-found=true
    kubectl delete -f namespace.yaml --ignore-not-found=true
    echo -e "${GREEN}✅ Cleanup completed${NC}"
}

# Main deployment function
deploy() {
    check_kubectl
    check_cluster
    create_namespace
    create_storage
    create_config
    deploy_app
    create_ingress
    wait_for_deployment
    show_status
    show_access_info
}

# Function to scale deployment
scale() {
    local replicas=$1
    echo -e "${BLUE}📈 Scaling deployment to ${replicas} replicas...${NC}"
    kubectl scale deployment/${APP_NAME} --replicas=${replicas} -n ${NAMESPACE}
    echo -e "${GREEN}✅ Scaled to ${replicas} replicas${NC}"
}

# Function to update deployment
update() {
    echo -e "${BLUE}🔄 Updating deployment...${NC}"
    kubectl rollout restart deployment/${APP_NAME} -n ${NAMESPACE}
    wait_for_deployment
    echo -e "${GREEN}✅ Deployment updated${NC}"
}

# Function to show logs
logs() {
    echo -e "${BLUE}📋 Showing logs...${NC}"
    kubectl logs -f deployment/${APP_NAME} -n ${NAMESPACE}
}

# Function to show help
show_help() {
    echo "docsIT Kubernetes Deployment Script"
    echo ""
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  deploy     Deploy docsIT to Kubernetes"
    echo "  status     Show deployment status"
    echo "  scale N    Scale deployment to N replicas"
    echo "  update     Update deployment (rolling restart)"
    echo "  logs       Show application logs"
    echo "  cleanup    Remove all resources"
    echo "  help       Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 deploy"
    echo "  $0 scale 5"
    echo "  $0 status"
    echo "  $0 cleanup"
}

# Main script logic
case "${1:-deploy}" in
    "deploy")
        deploy
        ;;
    "status")
        show_status
        ;;
    "scale")
        if [ -z "$2" ]; then
            echo -e "${RED}❌ Please specify number of replicas${NC}"
            exit 1
        fi
        scale $2
        ;;
    "update")
        update
        ;;
    "logs")
        logs
        ;;
    "cleanup")
        cleanup
        ;;
    "help"|"-h"|"--help")
        show_help
        ;;
    *)
        echo -e "${RED}❌ Unknown command: $1${NC}"
        show_help
        exit 1
        ;;
esac
