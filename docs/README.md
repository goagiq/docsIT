# docsIT Documentation

Welcome to the docsIT documentation system.

## Overview

docsIT is a Python-based documentation generation tool that creates markdown documentation and toolcards for Python codebases.

## Features

- **Code Analysis**: Python AST parser for comprehensive code analysis
- **Documentation Generation**: Markdown and HTML documentation generation
- **Toolcard Generation**: Standardized tool descriptions
- **MCP Server**: Model Context Protocol server integration
- **Web Interface**: Interactive documentation viewer
- **Search Functionality**: Full-text search across documentation
- **Git Integration**: Version control and CI/CD integration

## Quick Start

### CLI Usage

```bash
# Generate documentation
docsit generate src/ --output docs

# Start web server
docsit serve --port 8400
```

### MCP Server

```bash
# Start MCP server
docsit serve --host 0.0.0.0 --port 8400

# Access at http://localhost:8400
```

## API Endpoints

- `GET /health` - Health check
- `POST /docs/generate` - Generate documentation
- `GET /docs/{path}` - View documentation
- `POST /api/search` - Search documentation

## Configuration

docsIT uses a `docsit.yaml` configuration file for settings:

```yaml
project:
  name: "My Project"
  version: "1.0.0"

documentation:
  output_dir: "docs"
  template: "detailed"
  format: "markdown"

server:
  host: "127.0.0.1"
  port: 8400
```

## Examples

### Basic Documentation Generation

```python
from docsit.core import DocumentationGenerator

generator = DocumentationGenerator()
result = generator.generate_documentation(
    path="src/",
    template="detailed",
    output_format="markdown"
)
```

### Toolcard Generation

```python
from docsit.core import ToolcardGenerator

generator = ToolcardGenerator()
result = generator.generate_toolcard(
    function_path="my_module.my_function",
    include_examples=True
)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License - see LICENSE file for details.
