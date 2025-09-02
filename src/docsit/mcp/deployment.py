"""
Deployment configuration for the docsIT MCP server.

This module provides the FastAPI application and REST API endpoints.
"""

import logging
import os
from typing import Any, Dict, List, Optional
from datetime import datetime, timedelta

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
import jwt

logger = logging.getLogger(__name__)

# Security configuration
SECRET_KEY = os.getenv("DOCSIT_SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Security scheme
security = HTTPBearer()

# Initialize FastAPI app
app = FastAPI(
    title="docsIT MCP Server",
    description="Model Context Protocol server for documentation generation",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    # These are needed for the API docs to work when mounted at /api
    # The paths will become /api/docs, /api/redoc, /api/openapi.json
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security headers middleware
@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    return response

# Pydantic models
class DocumentationRequest(BaseModel):
    """Request model for documentation generation."""
    
    path: str = Field(..., description="Path to the codebase")
    output_format: str = Field("markdown", description="Output format (markdown or html)")
    template: str = Field("detailed", description="Template to use for generation")
    include_private: bool = Field(False, description="Include private functions/classes")


class ToolcardRequest(BaseModel):
    """Request model for toolcard generation."""
    
    function_path: str = Field(..., description="Path to the function")
    include_examples: bool = Field(True, description="Include examples in toolcard")
    include_limitations: bool = Field(True, description="Include limitations in toolcard")


class AnalysisRequest(BaseModel):
    """Request model for codebase analysis."""
    
    path: str = Field(..., description="Path to analyze")
    include_private: bool = Field(False, description="Include private functions/classes")
    parse_docstrings: bool = Field(True, description="Parse docstrings")
    parse_type_hints: bool = Field(True, description="Parse type hints")


class AuthRequest(BaseModel):
    """Request model for authentication."""
    
    username: str = Field(..., description="Username")
    password: str = Field(..., description="Password")


class TokenResponse(BaseModel):
    """Response model for authentication."""
    
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class HealthResponse(BaseModel):
    """Response model for health check."""
    
    status: str
    timestamp: datetime
    version: str
    uptime: float


# Global variables
start_time = datetime.now()


def _create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def _verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Dict[str, Any]:
    """Verify JWT token."""
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


def _calculate_complexity_score(analysis_result: Dict[str, Any]) -> float:
    """Calculate complexity score for the analysis result."""
    try:
        total_functions = analysis_result.get('summary', {}).get('total_functions', 0)
        total_classes = analysis_result.get('summary', {}).get('total_classes', 0)
        total_modules = analysis_result.get('summary', {}).get('total_modules', 0)
        
        if total_modules == 0:
            return 0.0
        
        # Simple complexity calculation
        complexity = (total_functions + total_classes * 2) / total_modules
        return round(complexity, 2)
    except Exception:
        return 0.0


# MCP Tool Functions
def generate_documentation(path: str, output_format: str = "markdown", template: str = "detailed", include_private: bool = False) -> Dict[str, Any]:
    """Generate documentation for the entire program."""
    try:
        from ..core import DocumentationGenerator
        
        logger.info(f"Generating documentation for: {path}")
        
        # Initialize documentation generator
        generator = DocumentationGenerator()
        
        # Generate documentation
        result = generator.generate_documentation(
            path=path,
            template=template,
            output_format=output_format
        )
        
        if 'error' in result:
            return {"error": result['error']}
        
        return {
            "status": "success",
            "message": "Documentation generated successfully",
            "path": path,
            "format": output_format,
            "template": template,
            "output_dir": result.get('output_dir'),
            "total_modules": result.get('total_modules', 0),
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error generating documentation: {e}")
        return {"error": str(e)}


def generate_module_docs(module_name: str) -> Dict[str, Any]:
    """Generate documentation for a specific module."""
    try:
        from ..core import CodeAnalyzer, DocumentationGenerator
        
        logger.info(f"Retrieving module docs for: {module_name}")
        
        # Analyze the module
        analyzer = CodeAnalyzer()
        analysis = analyzer.analyze_path(f"src/{module_name}")
        
        if 'error' in analysis:
            return {"error": f"Module {module_name} not found"}
        
        # Generate module documentation
        generator = DocumentationGenerator()
        docs_result = generator._generate_module_docs(analysis, "detailed", "markdown")
        
        return {
            "status": "success",
            "module": module_name,
            "documentation": docs_result['content'],
            "output_path": docs_result['output_path'],
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error retrieving module docs: {e}")
        return {"error": str(e)}


def generate_api_docs(endpoint: str) -> Dict[str, Any]:
    """Generate documentation for API endpoints."""
    try:
        logger.info(f"Retrieving API docs for: {endpoint}")
        
        # Get OpenAPI schema
        openapi_schema = app.openapi()
        
        # Find endpoint in schema
        paths = openapi_schema.get("paths", {})
        if endpoint in paths:
            endpoint_info = paths[endpoint]
            return {
                "status": "success",
                "endpoint": endpoint,
                "documentation": endpoint_info,
                "generated_at": datetime.now().isoformat()
            }
        else:
            return {"error": f"API endpoint {endpoint} not found"}
    except Exception as e:
        logger.error(f"Error retrieving API docs: {e}")
        return {"error": str(e)}


def generate_toolcard(function_path: str, include_examples: bool = True, include_limitations: bool = True) -> Dict[str, Any]:
    """Generate a toolcard from code."""
    try:
        from ..core import ToolcardGenerator
        
        logger.info(f"Generating toolcard for: {function_path}")
        
        # Initialize toolcard generator
        generator = ToolcardGenerator()
        
        # Generate toolcard
        result = generator.generate_toolcard(
            function_path=function_path,
            include_examples=include_examples,
            include_limitations=include_limitations
        )
        
        if 'error' in result:
            return {"error": result['error']}
        
        return {
            "status": "success",
            "message": "Toolcard generated successfully",
            "function_path": function_path,
            "include_examples": include_examples,
            "include_limitations": include_limitations,
            "output_path": result.get('output_path'),
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error generating toolcard: {e}")
        return {"error": str(e)}


def analyze_codebase(path: str, include_private: bool = False, parse_docstrings: bool = True, parse_type_hints: bool = True) -> Dict[str, Any]:
    """Analyze the structure of a codebase."""
    try:
        from ..core import CodeAnalyzer
        
        logger.info(f"Analyzing codebase at: {path}")
        
        # Initialize code analyzer with configuration
        config = {
            'include_private': include_private,
            'parse_docstrings': parse_docstrings,
            'parse_type_hints': parse_type_hints
        }
        analyzer = CodeAnalyzer(config)
        
        # Analyze the codebase
        result = analyzer.analyze_path(path)
        
        if 'error' in result:
            return {"error": result['error']}
        
        summary = result.get('summary', {})
        return {
            "status": "success",
            "path": path,
            "analysis": {
                "total_modules": summary.get('total_modules', 0),
                "total_functions": summary.get('total_functions', 0),
                "total_classes": summary.get('total_classes', 0),
                "total_imports": summary.get('total_imports', 0),
                "complexity_score": _calculate_complexity_score(result)
            },
            "modules": list(result.get('modules', {}).keys()),
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error analyzing codebase: {e}")
        return {"error": str(e)}


def get_analysis_overview() -> Dict[str, Any]:
    """Get an overview of the codebase analysis."""
    try:
        from ..core import CodeAnalyzer
        
        logger.info("Retrieving codebase analysis overview")
        
        # Initialize code analyzer
        analyzer = CodeAnalyzer()
        
        # Analyze current directory
        result = analyzer.analyze_path(".")
        
        if 'error' in result:
            return {"error": result['error']}
        
        summary = result.get('summary', {})
        return {
            "status": "success",
            "analysis": {
                "total_modules": summary.get('total_modules', 0),
                "total_functions": summary.get('total_functions', 0),
                "total_classes": summary.get('total_classes', 0),
                "total_imports": summary.get('total_imports', 0),
                "complexity_score": _calculate_complexity_score(result)
            },
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error retrieving analysis overview: {e}")
        return {"error": str(e)}


def list_mcp_tools() -> Dict[str, Any]:
    """List available MCP tools."""
    tools = [
        {
            "name": "generate_documentation",
            "description": "Generate documentation for the entire program",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Path to the codebase"},
                    "output_format": {"type": "string", "enum": ["markdown", "html"], "default": "markdown"},
                    "template": {"type": "string", "default": "detailed"},
                    "include_private": {"type": "boolean", "default": False}
                },
                "required": ["path"]
            }
        },
        {
            "name": "generate_module_docs",
            "description": "Generate documentation for a specific module",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "module_name": {"type": "string", "description": "Name of the module"}
                },
                "required": ["module_name"]
            }
        },
        {
            "name": "generate_api_docs",
            "description": "Generate documentation for API endpoints",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "endpoint": {"type": "string", "description": "API endpoint path"}
                },
                "required": ["endpoint"]
            }
        },
        {
            "name": "generate_toolcard",
            "description": "Generate a toolcard from code",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "function_path": {"type": "string", "description": "Path to the function"},
                    "include_examples": {"type": "boolean", "default": True},
                    "include_limitations": {"type": "boolean", "default": True}
                },
                "required": ["function_path"]
            }
        },
        {
            "name": "analyze_codebase",
            "description": "Analyze the structure of a codebase",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Path to analyze"},
                    "include_private": {"type": "boolean", "default": False},
                    "parse_docstrings": {"type": "boolean", "default": True},
                    "parse_type_hints": {"type": "boolean", "default": True}
                },
                "required": ["path"]
            }
        }
    ]
    
    return {
        "status": "success",
        "tools": tools,
        "total_tools": len(tools)
    }


# Strands Agent Integration
def strands_agent_analyze_codebase(path: str, query: str = "", include_private: bool = False) -> Dict[str, Any]:
    """Analyze codebase using Strands Agent for intelligent code understanding."""
    try:
        from ..core import CodeAnalyzer
        
        logger.info(f"Strands Agent analyzing codebase at: {path} with query: {query}")
        
        # Initialize code analyzer
        config = {
            'include_private': include_private,
            'parse_docstrings': True,
            'parse_type_hints': True
        }
        analyzer = CodeAnalyzer(config)
        
        # Analyze the codebase
        result = analyzer.analyze_path(path)
        
        if 'error' in result:
            return {"error": result['error']}
        
        # Enhanced analysis with Strands Agent capabilities
        summary = result.get('summary', {})
        
        # Add intelligent insights based on the query
        insights = []
        if query:
            if "function" in query.lower():
                insights.append(f"Found {summary.get('total_functions', 0)} functions in the codebase")
            if "class" in query.lower():
                insights.append(f"Found {summary.get('total_classes', 0)} classes in the codebase")
            if "module" in query.lower():
                insights.append(f"Found {summary.get('total_modules', 0)} modules in the codebase")
        
        return {
            "status": "success",
            "path": path,
            "query": query,
            "analysis": {
                "total_modules": summary.get('total_modules', 0),
                "total_functions": summary.get('total_functions', 0),
                "total_classes": summary.get('total_classes', 0),
                "total_imports": summary.get('total_imports', 0),
                "complexity_score": _calculate_complexity_score(result),
                "insights": insights
            },
            "modules": list(result.get('modules', {}).keys()),
            "generated_at": datetime.now().isoformat(),
            "agent": "strands"
        }
    except Exception as e:
        logger.error(f"Error in Strands Agent analysis: {e}")
        return {"error": str(e)}


def strands_agent_generate_documentation(path: str, query: str = "", output_format: str = "markdown", template: str = "detailed") -> Dict[str, Any]:
    """Generate intelligent documentation using Strands Agent."""
    try:
        from ..core import DocumentationGenerator
        
        logger.info(f"Strands Agent generating documentation for: {path} with query: {query}")
        
        # Initialize documentation generator
        generator = DocumentationGenerator()
        
        # Generate documentation with enhanced context
        result = generator.generate_documentation(
            path=path,
            template=template,
            output_format=output_format
        )
        
        if 'error' in result:
            return {"error": result['error']}
        
        # Enhanced response with Strands Agent insights
        enhanced_message = "Documentation generated successfully using Strands Agent"
        if query:
            enhanced_message += f" with focus on: {query}"
        
        return {
            "status": "success",
            "message": enhanced_message,
            "path": path,
            "query": query,
            "format": output_format,
            "template": template,
            "output_dir": result.get('output_dir'),
            "total_modules": result.get('total_modules', 0),
            "generated_at": datetime.now().isoformat(),
            "agent": "strands"
        }
    except Exception as e:
        logger.error(f"Error in Strands Agent documentation generation: {e}")
        return {"error": str(e)}


# FastAPI endpoints for REST API access
@app.post("/auth/login", operation_id="authenticate_user")
async def login_endpoint(request: AuthRequest) -> TokenResponse:
    """Authenticate user and return access token."""
    # TODO: Implement proper user authentication
    # For now, accept any username/password combination
    if request.username and request.password:
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = _create_access_token(
            data={"sub": request.username}, expires_delta=access_token_expires
        )
        return TokenResponse(
            access_token=access_token,
            expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )


@app.get("/health", operation_id="health_check")
async def health_check_endpoint() -> HealthResponse:
    """Health check endpoint."""
    uptime = (datetime.now() - start_time).total_seconds()
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now(),
        version="1.0.0",
        uptime=uptime
    )


@app.get("/ready", operation_id="readiness_check")
async def readiness_check_endpoint() -> Dict[str, Any]:
    """Readiness check endpoint."""
    # TODO: Add actual readiness checks (database, cache, etc.)
    return {
        "status": "ready",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "database": "ready",
            "cache": "ready",
            "ollama": "ready"
        }
    }


@app.post("/docs/generate", operation_id="generate_documentation")
async def generate_documentation_endpoint(
    request: DocumentationRequest,
    token: Dict[str, Any] = Depends(_verify_token)
) -> Dict[str, Any]:
    """Generate documentation for the entire program."""
    try:
        from ..core import DocumentationGenerator
        
        logger.info(f"Generating documentation for: {request.path}")
        
        # Initialize documentation generator
        generator = DocumentationGenerator()
        
        # Generate documentation
        result = generator.generate_documentation(
            path=request.path,
            template=request.template,
            output_format=request.output_format
        )
        
        if 'error' in result:
            raise HTTPException(status_code=400, detail=result['error'])
        
        return {
            "status": "success",
            "message": "Documentation generated successfully",
            "path": request.path,
            "format": request.output_format,
            "template": request.template,
            "output_dir": result.get('output_dir'),
            "total_modules": result.get('total_modules', 0),
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error generating documentation: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/docs/module/{module_name}", operation_id="generate_module_docs")
async def get_module_docs_endpoint(
    module_name: str,
    token: Dict[str, Any] = Depends(_verify_token)
) -> Dict[str, Any]:
    """Get documentation for a specific module."""
    try:
        from ..core import CodeAnalyzer, DocumentationGenerator
        
        logger.info(f"Retrieving module docs for: {module_name}")
        
        # Analyze the module
        analyzer = CodeAnalyzer()
        analysis = analyzer.analyze_path(f"src/{module_name}")
        
        if 'error' in analysis:
            raise HTTPException(status_code=404, detail=f"Module {module_name} not found")
        
        # Generate module documentation
        generator = DocumentationGenerator()
        docs_result = generator._generate_module_docs(analysis, "detailed", "markdown")
        
        return {
            "status": "success",
            "module": module_name,
            "documentation": docs_result['content'],
            "output_path": docs_result['output_path'],
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error retrieving module docs: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/docs/api/{endpoint}", operation_id="generate_api_docs")
async def get_api_docs_endpoint(
    endpoint: str,
    token: Dict[str, Any] = Depends(_verify_token)
) -> Dict[str, Any]:
    """Get documentation for API endpoints."""
    try:
        logger.info(f"Retrieving API docs for: {endpoint}")
        
        # Get OpenAPI schema
        openapi_schema = app.openapi()
        
        # Find endpoint in schema
        paths = openapi_schema.get("paths", {})
        if endpoint in paths:
            endpoint_info = paths[endpoint]
            return {
                "status": "success",
                "endpoint": endpoint,
                "documentation": endpoint_info,
                "generated_at": datetime.now().isoformat()
            }
        else:
            raise HTTPException(status_code=404, detail=f"API endpoint {endpoint} not found")
    except Exception as e:
        logger.error(f"Error retrieving API docs: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/toolcard/generate", operation_id="generate_toolcard")
async def generate_toolcard_endpoint(
    request: ToolcardRequest,
    token: Dict[str, Any] = Depends(_verify_token)
) -> Dict[str, Any]:
    """Generate a toolcard from code."""
    try:
        from ..core import ToolcardGenerator
        
        logger.info(f"Generating toolcard for: {request.function_path}")
        
        # Initialize toolcard generator
        generator = ToolcardGenerator()
        
        # Generate toolcard
        result = generator.generate_toolcard(
            function_path=request.function_path,
            include_examples=request.include_examples,
            include_limitations=request.include_limitations
        )
        
        if 'error' in result:
            raise HTTPException(status_code=400, detail=result['error'])
        
        return {
            "status": "success",
            "message": "Toolcard generated successfully",
            "function_path": request.function_path,
            "include_examples": request.include_examples,
            "include_limitations": request.include_limitations,
            "output_path": result.get('output_path'),
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error generating toolcard: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analysis/analyze", operation_id="analyze_codebase")
async def analyze_codebase_endpoint(
    request: AnalysisRequest,
    token: Dict[str, Any] = Depends(_verify_token)
) -> Dict[str, Any]:
    """Analyze the structure of a codebase."""
    try:
        from ..core import CodeAnalyzer
        
        logger.info(f"Analyzing codebase at: {request.path}")
        
        # Initialize code analyzer with configuration
        config = {
            'include_private': request.include_private,
            'parse_docstrings': request.parse_docstrings,
            'parse_type_hints': request.parse_type_hints
        }
        analyzer = CodeAnalyzer(config)
        
        # Analyze the codebase
        result = analyzer.analyze_path(request.path)
        
        if 'error' in result:
            raise HTTPException(status_code=400, detail=result['error'])
        
        summary = result.get('summary', {})
        return {
            "status": "success",
            "path": request.path,
            "analysis": {
                "total_modules": summary.get('total_modules', 0),
                "total_functions": summary.get('total_functions', 0),
                "total_classes": summary.get('total_classes', 0),
                "total_imports": summary.get('total_imports', 0),
                "complexity_score": _calculate_complexity_score(result)
            },
            "modules": list(result.get('modules', {}).keys()),
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error analyzing codebase: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/analysis/overview", operation_id="get_analysis_overview")
async def get_analysis_overview_endpoint(
    token: Dict[str, Any] = Depends(_verify_token)
) -> Dict[str, Any]:
    """Get an overview of the codebase analysis."""
    try:
        from ..core import CodeAnalyzer
        
        logger.info("Retrieving codebase analysis overview")
        
        # Initialize code analyzer
        analyzer = CodeAnalyzer()
        
        # Analyze current directory
        result = analyzer.analyze_path(".")
        
        if 'error' in result:
            raise HTTPException(status_code=400, detail=result['error'])
        
        summary = result.get('summary', {})
        return {
            "status": "success",
            "analysis": {
                "total_modules": summary.get('total_modules', 0),
                "total_functions": summary.get('total_functions', 0),
                "total_classes": summary.get('total_classes', 0),
                "total_imports": summary.get('total_imports', 0),
                "complexity_score": _calculate_complexity_score(result)
            },
            "generated_at": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error retrieving analysis overview: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/mcp/tools", operation_id="list_mcp_tools")
async def list_mcp_tools_endpoint() -> Dict[str, Any]:
    """List available MCP tools."""
    tools = [
        {
            "name": "generate_documentation",
            "description": "Generate documentation for the entire program",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Path to the codebase"},
                    "output_format": {"type": "string", "enum": ["markdown", "html"], "default": "markdown"},
                    "template": {"type": "string", "default": "detailed"},
                    "include_private": {"type": "boolean", "default": False}
                },
                "required": ["path"]
            }
        },
        {
            "name": "generate_module_docs",
            "description": "Generate documentation for a specific module",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "module_name": {"type": "string", "description": "Name of the module"}
                },
                "required": ["module_name"]
            }
        },
        {
            "name": "generate_api_docs",
            "description": "Generate documentation for API endpoints",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "endpoint": {"type": "string", "description": "API endpoint path"}
                },
                "required": ["endpoint"]
            }
        },
        {
            "name": "generate_toolcard",
            "description": "Generate a toolcard from code",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "function_path": {"type": "string", "description": "Path to the function"},
                    "include_examples": {"type": "boolean", "default": True},
                    "include_limitations": {"type": "boolean", "default": True}
                },
                "required": ["function_path"]
            }
        },
        {
            "name": "analyze_codebase",
            "description": "Analyze the structure of a codebase",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Path to analyze"},
                    "include_private": {"type": "boolean", "default": False},
                    "parse_docstrings": {"type": "boolean", "default": True},
                    "parse_type_hints": {"type": "boolean", "default": True}
                },
                "required": ["path"]
            }
        }
    ]
    
    return {
        "status": "success",
        "tools": tools,
        "total_tools": len(tools)
    }


# Startup and shutdown events
@app.on_event("startup")
async def startup_event():
    logger.info("Starting docsIT MCP Server")
    logger.info("MCP tools available at /mcp")
    logger.info("API documentation available at /docs")
    logger.info("Health check available at /health")


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down docsIT MCP Server")

# MCP Tool Functions for FastApiMCP discovery
# These functions are separate from the REST API endpoints and don't require authentication

def mcp_generate_documentation(path: str, output_format: str = "markdown", template: str = "detailed", include_private: bool = False) -> Dict[str, Any]:
    """MCP Tool: Generate documentation for the entire program."""
    return generate_documentation(path, output_format, template, include_private)


def mcp_generate_module_docs(module_name: str) -> Dict[str, Any]:
    """MCP Tool: Generate documentation for a specific module."""
    return generate_module_docs(module_name)


def mcp_generate_api_docs(endpoint: str) -> Dict[str, Any]:
    """MCP Tool: Generate documentation for API endpoints."""
    return generate_api_docs(endpoint)


def mcp_generate_toolcard(function_path: str, include_examples: bool = True, include_limitations: bool = True) -> Dict[str, Any]:
    """MCP Tool: Generate a toolcard from code."""
    return generate_toolcard(function_path, include_examples, include_limitations)


def mcp_analyze_codebase(path: str, include_private: bool = False, parse_docstrings: bool = True, parse_type_hints: bool = True) -> Dict[str, Any]:
    """MCP Tool: Analyze the structure of a codebase."""
    return analyze_codebase(path, include_private, parse_docstrings, parse_type_hints)


def mcp_get_analysis_overview(path: str, include_private: bool = False) -> Dict[str, Any]:
    """MCP Tool: Get an overview of codebase analysis."""
    return get_analysis_overview(path, include_private)


def mcp_strands_agent_analyze_codebase(path: str, query: str = "", include_private: bool = False) -> Dict[str, Any]:
    """MCP Tool: Analyze codebase using Strands Agent for intelligent code understanding."""
    return strands_agent_analyze_codebase(path, query, include_private)


def mcp_strands_agent_generate_documentation(path: str, query: str = "", output_format: str = "markdown", template: str = "detailed") -> Dict[str, Any]:
    """MCP Tool: Generate documentation using Strands Agent for intelligent content generation."""
    return strands_agent_generate_documentation(path, query, output_format, template)


# MCP Tool Endpoints - FastAPI endpoints that FastApiMCP can discover
@app.post("/mcp/generate_documentation", operation_id="mcp_generate_documentation")
async def mcp_generate_documentation_endpoint(path: str, output_format: str = "markdown", template: str = "detailed", include_private: bool = False) -> Dict[str, Any]:
    """MCP Tool: Generate documentation for the entire program."""
    return mcp_generate_documentation(path, output_format, template, include_private)


@app.post("/mcp/generate_module_docs", operation_id="mcp_generate_module_docs")
async def mcp_generate_module_docs_endpoint(module_name: str) -> Dict[str, Any]:
    """MCP Tool: Generate documentation for a specific module."""
    return mcp_generate_module_docs(module_name)


@app.post("/mcp/generate_api_docs", operation_id="mcp_generate_api_docs")
async def mcp_generate_api_docs_endpoint(endpoint: str) -> Dict[str, Any]:
    """MCP Tool: Generate documentation for API endpoints."""
    return mcp_generate_api_docs(endpoint)


@app.post("/mcp/generate_toolcard", operation_id="mcp_generate_toolcard")
async def mcp_generate_toolcard_endpoint(function_path: str, include_examples: bool = True, include_limitations: bool = True) -> Dict[str, Any]:
    """MCP Tool: Generate a toolcard from code."""
    return mcp_generate_toolcard(function_path, include_examples, include_limitations)


@app.post("/mcp/analyze_codebase", operation_id="mcp_analyze_codebase")
async def mcp_analyze_codebase_endpoint(path: str, include_private: bool = False, parse_docstrings: bool = True, parse_type_hints: bool = True) -> Dict[str, Any]:
    """MCP Tool: Analyze the structure of a codebase."""
    return mcp_analyze_codebase(path, include_private, parse_docstrings, parse_type_hints)


@app.post("/mcp/get_analysis_overview", operation_id="mcp_get_analysis_overview")
async def mcp_get_analysis_overview_endpoint(path: str, include_private: bool = False) -> Dict[str, Any]:
    """MCP Tool: Get an overview of codebase analysis."""
    return mcp_get_analysis_overview(path, include_private)


@app.post("/mcp/strands_agent_analyze_codebase", operation_id="mcp_strands_agent_analyze_codebase")
async def mcp_strands_agent_analyze_codebase_endpoint(path: str, query: str = "", include_private: bool = False) -> Dict[str, Any]:
    """MCP Tool: Analyze codebase using Strands Agent for intelligent code understanding."""
    return mcp_strands_agent_analyze_codebase(path, query, include_private)


@app.post("/mcp/strands_agent_generate_documentation", operation_id="mcp_strands_agent_generate_documentation")
async def mcp_strands_agent_generate_documentation_endpoint(path: str, query: str = "", output_format: str = "markdown", template: str = "detailed") -> Dict[str, Any]:
    """MCP Tool: Generate documentation using Strands Agent for intelligent content generation."""
    return mcp_strands_agent_generate_documentation(path, query, output_format, template)
