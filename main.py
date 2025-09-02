#!/usr/bin/env python3
"""
docsIT Server - Web UI + MCP Server + Tools
Provides both web interface, MCP protocol capabilities, and simple tool endpoints
"""

import os
import sys
from fastapi import FastAPI, Query
from fastapi.responses import RedirectResponse
from fastapi_mcp import FastApiMCP
import uvicorn

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from docsit.mcp.deployment import (
    app as api_app,
    mcp_generate_documentation,
    mcp_generate_module_docs,
    mcp_generate_api_docs,
    mcp_generate_toolcard,
    mcp_analyze_codebase,
    mcp_get_analysis_overview,
    mcp_strands_agent_analyze_codebase,
    mcp_strands_agent_generate_documentation
)


def main():
    # Create the main FastAPI app
    app = FastAPI(
        title="docsIT Server",
        description="Web UI, MCP Server, and Tool Server for documentation generation",
        version="1.0.0"
    )
    
    # Mount REST API endpoints from deployment.py at /api
    app.mount("/api", api_app)
    
    # Add redirect from root to API docs
    @app.get("/")
    async def root():
        return RedirectResponse(url="/api/docs")
    
    # Add a simple status endpoint to verify the server is working
    @app.get("/status")
    async def status():
        """Simple status endpoint to verify server is running."""
        return {
            "status": "running",
            "service": "docsIT Server",
            "version": "1.0.0",
            "endpoints": {
                "api_docs": "/api/docs",
                "mcp": "/mcp",
                "tools": "/tool/*",
                "status": "/status"
            }
        }
    
    # Add health check endpoint for Docker
    @app.get("/health")
    async def health():
        """Health check endpoint for Docker health checks."""
        return {
            "status": "healthy",
            "service": "docsIT Server",
            "timestamp": "2024-01-01T00:00:00Z"
        }
    
    # Add a simple tool info endpoint for GET requests
    @app.get("/tool")
    async def tool_info():
        """Provide information about available tool endpoints."""
        return {
            "tool_endpoints": "/tool/*",
            "description": "Direct access to docsIT functions",
            "available_tools": [
                "/tool/generate_documentation",
                "/tool/generate_module_docs", 
                "/tool/generate_api_docs",
                "/tool/generate_toolcard",
                "/tool/analyze_codebase",
                "/tool/get_analysis_overview",
                "/tool/strands_agent_analyze_codebase",
                "/tool/strands_agent_generate_documentation"
            ],
            "usage": "Send POST requests with appropriate parameters"
        }
    
    # Add a simple MCP info endpoint for GET requests
    @app.get("/mcp")
    async def mcp_info():
        """Provide information about the MCP endpoint."""
        return {
            "mcp_endpoint": "/mcp",
            "protocol": "JSON-RPC 2.0",
            "transport": "HTTP",
            "description": "Model Context Protocol endpoint for AI assistant integration",
            "usage": "Send POST requests with JSON-RPC 2.0 format",
            "example": {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/list",
                "params": {}
            }
        }
    
    # Create FastApiMCP instance - let it auto-discover tools from the app
    # This approach should work better than trying to manually specify operations
    mcp = FastApiMCP(api_app)
    
    # Mount the MCP operations to the main app using HTTP transport
    mcp.mount_http(app, mount_path="/mcp")
    
    # Simple tool endpoints that Cursor can call directly
    @app.post("/tool/generate_documentation")
    async def tool_generate_documentation(
        path: str = Query(..., description="Path to the codebase"),
        output_format: str = Query("markdown", description="Output format"),
        template: str = Query("detailed", description="Template to use"),
        include_private: bool = Query(False, description="Include private functions")
    ):
        """Generate documentation for the entire program."""
        return mcp_generate_documentation(path, output_format, template, include_private)
    
    @app.post("/tool/generate_module_docs")
    async def tool_generate_module_docs(
        module_name: str = Query(..., description="Name of the module")
    ):
        """Generate documentation for a specific module."""
        return mcp_generate_module_docs(module_name)
    
    @app.post("/tool/generate_api_docs")
    async def tool_generate_api_docs(
        endpoint: str = Query(..., description="API endpoint path")
    ):
        """Generate documentation for API endpoints."""
        return mcp_generate_api_docs(endpoint)
    
    @app.post("/tool/generate_toolcard")
    async def tool_generate_toolcard(
        function_path: str = Query(..., description="Path to the function"),
        include_examples: bool = Query(True, description="Include examples"),
        include_limitations: bool = Query(True, description="Include limitations")
    ):
        """Generate a toolcard from code."""
        return mcp_generate_toolcard(function_path, include_examples, include_limitations)
    
    @app.post("/tool/analyze_codebase")
    async def tool_analyze_codebase(
        path: str = Query(..., description="Path to analyze"),
        include_private: bool = Query(False, description="Include private functions"),
        parse_docstrings: bool = Query(True, description="Parse docstrings"),
        parse_type_hints: bool = Query(True, description="Parse type hints")
    ):
        """Analyze the structure of a codebase."""
        return mcp_analyze_codebase(path, include_private, parse_docstrings, parse_type_hints)
    
    @app.post("/tool/get_analysis_overview")
    async def tool_get_analysis_overview(
        path: str = Query(..., description="Path to analyze"),
        include_private: bool = Query(False, description="Include private functions")
    ):
        """Get an overview of codebase analysis."""
        return mcp_get_analysis_overview(path, include_private)
    
    @app.post("/tool/strands_agent_analyze_codebase")
    async def tool_strands_agent_analyze_codebase(
        path: str = Query(..., description="Path to analyze"),
        query: str = Query("", description="Query for analysis"),
        include_private: bool = Query(False, description="Include private functions")
    ):
        """Analyze codebase using Strands Agent for intelligent code understanding."""
        return mcp_strands_agent_analyze_codebase(path, query, include_private)
    
    @app.post("/tool/strands_agent_generate_documentation")
    async def tool_strands_agent_generate_documentation(
        path: str = Query(..., description="Path to analyze"),
        query: str = Query("", description="Query for documentation"),
        output_format: str = Query("markdown", description="Output format"),
        template: str = Query("detailed", description="Template to use")
    ):
        """Generate documentation using Strands Agent for intelligent content generation."""
        return mcp_strands_agent_generate_documentation(path, query, output_format, template)
    
    # Run the server with uvicorn
    port = int(os.environ.get('PORT', 8400))
    host = os.environ.get('HOST', '127.0.0.1')
    print(f"Starting docsIT Server on {host}:{port}")
    print(f"REST API available at: http://{host}:{port}/api")
    print(f"MCP endpoint available at: http://{host}:{port}/mcp")
    print(f"Tools available at: http://{host}:{port}/tool")
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()
