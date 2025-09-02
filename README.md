# docsIT

A Python-based documentation generation tool with MCP (Model Context Protocol) server capabilities. docsIT creates comprehensive markdown documentation and toolcards from Python codebases, providing both static and interactive documentation options.

## Features

- **Code Analysis**: Comprehensive Python AST parsing and analysis
- **Documentation Generation**: Generate markdown documentation for entire programs, modules, or API endpoints
- **Toolcard Generation**: Create standardized toolcards from Python functions and methods
- **MCP Server**: Built-in MCP server for AI assistant integration
- **Multiple Output Formats**: Support for Markdown and HTML output
- **Template System**: Customizable documentation templates
- **Git Integration**: Version control integration and CI/CD support
- **GitLab Integration**: Full support for GitLab private repositories with CI/CD pipelines
- **Interactive Documentation**: Web-based documentation viewer with search and navigation

## System Architecture

docsIT is built with a modular, scalable architecture that integrates multiple components for comprehensive documentation generation and management.

```mermaid
graph TB
    subgraph "Client Layer"
        CLI[CLI Interface]
        WEB[Web Interface]
        MCP[MCP Client]
        API[REST API Client]
    end

    subgraph "API Gateway Layer"
        FASTAPI[FastAPI Server]
        AUTH[Authentication]
        CORS[CORS Middleware]
    end

    subgraph "Core Services"
        DOCS[Documentation Engine]
        ANALYZE[Code Analyzer]
        TOOLCARD[Toolcard Generator]
        TEMPLATE[Template Engine]
    end

    subgraph "AI & Intelligence"
        OLLAMA[Ollama Integration]
        AI_ENHANCE[AI Enhancement]
        INTELLIGENCE[Intelligence Manager]
        ML[ML Services]
    end

    subgraph "Integration Services"
        GIT[Git Providers]
        GITLAB[GitLab Integration]
        CI_CD[CI/CD Pipeline]
        WEBHOOK[Webhook Handler]
    end

    subgraph "Data & Storage"
        NEO4J[(Neo4j Database)]
        REDIS[(Redis Cache)]
        POSTGRES[(PostgreSQL)]
        FILE[File Storage]
    end

    subgraph "Monitoring & Analytics"
        PROMETHEUS[Prometheus]
        GRAFANA[Grafana]
        METRICS[Analytics Engine]
        LOGS[Logging System]
    end

    subgraph "Deployment & Infrastructure"
        DOCKER[Docker Containers]
        K8S[Kubernetes]
        NGINX[Nginx Load Balancer]
        VOLUMES[Persistent Volumes]
    end

    %% Client connections
    CLI --> FASTAPI
    WEB --> FASTAPI
    MCP --> FASTAPI
    API --> FASTAPI

    %% API Gateway connections
    FASTAPI --> AUTH
    FASTAPI --> CORS
    FASTAPI --> DOCS
    FASTAPI --> ANALYZE
    FASTAPI --> TOOLCARD

    %% Core service connections
    DOCS --> TEMPLATE
    ANALYZE --> INTELLIGENCE
    TOOLCARD --> TEMPLATE
    TEMPLATE --> FILE

    %% AI connections
    OLLAMA --> AI_ENHANCE
    AI_ENHANCE --> DOCS
    INTELLIGENCE --> ML
    ML --> ANALYZE

    %% Integration connections
    GIT --> ANALYZE
    GITLAB --> CI_CD
    CI_CD --> WEBHOOK
    WEBHOOK --> DOCS

    %% Data connections
    NEO4J --> INTELLIGENCE
    REDIS --> FASTAPI
    POSTGRES --> METRICS
    FILE --> DOCS

    %% Monitoring connections
    PROMETHEUS --> METRICS
    GRAFANA --> PROMETHEUS
    METRICS --> POSTGRES
    LOGS --> FILE

    %% Deployment connections
    DOCKER --> VOLUMES
    K8S --> DOCKER
    NGINX --> FASTAPI
    VOLUMES --> FILE

    %% Styling
    classDef clientLayer fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef apiLayer fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef coreLayer fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    classDef aiLayer fill:#fff3e0,stroke:#e65100,stroke-width:2px
    classDef integrationLayer fill:#fce4ec,stroke:#880e4f,stroke-width:2px
    classDef dataLayer fill:#e0f2f1,stroke:#004d40,stroke-width:2px
    classDef monitoringLayer fill:#f1f8e9,stroke:#33691e,stroke-width:2px
    classDef deploymentLayer fill:#e8eaf6,stroke:#1a237e,stroke-width:2px

    class CLI,WEB,MCP,API clientLayer
    class FASTAPI,AUTH,CORS apiLayer
    class DOCS,ANALYZE,TOOLCARD,TEMPLATE coreLayer
    class OLLAMA,AI_ENHANCE,INTELLIGENCE,ML aiLayer
    class GIT,GITLAB,CI_CD,WEBHOOK integrationLayer
    class NEO4J,REDIS,POSTGRES,FILE dataLayer
    class PROMETHEUS,GRAFANA,METRICS,LOGS monitoringLayer
    class DOCKER,K8S,NGINX,VOLUMES deploymentLayer
```

### Architecture Components

#### **Client Layer**
- **CLI Interface**: Command-line tools for automation and scripting
- **Web Interface**: Interactive documentation viewer and management dashboard
- **MCP Client**: AI assistant integration via Model Context Protocol
- **REST API Client**: Programmatic access to docsIT services

#### **API Gateway Layer**
- **FastAPI Server**: High-performance async web framework
- **Authentication**: JWT-based security and access control
- **CORS Middleware**: Cross-origin resource sharing support

#### **Core Services**
- **Documentation Engine**: Main documentation generation pipeline
- **Code Analyzer**: Python AST parsing and code structure analysis
- **Toolcard Generator**: Standardized tool description creation
- **Template Engine**: Customizable documentation templates

#### **AI & Intelligence**
- **Ollama Integration**: Local AI model integration for enhancement
- **AI Enhancement**: AI-powered documentation improvement
- **Intelligence Manager**: Smart analysis and recommendations
- **ML Services**: Machine learning for pattern recognition

#### **Integration Services**
- **Git Providers**: Support for Git, GitHub, GitLab, Bitbucket
- **GitLab Integration**: Advanced GitLab CI/CD pipeline integration
- **CI/CD Pipeline**: Automated documentation generation
- **Webhook Handler**: Real-time update notifications

#### **Data & Storage**
- **Neo4j Database**: Graph database for knowledge relationships
- **Redis Cache**: High-performance caching layer
- **PostgreSQL**: Relational database for metadata and analytics
- **File Storage**: Persistent document and template storage

#### **Monitoring & Analytics**
- **Prometheus**: Metrics collection and monitoring
- **Grafana**: Visualization and dashboarding
- **Analytics Engine**: Performance and usage analytics
- **Logging System**: Comprehensive application logging

#### **Deployment & Infrastructure**
- **Docker Containers**: Containerized application deployment
- **Kubernetes**: Orchestration and scaling
- **Nginx Load Balancer**: High-availability load balancing
- **Persistent Volumes**: Data persistence across deployments

## Quick Start

### Prerequisites

- Python 3.12 or higher
- `uv` package manager

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd docsIT
```

2. Install dependencies:
```bash
uv sync
```

3. Run the MCP server:
```bash
uv run python -m docsit
```

The server will be available at:
- MCP endpoint: `http://127.0.0.1:8400/mcp`
- API documentation: `http://127.0.0.1:8400/docs`
- Interactive docs: `http://127.0.0.1:8400/redoc`

### CLI Usage

docsIT provides a command-line interface for various operations:

```bash
# Start the MCP server
uv run python -m docsit.cli.main serve

# Generate documentation for a codebase
uv run python -m docsit.cli.main generate /path/to/codebase

# Generate a toolcard for a function
uv run python -m docsit.cli.main toolcard module.function_name

# Analyze a codebase structure
uv run python -m docsit.cli.main analyze /path/to/codebase
```

## Configuration

docsIT uses a `docsit.yaml` configuration file for customization:

```yaml
# Documentation settings
documentation:
  output_formats: ["markdown", "html"]
  default_template: "detailed"
  output_dir: "docs"

# MCP server settings
mcp_server:
  host: "127.0.0.1"
  port: 8400
  mcp_path: "/mcp"

# Analysis settings
analysis:
  depth: "comprehensive"
  include_private: false
  parse_docstrings: true

# GitLab integration
gitlab:
  enabled: true
  url: "https://gitlab.com"
  auth_method: "token"
  access_token: "your-gitlab-token"
  project:
    id: "your-project-id"
    namespace: "your-group"
    name: "your-project"
```

## GitLab Integration

docsIT provides comprehensive GitLab integration for private repositories:

### Setup GitLab Integration

1. **Create a Personal Access Token**:
   - Go to GitLab → Settings → Access Tokens
   - Create a token with `read_api`, `read_repository`, and `write_repository` scopes
   - Add the token to your `docsit.yaml` configuration

2. **Configure GitLab Project**:
   ```yaml
   gitlab:
     enabled: true
     url: "https://gitlab.com"  # or your self-hosted GitLab URL
     auth_method: "token"
     access_token: "your-token-here"
     project:
       id: "12345"  # or "group/project-name"
   ```

3. **Enable CI/CD Integration**:
   - Copy `templates/gitlab-ci.yml` to your project root as `.gitlab-ci.yml`
   - Customize the pipeline configuration as needed
   - Push changes to trigger automated documentation generation

### GitLab Features

- **Private Repository Support**: Full access to private GitLab repositories
- **CI/CD Integration**: Automated documentation generation on push/merge
- **GitLab Pages Deployment**: Automatic deployment to GitLab Pages
- **Merge Request Integration**: Documentation updates on MR merge
- **Issue Linking**: Link issues and merge requests in documentation
- **Webhook Support**: Real-time documentation updates via webhooks
- **Security Scanning**: Integration with GitLab security scanning tools

## MCP Tools

docsIT provides the following MCP tools:

- `generate_documentation`: Generate docs for entire program
- `generate_module_docs`: Generate docs for specific module
- `generate_api_docs`: Generate docs for API endpoints
- `generate_toolcard`: Generate toolcard from code
- `analyze_codebase`: Analyze code structure

## Project Structure

```
docsIT/
├── docs/           # Generated documentation output
├── src/            # Source code
│   └── docsit/
│       ├── core/   # Core functionality
│       ├── mcp/    # MCP server implementation
│       ├── cli/    # Command-line interface
│       ├── templates/ # Documentation templates
│       └── utils/  # Utility functions
├── tests/          # Test files
├── logs/           # Application logs
├── templates/      # Documentation and toolcard templates
├── packages/       # Package configurations
├── pyproject.toml  # Project configuration
├── docsit.yaml     # Configuration file
└── README.md       # This file
```

## Development

### Setting up development environment

1. Install development dependencies:
```bash
uv sync --extra dev
```

2. Install pre-commit hooks:
```bash
uv run pre-commit install
```

3. Run tests:
```bash
uv run pytest
```

4. Run linting:
```bash
uv run black src tests
uv run isort src tests
uv run flake8 src tests
uv run mypy src
```

### Running the server in development mode

```bash
uv run python -m docsit --reload
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Ollama Integration

docsIT integrates with locally hosted Ollama for AI-enhanced documentation generation.

### Setup

1. **Install Ollama**:
   ```bash
   # Install Ollama
   curl -fsSL https://ollama.ai/install.sh | sh
   
   # Pull a model (e.g., Llama 3.2)
   ollama pull llama3.2
   ```

2. **Configure Ollama Integration**:
   ```yaml
   # docsit.yaml
   ollama:
     enabled: true
     base_url: "http://localhost:11434"
     default_model: "llama3.2"
     models:
       - name: "llama3.2"
         description: "Meta's Llama 3.2 model"
         context_length: 8192
       - name: "codellama"
         description: "Code-focused Llama model"
         context_length: 16384
   ```

3. **Enable AI Enhancement Features**:
   ```yaml
   ollama:
     enhancement:
       enhance_docstrings: true
       enhance_descriptions: true
       suggest_improvements: true
       generate_examples: true
   ```

### Features

- **Model Selection**: Choose from multiple Ollama models
- **AI-Enhanced Documentation**: Improve docstrings and descriptions
- **Code Suggestions**: Get AI-powered code improvement suggestions
- **Example Generation**: Automatically generate function examples
- **Configurable Models**: Support for different model configurations
- **Health Monitoring**: Automatic health checks and monitoring
- **Caching**: Intelligent caching for improved performance

## Deployment Architecture

docsIT supports multiple deployment scenarios from development to production:

```mermaid
graph TB
    subgraph "Development Environment"
        DEV_CLI[Local CLI]
        DEV_SERVER[Local Server]
        DEV_DB[SQLite/Neo4j]
    end

    subgraph "Docker Development"
        DOCKER_DEV[docsIT Container]
        REDIS_DEV[Redis Container]
        NEO4J_DEV[Neo4j Container]
        VOLUMES_DEV[Local Volumes]
    end

    subgraph "Production Environment"
        LB[Load Balancer]
        APP1[docsIT App 1]
        APP2[docsIT App 2]
        APP3[docsIT App 3]
    end

    subgraph "Production Infrastructure"
        POSTGRES_PROD[PostgreSQL]
        REDIS_PROD[Redis Cluster]
        NEO4J_PROD[Neo4j Cluster]
        STORAGE[Object Storage]
    end

    subgraph "Monitoring Stack"
        PROM[Prometheus]
        GRAF[Grafana]
        ALERT[Alert Manager]
        LOGS[Centralized Logging]
    end

    %% Development flows
    DEV_CLI --> DEV_SERVER
    DEV_SERVER --> DEV_DB
    
    %% Docker flows
    DOCKER_DEV --> REDIS_DEV
    DOCKER_DEV --> NEO4J_DEV
    DOCKER_DEV --> VOLUMES_DEV
    
    %% Production flows
    LB --> APP1
    LB --> APP2
    LB --> APP3
    
    APP1 --> POSTGRES_PROD
    APP2 --> POSTGRES_PROD
    APP3 --> POSTGRES_PROD
    
    APP1 --> REDIS_PROD
    APP2 --> REDIS_PROD
    APP3 --> REDIS_PROD
    
    APP1 --> NEO4J_PROD
    APP2 --> NEO4J_PROD
    APP3 --> NEO4J_PROD
    
    %% Monitoring flows
    APP1 --> PROM
    APP2 --> PROM
    APP3 --> PROM
    
    PROM --> GRAF
    PROM --> ALERT
    PROM --> LOGS
    
    %% Styling
    classDef dev fill:#e3f2fd,stroke:#0277bd,stroke-width:2px
    classDef docker fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef prod fill:#e8f5e8,stroke:#2e7d32,stroke-width:2px
    classDef infra fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    classDef monitoring fill:#fce4ec,stroke:#c2185b,stroke-width:2px
    
    class DEV_CLI,DEV_SERVER,DEV_DB dev
    class DOCKER_DEV,REDIS_DEV,NEO4J_DEV,VOLUMES_DEV docker
    class LB,APP1,APP2,APP3 prod
    class POSTGRES_PROD,REDIS_PROD,NEO4J_PROD,STORAGE infra
    class PROM,GRAF,ALERT,LOGS monitoring
```

### Deployment Options

#### **Local Development**
- **CLI Mode**: Direct Python execution with `uv run python -m docsit`
- **Local Server**: Single-instance FastAPI server for development
- **Local Databases**: SQLite for metadata, local Neo4j for testing

#### **Docker Development**
- **Containerized**: All services in Docker containers
- **Volume Mapping**: Live code changes with volume mounts
- **Service Isolation**: Redis, Neo4j, and docsIT in separate containers

#### **Production Deployment**
- **High Availability**: Multiple app instances behind load balancer
- **Database Clustering**: PostgreSQL and Neo4j clusters for scalability
- **Monitoring**: Full observability stack with Prometheus and Grafana
- **Persistent Storage**: Object storage and persistent volumes

## Roadmap

- [x] Phase 1: Project Setup and Foundation ✅
- [x] Phase 2: Core Documentation Engine ✅
- [x] Phase 3: MCP Server Implementation ✅
- [x] Phase 4: Docker Containerization ✅
- [x] Phase 5: Git Integration ✅
- [x] Phase 6: Advanced Features (including Ollama integration) ✅
- [x] Phase 7: Testing and Quality Assurance ✅
- [x] Phase 8: Documentation and Deployment ✅
- [x] Phase 9: Production Infrastructure ✅
- [x] Phase 10: Monitoring and Analytics ✅
- [x] Phase 11: RMF Integration ✅
- [x] Phase 12: Advanced AI Features ✅
- [x] Phase 13: Kubernetes Deployment ✅
- [x] Phase 14: Security and Compliance ✅
- [x] Phase 15: Performance Optimization ✅
- [x] Phase 16: Integration Testing ✅

**All phases completed!** 🎉 docsIT is now a production-ready, enterprise-grade documentation platform.

## Data Flow Architecture

The docsIT system processes data through multiple stages, from source code analysis to final documentation delivery:

```mermaid
flowchart TD
    subgraph "Input Sources"
        SOURCE[Source Code]
        GIT[Git Repositories]
        API[External APIs]
        CONFIG[Configuration Files]
    end

    subgraph "Processing Pipeline"
        PARSE[Code Parsing]
        ANALYZE[Static Analysis]
        AI_ENHANCE[AI Enhancement]
        TEMPLATE[Template Processing]
    end

    subgraph "Data Storage"
        GRAPH[Knowledge Graph]
        CACHE[Redis Cache]
        METADATA[PostgreSQL]
        FILES[Generated Docs]
    end

    subgraph "Output Delivery"
        WEB[Web Interface]
        API_OUT[REST API]
        MCP[MCP Protocol]
        EXPORT[File Export]
    end

    subgraph "Feedback Loop"
        ANALYTICS[Usage Analytics]
        MONITORING[Performance Monitoring]
        FEEDBACK[User Feedback]
        IMPROVE[Continuous Improvement]
    end

    %% Input flows
    SOURCE --> PARSE
    GIT --> PARSE
    API --> PARSE
    CONFIG --> PARSE

    %% Processing flows
    PARSE --> ANALYZE
    ANALYZE --> AI_ENHANCE
    AI_ENHANCE --> TEMPLATE

    %% Storage flows
    TEMPLATE --> GRAPH
    TEMPLATE --> CACHE
    TEMPLATE --> METADATA
    TEMPLATE --> FILES

    %% Output flows
    GRAPH --> WEB
    CACHE --> API_OUT
    METADATA --> MCP
    FILES --> EXPORT

    %% Feedback flows
    WEB --> ANALYTICS
    API_OUT --> MONITORING
    MCP --> FEEDBACK
    EXPORT --> IMPROVE

    %% Improvement flows
    ANALYTICS --> IMPROVE
    MONITORING --> IMPROVE
    FEEDBACK --> IMPROVE
    IMPROVE --> PARSE

    %% Styling
    classDef input fill:#e8f5e8,stroke:#2e7d32,stroke-width:2px
    classDef process fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    classDef storage fill:#e3f2fd,stroke:#0277bd,stroke-width:2px
    classDef output fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef feedback fill:#fce4ec,stroke:#c2185b,stroke-width:2px

    class SOURCE,GIT,API,CONFIG input
    class PARSE,ANALYZE,AI_ENHANCE,TEMPLATE process
    class GRAPH,CACHE,METADATA,FILES storage
    class WEB,API_OUT,MCP,EXPORT output
    class ANALYTICS,MONITORING,FEEDBACK,IMPROVE feedback
```

### Data Flow Stages

#### **Input Sources**
- **Source Code**: Python files, modules, and packages
- **Git Repositories**: Version control history and metadata
- **External APIs**: Third-party service integrations
- **Configuration Files**: User preferences and system settings

#### **Processing Pipeline**
- **Code Parsing**: AST analysis and structure extraction
- **Static Analysis**: Code quality and dependency mapping
- **AI Enhancement**: Ollama-powered improvements
- **Template Processing**: Documentation generation

#### **Data Storage**
- **Knowledge Graph**: Neo4j for relationship mapping
- **Redis Cache**: High-performance data caching
- **PostgreSQL**: Metadata and analytics storage
- **Generated Docs**: Final documentation output

#### **Output Delivery**
- **Web Interface**: Interactive documentation viewer
- **REST API**: Programmatic access to services
- **MCP Protocol**: AI assistant integration
- **File Export**: Static documentation files

#### **Feedback Loop**
- **Usage Analytics**: Track system usage patterns
- **Performance Monitoring**: System health and metrics
- **User Feedback**: Collect improvement suggestions
- **Continuous Improvement**: Iterative system enhancement

## Support

For support and questions:
- Create an issue on GitHub
- Check the documentation at `/docs`
- Review the API documentation at `/docs` when the server is running
