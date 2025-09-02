# docsIT Configuration Reference

## Table of Contents
1. [Overview](#overview)
2. [Configuration File Structure](#configuration-file-structure)
3. [Project Settings](#project-settings)
4. [Documentation Settings](#documentation-settings)
5. [MCP Server Configuration](#mcp-server-configuration)
6. [Git Integration](#git-integration)
7. [Ollama Integration](#ollama-integration)
8. [Playwright Integration](#playwright-integration)
9. [Logging Configuration](#logging-configuration)
10. [Environment Variables](#environment-variables)
11. [Validation](#validation)

## Overview

docsIT uses a YAML configuration file (`docsit.yaml`) to customize all aspects of documentation generation, server behavior, and integrations. This reference provides detailed information about all available configuration options.

### Configuration File Location

docsIT looks for configuration files in the following order:

1. `./docsit.yaml` (current directory)
2. `./docsit.yml` (current directory)
3. `~/.docsit/config.yaml` (user home directory)
4. `/etc/docsit/config.yaml` (system-wide)

### Configuration File Format

The configuration file uses YAML format with the following structure:

```yaml
# docsIT Configuration File
project:
  # Project metadata
documentation:
  # Documentation generation settings
mcp_server:
  # MCP server configuration
git:
  # Git integration settings
ollama:
  # Ollama AI integration
playwright:
  # Playwright testing integration
logging:
  # Logging configuration
```

## Configuration File Structure

### Complete Configuration Template

```yaml
# docsIT Configuration File
# Version: 1.0.0

# Project metadata
project:
  name: "My Python Project"
  description: "A comprehensive Python application"
  version: "1.0.0"
  author: "Your Name"
  email: "your.email@example.com"
  license: "MIT"
  repository: "https://github.com/your-org/your-project"
  homepage: "https://your-project.com"
  keywords: ["python", "documentation", "api"]
  classifiers:
    - "Development Status :: 4 - Beta"
    - "Intended Audience :: Developers"
    - "License :: OSI Approved :: MIT License"
    - "Programming Language :: Python :: 3"
    - "Programming Language :: Python :: 3.12"

# Documentation generation settings
documentation:
  # Template configuration
  templates:
    default: "detailed"  # Options: simple, detailed, leadership
    custom_templates_dir: "./templates"
    template_variables:
      company_name: "Your Company"
      logo_url: "https://your-company.com/logo.png"
      footer_text: "© 2024 Your Company"
  
  # Output configuration
  output:
    directory: "./docs"
    formats: ["markdown", "html"]  # Options: markdown, html, pdf
    include_toc: true
    include_breadcrumbs: true
    include_search: true
    syntax_highlighting: true
    theme: "default"  # Options: default, dark, light, custom
    custom_css: "./assets/custom.css"
    custom_js: "./assets/custom.js"
  
  # Analysis configuration
  analysis:
    include_private: false
    include_imports: true
    include_dependencies: true
    include_type_hints: true
    max_complexity: 10
    min_docstring_length: 10
    exclude_patterns:
      - "test_*"
      - "*_test.py"
      - "conftest.py"
    include_patterns:
      - "*.py"
  
  # Quality checks
  quality:
    enabled: true
    rules:
      - name: "docstring_presence"
        enabled: true
        severity: "warning"
      - name: "type_hints"
        enabled: true
        severity: "info"
      - name: "complexity"
        enabled: true
        severity: "error"
        max_complexity: 10
      - name: "line_length"
        enabled: true
        severity: "warning"
        max_length: 100

# MCP Server configuration
mcp_server:
  enabled: true
  host: "127.0.0.1"
  port: 8400
  workers: 1
  reload: false  # Enable for development
  
  # Authentication
  authentication:
    enabled: true
    secret_key: "${DOCSIT_SECRET_KEY}"  # Use environment variable
    token_expiry: 3600  # seconds
    algorithm: "HS256"
    issuer: "docsit"
    audience: "docsit-clients"
  
  # CORS configuration
  cors:
    enabled: true
    origins:
      - "http://localhost:3000"
      - "http://localhost:8080"
      - "https://your-domain.com"
    methods: ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    headers: ["Content-Type", "Authorization"]
    credentials: true
  
  # Rate limiting
  rate_limiting:
    enabled: true
    requests_per_minute: 100
    burst_size: 10
  
  # Security headers
  security:
    enabled: true
    headers:
      - "X-Content-Type-Options: nosniff"
      - "X-Frame-Options: DENY"
      - "X-XSS-Protection: 1; mode=block"
      - "Strict-Transport-Security: max-age=31536000"

# Git integration
git:
  enabled: true
  auto_detect: true
  track_changes: true
  include_commit_history: true
  max_commits: 100
  
  # Repository settings
  repository:
    path: "."  # Path to git repository
    remote: "origin"
    branch: "main"
  
  # GitLab integration
  gitlab:
    enabled: true
    url: "https://gitlab.com"
    token: "${GITLAB_TOKEN}"  # Use environment variable
    project_id: "12345"
    group_id: "67890"
    
    # Features
    features:
      merge_requests: true
      issues: true
      pipelines: true
      webhooks: true
      wiki: true
      snippets: true
    
    # CI/CD integration
    ci_cd:
      enabled: true
      pipeline_file: ".gitlab-ci.yml"
      auto_deploy: true
      deploy_branch: "main"
    
    # Webhook configuration
    webhooks:
      enabled: true
      url: "https://your-app.com/webhooks/gitlab"
      secret: "${GITLAB_WEBHOOK_SECRET}"
      events:
        - "push"
        - "merge_request"
        - "issue"
  
  # GitHub integration
  github:
    enabled: false
    token: "${GITHUB_TOKEN}"
    repository: "your-org/your-repo"
    features:
      issues: true
      pull_requests: true
      actions: true

# Ollama integration for AI enhancement
ollama:
  enabled: true
  url: "http://localhost:11434"
  timeout: 30
  retry_attempts: 3
  retry_delay: 1
  
  # Model configuration
  default_model: "llama3.1"
  models:
    - name: "llama3.1"
      description: "General purpose model"
      context_length: 8192
      parameters: 8
    - name: "codellama"
      description: "Code-specific model"
      context_length: 16384
      parameters: 7
    - name: "mistral"
      description: "Fast and efficient model"
      context_length: 4096
      parameters: 7
  
  # AI features
  features:
    docstring_generation: true
    code_explanation: true
    improvement_suggestions: true
    documentation_enhancement: true
  
  # Prompt templates
  prompts:
    docstring_generation: |
      Generate a comprehensive docstring for the following Python function:
      
      Function: {function_name}
      Signature: {signature}
      Code: {code}
      
      Requirements:
      - Follow Google docstring format
      - Include parameter descriptions
      - Include return value description
      - Include examples if applicable
      - Include any exceptions that might be raised
    
    code_explanation: |
      Explain the following Python code in simple terms:
      
      Code: {code}
      
      Provide:
      - What the code does
      - How it works
      - Key concepts used
      - Potential improvements

# Playwright integration for testing
playwright:
  enabled: true
  mcp_server_url: "http://127.0.0.1:8400/mcp"
  browser: "chromium"  # Options: chromium, firefox, webkit
  headless: true
  timeout: 30000  # milliseconds
  
  # Viewport configuration
  viewport_sizes:
    - [1920, 1080]  # Desktop
    - [1366, 768]   # Laptop
    - [768, 1024]   # Tablet portrait
    - [1024, 768]   # Tablet landscape
    - [375, 667]    # Mobile portrait (iPhone SE)
    - [414, 896]    # Mobile portrait (iPhone 11)
  
  # Testing configuration
  testing:
    enabled: true
    output_dir: "./test-results"
    
    # Accessibility testing
    accessibility:
      enabled: true
      standards: ["WCAG2.1", "WCAG2.2"]
      level: "AA"  # Options: A, AA, AAA
      include_automatic: true
      include_manual: false
    
    # Screenshot generation
    screenshots:
      enabled: true
      formats: ["png", "webp"]
      quality: 90
      full_page: true
      element_screenshots: true
    
    # Link validation
    link_validation:
      enabled: true
      check_external: true
      check_internal: true
      timeout: 30
      retry_count: 3
      exclude_patterns:
        - "mailto:*"
        - "tel:*"
    
    # Performance testing
    performance:
      enabled: false
      metrics:
        - "first-contentful-paint"
        - "largest-contentful-paint"
        - "cumulative-layout-shift"
      thresholds:
        first_contentful_paint: 2000
        largest_contentful_paint: 4000
        cumulative_layout_shift: 0.1

# Logging configuration
logging:
  level: "INFO"  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
  format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
  date_format: "%Y-%m-%d %H:%M:%S"
  
  # File logging
  file:
    enabled: true
    path: "./logs/docsit.log"
    max_size: "10MB"
    backup_count: 5
    encoding: "utf-8"
  
  # Console logging
  console:
    enabled: true
    colored: true
  
  # Structured logging
  structured:
    enabled: false
    format: "json"
  
  # Loggers
  loggers:
    docsit:
      level: "INFO"
      propagate: false
    docsit.analysis:
      level: "DEBUG"
    docsit.server:
      level: "INFO"
    docsit.git:
      level: "WARNING"

# Performance configuration
performance:
  # Caching
  cache:
    enabled: true
    directory: "./.docsit/cache"
    max_size: "100MB"
    ttl: 3600  # seconds
  
  # Parallel processing
  parallel:
    enabled: true
    max_workers: 4
    chunk_size: 10
  
  # Memory management
  memory:
    max_usage: "512MB"
    gc_threshold: 0.8

# Development settings
development:
  enabled: false
  debug: false
  profile: false
  hot_reload: false
  mock_external_services: false
```

## Project Settings

### Basic Project Information

```yaml
project:
  name: "My Python Project"           # Project name
  description: "Project description"  # Brief description
  version: "1.0.0"                   # Version number
  author: "Your Name"                # Author name
  email: "your.email@example.com"    # Author email
  license: "MIT"                     # License type
  repository: "https://github.com/..." # Repository URL
  homepage: "https://your-project.com" # Project homepage
  keywords: ["python", "api"]        # Keywords for search
  classifiers:                       # PyPI classifiers
    - "Development Status :: 4 - Beta"
    - "Programming Language :: Python :: 3.12"
```

### Advanced Project Settings

```yaml
project:
  # Additional metadata
  maintainers:
    - name: "Maintainer 1"
      email: "maintainer1@example.com"
    - name: "Maintainer 2"
      email: "maintainer2@example.com"
  
  # Project URLs
  urls:
    documentation: "https://docs.your-project.com"
    changelog: "https://github.com/your-org/your-project/blob/main/CHANGELOG.md"
    bug_tracker: "https://github.com/your-org/your-project/issues"
    source: "https://github.com/your-org/your-project"
  
  # Dependencies
  dependencies:
    python: ">=3.12"
    packages:
      - "fastapi>=0.100.0"
      - "pydantic>=2.0.0"
      - "jinja2>=3.1.0"
```

## Documentation Settings

### Template Configuration

```yaml
documentation:
  templates:
    default: "detailed"              # Default template
    custom_templates_dir: "./templates" # Custom templates directory
    template_variables:              # Template variables
      company_name: "Your Company"
      logo_url: "https://your-company.com/logo.png"
      footer_text: "© 2024 Your Company"
      custom_css: "./assets/custom.css"
      custom_js: "./assets/custom.js"
```

### Output Configuration

```yaml
documentation:
  output:
    directory: "./docs"              # Output directory
    formats: ["markdown", "html"]    # Output formats
    include_toc: true               # Include table of contents
    include_breadcrumbs: true       # Include breadcrumb navigation
    include_search: true            # Include search functionality
    syntax_highlighting: true       # Enable syntax highlighting
    theme: "default"                # Theme selection
    custom_css: "./assets/custom.css" # Custom CSS file
    custom_js: "./assets/custom.js"   # Custom JavaScript file
```

### Analysis Configuration

```yaml
documentation:
  analysis:
    include_private: false          # Include private members
    include_imports: true           # Include import statements
    include_dependencies: true      # Include dependency analysis
    include_type_hints: true        # Include type hints
    max_complexity: 10              # Maximum cyclomatic complexity
    min_docstring_length: 10        # Minimum docstring length
    exclude_patterns:               # Patterns to exclude
      - "test_*"
      - "*_test.py"
      - "conftest.py"
    include_patterns:               # Patterns to include
      - "*.py"
```

## MCP Server Configuration

### Basic Server Settings

```yaml
mcp_server:
  enabled: true                     # Enable MCP server
  host: "127.0.0.1"                # Server host
  port: 8400                       # Server port
  workers: 1                       # Number of workers
  reload: false                    # Enable auto-reload
```

### Authentication

```yaml
mcp_server:
  authentication:
    enabled: true                   # Enable authentication
    secret_key: "${DOCSIT_SECRET_KEY}" # JWT secret key
    token_expiry: 3600             # Token expiry in seconds
    algorithm: "HS256"             # JWT algorithm
    issuer: "docsit"               # JWT issuer
    audience: "docsit-clients"     # JWT audience
```

### CORS Configuration

```yaml
mcp_server:
  cors:
    enabled: true                   # Enable CORS
    origins:                        # Allowed origins
      - "http://localhost:3000"
      - "http://localhost:8080"
      - "https://your-domain.com"
    methods:                        # Allowed methods
      - "GET"
      - "POST"
      - "PUT"
      - "DELETE"
      - "OPTIONS"
    headers:                        # Allowed headers
      - "Content-Type"
      - "Authorization"
    credentials: true               # Allow credentials
```

## Git Integration

### Basic Git Settings

```yaml
git:
  enabled: true                     # Enable Git integration
  auto_detect: true                # Auto-detect repository
  track_changes: true              # Track documentation changes
  include_commit_history: true     # Include commit history
  max_commits: 100                 # Maximum commits to include
```

### GitLab Integration

```yaml
git:
  gitlab:
    enabled: true                   # Enable GitLab integration
    url: "https://gitlab.com"       # GitLab instance URL
    token: "${GITLAB_TOKEN}"        # GitLab access token
    project_id: "12345"            # GitLab project ID
    group_id: "67890"              # GitLab group ID
    
    features:                       # Enabled features
      merge_requests: true
      issues: true
      pipelines: true
      webhooks: true
      wiki: true
      snippets: true
```

## Ollama Integration

### Basic Ollama Settings

```yaml
ollama:
  enabled: true                     # Enable Ollama integration
  url: "http://localhost:11434"     # Ollama server URL
  timeout: 30                      # Request timeout
  retry_attempts: 3                # Retry attempts
  retry_delay: 1                   # Retry delay in seconds
```

### Model Configuration

```yaml
ollama:
  default_model: "llama3.1"        # Default model
  models:                          # Available models
    - name: "llama3.1"
      description: "General purpose model"
      context_length: 8192
      parameters: 8
    - name: "codellama"
      description: "Code-specific model"
      context_length: 16384
      parameters: 7
```

## Playwright Integration

### Basic Playwright Settings

```yaml
playwright:
  enabled: true                     # Enable Playwright integration
  mcp_server_url: "http://127.0.0.1:8400/mcp" # Playwright MCP server URL
  browser: "chromium"              # Browser to use
  headless: true                   # Run in headless mode
  timeout: 30000                   # Timeout in milliseconds
```

### Testing Configuration

```yaml
playwright:
  testing:
    enabled: true                   # Enable testing
    output_dir: "./test-results"    # Test results directory
    
    accessibility:                  # Accessibility testing
      enabled: true
      standards: ["WCAG2.1", "WCAG2.2"]
      level: "AA"
    
    screenshots:                    # Screenshot generation
      enabled: true
      formats: ["png", "webp"]
      quality: 90
      full_page: true
```

## Logging Configuration

### Basic Logging

```yaml
logging:
  level: "INFO"                     # Log level
  format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
  date_format: "%Y-%m-%d %H:%M:%S"
```

### File Logging

```yaml
logging:
  file:
    enabled: true                   # Enable file logging
    path: "./logs/docsit.log"       # Log file path
    max_size: "10MB"               # Maximum file size
    backup_count: 5                # Number of backup files
    encoding: "utf-8"              # File encoding
```

## Environment Variables

### Using Environment Variables

You can use environment variables in your configuration file using the `${VARIABLE_NAME}` syntax:

```yaml
# Use environment variables
git:
  gitlab:
    token: "${GITLAB_TOKEN}"
    url: "${GITLAB_URL:-https://gitlab.com}"  # With default value

ollama:
  url: "${OLLAMA_URL:-http://localhost:11434}"

mcp_server:
  authentication:
    secret_key: "${DOCSIT_SECRET_KEY}"
```

### Required Environment Variables

```bash
# GitLab integration
export GITLAB_TOKEN="your-gitlab-token"
export GITLAB_URL="https://gitlab.com"  # Optional

# GitHub integration
export GITHUB_TOKEN="your-github-token"

# Ollama integration
export OLLAMA_URL="http://localhost:11434"  # Optional

# Security
export DOCSIT_SECRET_KEY="your-secret-key"
export GITLAB_WEBHOOK_SECRET="your-webhook-secret"
```

## Validation

### Configuration Validation

docsIT validates your configuration file on startup. You can also validate it manually:

```bash
# Validate configuration file
docsit config validate

# Validate with specific file
docsit config validate --config ./docsit.yaml

# Show current configuration
docsit config show

# Show configuration with resolved environment variables
docsit config show --resolve-env
```

### Common Validation Errors

1. **Invalid YAML syntax**: Check for proper indentation and syntax
2. **Missing required fields**: Ensure all required fields are present
3. **Invalid values**: Check that values match expected types and ranges
4. **Environment variable not set**: Ensure all referenced environment variables are set

### Configuration Schema

The configuration follows a strict schema. Here are the main validation rules:

- `project.name`: Required string
- `project.version`: Required string matching semantic versioning
- `mcp_server.port`: Integer between 1 and 65535
- `documentation.formats`: Array of valid format strings
- `git.gitlab.token`: Required if GitLab integration is enabled
- `ollama.url`: Valid URL format
- `logging.level`: One of DEBUG, INFO, WARNING, ERROR, CRITICAL

---

For more information, see the [User Guide](user-guide.md) or [API Documentation](api-documentation.md).
