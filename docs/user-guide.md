# docsIT User Guide

## Table of Contents
1. [Introduction](#introduction)
2. [Installation](#installation)
3. [Quick Start](#quick-start)
4. [Configuration](#configuration)
5. [CLI Commands](#cli-commands)
6. [MCP Server](#mcp-server)
7. [Git Integration](#git-integration)
8. [Advanced Features](#advanced-features)
9. [Troubleshooting](#troubleshooting)
10. [Examples](#examples)

## Introduction

docsIT is a powerful Python-based documentation generation tool that creates comprehensive markdown documentation and toolcards for Python codebases. It provides both static markdown output and interactive documentation, with MCP (Model Context Protocol) server capabilities for integration with AI assistants.

### Key Features

- **📚 Comprehensive Documentation**: Generate detailed documentation for entire programs, modules, or API endpoints
- **🃏 Toolcard Generation**: Create standardized toolcards from function signatures and docstrings
- **🌐 Interactive Web Interface**: Browse documentation with search, filtering, and navigation
- **🔗 MCP Server Integration**: Seamlessly integrate with AI assistants via MCP protocol
- **📊 Git Integration**: Track documentation changes and integrate with CI/CD pipelines
- **🎨 Customizable Templates**: Use built-in templates or create your own
- **🤖 AI Enhancement**: Integrate with Ollama for AI-powered documentation improvements
- **🔍 Advanced Analysis**: Configurable code analysis rules and quality metrics

## Installation

### Prerequisites

- Python 3.12 or higher
- Git (for version control integration)
- Node.js 18+ (optional, for Playwright MCP integration)

### Install docsIT

```bash
# Clone the repository
git clone https://github.com/your-org/docsit.git
cd docsit

# Install using uv (recommended)
uv sync

# Or install using pip
pip install -e .
```

### Verify Installation

```bash
# Check if docsIT is installed correctly
docsit --version

# Run the test suite
docsit test
```

## Quick Start

### 1. Basic Documentation Generation

```bash
# Generate documentation for your Python project
docsit generate --input ./src --output ./docs

# Generate documentation for a specific module
docsit generate --input ./src/my_module.py --output ./docs
```

### 2. Start the MCP Server

```bash
# Start the MCP server (accessible at http://127.0.0.1:8400/mcp)
docsit server start

# Start with custom configuration
docsit server start --config ./docsit.yaml --port 8400
```

### 3. Generate Toolcards

```bash
# Generate toolcards for all functions in a module
docsit toolcard --input ./src/my_module.py --output ./toolcards

# Generate a specific toolcard
docsit toolcard --function my_function --input ./src/my_module.py
```

## Configuration

docsIT uses a YAML configuration file (`docsit.yaml`) to customize behavior. Here's a comprehensive example:

```yaml
# docsIT Configuration File
project:
  name: "My Python Project"
  description: "A comprehensive Python application"
  version: "1.0.0"
  author: "Your Name"
  license: "MIT"

# Documentation settings
documentation:
  templates:
    default: "detailed"  # Options: simple, detailed, leadership
    formats: ["markdown", "html"]
  
  output:
    directory: "./docs"
    include_toc: true
    include_breadcrumbs: true
    syntax_highlighting: true
  
  analysis:
    include_private: false
    include_imports: true
    include_dependencies: true
    max_complexity: 10

# MCP Server configuration
mcp_server:
  enabled: true
  host: "127.0.0.1"
  port: 8400
  authentication:
    enabled: true
    secret_key: "your-secret-key-here"
    token_expiry: 3600  # seconds
  
  cors:
    enabled: true
    origins: ["http://localhost:3000", "http://localhost:8080"]

# Git integration
git:
  enabled: true
  auto_detect: true
  track_changes: true
  include_commit_history: true
  
  gitlab:
    enabled: true
    url: "https://gitlab.com"
    token: "${GITLAB_TOKEN}"  # Use environment variable
    project_id: "12345"
    
    features:
      merge_requests: true
      issues: true
      pipelines: true
      webhooks: true

# Ollama integration for AI enhancement
ollama:
  enabled: true
  url: "http://localhost:11434"
  default_model: "llama3.1"
  timeout: 30
  
  models:
    - name: "llama3.1"
      description: "General purpose model"
    - name: "codellama"
      description: "Code-specific model"

# Playwright MCP integration (optional)
playwright:
  enabled: true
  mcp_server_url: "http://127.0.0.1:8400/mcp"
  browser: "chromium"
  headless: true
  
  testing:
    viewport_sizes:
      - [1920, 1080]  # Desktop
      - [768, 1024]   # Tablet
      - [375, 667]    # Mobile
    
    accessibility:
      enabled: true
      standards: ["WCAG2.1", "WCAG2.2"]
    
    screenshots:
      enabled: true
      formats: ["png", "webp"]
      quality: 90

# Logging configuration
logging:
  level: "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
  file: "./logs/docsit.log"
  max_size: "10MB"
  backup_count: 5
  format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
```

### Environment Variables

You can use environment variables in your configuration:

```yaml
git:
  gitlab:
    token: "${GITLAB_TOKEN}"
    url: "${GITLAB_URL:-https://gitlab.com}"

ollama:
  url: "${OLLAMA_URL:-http://localhost:11434}"
```

## CLI Commands

### Core Commands

#### `docsit generate`
Generate documentation for Python code.

```bash
# Basic usage
docsit generate --input ./src --output ./docs

# Advanced options
docsit generate \
  --input ./src \
  --output ./docs \
  --template detailed \
  --format markdown,html \
  --include-private \
  --max-complexity 15
```

**Options:**
- `--input, -i`: Input directory or file
- `--output, -o`: Output directory
- `--template, -t`: Template to use (simple, detailed, leadership)
- `--format, -f`: Output formats (markdown, html, pdf)
- `--include-private`: Include private functions/classes
- `--max-complexity`: Maximum cyclomatic complexity
- `--config, -c`: Configuration file path

#### `docsit toolcard`
Generate toolcards from function signatures.

```bash
# Generate toolcards for a module
docsit toolcard --input ./src/my_module.py --output ./toolcards

# Generate specific toolcard
docsit toolcard --function my_function --input ./src/my_module.py

# Generate with custom template
docsit toolcard --input ./src --template custom_toolcard
```

#### `docsit analyze`
Analyze code structure and quality.

```bash
# Analyze entire codebase
docsit analyze --input ./src

# Analyze with specific rules
docsit analyze --input ./src --rules complexity,docstring,typehints

# Generate analysis report
docsit analyze --input ./src --output ./analysis_report.html
```

### Server Commands

#### `docsit server start`
Start the MCP server.

```bash
# Start with default settings
docsit server start

# Start with custom configuration
docsit server start --config ./docsit.yaml --port 8400 --host 0.0.0.0

# Start in development mode
docsit server start --dev --reload
```

#### `docsit server stop`
Stop the MCP server.

```bash
docsit server stop
```

#### `docsit server status`
Check server status.

```bash
docsit server status
```

### Git Commands

#### `docsit git detect`
Detect Git repository information.

```bash
docsit git detect
```

#### `docsit git analyze`
Analyze Git repository and generate documentation.

```bash
docsit git analyze --output ./docs
```

### Playwright Commands (Optional)

#### `docsit playwright test-docs`
Test generated documentation using Playwright.

```bash
docsit playwright test-docs --path ./docs --output ./test-results
```

#### `docsit playwright validate-links`
Validate links in documentation.

```bash
docsit playwright validate-links --path ./docs --external --internal
```

#### `docsit playwright capture-screenshots`
Capture screenshots of documentation.

```bash
docsit playwright capture-screenshots --path ./docs --output ./screenshots
```

## MCP Server

The MCP server provides HTTP endpoints for integration with AI assistants and other tools.

### Available Endpoints

#### Documentation Endpoints

- `POST /docs/generate` - Generate documentation
- `GET /docs/module/{module_name}` - Get module documentation
- `GET /docs/api/{endpoint}` - Get API documentation
- `GET /docs/overview` - Get documentation overview

#### Toolcard Endpoints

- `POST /toolcard/generate` - Generate toolcard
- `GET /toolcard/{function_name}` - Get specific toolcard
- `GET /toolcards` - List all toolcards

#### Analysis Endpoints

- `GET /analysis/overview` - Get codebase overview
- `POST /analysis/analyze` - Analyze codebase
- `GET /analysis/rules` - List analysis rules

#### System Endpoints

- `GET /health` - Health check
- `GET /ready` - Readiness check
- `GET /mcp/tools` - List MCP tools
- `POST /auth/login` - Authenticate user

### Example API Usage

```bash
# Generate documentation via API
curl -X POST "http://127.0.0.1:8400/docs/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "input_path": "./src",
    "output_path": "./docs",
    "template": "detailed"
  }'

# Get module documentation
curl "http://127.0.0.1:8400/docs/module/my_module"

# Generate toolcard
curl -X POST "http://127.0.0.1:8400/toolcard/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "function_name": "my_function",
    "module_path": "./src/my_module.py"
  }'
```

### MCP Protocol Integration

The server implements the MCP protocol for AI assistant integration:

```python
# Example MCP client usage
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    async with stdio_client(StdioServerParameters(
        command="docsit",
        args=["server", "start", "--stdio"]
    )) as (read, write):
        async with ClientSession(read, write) as session:
            # List available tools
            tools = await session.list_tools()
            print("Available tools:", tools)
            
            # Generate documentation
            result = await session.call_tool(
                "generate_documentation",
                {
                    "input_path": "./src",
                    "output_path": "./docs"
                }
            )
            print("Documentation generated:", result)

asyncio.run(main())
```

## Git Integration

docsIT provides comprehensive Git integration for tracking documentation changes and CI/CD integration.

### Repository Detection

docsIT automatically detects Git repositories and extracts metadata:

```bash
# Detect repository information
docsit git detect

# Output example:
# Repository: https://gitlab.com/my-org/my-project
# Branch: main
# Last commit: abc123 - Update documentation
# Provider: gitlab
```

### GitLab Integration

For GitLab repositories, docsIT provides additional features:

```yaml
git:
  gitlab:
    enabled: true
    url: "https://gitlab.com"
    token: "${GITLAB_TOKEN}"
    project_id: "12345"
    
    features:
      merge_requests: true    # Update MR descriptions
      issues: true           # Link issues in documentation
      pipelines: true        # CI/CD integration
      webhooks: true         # Real-time updates
```

### CI/CD Integration

#### GitHub Actions

```yaml
# .github/workflows/docs.yml
name: Generate Documentation

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.12'
      
      - name: Install docsIT
        run: |
          pip install docsit
      
      - name: Generate Documentation
        run: |
          docsit generate --input ./src --output ./docs
      
      - name: Deploy to GitHub Pages
        uses: peaceiris/actions-gh-pages@v3
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./docs
```

#### GitLab CI/CD

```yaml
# .gitlab-ci.yml
stages:
  - docs

generate_docs:
  stage: docs
  image: python:3.12
  script:
    - pip install docsit
    - docsit generate --input ./src --output ./docs
  artifacts:
    paths:
      - docs/
    expire_in: 1 week

pages:
  stage: deploy
  script:
    - mkdir public
    - cp -r docs/* public/
  artifacts:
    paths:
      - public
  only:
    - main
```

## Advanced Features

### Template System

docsIT supports customizable templates for documentation and toolcards.

#### Built-in Templates

- **Simple**: Basic documentation with minimal styling
- **Detailed**: Comprehensive documentation with advanced features
- **Leadership**: Executive summary format

#### Custom Templates

Create custom templates in the `templates/` directory:

```html
<!-- templates/custom_documentation.html -->
<!DOCTYPE html>
<html>
<head>
    <title>{{ project.name }} - Documentation</title>
    <style>
        /* Custom CSS */
        .header { background: #2c3e50; color: white; }
        .function { border-left: 3px solid #3498db; }
    </style>
</head>
<body>
    <div class="header">
        <h1>{{ project.name }}</h1>
        <p>{{ project.description }}</p>
    </div>
    
    <div class="content">
        {% for module in modules %}
        <div class="module">
            <h2>{{ module.name }}</h2>
            {% for function in module.functions %}
            <div class="function">
                <h3>{{ function.name }}</h3>
                <p>{{ function.docstring }}</p>
            </div>
            {% endfor %}
        </div>
        {% endfor %}
    </div>
</body>
</html>
```

### Analysis Rules

Configure custom analysis rules for code quality:

```yaml
analysis:
  rules:
    - name: "docstring_presence"
      enabled: true
      severity: "warning"
      description: "Functions should have docstrings"
    
    - name: "type_hints"
      enabled: true
      severity: "info"
      description: "Functions should have type hints"
    
    - name: "complexity"
      enabled: true
      severity: "error"
      max_complexity: 10
      description: "Functions should not be too complex"
```

### Ollama Integration

Enhance documentation with AI-powered features:

```bash
# List available models
docsit ai list-models

# Generate enhanced docstring
docsit ai generate-docstring --function my_function --input ./src/my_module.py

# Suggest improvements
docsit ai suggest-improvements --input ./src
```

## Troubleshooting

### Common Issues

#### 1. MCP Server Won't Start

**Problem**: Server fails to start with port already in use error.

**Solution**:
```bash
# Check if port is in use
netstat -tulpn | grep :8400

# Kill process using the port
sudo kill -9 <PID>

# Or use a different port
docsit server start --port 8401
```

#### 2. Git Integration Not Working

**Problem**: Git repository not detected.

**Solution**:
```bash
# Check if you're in a Git repository
git status

# Initialize Git repository if needed
git init

# Check Git configuration
docsit git detect --verbose
```

#### 3. Ollama Connection Failed

**Problem**: Cannot connect to Ollama server.

**Solution**:
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Start Ollama server
ollama serve

# Check docsIT configuration
docsit config validate
```

#### 4. Template Not Found

**Problem**: Custom template not loading.

**Solution**:
```bash
# Check template path
docsit config show

# Verify template exists
ls -la templates/

# Use absolute path
docsit generate --template /full/path/to/template
```

### Debug Mode

Enable debug mode for detailed logging:

```bash
# Set debug level
export DOCSIT_LOG_LEVEL=DEBUG

# Or use command line option
docsit generate --input ./src --output ./docs --debug
```

### Log Files

Check log files for detailed error information:

```bash
# View recent logs
tail -f logs/docsit.log

# Search for errors
grep ERROR logs/docsit.log
```

## Examples

### Example 1: Basic Python Project

```python
# src/calculator.py
"""
A simple calculator module with basic arithmetic operations.
"""

def add(a: float, b: float) -> float:
    """
    Add two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Sum of a and b
    """
    return a + b

def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

class Calculator:
    """A calculator class with advanced operations."""
    
    def __init__(self, precision: int = 2):
        """
        Initialize calculator.
        
        Args:
            precision: Number of decimal places
        """
        self.precision = precision
    
    def divide(self, a: float, b: float) -> float:
        """Divide two numbers with specified precision."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return round(a / b, self.precision)
```

Generate documentation:

```bash
docsit generate --input ./src/calculator.py --output ./docs
```

### Example 2: FastAPI Application

```python
# src/api.py
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="My API", version="1.0.0")

class Item(BaseModel):
    name: str
    price: float
    description: str = None

@app.post("/items/")
async def create_item(item: Item):
    """Create a new item."""
    return {"message": f"Item {item.name} created"}

@app.get("/items/{item_id}")
async def get_item(item_id: int):
    """Get item by ID."""
    return {"item_id": item_id}
```

Generate API documentation:

```bash
docsit generate --input ./src/api.py --output ./docs --template detailed
```

### Example 3: Complex Project Structure

```
my_project/
├── src/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── database.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── middleware.py
│   └── utils/
│       ├── __init__.py
│       ├── helpers.py
│       └── validators.py
├── tests/
├── docs/
├── docsit.yaml
└── README.md
```

Generate comprehensive documentation:

```bash
docsit generate --input ./src --output ./docs --template detailed --format markdown,html
```

### Example 4: CI/CD Integration

```yaml
# .github/workflows/docs.yml
name: Documentation

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  docs:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
        with:
          fetch-depth: 0  # Full history for Git integration
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.12'
      
      - name: Install dependencies
        run: |
          pip install docsit
          pip install -r requirements.txt
      
      - name: Generate Documentation
        run: |
          docsit generate \
            --input ./src \
            --output ./docs \
            --template detailed \
            --format markdown,html
      
      - name: Test Documentation
        run: |
          docsit playwright test-docs \
            --path ./docs \
            --output ./test-results
      
      - name: Deploy Documentation
        if: github.ref == 'refs/heads/main'
        uses: peaceiris/actions-gh-pages@v3
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./docs
```

---

For more information, visit the [API Documentation](api-documentation.md) or [Configuration Reference](configuration-reference.md).
