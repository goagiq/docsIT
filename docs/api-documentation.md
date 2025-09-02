# docsIT API Documentation

## Table of Contents
1. [Overview](#overview)
2. [Authentication](#authentication)
3. [Endpoints](#endpoints)
4. [Data Models](#data-models)
5. [Error Handling](#error-handling)
6. [Rate Limiting](#rate-limiting)
7. [SDK Examples](#sdk-examples)

## Overview

The docsIT API provides RESTful endpoints for generating documentation, creating toolcards, and analyzing codebases. The API is built on FastAPI and follows OpenAPI 3.0 specifications.

### Base URL
```
http://127.0.0.1:8400
```

### API Version
```
v1
```

### Content Types
- **Request**: `application/json`
- **Response**: `application/json`

## Authentication

docsIT uses JWT (JSON Web Tokens) for authentication. Include the token in the Authorization header:

```http
Authorization: Bearer <your-jwt-token>
```

### Login Endpoint

```http
POST /auth/login
```

**Request Body:**
```json
{
  "username": "your-username",
  "password": "your-password"
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 3600
}
```

## Endpoints

### Documentation Endpoints

#### Generate Documentation

```http
POST /docs/generate
```

Generate documentation for a Python codebase.

**Request Body:**
```json
{
  "input_path": "./src",
  "output_path": "./docs",
  "template": "detailed",
  "formats": ["markdown", "html"],
  "options": {
    "include_private": false,
    "include_imports": true,
    "max_complexity": 10
  }
}
```

**Response:**
```json
{
  "success": true,
  "message": "Documentation generated successfully",
  "output_path": "./docs",
  "files_generated": [
    "index.html",
    "modules.html",
    "api.html"
  ],
  "statistics": {
    "modules_processed": 5,
    "functions_documented": 23,
    "classes_documented": 8,
    "generation_time": "2.3s"
  }
}
```

#### Get Module Documentation

```http
GET /docs/module/{module_name}
```

Retrieve documentation for a specific module.

**Parameters:**
- `module_name` (path): Name of the module

**Response:**
```json
{
  "module_name": "my_module",
  "description": "A sample module",
  "functions": [
    {
      "name": "my_function",
      "signature": "my_function(a: int, b: str) -> bool",
      "docstring": "A sample function",
      "parameters": [
        {
          "name": "a",
          "type": "int",
          "description": "First parameter"
        }
      ],
      "returns": {
        "type": "bool",
        "description": "Boolean result"
      }
    }
  ],
  "classes": [],
  "imports": ["os", "sys"]
}
```

#### Get API Documentation

```http
GET /docs/api/{endpoint}
```

Get documentation for a specific API endpoint.

**Parameters:**
- `endpoint` (path): API endpoint path

**Response:**
```json
{
  "endpoint": "/api/users",
  "method": "GET",
  "description": "Get list of users",
  "parameters": [
    {
      "name": "limit",
      "type": "int",
      "required": false,
      "default": 10,
      "description": "Maximum number of users to return"
    }
  ],
  "responses": {
    "200": {
      "description": "Successful response",
      "schema": {
        "type": "array",
        "items": {
          "$ref": "#/definitions/User"
        }
      }
    }
  }
}
```

#### Get Documentation Overview

```http
GET /docs/overview
```

Get an overview of all available documentation.

**Response:**
```json
{
  "project": {
    "name": "My Project",
    "version": "1.0.0",
    "description": "A sample project"
  },
  "modules": [
    {
      "name": "core.models",
      "path": "./src/core/models.py",
      "functions_count": 5,
      "classes_count": 3
    }
  ],
  "total_statistics": {
    "modules": 8,
    "functions": 45,
    "classes": 12,
    "lines_of_code": 1250
  }
}
```

### Toolcard Endpoints

#### Generate Toolcard

```http
POST /toolcard/generate
```

Generate a toolcard from a function signature.

**Request Body:**
```json
{
  "function_name": "my_function",
  "module_path": "./src/my_module.py",
  "template": "default"
}
```

**Response:**
```json
{
  "success": true,
  "toolcard": {
    "name": "my_function",
    "description": "A sample function that does something useful",
    "inputSchema": {
      "type": "object",
      "properties": {
        "a": {
          "type": "integer",
          "description": "First parameter"
        },
        "b": {
          "type": "string",
          "description": "Second parameter"
        }
      },
      "required": ["a", "b"]
    },
    "outputSchema": {
      "type": "boolean",
      "description": "Boolean result"
    }
  }
}
```

#### Get Specific Toolcard

```http
GET /toolcard/{function_name}
```

Retrieve a specific toolcard.

**Parameters:**
- `function_name` (path): Name of the function

**Response:**
```json
{
  "function_name": "my_function",
  "toolcard": {
    "name": "my_function",
    "description": "A sample function",
    "inputSchema": {
      "type": "object",
      "properties": {
        "a": {"type": "integer"},
        "b": {"type": "string"}
      }
    },
    "outputSchema": {
      "type": "boolean"
    }
  }
}
```

#### List All Toolcards

```http
GET /toolcards
```

Get a list of all available toolcards.

**Query Parameters:**
- `module` (optional): Filter by module name
- `limit` (optional): Maximum number of toolcards to return (default: 100)
- `offset` (optional): Number of toolcards to skip (default: 0)

**Response:**
```json
{
  "toolcards": [
    {
      "name": "my_function",
      "module": "my_module",
      "description": "A sample function"
    }
  ],
  "total": 1,
  "limit": 100,
  "offset": 0
}
```

### Analysis Endpoints

#### Get Codebase Overview

```http
GET /analysis/overview
```

Get an overview of the codebase structure and statistics.

**Response:**
```json
{
  "project_info": {
    "name": "My Project",
    "version": "1.0.0",
    "total_files": 15,
    "total_lines": 1250
  },
  "modules": [
    {
      "name": "core.models",
      "path": "./src/core/models.py",
      "functions": 5,
      "classes": 3,
      "lines": 150,
      "complexity": 8.5
    }
  ],
  "statistics": {
    "total_functions": 45,
    "total_classes": 12,
    "average_complexity": 6.2,
    "docstring_coverage": 85.5
  }
}
```

#### Analyze Codebase

```http
POST /analysis/analyze
```

Perform comprehensive code analysis.

**Request Body:**
```json
{
  "input_path": "./src",
  "rules": ["complexity", "docstring", "typehints"],
  "options": {
    "max_complexity": 10,
    "include_private": false
  }
}
```

**Response:**
```json
{
  "success": true,
  "analysis_results": {
    "complexity": {
      "passed": 40,
      "failed": 5,
      "issues": [
        {
          "file": "./src/complex_module.py",
          "function": "complex_function",
          "complexity": 15,
          "threshold": 10,
          "severity": "error"
        }
      ]
    },
    "docstring": {
      "passed": 42,
      "failed": 3,
      "coverage": 93.3
    },
    "typehints": {
      "passed": 35,
      "failed": 10,
      "coverage": 77.8
    }
  },
  "summary": {
    "total_checks": 135,
    "passed": 117,
    "failed": 18,
    "success_rate": 86.7
  }
}
```

#### List Analysis Rules

```http
GET /analysis/rules
```

Get a list of available analysis rules.

**Response:**
```json
{
  "rules": [
    {
      "name": "complexity",
      "description": "Check cyclomatic complexity",
      "enabled": true,
      "configurable": true,
      "parameters": {
        "max_complexity": {
          "type": "integer",
          "default": 10,
          "description": "Maximum allowed complexity"
        }
      }
    },
    {
      "name": "docstring",
      "description": "Check for docstring presence",
      "enabled": true,
      "configurable": false
    }
  ]
}
```

### System Endpoints

#### Health Check

```http
GET /health
```

Check if the service is healthy.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00Z",
  "version": "1.0.0",
  "uptime": 3600
}
```

#### Readiness Check

```http
GET /ready
```

Check if the service is ready to accept requests.

**Response:**
```json
{
  "status": "ready",
  "timestamp": "2024-01-01T12:00:00Z",
  "dependencies": {
    "database": "connected",
    "ollama": "connected",
    "git": "available"
  }
}
```

#### List MCP Tools

```http
GET /mcp/tools
```

Get a list of available MCP tools.

**Response:**
```json
{
  "tools": [
    {
      "name": "generate_documentation",
      "description": "Generate documentation for Python code",
      "inputSchema": {
        "type": "object",
        "properties": {
          "input_path": {"type": "string"},
          "output_path": {"type": "string"}
        }
      }
    },
    {
      "name": "generate_toolcard",
      "description": "Generate toolcard from function",
      "inputSchema": {
        "type": "object",
        "properties": {
          "function_name": {"type": "string"},
          "module_path": {"type": "string"}
        }
      }
    }
  ]
}
```

## Data Models

### Project

```json
{
  "name": "string",
  "version": "string",
  "description": "string",
  "author": "string",
  "license": "string"
}
```

### Module

```json
{
  "name": "string",
  "path": "string",
  "description": "string",
  "functions": [Function],
  "classes": [Class],
  "imports": ["string"]
}
```

### Function

```json
{
  "name": "string",
  "signature": "string",
  "docstring": "string",
  "parameters": [Parameter],
  "returns": ReturnType,
  "decorators": ["string"],
  "line_number": "integer"
}
```

### Class

```json
{
  "name": "string",
  "docstring": "string",
  "methods": [Function],
  "attributes": [Attribute],
  "inheritance": ["string"],
  "line_number": "integer"
}
```

### Parameter

```json
{
  "name": "string",
  "type": "string",
  "description": "string",
  "default": "any",
  "required": "boolean"
}
```

### Toolcard

```json
{
  "name": "string",
  "description": "string",
  "inputSchema": {
    "type": "object",
    "properties": {},
    "required": []
  },
  "outputSchema": {
    "type": "object",
    "properties": {}
  }
}
```

### AnalysisResult

```json
{
  "rule_name": "string",
  "passed": "integer",
  "failed": "integer",
  "issues": [Issue],
  "coverage": "number"
}
```

### Issue

```json
{
  "file": "string",
  "function": "string",
  "line_number": "integer",
  "message": "string",
  "severity": "error|warning|info"
}
```

## Error Handling

The API uses standard HTTP status codes and returns error information in JSON format.

### Error Response Format

```json
{
  "error": {
    "code": "string",
    "message": "string",
    "details": "object",
    "timestamp": "string"
  }
}
```

### Common Error Codes

| Status Code | Error Code | Description |
|-------------|------------|-------------|
| 400 | `INVALID_REQUEST` | Invalid request format or parameters |
| 401 | `UNAUTHORIZED` | Authentication required |
| 403 | `FORBIDDEN` | Insufficient permissions |
| 404 | `NOT_FOUND` | Resource not found |
| 422 | `VALIDATION_ERROR` | Request validation failed |
| 500 | `INTERNAL_ERROR` | Internal server error |
| 503 | `SERVICE_UNAVAILABLE` | Service temporarily unavailable |

### Example Error Responses

#### Validation Error (422)

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Request validation failed",
    "details": {
      "field": "input_path",
      "message": "Path does not exist"
    },
    "timestamp": "2024-01-01T12:00:00Z"
  }
}
```

#### Authentication Error (401)

```json
{
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Authentication required",
    "details": {
      "required": "Bearer token"
    },
    "timestamp": "2024-01-01T12:00:00Z"
  }
}
```

## Rate Limiting

The API implements rate limiting to prevent abuse:

- **Default**: 100 requests per minute per IP
- **Authenticated**: 1000 requests per minute per user
- **Headers**: Rate limit information is included in response headers

### Rate Limit Headers

```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
```

### Rate Limit Exceeded Response (429)

```json
{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Rate limit exceeded",
    "details": {
      "limit": 100,
      "reset_time": "2024-01-01T12:01:00Z"
    },
    "timestamp": "2024-01-01T12:00:00Z"
  }
}
```

## SDK Examples

### Python SDK

```python
import requests
from typing import Dict, Any

class DocsITClient:
    def __init__(self, base_url: str = "http://127.0.0.1:8400", token: str = None):
        self.base_url = base_url
        self.session = requests.Session()
        if token:
            self.session.headers.update({"Authorization": f"Bearer {token}"})
    
    def generate_documentation(self, input_path: str, output_path: str, **options) -> Dict[str, Any]:
        """Generate documentation for a Python codebase."""
        response = self.session.post(
            f"{self.base_url}/docs/generate",
            json={
                "input_path": input_path,
                "output_path": output_path,
                **options
            }
        )
        response.raise_for_status()
        return response.json()
    
    def generate_toolcard(self, function_name: str, module_path: str) -> Dict[str, Any]:
        """Generate a toolcard for a function."""
        response = self.session.post(
            f"{self.base_url}/toolcard/generate",
            json={
                "function_name": function_name,
                "module_path": module_path
            }
        )
        response.raise_for_status()
        return response.json()
    
    def analyze_codebase(self, input_path: str, rules: list = None) -> Dict[str, Any]:
        """Analyze a codebase."""
        response = self.session.post(
            f"{self.base_url}/analysis/analyze",
            json={
                "input_path": input_path,
                "rules": rules or ["complexity", "docstring", "typehints"]
            }
        )
        response.raise_for_status()
        return response.json()

# Usage example
client = DocsITClient(token="your-jwt-token")

# Generate documentation
result = client.generate_documentation(
    input_path="./src",
    output_path="./docs",
    template="detailed",
    formats=["markdown", "html"]
)
print(f"Generated {len(result['files_generated'])} files")

# Generate toolcard
toolcard = client.generate_toolcard("my_function", "./src/my_module.py")
print(f"Toolcard: {toolcard['toolcard']['name']}")

# Analyze codebase
analysis = client.analyze_codebase("./src")
print(f"Analysis completed: {analysis['summary']['success_rate']}% success rate")
```

### JavaScript/Node.js SDK

```javascript
class DocsITClient {
    constructor(baseUrl = 'http://127.0.0.1:8400', token = null) {
        this.baseUrl = baseUrl;
        this.headers = {
            'Content-Type': 'application/json'
        };
        if (token) {
            this.headers['Authorization'] = `Bearer ${token}`;
        }
    }
    
    async generateDocumentation(inputPath, outputPath, options = {}) {
        const response = await fetch(`${this.baseUrl}/docs/generate`, {
            method: 'POST',
            headers: this.headers,
            body: JSON.stringify({
                input_path: inputPath,
                output_path: outputPath,
                ...options
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    }
    
    async generateToolcard(functionName, modulePath) {
        const response = await fetch(`${this.baseUrl}/toolcard/generate`, {
            method: 'POST',
            headers: this.headers,
            body: JSON.stringify({
                function_name: functionName,
                module_path: modulePath
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    }
    
    async analyzeCodebase(inputPath, rules = ['complexity', 'docstring', 'typehints']) {
        const response = await fetch(`${this.baseUrl}/analysis/analyze`, {
            method: 'POST',
            headers: this.headers,
            body: JSON.stringify({
                input_path: inputPath,
                rules: rules
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    }
}

// Usage example
const client = new DocsITClient('http://127.0.0.1:8400', 'your-jwt-token');

// Generate documentation
client.generateDocumentation('./src', './docs', {
    template: 'detailed',
    formats: ['markdown', 'html']
}).then(result => {
    console.log(`Generated ${result.files_generated.length} files`);
}).catch(error => {
    console.error('Error:', error);
});

// Generate toolcard
client.generateToolcard('myFunction', './src/myModule.py')
    .then(toolcard => {
        console.log(`Toolcard: ${toolcard.toolcard.name}`);
    })
    .catch(error => {
        console.error('Error:', error);
    });
```

### cURL Examples

#### Generate Documentation

```bash
curl -X POST "http://127.0.0.1:8400/docs/generate" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-jwt-token" \
  -d '{
    "input_path": "./src",
    "output_path": "./docs",
    "template": "detailed",
    "formats": ["markdown", "html"]
  }'
```

#### Generate Toolcard

```bash
curl -X POST "http://127.0.0.1:8400/toolcard/generate" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-jwt-token" \
  -d '{
    "function_name": "my_function",
    "module_path": "./src/my_module.py"
  }'
```

#### Analyze Codebase

```bash
curl -X POST "http://127.0.0.1:8400/analysis/analyze" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-jwt-token" \
  -d '{
    "input_path": "./src",
    "rules": ["complexity", "docstring", "typehints"]
  }'
```

---

For more information, see the [User Guide](user-guide.md) or [Configuration Reference](configuration-reference.md).
