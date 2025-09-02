# docsIT Tools Quick Reference

## Server Information
- **Base URL**: `http://127.0.0.1:8400`
- **REST API**: `/api/*`
- **MCP Endpoint**: `/mcp` (experimental)
- **HTTP Tools**: `/tool/*` (recommended)

## Available Tools

### 🔍 Codebase Analysis

| Tool | Endpoint | Required Parameters | Optional Parameters |
|------|----------|-------------------|-------------------|
| **analyze_codebase** | `/tool/analyze_codebase` | `path` | `include_private`, `parse_docstrings`, `parse_type_hints` |
| **get_analysis_overview** | `/tool/get_analysis_overview` | `path` | `include_private` |

**Example:**
```bash
curl -X POST "http://127.0.0.1:8400/tool/analyze_codebase?path=.&include_private=false"
```

### 📚 Documentation Generation

| Tool | Endpoint | Required Parameters | Optional Parameters |
|------|----------|-------------------|-------------------|
| **generate_documentation** | `/tool/generate_documentation` | `path` | `output_format`, `template`, `include_private` |
| **generate_module_docs** | `/tool/generate_module_docs` | `module_name` | - |
| **generate_api_docs** | `/tool/generate_api_docs` | `endpoint` | - |

**Example:**
```bash
curl -X POST "http://127.0.0.1:8400/tool/generate_documentation?path=.&output_format=html&template=detailed"
```

### 🃏 Toolcard Generation

| Tool | Endpoint | Required Parameters | Optional Parameters |
|------|----------|-------------------|-------------------|
| **generate_toolcard** | `/tool/generate_toolcard` | `function_path` | `include_examples`, `include_limitations` |

**Example:**
```bash
curl -X POST "http://127.0.0.1:8400/tool/generate_toolcard?function_path=src/docsit/mcp/deployment.py&include_examples=true"
```

### 🤖 AI-Powered Tools (Strands Agent)

| Tool | Endpoint | Required Parameters | Optional Parameters |
|------|----------|-------------------|-------------------|
| **strands_agent_analyze_codebase** | `/tool/strands_agent_analyze_codebase` | `path` | `query`, `include_private` |
| **strands_agent_generate_documentation** | `/tool/strands_agent_generate_documentation` | `path` | `query`, `output_format`, `template` |

**Example:**
```bash
curl -X POST "http://127.0.0.1:8400/tool/strands_agent_analyze_codebase?path=.&query=Explain the MCP server architecture"
```

## Parameter Details

### Common Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `path` | string | - | Path to analyze (use "." for current directory) |
| `output_format` | string | "markdown" | Output format: "markdown" or "html" |
| `template` | string | "detailed" | Template: "detailed" or "leadership" |
| `include_private` | boolean | false | Include private functions/classes |
| `parse_docstrings` | boolean | true | Parse docstrings in analysis |
| `parse_type_hints` | boolean | true | Parse type hints in analysis |

### Tool-Specific Parameters

| Tool | Parameter | Type | Description |
|------|-----------|------|-------------|
| `generate_module_docs` | `module_name` | string | Full module path (e.g., "src.docsit.mcp.deployment") |
| `generate_api_docs` | `endpoint` | string | API endpoint path (e.g., "/docs/generate") |
| `generate_toolcard` | `function_path` | string | Path to function file |
| `generate_toolcard` | `include_examples` | boolean | Include usage examples |
| `generate_toolcard` | `include_limitations` | boolean | Include limitations |
| `strands_agent_*` | `query` | string | AI query for analysis/documentation |

## Response Format

All tools return JSON responses with this structure:

```json
{
  "status": "success",
  "message": "Operation completed successfully",
  "path": ".",
  "format": "html",
  "template": "detailed",
  "output_dir": "docs",
  "total_modules": 47,
  "generated_at": "2025-09-01T11:56:55.459414"
}
```

## Error Responses

```json
{
  "detail": "Error description"
}
```

Common HTTP status codes:
- **200**: Success
- **400**: Bad Request
- **404**: Not Found
- **422**: Unprocessable Entity
- **500**: Internal Server Error

## Quick Test Commands

### Test Server Health
```bash
curl -X GET "http://127.0.0.1:8400/api/health"
```

### Test Basic Analysis
```bash
curl -X POST "http://127.0.0.1:8400/tool/analyze_codebase?path=."
```

### Test Documentation Generation
```bash
curl -X POST "http://127.0.0.1:8400/tool/generate_documentation?path=.&output_format=html"
```

### Test Toolcard Generation
```bash
curl -X POST "http://127.0.0.1:8400/tool/generate_toolcard?function_path=main.py"
```

## Python Client Example

```python
import requests

def call_tool(tool_name, **params):
    response = requests.post(
        f"http://127.0.0.1:8400/tool/{tool_name}",
        params=params
    )
    return response.json()

# Usage
analysis = call_tool("analyze_codebase", path=".")
docs = call_tool("generate_documentation", path=".", output_format="html")
```

## JavaScript Client Example

```javascript
async function callTool(toolName, params = {}) {
    const queryString = new URLSearchParams(params).toString();
    const response = await fetch(`http://127.0.0.1:8400/tool/${toolName}?${queryString}`, {
        method: 'POST'
    });
    return await response.json();
}

// Usage
callTool('analyze_codebase', { path: '.' })
    .then(result => console.log(result));
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Connection refused | Start server: `python main.py` |
| Port in use | Kill processes: `taskkill //F //IM python.exe` |
| 404 errors | Check endpoint URLs (use `/tool/*`, not `/tools/*`) |
| Parameter errors | Verify parameter names and types |
| Server hanging | Restart server and check logs |

## Server Management

```bash
# Start server
python main.py

# Check if running
netstat -ano | findstr :8400

# Kill server
taskkill //F //IM python.exe

# View logs
# Check terminal where server is running
```
