# docsIT MCP Server Documentation

## Overview

The docsIT project implements a Model Context Protocol (MCP) server using FastAPI and FastApiMCP, providing both MCP protocol capabilities and simplified HTTP tool endpoints for AI agents like Cursor.

## Architecture

### File Structure

```
docsIT/
├── main.py                    # Main server entry point (project root)
├── src/
│   └── docsit/
│       ├── mcp/
│       │   ├── __init__.py
│       │   ├── deployment.py  # Core FastAPI app and REST API endpoints
│       │   └── __main__.py    # CLI entry point
│       └── __init__.py
└── docs/                      # Generated documentation
```

### Key Components

1. **main.py** - Root server that combines web UI, MCP server, and HTTP tools
2. **deployment.py** - Core FastAPI application with all REST API endpoints
3. **FastApiMCP** - MCP protocol integration layer

## MCP Server Implementation

### FastApiMCP Configuration

The MCP server is configured in `main.py`:

```python
# Create FastApiMCP instance - let it auto-discover tools from the app
mcp = FastApiMCP(api_app)

# Mount the MCP operations to the main app using HTTP transport
mcp.mount_http(app, mount_path="/mcp")
```

### Tool Registration Process

#### 1. MCP Tool Functions

Tools are defined as module-level functions in `deployment.py`:

```python
def generate_documentation(path: str, output_format: str = "markdown", 
                          template: str = "detailed", include_private: bool = False):
    """Generate documentation for the entire program."""
    # Implementation...
```

#### 2. MCP Wrapper Functions

For MCP discovery, wrapper functions are created without authentication:

```python
def mcp_generate_documentation(path: str, output_format: str = "markdown", 
                              template: str = "detailed", include_private: bool = False):
    """MCP wrapper for generate_documentation."""
    return generate_documentation(path, output_format, template, include_private)
```

#### 3. FastAPI Endpoints

MCP tools are exposed via FastAPI endpoints:

```python
@app.post("/mcp/generate_documentation", operation_id="mcp_generate_documentation")
async def mcp_generate_documentation_endpoint(
    request: DocumentationRequest
) -> dict:
    return mcp_generate_documentation(
        request.path, request.output_format, request.template, request.include_private
    )
```

## HTTP Tool Endpoints

### Simplified Tool Access

For easier integration, tools are also available via simple HTTP endpoints:

```
POST /tool/generate_documentation?path=.&output_format=html&template=detailed
POST /tool/analyze_codebase?path=.&include_private=false
POST /tool/generate_toolcard?function_path=src/docsit/mcp/deployment.py
```

### Available Tools

1. **generate_documentation** - Generate full codebase documentation
2. **generate_module_docs** - Generate module-specific documentation
3. **generate_api_docs** - Generate API endpoint documentation
4. **generate_toolcard** - Generate function toolcards
5. **analyze_codebase** - Analyze codebase structure
6. **get_analysis_overview** - Get analysis summary
7. **strands_agent_analyze_codebase** - AI-powered code analysis
8. **strands_agent_generate_documentation** - AI-powered documentation

## MCP Protocol vs HTTP Tools

### MCP Protocol

- **Endpoint**: `/mcp`
- **Protocol**: Full MCP protocol with session management
- **Discovery**: Tools are auto-discovered by FastApiMCP
- **Complexity**: Requires proper MCP client implementation
- **Status**: Currently experiencing session management issues

### HTTP Tools

- **Endpoint**: `/tool/*`
- **Protocol**: Simple HTTP POST with query parameters
- **Discovery**: Direct endpoint access
- **Complexity**: Simple HTTP requests
- **Status**: Working reliably

## Troubleshooting Common MCP Issues

### 1. 404 Not Found on /mcp

**Symptoms**: `{"detail":"Not Found"}` when accessing `/mcp`

**Causes**:
- FastApiMCP not properly mounted
- Incorrect mount path configuration
- Server not started

**Solutions**:
- Verify `mcp.mount_http(app, mount_path="/mcp")` in main.py
- Check server logs for startup errors
- Ensure server is running on correct port

### 2. 406 Not Acceptable

**Symptoms**: `Client must accept both application/json and text/event-stream`

**Causes**: Missing proper Accept headers in MCP requests

**Solutions**:
```bash
curl -H "Accept: application/json, text/event-stream" \
     -X POST http://127.0.0.1:8400/mcp \
     -d '{"jsonrpc": "2.0", "id": 1, "method": "initialize"}'
```

### 3. 400 Bad Request: Missing Session ID

**Symptoms**: Session management failures after successful initialization

**Causes**: FastApiMCP session handling issues

**Solutions**:
- Use HTTP tools instead of MCP protocol
- Check FastApiMCP version compatibility
- Verify tool function signatures

### 4. Port Already in Use

**Symptoms**: `[Errno 10048]` when starting server

**Solutions**:
```bash
# Windows
netstat -ano | findstr :8400
taskkill //PID <PID> //F

# Or kill all Python processes
taskkill //F //IM python.exe
```

## Testing MCP Server

### 1. Test HTTP Tools

```bash
# Test basic tool functionality
curl -X POST "http://127.0.0.1:8400/tool/analyze_codebase?path=."

# Test documentation generation
curl -X POST "http://127.0.0.1:8400/tool/generate_documentation?path=.&output_format=html"
```

### 2. Test MCP Protocol

```bash
# Initialize MCP session
curl -H "Accept: application/json, text/event-stream" \
     -X POST http://127.0.0.1:8400/mcp \
     -d '{"jsonrpc": "2.0", "id": 1, "method": "initialize"}'

# List available tools
curl -H "Accept: application/json, text/event-stream" \
     -X POST http://127.0.0.1:8400/mcp \
     -d '{"jsonrpc": "2.0", "id": 2, "method": "tools/list"}'
```

## Configuration

### Environment Variables

```bash
PORT=8400          # Server port (default: 8400)
HOST=127.0.0.1    # Server host (default: 127.0.0.1)
```

### Server Startup

```bash
# Activate virtual environment
source .venv/Scripts/activate

# Start server
python main.py
```

## Integration with Cursor

### Option 1: HTTP Tools (Recommended)

Use the simple HTTP endpoints directly:

```python
import requests

# Generate documentation
response = requests.post(
    "http://127.0.0.1:8400/tool/generate_documentation",
    params={
        "path": ".",
        "output_format": "html",
        "template": "detailed"
    }
)
```

### Option 2: MCP Protocol

Configure Cursor to use the MCP endpoint at `http://127.0.0.1:8400/mcp`

**Note**: Currently experiencing session management issues

## Best Practices

1. **Use HTTP Tools**: For reliable integration, prefer `/tool/*` endpoints
2. **Error Handling**: Always check response status codes
3. **Parameter Validation**: Ensure required parameters are provided
4. **Server Management**: Properly stop/start server to avoid port conflicts
5. **Logging**: Monitor server logs for debugging

## Future Improvements

1. **Fix MCP Session Management**: Resolve FastApiMCP session issues
2. **Enhanced Error Handling**: Better error messages and validation
3. **Authentication**: Secure HTTP tool endpoints if needed
4. **Monitoring**: Add health checks and metrics
5. **Documentation**: Auto-generate API documentation

## Support

For issues and questions:
1. Check server logs for error messages
2. Verify endpoint accessibility
3. Test with simple HTTP tools first
4. Review this documentation for troubleshooting steps
