#!/usr/bin/env python3
"""
MCP Server Template - main.py
Server entry point that mounts the MCP server and runs the application

CUSTOMIZE THIS FILE FOR YOUR PROJECT:
1. Update server title and description
2. Modify port/host configuration if needed
3. Add custom startup messages
4. Customize HTTP tool endpoints if needed
"""

import os
import sys
from fastapi import FastAPI, Query
from fastapi.responses import RedirectResponse
from fastapi_mcp import FastApiMCP
import uvicorn
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Add the src directory to the path if needed
# CUSTOMIZE: Modify this path if your deployment.py is in a different location
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import your deployment app
# CUSTOMIZE: Change this import path if needed
try:
    from deployment import app as api_app
    logger.info("Successfully imported deployment app")
except ImportError as e:
    logger.error(f"Failed to import deployment app: {e}")
    logger.info("Trying direct import...")
    try:
        # Try importing from current directory
        sys.path.insert(0, os.path.dirname(__file__))
        from deployment import app as api_app
        logger.info("Successfully imported deployment app from current directory")
    except ImportError as e2:
        logger.error(f"Failed to import deployment app: {e2}")
        sys.exit(1)

def main():
    """Main server function."""
    
    # CUSTOMIZE: Update these values for your project
    server_title = "Your MCP Server"  # Change this to your project name
    server_description = "FastAPI + MCP Server for tool integration"  # Update description
    server_version = "1.0.0"  # Update version
    
    # Create the main FastAPI app
    app = FastAPI(
        title=server_title,
        description=server_description,
        version=server_version
    )
    
    # Mount your REST API endpoints
    app.mount("/api", api_app)
    logger.info("Mounted REST API at /api")
    
    # Add redirect from root to API docs
    @app.get("/")
    async def root():
        """Redirect root to API documentation."""
        return RedirectResponse(url="/api/docs")
    
    # ============================================================================
    # CUSTOMIZE: FastApiMCP Configuration
    # ============================================================================
    
    try:
        # Create FastApiMCP instance
        # This will auto-discover tools from the mounted app
        mcp = FastApiMCP(api_app)
        logger.info("FastApiMCP initialized successfully")
        
        # Mount the MCP operations to the main app using HTTP transport
        mcp.mount_http(app, mount_path="/mcp")
        logger.info("MCP operations mounted at /mcp")
        
        # Alternative: Explicitly specify operations (uncomment if needed)
        # mcp = FastApiMCP(
        #     api_app,
        #     include_operations=[
        #         "mcp_analyze_codebase",
        #         "mcp_generate_documentation",
        #         "mcp_get_codebase_overview"
        #     ]
        # )
        
    except Exception as e:
        logger.error(f"Failed to initialize FastApiMCP: {e}")
        logger.warning("MCP functionality will not be available")
        logger.info("HTTP tools will still work as fallback")
    
    # ============================================================================
    # CUSTOMIZE: HTTP Tool Endpoints (Optional but Recommended)
    # ============================================================================
    
    try:
        # Simple tool endpoints for direct HTTP access
        @app.post("/tool/analyze_codebase")
        async def tool_analyze_codebase(
            path: str = Query(..., description="Path to analyze"),
            include_private: bool = Query(False, description="Include private functions"),
            parse_docstrings: bool = Query(True, description="Parse docstrings"),
            parse_type_hints: bool = Query(True, description="Parse type hints")
        ):
            """Analyze codebase structure."""
            try:
                from deployment import mcp_analyze_codebase
                return mcp_analyze_codebase(path, include_private, parse_docstrings, parse_type_hints)
            except ImportError:
                return {"status": "error", "message": "Tool not available"}
        
        @app.post("/tool/generate_documentation")
        async def tool_generate_documentation(
            path: str = Query(..., description="Path to analyze"),
            output_format: str = Query("markdown", description="Output format"),
            template: str = Query("detailed", description="Template to use"),
            include_private: bool = Query(False, description="Include private functions")
        ):
            """Generate documentation."""
            try:
                from deployment import mcp_generate_documentation
                return mcp_generate_documentation(path, output_format, template, include_private)
            except ImportError:
                return {"status": "error", "message": "Tool not available"}
        
        @app.post("/tool/get_overview")
        async def tool_get_overview(
            path: str = Query(..., description="Path to analyze"),
            analysis_type: str = Query("overview", description="Analysis type"),
            include_private: bool = Query(False, description="Include private functions")
        ):
            """Get codebase overview."""
            try:
                from deployment import mcp_get_codebase_overview
                return mcp_get_codebase_overview(path, analysis_type, include_private)
            except ImportError:
                return {"status": "error", "message": "Tool not available"}
        
        logger.info("HTTP tool endpoints configured successfully")
        
    except Exception as e:
        logger.error(f"Failed to configure HTTP tool endpoints: {e}")
    
    # ============================================================================
    # CUSTOMIZE: Server Configuration
    # ============================================================================
    
    # Get configuration from environment variables
    port = int(os.environ.get('PORT', 8400))  # CUSTOMIZE: Change default port if needed
    host = os.environ.get('HOST', '127.0.0.1')  # CUSTOMIZE: Change default host if needed
    
    # CUSTOMIZE: Add your custom startup messages here
    print("=" * 60)
    print(f"🚀 Starting {server_title} v{server_version}")
    print("=" * 60)
    print(f"📍 Server: {host}:{port}")
    print(f"🌐 REST API: http://{host}:{port}/api")
    print(f"🔧 MCP Endpoint: http://{host}:{port}/mcp")
    print(f"🛠️  HTTP Tools: http://{host}:{port}/tool")
    print(f"📚 API Docs: http://{host}:{port}/api/docs")
    print(f"❤️  Health Check: http://{host}:{port}/api/health")
    print("=" * 60)
    
    # Log startup information
    logger.info(f"Starting {server_title} on {host}:{port}")
    logger.info(f"REST API available at: http://{host}:{port}/api")
    logger.info(f"MCP endpoint available at: http://{host}:{port}/mcp")
    logger.info(f"Tools available at: http://{host}:{port}/tool")
    
    # Run the server
    try:
        uvicorn.run(
            app, 
            host=host, 
            port=port,
            log_level="info"
        )
    except Exception as e:
        logger.error(f"Failed to start server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
