"""
Main entry point for the docsIT MCP server.

This module provides the FastAPI application and MCP server integration.
"""

from .deployment import app
from fastapi_mcp import FastApiMCP
import uvicorn
import os


def main():
    # Create FastApiMCP instance with the deployment app and specify operations
    mcp = FastApiMCP(app, include_operations=[
        "generate_documentation",
        "generate_module_docs", 
        "generate_api_docs",
        "generate_toolcard",
        "analyze_codebase",
        "get_analysis_overview",
        "list_mcp_tools",
        "strands_agent_analyze_codebase",
        "strands_agent_generate_documentation"
    ])
    
    # Mount the MCP operations using HTTP transport (recommended)
    # Try mounting without specifying the app again
    mcp.mount_http()
    
    # Get configuration from environment
    host = os.getenv("DOCSIT_HOST", "127.0.0.1")
    port = int(os.getenv("DOCSIT_PORT", "8400"))
    reload = os.getenv("DOCSIT_RELOAD", "false").lower() == "true"
    log_level = os.getenv("DOCSIT_LOG_LEVEL", "info")
    
    # Run the FastAPI server with uvicorn
    uvicorn.run(
        app, 
        host=host, 
        port=port,
        reload=reload,
        log_level=log_level,
        access_log=True
    )


if __name__ == "__main__":
    main()
