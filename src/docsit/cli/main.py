"""
Command-line interface for docsIT.

This module provides the CLI commands for documentation generation
and MCP server management.
"""

import click
import logging
from pathlib import Path

import uvicorn
from .phase6_commands import phase6
from .git_commands import git
from .playwright_commands import playwright


@click.group()
@click.version_option(version="0.1.0")
@click.option("--verbose", "-v", is_flag=True,
              help="Enable verbose logging")
def cli(verbose: bool) -> None:
    """docsIT - Python documentation generation tool with MCP server capabilities."""
    if verbose:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)


# Add command groups
cli.add_command(phase6)
cli.add_command(git)
cli.add_command(playwright)

# Add RMF commands
try:
    from .rmf_commands import rmf
    cli.add_command(rmf)
except ImportError:
    # RMF commands not available, skip silently
    pass


@cli.command()
@click.option("--host", default="127.0.0.1", help="Host to bind to")
@click.option("--port", default=8400, help="Port to bind to")
@click.option("--reload", is_flag=True, help="Enable auto-reload")
def serve(host: str, port: int, reload: bool) -> None:
    """Start the docsIT MCP server."""
    try:
        # Ensure logs directory exists
        Path("logs").mkdir(exist_ok=True)
        
        # Import the deployment module which contains the actual MCP server
        from ..mcp.deployment import app
        
        click.echo(f"Starting docsIT MCP server on {host}:{port}")
        click.echo(f"MCP endpoint: http://{host}:{port}/mcp")
        click.echo(f"API docs: http://{host}:{port}/docs")
        click.echo(f"REST API: http://{host}:{port}/api")
        click.echo(f"Tools: http://{host}:{port}/tool")
        
        uvicorn.run(
            app,
            host=host,
            port=port,
            reload=reload,
            log_level="info"
        )
        
    except Exception as e:
        click.echo(f"Error starting server: {e}", err=True)
        raise click.Abort()


@cli.command()
@click.argument("path", type=click.Path(exists=True, file_okay=False, 
                                       dir_okay=True))
@click.option("--output", "-o", default="docs", help="Output directory")
@click.option("--format", "-f", "output_format", 
              type=click.Choice(["markdown", "html"]), 
              default="markdown", help="Output format")
@click.option("--template", "-t", default="detailed", help="Template to use")
def generate(path: str, output: str, output_format: str, 
             template: str) -> None:
    """Generate documentation for a Python codebase."""
    try:
        # Import the actual function from deployment module
        from ..mcp.deployment import mcp_generate_documentation
        
        click.echo(f"Generating {output_format} documentation for {path}")
        click.echo(f"Using template: {template}")
        click.echo(f"Output directory: {output}")
        
        # Call the actual function
        result = mcp_generate_documentation(path, output_format, 
                                          template, False)
        
        if result.get("success"):
            click.echo("✅ Documentation generated successfully!")
            output_path = result.get('output_path', 'docs/')
            click.echo(f"📁 Output location: {output_path}")
        else:
            error_msg = result.get('error', 'Unknown error')
            click.echo(f"❌ Error generating documentation: {error_msg}", 
                      err=True)
            
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        raise click.Abort()


@cli.command()
@click.argument("path", type=click.Path(exists=True, file_okay=False, 
                                       dir_okay=True))
@click.option("--include-private", is_flag=True, 
              help="Include private functions/classes")
@click.option("--parse-docstrings", is_flag=True, default=True, 
              help="Parse docstrings")
@click.option("--parse-type-hints", is_flag=True, default=True, 
              help="Parse type hints")
def analyze(path: str, include_private: bool, parse_docstrings: bool, 
            parse_type_hints: bool) -> None:
    """Analyze the structure of a Python codebase."""
    try:
        # Import the actual function from deployment module
        from ..mcp.deployment import mcp_analyze_codebase
        
        click.echo(f"🔍 Analyzing codebase structure for {path}")
        click.echo(f"Include private: {include_private}")
        click.echo(f"Parse docstrings: {parse_docstrings}")
        click.echo(f"Parse type hints: {parse_type_hints}")
        
        # Call the actual function
        result = mcp_analyze_codebase(path, include_private, 
                                    parse_docstrings, parse_type_hints)
        
        if result.get("success"):
            click.echo("✅ Analysis completed successfully!")
            analysis_data = result.get("data", {})
            modules = analysis_data.get('total_modules', 0)
            functions = analysis_data.get('total_functions', 0)
            classes = analysis_data.get('total_classes', 0)
            click.echo(f"📊 Modules found: {modules}")
            click.echo(f"🔧 Functions found: {functions}")
            click.echo(f"🏗️  Classes found: {classes}")
        else:
            error_msg = result.get('error', 'Unknown error')
            click.echo(f"❌ Error analyzing codebase: {error_msg}", 
                      err=True)
            
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        raise click.Abort()


@cli.command()
@click.argument("module_name")
def generate_module_docs(module_name: str) -> None:
    """Generate documentation for a specific module."""
    try:
        # Import the actual function from deployment module
        from ..mcp.deployment import mcp_generate_module_docs
        
        click.echo(f"📚 Generating module documentation for: {module_name}")
        
        # Call the actual function
        result = mcp_generate_module_docs(module_name)
        
        if result.get("success"):
            click.echo("✅ Module documentation generated successfully!")
            output_path = result.get('output_path', 'docs/')
            click.echo(f"📁 Output: {output_path}")
        else:
            error_msg = result.get('error', 'Unknown error')
            click.echo(f"❌ Error generating module docs: {error_msg}", 
                      err=True)
            
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        raise click.Abort()


@cli.command()
@click.argument("endpoint")
def generate_api_docs(endpoint: str) -> None:
    """Generate documentation for API endpoints."""
    try:
        # Import the actual function from deployment module
        from ..mcp.deployment import mcp_generate_api_docs
        
        click.echo(f"🌐 Generating API documentation for: {endpoint}")
        
        # Call the actual function
        result = mcp_generate_api_docs(endpoint)
        
        if result.get("success"):
            click.echo("✅ API documentation generated successfully!")
            output_path = result.get('output_path', 'docs/')
            click.echo(f"📁 Output: {output_path}")
        else:
            error_msg = result.get('error', 'Unknown error')
            click.echo(f"❌ Error generating API docs: {error_msg}", 
                      err=True)
            
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        raise click.Abort()


@cli.command()
@click.argument("function_path")
@click.option("--include-examples", is_flag=True, default=True, 
              help="Include examples")
@click.option("--include-limitations", is_flag=True, default=True, 
              help="Include limitations")
def generate_toolcard(function_path: str, include_examples: bool, 
                     include_limitations: bool) -> None:
    """Generate a toolcard from code."""
    try:
        # Import the actual function from deployment module
        from ..mcp.deployment import mcp_generate_toolcard
        
        click.echo(f"🃏 Generating toolcard for: {function_path}")
        click.echo(f"Include examples: {include_examples}")
        click.echo(f"Include limitations: {include_limitations}")
        
        # Call the actual function
        result = mcp_generate_toolcard(function_path, include_examples, 
                                     include_limitations)
        
        if result.get("success"):
            click.echo("✅ Toolcard generated successfully!")
            output_path = result.get('output_path', 'docs/')
            click.echo(f"📁 Output: {output_path}")
        else:
            error_msg = result.get('error', 'Unknown error')
            click.echo(f"❌ Error generating toolcard: {error_msg}", 
                      err=True)
            
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        raise click.Abort()


if __name__ == "__main__":
    cli()
