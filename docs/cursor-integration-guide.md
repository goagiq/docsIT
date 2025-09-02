# Cursor Integration Guide for docsIT HTTP Tools

## Overview

This guide explains how to integrate docsIT's HTTP tools with Cursor, providing reliable access to documentation generation and code analysis capabilities without the complexity of the MCP protocol.

## Why HTTP Tools Instead of MCP?

- **Reliability**: HTTP tools work consistently without session management issues
- **Simplicity**: Direct HTTP POST requests with query parameters
- **Debugging**: Easy to test with curl or any HTTP client
- **Compatibility**: Works with any HTTP client, not just MCP-aware tools

## Available Tools

### 1. Codebase Analysis

#### Analyze Codebase Structure
```bash
curl -X POST "http://127.0.0.1:8400/tool/analyze_codebase" \
  -G \
  -d "path=." \
  -d "include_private=false" \
  -d "parse_docstrings=true" \
  -d "parse_type_hints=true"
```

**Parameters:**
- `path` (required): Path to analyze (use "." for current directory)
- `include_private` (optional): Include private functions/classes (default: false)
- `parse_docstrings` (optional): Parse docstrings (default: true)
- `parse_type_hints` (optional): Parse type hints (default: true)

#### Get Analysis Overview
```bash
curl -X POST "http://127.0.0.1:8400/tool/get_analysis_overview" \
  -G \
  -d "path=." \
  -d "include_private=false"
```

### 2. Documentation Generation

#### Generate Full Codebase Documentation
```bash
curl -X POST "http://127.0.0.1:8400/tool/generate_documentation" \
  -G \
  -d "path=." \
  -d "output_format=html" \
  -d "template=detailed" \
  -d "include_private=false"
```

**Parameters:**
- `path` (required): Path to the codebase
- `output_format` (optional): "markdown" or "html" (default: "markdown")
- `template` (optional): "detailed" or "leadership" (default: "detailed")
- `include_private` (optional): Include private functions (default: false)

#### Generate Module Documentation
```bash
curl -X POST "http://127.0.0.1:8400/tool/generate_module_docs" \
  -G \
  -d "module_name=src.docsit.mcp.deployment"
```

#### Generate API Documentation
```bash
curl -X POST "http://127.0.0.1:8400/tool/generate_api_docs" \
  -G \
  -d "endpoint=/docs/generate"
```

### 3. Toolcard Generation

#### Generate Function Toolcard
```bash
curl -X POST "http://127.0.0.1:8400/tool/generate_toolcard" \
  -G \
  -d "function_path=src/docsit/mcp/deployment.py:generate_documentation" \
  -d "include_examples=true" \
  -d "include_limitations=true"
```

**Parameters:**
- `function_path` (required): Path to the function file
- `include_examples` (optional): Include usage examples (default: true)
- `include_limitations` (optional): Include limitations (default: true)

### 4. AI-Powered Analysis (Strands Agent)

#### Intelligent Codebase Analysis
```bash
curl -X POST "http://127.0.0.1:8400/tool/strands_agent_analyze_codebase" \
  -G \
  -d "path=." \
  -d "query=Explain the MCP server architecture and how tools are registered" \
  -d "include_private=false"
```

#### AI-Generated Documentation
```bash
curl -X POST "http://127.0.0.1:8400/tool/strands_agent_generate_documentation" \
  -G \
  -d "path=." \
  -d "query=Create a user guide for the MCP server implementation" \
  -d "output_format=markdown" \
  -d "template=detailed"
```

## Python Integration Examples

### Basic HTTP Client
```python
import requests
import json

class DocsITClient:
    def __init__(self, base_url="http://127.0.0.1:8400"):
        self.base_url = base_url
    
    def analyze_codebase(self, path=".", include_private=False):
        """Analyze codebase structure."""
        response = requests.post(
            f"{self.base_url}/tool/analyze_codebase",
            params={
                "path": path,
                "include_private": include_private
            }
        )
        return response.json()
    
    def generate_documentation(self, path=".", output_format="html", template="detailed"):
        """Generate codebase documentation."""
        response = requests.post(
            f"{self.base_url}/tool/generate_documentation",
            params={
                "path": path,
                "output_format": output_format,
                "template": template
            }
        )
        return response.json()
    
    def generate_toolcard(self, function_path, include_examples=True):
        """Generate function toolcard."""
        response = requests.post(
            f"{self.base_url}/tool/generate_toolcard",
            params={
                "function_path": function_path,
                "include_examples": include_examples
            }
        )
        return response.json()

# Usage
client = DocsITClient()
analysis = client.analyze_codebase(".")
print(f"Found {analysis['analysis']['total_modules']} modules")
```

### Async HTTP Client
```python
import aiohttp
import asyncio

class AsyncDocsITClient:
    def __init__(self, base_url="http://127.0.0.1:8400"):
        self.base_url = base_url
    
    async def analyze_codebase(self, path=".", include_private=False):
        """Async analyze codebase structure."""
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/tool/analyze_codebase",
                params={
                    "path": path,
                    "include_private": include_private
                }
            ) as response:
                return await response.json()
    
    async def generate_documentation(self, path=".", output_format="html"):
        """Async generate documentation."""
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/tool/generate_documentation",
                params={
                    "path": path,
                    "output_format": output_format
                }
            ) as response:
                return await response.json()

# Usage
async def main():
    client = AsyncDocsITClient()
    analysis = await client.analyze_codebase(".")
    print(f"Analysis complete: {analysis['status']}")

asyncio.run(main())
```

## JavaScript/Node.js Integration

### Fetch API
```javascript
class DocsITClient {
    constructor(baseUrl = 'http://127.0.0.1:8400') {
        this.baseUrl = baseUrl;
    }
    
    async analyzeCodebase(path = '.', includePrivate = false) {
        const params = new URLSearchParams({
            path: path,
            include_private: includePrivate
        });
        
        const response = await fetch(`${this.baseUrl}/tool/analyze_codebase?${params}`, {
            method: 'POST'
        });
        
        return await response.json();
    }
    
    async generateDocumentation(path = '.', outputFormat = 'html', template = 'detailed') {
        const params = new URLSearchParams({
            path: path,
            output_format: outputFormat,
            template: template
        });
        
        const response = await fetch(`${this.baseUrl}/tool/generate_documentation?${params}`, {
            method: 'POST'
        });
        
        return await response.json();
    }
}

// Usage
const client = new DocsITClient();
client.analyzeCodebase('.')
    .then(analysis => console.log('Analysis:', analysis))
    .catch(error => console.error('Error:', error));
```

## Cursor-Specific Integration

### 1. Direct HTTP Calls
Use Cursor's built-in HTTP capabilities to call the tools directly:

```python
# In Cursor, you can make direct HTTP calls to the tools
import requests

def get_codebase_analysis():
    response = requests.post(
        "http://127.0.0.1:8400/tool/analyze_codebase",
        params={"path": "."}
    )
    return response.json()

# Use the analysis data in your Cursor workflow
analysis = get_codebase_analysis()
print(f"Total modules: {analysis['analysis']['total_modules']}")
```

### 2. Tool Wrapper Functions
Create wrapper functions that Cursor can easily call:

```python
def analyze_current_project():
    """Analyze the current project using docsIT."""
    try:
        response = requests.post(
            "http://127.0.0.1:8400/tool/analyze_codebase",
            params={"path": "."}
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {"error": f"Failed to analyze codebase: {e}"}

def generate_project_docs(output_format="html"):
    """Generate documentation for the current project."""
    try:
        response = requests.post(
            "http://127.0.0.1:8400/tool/generate_documentation",
            params={
                "path": ".",
                "output_format": output_format,
                "template": "detailed"
            }
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {"error": f"Failed to generate documentation: {e}"}
```

## Error Handling

### Common HTTP Status Codes

- **200 OK**: Request successful
- **400 Bad Request**: Invalid parameters
- **404 Not Found**: Endpoint not found
- **422 Unprocessable Entity**: Parameter validation failed
- **500 Internal Server Error**: Server error

### Error Handling Example
```python
def safe_tool_call(tool_name, **params):
    """Safely call a docsIT tool with error handling."""
    try:
        response = requests.post(
            f"http://127.0.0.1:8400/tool/{tool_name}",
            params=params
        )
        
        if response.status_code == 200:
            return {"success": True, "data": response.json()}
        elif response.status_code == 422:
            return {"success": False, "error": "Invalid parameters", "details": response.json()}
        else:
            return {"success": False, "error": f"HTTP {response.status_code}", "details": response.text}
            
    except requests.RequestException as e:
        return {"success": False, "error": f"Request failed: {e}"}

# Usage
result = safe_tool_call("analyze_codebase", path=".")
if result["success"]:
    print("Analysis successful:", result["data"])
else:
    print("Analysis failed:", result["error"])
```

## Testing Your Integration

### 1. Verify Server is Running
```bash
curl -X GET "http://127.0.0.1:8400/api/health"
```

### 2. Test Basic Tool
```bash
curl -X POST "http://127.0.0.1:8400/tool/analyze_codebase?path=."
```

### 3. Test with Parameters
```bash
curl -X POST "http://127.0.0.1:8400/tool/generate_documentation?path=.&output_format=html&template=detailed"
```

## Troubleshooting

### Common Issues

1. **Connection Refused**: Server not running
   - Start server: `python main.py`
   - Check port: `netstat -ano | findstr :8400`

2. **404 Not Found**: Wrong endpoint
   - Verify endpoint: `/tool/analyze_codebase` not `/tools/analyze_codebase`
   - Check server logs for available endpoints

3. **422 Unprocessable Entity**: Invalid parameters
   - Check parameter names and types
   - Ensure required parameters are provided

4. **Timeout**: Server overloaded
   - Check server logs for errors
   - Restart server if needed

### Debug Mode
Enable verbose logging in your HTTP client:

```python
import logging
import http.client

# Enable debug logging
http.client.HTTPConnection.debuglevel = 1
logging.basicConfig(level=logging.DEBUG)
```

## Best Practices

1. **Always Check Response Status**: Verify HTTP status codes
2. **Handle Errors Gracefully**: Implement proper error handling
3. **Use Timeouts**: Set reasonable request timeouts
4. **Validate Parameters**: Ensure parameters are correct before sending
5. **Monitor Server Health**: Check server status before making requests
6. **Cache Results**: Cache analysis results when appropriate
7. **Log Requests**: Log tool calls for debugging

## Next Steps

1. **Test Basic Integration**: Start with simple tool calls
2. **Implement Error Handling**: Add robust error handling
3. **Create Wrapper Functions**: Build convenient interfaces
4. **Add to Your Workflow**: Integrate tools into your development process
5. **Monitor Performance**: Track tool usage and response times
6. **Provide Feedback**: Report any issues or improvement suggestions
