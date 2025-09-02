# 



## Overview



## Functions

### add_security_headers

None

**Signature:**
```python
async def add_security_headers (request, call_next)
```

**Parameters:**
- `request` (None): 
- `call_next` (None): 

**Returns:**
None

**Example:**
```python

```

---
### login_endpoint

Authenticate user and return access token.

**Signature:**
```python
async def login_endpoint (request: AuthRequest)  -> TokenResponse
```

**Parameters:**
- `request` (AuthRequest): 

**Returns:**
TokenResponse

**Example:**
```python

```

---
### health_check_endpoint

Health check endpoint.

**Signature:**
```python
async def health_check_endpoint ()  -> HealthResponse
```

**Parameters:**

**Returns:**
HealthResponse

**Example:**
```python

```

---
### readiness_check_endpoint

Readiness check endpoint.

**Signature:**
```python
async def readiness_check_endpoint ()  -> Dict[str, Any]
```

**Parameters:**

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### generate_documentation_endpoint

Generate documentation for the entire program.

**Signature:**
```python
async def generate_documentation_endpoint (request: DocumentationRequest, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `request` (DocumentationRequest): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_module_docs_endpoint

Get documentation for a specific module.

**Signature:**
```python
async def get_module_docs_endpoint (module_name: str, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `module_name` (str): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_api_docs_endpoint

Get documentation for API endpoints.

**Signature:**
```python
async def get_api_docs_endpoint (endpoint: str, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `endpoint` (str): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### generate_toolcard_endpoint

Generate a toolcard from code.

**Signature:**
```python
async def generate_toolcard_endpoint (request: ToolcardRequest, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `request` (ToolcardRequest): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### analyze_codebase_endpoint

Analyze the structure of a codebase.

**Signature:**
```python
async def analyze_codebase_endpoint (request: AnalysisRequest, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `request` (AnalysisRequest): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_analysis_overview_endpoint

Get an overview of the codebase analysis.

**Signature:**
```python
async def get_analysis_overview_endpoint (token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### list_mcp_tools_endpoint

List available MCP tools.

**Signature:**
```python
async def list_mcp_tools_endpoint (token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_mcp_tools

Get the list of available MCP tools.

**Signature:**
```python
def get_mcp_tools (self)  -> List[Dict[str, Any]]
```

**Parameters:**
- `self` (None): 

**Returns:**
List[Dict[str, Any]]

**Example:**
```python

```

---
### add_security_headers

None

**Signature:**
```python
async def add_security_headers (request, call_next)
```

**Parameters:**
- `request` (None): 
- `call_next` (None): 

**Returns:**
None

**Example:**
```python

```

---
### login_endpoint

Authenticate user and return access token.

**Signature:**
```python
async def login_endpoint (request: AuthRequest)  -> TokenResponse
```

**Parameters:**
- `request` (AuthRequest): 

**Returns:**
TokenResponse

**Example:**
```python

```

---
### health_check_endpoint

Health check endpoint.

**Signature:**
```python
async def health_check_endpoint ()  -> HealthResponse
```

**Parameters:**

**Returns:**
HealthResponse

**Example:**
```python

```

---
### readiness_check_endpoint

Readiness check endpoint.

**Signature:**
```python
async def readiness_check_endpoint ()  -> Dict[str, Any]
```

**Parameters:**

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### generate_documentation_endpoint

Generate documentation for the entire program.

**Signature:**
```python
async def generate_documentation_endpoint (request: DocumentationRequest, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `request` (DocumentationRequest): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_module_docs_endpoint

Get documentation for a specific module.

**Signature:**
```python
async def get_module_docs_endpoint (module_name: str, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `module_name` (str): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_api_docs_endpoint

Get documentation for API endpoints.

**Signature:**
```python
async def get_api_docs_endpoint (endpoint: str, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `endpoint` (str): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### generate_toolcard_endpoint

Generate a toolcard from code.

**Signature:**
```python
async def generate_toolcard_endpoint (request: ToolcardRequest, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `request` (ToolcardRequest): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### analyze_codebase_endpoint

Analyze the structure of a codebase.

**Signature:**
```python
async def analyze_codebase_endpoint (request: AnalysisRequest, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `request` (AnalysisRequest): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_analysis_overview_endpoint

Get an overview of the codebase analysis.

**Signature:**
```python
async def get_analysis_overview_endpoint (token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### list_mcp_tools_endpoint

List available MCP tools.

**Signature:**
```python
async def list_mcp_tools_endpoint (token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

**Example:**
```python

```

---
### get_mcp_tools

Get the list of available MCP tools.

**Signature:**
```python
def get_mcp_tools (self)  -> List[Dict[str, Any]]
```

**Parameters:**
- `self` (None): 

**Returns:**
List[Dict[str, Any]]

**Example:**
```python

```

---

## Classes

### DocumentationRequest

Request model for documentation generation.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### ToolcardRequest

Request model for toolcard generation.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### AnalysisRequest

Request model for codebase analysis.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### AuthRequest

Request model for authentication.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### TokenResponse

Response model for authentication.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### HealthResponse

Response model for health check.

**Inheritance:**
```python

```

**Methods:**

**Attributes:**

---
### MCPServer

MCP Server for docsIT with FastAPI integration.

**Inheritance:**
```python

```

**Methods:**
#### add_security_headers

None

**Signature:**
```python
async def add_security_headers (request, call_next)
```

**Parameters:**
- `request` (None): 
- `call_next` (None): 

**Returns:**
None

---
#### login_endpoint

Authenticate user and return access token.

**Signature:**
```python
async def login_endpoint (request: AuthRequest)  -> TokenResponse
```

**Parameters:**
- `request` (AuthRequest): 

**Returns:**
TokenResponse

---
#### health_check_endpoint

Health check endpoint.

**Signature:**
```python
async def health_check_endpoint ()  -> HealthResponse
```

**Parameters:**

**Returns:**
HealthResponse

---
#### readiness_check_endpoint

Readiness check endpoint.

**Signature:**
```python
async def readiness_check_endpoint ()  -> Dict[str, Any]
```

**Parameters:**

**Returns:**
Dict[str, Any]

---
#### generate_documentation_endpoint

Generate documentation for the entire program.

**Signature:**
```python
async def generate_documentation_endpoint (request: DocumentationRequest, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `request` (DocumentationRequest): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

---
#### get_module_docs_endpoint

Get documentation for a specific module.

**Signature:**
```python
async def get_module_docs_endpoint (module_name: str, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `module_name` (str): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

---
#### get_api_docs_endpoint

Get documentation for API endpoints.

**Signature:**
```python
async def get_api_docs_endpoint (endpoint: str, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `endpoint` (str): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

---
#### generate_toolcard_endpoint

Generate a toolcard from code.

**Signature:**
```python
async def generate_toolcard_endpoint (request: ToolcardRequest, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `request` (ToolcardRequest): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

---
#### analyze_codebase_endpoint

Analyze the structure of a codebase.

**Signature:**
```python
async def analyze_codebase_endpoint (request: AnalysisRequest, token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `request` (AnalysisRequest): 
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

---
#### get_analysis_overview_endpoint

Get an overview of the codebase analysis.

**Signature:**
```python
async def get_analysis_overview_endpoint (token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

---
#### list_mcp_tools_endpoint

List available MCP tools.

**Signature:**
```python
async def list_mcp_tools_endpoint (token: Dict[str, Any])  -> Dict[str, Any]
```

**Parameters:**
- `token` (Dict[str, Any]): 

**Returns:**
Dict[str, Any]

---
#### get_mcp_tools

Get the list of available MCP tools.

**Signature:**
```python
def get_mcp_tools (self)  -> List[Dict[str, Any]]
```

**Parameters:**
- `self` (None): 

**Returns:**
List[Dict[str, Any]]

---

**Attributes:**

---

## Constants

### ALGORITHM

HS256



---
### ACCESS_TOKEN_EXPIRE_MINUTES

30



---
### config

{'include_private': request.include_private, 'parse_docstrings': request.parse_docstrings, 'parse_type_hints': request.parse_type_hints}



---

## Imports

```python
[{'type': 'import', 'module': 'logging', 'alias': None, 'line': 8, 'level': 0}, {'type': 'import', 'module': 'os', 'alias': None, 'line': 9, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Any', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Dict', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'List', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'typing', 'name': 'Optional', 'alias': None, 'line': 10, 'level': 0}, {'type': 'from_import', 'module': 'datetime', 'name': 'datetime', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'datetime', 'name': 'timedelta', 'alias': None, 'line': 11, 'level': 0}, {'type': 'from_import', 'module': 'fastapi', 'name': 'FastAPI', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'fastapi', 'name': 'HTTPException', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'fastapi', 'name': 'Depends', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'fastapi', 'name': 'status', 'alias': None, 'line': 13, 'level': 0}, {'type': 'from_import', 'module': 'fastapi.middleware.cors', 'name': 'CORSMiddleware', 'alias': None, 'line': 14, 'level': 0}, {'type': 'from_import', 'module': 'fastapi.security', 'name': 'HTTPBearer', 'alias': None, 'line': 15, 'level': 0}, {'type': 'from_import', 'module': 'fastapi.security', 'name': 'HTTPAuthorizationCredentials', 'alias': None, 'line': 15, 'level': 0}, {'type': 'from_import', 'module': 'fastapi_mcp', 'name': 'FastApiMCP', 'alias': None, 'line': 16, 'level': 0}, {'type': 'from_import', 'module': 'pydantic', 'name': 'BaseModel', 'alias': None, 'line': 17, 'level': 0}, {'type': 'from_import', 'module': 'pydantic', 'name': 'Field', 'alias': None, 'line': 17, 'level': 0}, {'type': 'import', 'module': 'jwt', 'alias': None, 'line': 18, 'level': 0}, {'type': 'from_import', 'module': 'core', 'name': 'DocumentationGenerator', 'alias': None, 'line': 213, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'CodeAnalyzer', 'alias': None, 'line': 251, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'DocumentationGenerator', 'alias': None, 'line': 251, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'ToolcardGenerator', 'alias': None, 'line': 312, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'CodeAnalyzer', 'alias': None, 'line': 349, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'CodeAnalyzer', 'alias': None, 'line': 391, 'level': 2}, {'type': 'from_import', 'module': 'web', 'name': 'WebInterface', 'alias': None, 'line': 440, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'DocumentationGenerator', 'alias': None, 'line': 213, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'CodeAnalyzer', 'alias': None, 'line': 251, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'DocumentationGenerator', 'alias': None, 'line': 251, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'ToolcardGenerator', 'alias': None, 'line': 312, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'CodeAnalyzer', 'alias': None, 'line': 349, 'level': 2}, {'type': 'from_import', 'module': 'core', 'name': 'CodeAnalyzer', 'alias': None, 'line': 391, 'level': 2}, {'type': 'from_import', 'module': 'web', 'name': 'WebInterface', 'alias': None, 'line': 440, 'level': 2}]
```

## Dependencies

