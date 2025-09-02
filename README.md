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

## Roadmap

- [x] Phase 1: Project Setup and Foundation ✅
- [x] Phase 2: Core Documentation Engine ✅
- [x] Phase 3: MCP Server Implementation ✅
- [ ] Phase 4: Interactive Documentation
- [ ] Phase 5: Git Integration
- [ ] Phase 6: Advanced Features (including Ollama integration)
- [ ] Phase 7: Testing and Quality Assurance
- [ ] Phase 8: Documentation and Deployment

## Support

For support and questions:
- Create an issue on GitHub
- Check the documentation at `/docs`
- Review the API documentation at `/docs` when the server is running
