# docsIT Troubleshooting Guide

## Table of Contents
1. [Common Issues](#common-issues)
2. [Installation Problems](#installation-problems)
3. [Configuration Issues](#configuration-issues)
4. [MCP Server Issues](#mcp-server-issues)
5. [Git Integration Issues](#git-integration-issues)
6. [Ollama Integration Issues](#ollama-integration-issues)
7. [Playwright Integration Issues](#playwright-integration-issues)
8. [Performance Issues](#performance-issues)
9. [Debug Mode](#debug-mode)
10. [Getting Help](#getting-help)

## Common Issues

### Issue: Command Not Found

**Problem**: `docsit` command is not recognized.

**Solutions**:
```bash
# Check if docsIT is installed
pip show docsit

# Reinstall docsIT
pip install -e .

# Check PATH
echo $PATH

# Add to PATH if needed
export PATH="$HOME/.local/bin:$PATH"
```

### Issue: Permission Denied

**Problem**: Permission errors when writing to output directory.

**Solutions**:
```bash
# Check directory permissions
ls -la ./docs

# Fix permissions
chmod 755 ./docs
chown $USER:$USER ./docs

# Use different output directory
docsit generate --input ./src --output ~/docs
```

### Issue: Module Not Found

**Problem**: `ModuleNotFoundError` when running docsIT.

**Solutions**:
```bash
# Check Python path
python -c "import sys; print(sys.path)"

# Install in development mode
pip install -e .

# Check virtual environment
which python
pip list | grep docsit
```

## Installation Problems

### Issue: uv Installation Fails

**Problem**: `uv` package manager installation fails.

**Solutions**:
```bash
# Install uv manually
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or use pip
pip install uv

# Check uv installation
uv --version
```

### Issue: Python Version Incompatibility

**Problem**: docsIT requires Python 3.12+ but older version is installed.

**Solutions**:
```bash
# Check Python version
python --version

# Install Python 3.12+
# On Ubuntu/Debian
sudo apt update
sudo apt install python3.12 python3.12-venv

# On macOS with Homebrew
brew install python@3.12

# On Windows
# Download from python.org

# Create virtual environment with specific version
python3.12 -m venv .venv
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate     # Windows
```

### Issue: Dependency Conflicts

**Problem**: Package dependency conflicts during installation.

**Solutions**:
```bash
# Create clean virtual environment
python -m venv .venv
source .venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install with no dependencies first
pip install --no-deps docsit

# Install dependencies manually
pip install fastapi uvicorn pydantic jinja2 pyyaml click
```

## Configuration Issues

### Issue: Configuration File Not Found

**Problem**: docsIT cannot find configuration file.

**Solutions**:
```bash
# Check current directory
pwd
ls -la docsit.yaml

# Create default configuration
docsit config init

# Specify configuration file
docsit generate --config ./custom-config.yaml

# Check configuration file locations
docsit config show --help
```

### Issue: Invalid YAML Syntax

**Problem**: YAML syntax errors in configuration file.

**Solutions**:
```bash
# Validate YAML syntax
python -c "import yaml; yaml.safe_load(open('docsit.yaml'))"

# Use online YAML validator
# https://www.yamllint.com/

# Check indentation (use spaces, not tabs)
cat -A docsit.yaml
```

### Issue: Environment Variables Not Resolved

**Problem**: Environment variables in configuration are not being resolved.

**Solutions**:
```bash
# Check environment variables
echo $GITLAB_TOKEN
echo $OLLAMA_URL

# Set environment variables
export GITLAB_TOKEN="your-token"
export OLLAMA_URL="http://localhost:11434"

# Use absolute paths
docsit generate --config /full/path/to/docsit.yaml

# Check resolved configuration
docsit config show --resolve-env
```

## MCP Server Issues

### Issue: Port Already in Use

**Problem**: MCP server fails to start because port 8400 is already in use.

**Solutions**:
```bash
# Check what's using the port
netstat -tulpn | grep :8400
# or
lsof -i :8400

# Kill the process
sudo kill -9 <PID>

# Use different port
docsit server start --port 8401

# Check if docsIT is already running
ps aux | grep docsit
```

### Issue: Server Won't Start

**Problem**: MCP server fails to start with error.

**Solutions**:
```bash
# Check server logs
tail -f logs/docsit.log

# Start with debug mode
docsit server start --debug

# Check configuration
docsit config validate

# Test with minimal configuration
docsit server start --config /dev/null
```

### Issue: Authentication Errors

**Problem**: JWT authentication fails.

**Solutions**:
```bash
# Check secret key configuration
docsit config show | grep secret_key

# Generate new secret key
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Update configuration
export DOCSIT_SECRET_KEY="your-new-secret-key"

# Test authentication
curl -X POST "http://127.0.0.1:8400/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "test", "password": "test"}'
```

### Issue: CORS Errors

**Problem**: CORS errors when accessing API from browser.

**Solutions**:
```yaml
# Update CORS configuration in docsit.yaml
mcp_server:
  cors:
    enabled: true
    origins:
      - "http://localhost:3000"
      - "http://localhost:8080"
      - "https://your-domain.com"
    credentials: true
```

## Git Integration Issues

### Issue: Git Repository Not Detected

**Problem**: docsIT cannot detect Git repository.

**Solutions**:
```bash
# Check if you're in a Git repository
git status

# Initialize Git repository
git init

# Check Git configuration
git config --list

# Test Git integration
docsit git detect --verbose
```

### Issue: GitLab Authentication Fails

**Problem**: GitLab API authentication fails.

**Solutions**:
```bash
# Check GitLab token
echo $GITLAB_TOKEN

# Test GitLab API access
curl -H "Authorization: Bearer $GITLAB_TOKEN" \
  "https://gitlab.com/api/v4/user"

# Check GitLab URL
docsit config show | grep gitlab_url

# Verify project ID
curl -H "Authorization: Bearer $GITLAB_TOKEN" \
  "https://gitlab.com/api/v4/projects/$PROJECT_ID"
```

### Issue: GitLab Webhook Fails

**Problem**: GitLab webhooks are not working.

**Solutions**:
```bash
# Check webhook URL accessibility
curl -X POST "https://your-app.com/webhooks/gitlab" \
  -H "Content-Type: application/json" \
  -d '{"test": "data"}'

# Check webhook secret
echo $GITLAB_WEBHOOK_SECRET

# Test webhook locally
docsit server start --host 0.0.0.0 --port 8400
```

## Ollama Integration Issues

### Issue: Ollama Connection Failed

**Problem**: Cannot connect to Ollama server.

**Solutions**:
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Start Ollama server
ollama serve

# Check Ollama configuration
docsit config show | grep ollama

# Test Ollama connection
docsit ai list-models
```

### Issue: Model Not Found

**Problem**: Specified Ollama model is not available.

**Solutions**:
```bash
# List available models
ollama list

# Pull the model
ollama pull llama3.1

# Check model status
ollama show llama3.1

# Update configuration
docsit config show | grep default_model
```

### Issue: Ollama Timeout

**Problem**: Ollama requests timeout.

**Solutions**:
```yaml
# Increase timeout in configuration
ollama:
  timeout: 60  # Increase from 30 to 60 seconds
  retry_attempts: 5
  retry_delay: 2
```

## Playwright Integration Issues

### Issue: Playwright MCP Server Not Available

**Problem**: Playwright MCP server is not running.

**Solutions**:
```bash
# Install Playwright MCP server
npm install -g @playwright/mcp

# Start Playwright MCP server
npx @playwright/mcp

# Check if server is running
curl http://127.0.0.1:8400/mcp

# Test Playwright integration
docsit playwright test-docs --path ./docs
```

### Issue: Browser Installation Failed

**Problem**: Playwright browsers are not installed.

**Solutions**:
```bash
# Install Playwright browsers
npx playwright install

# Install specific browser
npx playwright install chromium

# Check browser installation
npx playwright --version
```

### Issue: Screenshot Generation Fails

**Problem**: Screenshot generation fails with errors.

**Solutions**:
```bash
# Check output directory permissions
ls -la ./screenshots

# Create output directory
mkdir -p ./screenshots

# Test with different browser
docsit playwright capture-screenshots \
  --path ./docs \
  --output ./screenshots \
  --browser firefox
```

## Performance Issues

### Issue: Slow Documentation Generation

**Problem**: Documentation generation is very slow.

**Solutions**:
```bash
# Enable parallel processing
docsit generate --input ./src --output ./docs --parallel

# Increase memory limit
export DOCSIT_MAX_MEMORY=1024MB

# Use caching
docsit generate --input ./src --output ./docs --cache

# Profile performance
docsit generate --input ./src --output ./docs --profile
```

### Issue: High Memory Usage

**Problem**: docsIT uses too much memory.

**Solutions**:
```yaml
# Configure memory limits
performance:
  memory:
    max_usage: "256MB"
    gc_threshold: 0.7

# Reduce parallel workers
performance:
  parallel:
    max_workers: 2
```

### Issue: Large Codebase Processing

**Problem**: Processing large codebases takes too long.

**Solutions**:
```bash
# Process in chunks
docsit generate --input ./src --output ./docs --chunk-size 50

# Exclude unnecessary files
docsit generate --input ./src --output ./docs \
  --exclude "test_*,*_test.py,conftest.py"

# Use incremental generation
docsit generate --input ./src --output ./docs --incremental
```

## Debug Mode

### Enable Debug Mode

```bash
# Set debug environment variable
export DOCSIT_LOG_LEVEL=DEBUG

# Or use command line option
docsit generate --input ./src --output ./docs --debug

# Start server in debug mode
docsit server start --debug
```

### Debug Configuration

```yaml
# Enable debug logging
logging:
  level: "DEBUG"
  file:
    enabled: true
    path: "./logs/docsit-debug.log"

# Enable development mode
development:
  enabled: true
  debug: true
  profile: true
```

### Debug Information

```bash
# Show debug information
docsit config show --debug

# Validate configuration with debug
docsit config validate --debug

# Show system information
docsit system info
```

## Getting Help

### Log Files

Check log files for detailed error information:

```bash
# View recent logs
tail -f logs/docsit.log

# Search for errors
grep ERROR logs/docsit.log

# View debug logs
tail -f logs/docsit-debug.log
```

### System Information

Gather system information for troubleshooting:

```bash
# Show system info
docsit system info

# Show configuration
docsit config show

# Show environment
docsit system env

# Show dependencies
docsit system deps
```

### Community Support

- **GitHub Issues**: Report bugs and request features
- **Documentation**: Check the user guide and API documentation
- **Discord**: Join the community Discord server
- **Stack Overflow**: Ask questions with the `docsit` tag

### Reporting Issues

When reporting issues, include:

1. **System Information**:
   ```bash
   docsit system info
   ```

2. **Configuration**:
   ```bash
   docsit config show
   ```

3. **Error Logs**:
   ```bash
   tail -n 100 logs/docsit.log
   ```

4. **Steps to Reproduce**:
   - Exact commands used
   - Input files or code
   - Expected vs actual behavior

5. **Environment**:
   - Operating system
   - Python version
   - docsIT version

### Example Issue Report

```markdown
## Issue Description
docsIT fails to generate documentation for my Python project.

## System Information
- OS: Ubuntu 22.04
- Python: 3.12.0
- docsIT: 1.0.0

## Steps to Reproduce
1. Run `docsit generate --input ./src --output ./docs`
2. Get error: `ModuleNotFoundError: No module named 'my_module'`

## Configuration
```yaml
project:
  name: "My Project"
documentation:
  output:
    directory: "./docs"
```

## Error Logs
```
2024-01-01 12:00:00 - docsit - ERROR - ModuleNotFoundError: No module named 'my_module'
```

## Expected Behavior
Documentation should be generated successfully.

## Actual Behavior
Generation fails with module not found error.
```

---

For more information, see the [User Guide](user-guide.md), [API Documentation](api-documentation.md), or [Configuration Reference](configuration-reference.md).
