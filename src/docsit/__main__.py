"""
Main entry point for docsIT.

This module provides the command-line interface and server startup.
"""

import logging
import os
import sys
from pathlib import Path

import click

from .mcp.deployment import app

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

@click.group()
@click.version_option(version="1.0.0")
def cli():
    """docsIT - Documentation Generation Tool with MCP Integration"""
    pass

# Register MCP integration commands
try:
    from .cli.mcp_commands import register_mcp_commands
    register_mcp_commands(cli)
    logger.info("MCP integration commands registered successfully")
except ImportError as e:
    logger.warning(f"Could not register MCP integration commands: {e}")
    logger.info("MCP integration commands will not be available")

# Register intelligence commands
try:
    from .cli.intelligence_commands import register_intelligence_commands
    register_intelligence_commands(cli)
    logger.info("Intelligence commands registered successfully")
except ImportError as e:
    logger.warning(f"Could not register intelligence commands: {e}")
    logger.info("Intelligence commands will not be available")

# Register ML commands
try:
    from .cli.ml_commands import ml
    cli.add_command(ml)
    logger.info("ML commands registered successfully")
except ImportError as e:
    logger.warning(f"Could not register ML commands: {e}")
    logger.info("ML commands will not be available")

# Register Analytics commands
try:
    from .cli.analytics_commands import analytics
    cli.add_command(analytics)
    logger.info("Analytics commands registered successfully")
except ImportError as e:
    logger.warning(f"Could not register Analytics commands: {e}")
    logger.info("Analytics commands will not be available")

# Register Collaboration commands
try:
    from .cli.collaboration import collaboration
    cli.add_command(collaboration)
    logger.info("Collaboration commands registered successfully")
except ImportError as e:
    logger.warning(f"Could not register Collaboration commands: {e}")
    logger.info("Collaboration commands will not be available")

# Register Integration commands
try:
    from .cli.integrations import integrations
    cli.add_command(integrations)
    logger.info("Integration commands registered successfully")
except ImportError as e:
    logger.warning(f"Could not register Integration commands: {e}")
    logger.info("Integration commands will not be available")

# Register RMF commands
try:
    from .cli.rmf_commands import rmf
    cli.add_command(rmf)
    logger.info("RMF commands registered successfully")
except ImportError as e:
    logger.warning(f"Could not register RMF commands: {e}")
    logger.info("RMF commands will not be available")

@cli.command()
@click.option("--host", default="127.0.0.1", help="Host to bind to")
@click.option("--port", default=8400, help="Port to bind to")
@click.option("--reload", is_flag=True, help="Enable auto-reload")
@click.option("--log-level", default="info", help="Log level")
def serve(host: str, port: int, reload: bool, log_level: str):
    """Start the docsIT MCP server."""
    try:
        import uvicorn
        
        # Set environment variables
        os.environ["DOCSIT_HOST"] = host
        os.environ["DOCSIT_PORT"] = str(port)
        os.environ["DOCSIT_RELOAD"] = str(reload).lower()
        os.environ["DOCSIT_LOG_LEVEL"] = log_level
        
        # Create the application
        # app = create_app() # This line is removed as per the edit hint
        
        logger.info(f"Starting docsIT MCP Server on {host}:{port}")
        logger.info(f"Reload mode: {reload}")
        logger.info(f"Log level: {log_level}")
        logger.info("MCP tools available at /mcp")
        logger.info("API documentation available at /docs")
        logger.info("Health check available at /health")
        
        # Run the server
        uvicorn.run(
            app, # Changed from create_app() to app
            host=host,
            port=port,
            reload=reload,
            log_level=log_level,
            access_log=True
        )
        
    except ImportError:
        logger.error("uvicorn not installed. Please install with: uv sync")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Failed to start server: {e}")
        sys.exit(1)

@cli.command()
@click.argument("path", type=click.Path(exists=True, file_okay=False, dir_okay=True))
@click.option("--output", "-o", default="docs", help="Output directory")
@click.option("--template", "-t", default="detailed", help="Template to use")
@click.option("--format", "-f", default="markdown", help="Output format")
@click.option("--include-private", is_flag=True, help="Include private functions/classes")
def generate(path: str, output: str, template: str, format: str, include_private: bool):
    """Generate documentation for a codebase."""
    try:
        from .core import DocumentationGenerator
        
        logger.info(f"Generating documentation for: {path}")
        
        # Initialize generator with configuration
        config = {
            'output_dir': output,
            'include_private': include_private
        }
        generator = DocumentationGenerator(config)
        
        # Generate documentation
        result = generator.generate_documentation(
            path=path,
            template=template,
            output_format=format
        )
        
        if 'error' in result:
            logger.error(f"Failed to generate documentation: {result['error']}")
            sys.exit(1)
        
        logger.info(f"Documentation generated successfully in: {result.get('output_dir')}")
        logger.info(f"Total modules: {result.get('total_modules', 0)}")
        
    except Exception as e:
        logger.error(f"Failed to generate documentation: {e}")
        sys.exit(1)

@cli.command()
@click.argument("function_path")
@click.option("--output", "-o", default="docs/toolcards", help="Output directory")
@click.option("--include-examples", is_flag=True, default=True, help="Include examples")
@click.option("--include-limitations", is_flag=True, default=True, help="Include limitations")
def toolcard(function_path: str, output: str, include_examples: bool, include_limitations: bool):
    """Generate a toolcard for a function."""
    try:
        from .core import ToolcardGenerator
        
        logger.info(f"Generating toolcard for: {function_path}")
        
        # Initialize generator with configuration
        config = {'output_dir': output}
        generator = ToolcardGenerator(config)
        
        # Generate toolcard
        result = generator.generate_toolcard(
            function_path=function_path,
            include_examples=include_examples,
            include_limitations=include_limitations
        )
        
        if 'error' in result:
            logger.error(f"Failed to generate toolcard: {result['error']}")
            sys.exit(1)
        
        logger.info(f"Toolcard generated successfully: {result.get('output_path')}")
        
    except Exception as e:
        logger.error(f"Failed to generate toolcard: {e}")
        sys.exit(1)

@cli.command()
@click.argument("path", type=click.Path(exists=True, file_okay=False, dir_okay=True))
@click.option("--include-private", is_flag=True, help="Include private functions/classes")
@click.option("--parse-docstrings", is_flag=True, default=True, help="Parse docstrings")
@click.option("--parse-type-hints", is_flag=True, default=True, help="Parse type hints")
def analyze(path: str, include_private: bool, parse_docstrings: bool, parse_type_hints: bool):
    """Analyze a codebase structure."""
    try:
        from .core import CodeAnalyzer
        
        logger.info(f"Analyzing codebase at: {path}")
        
        # Initialize analyzer with configuration
        config = {
            'include_private': include_private,
            'parse_docstrings': parse_docstrings,
            'parse_type_hints': parse_type_hints
        }
        analyzer = CodeAnalyzer(config)
        
        # Analyze the codebase
        result = analyzer.analyze_path(path)
        
        if 'error' in result:
            logger.error(f"Failed to analyze codebase: {result['error']}")
            sys.exit(1)
        
        summary = result.get('summary', {})
        logger.info("Analysis completed successfully:")
        logger.info(f"  Total modules: {summary.get('total_modules', 0)}")
        logger.info(f"  Total functions: {summary.get('total_functions', 0)}")
        logger.info(f"  Total classes: {summary.get('total_classes', 0)}")
        logger.info(f"  Total imports: {summary.get('total_imports', 0)}")
        
    except Exception as e:
        logger.error(f"Failed to analyze codebase: {e}")
        sys.exit(1)

@cli.command()
def info():
    """Show docsIT information."""
    click.echo("docsIT - Documentation Generation Tool with MCP Integration")
    click.echo("Version: 1.0.0")
    click.echo("")
    click.echo("Features:")
    click.echo("  • Python code analysis using AST")
    click.echo("  • Markdown and HTML documentation generation")
    click.echo("  • Toolcard generation for functions")
    click.echo("  • MCP server integration")
    click.echo("  • GitLab integration support")
    click.echo("  • Ollama AI integration")
    click.echo("  • Team collaboration and project management")
    click.echo("  • External system integrations (CI/CD, project management)")
    click.echo("")
    click.echo("Commands:")
    click.echo("  serve     - Start the MCP server")
    click.echo("  generate  - Generate documentation")
    click.echo("  toolcard  - Generate toolcards")
    click.echo("  analyze   - Analyze codebase structure")
    click.echo("  collaboration - Team collaboration features")
    click.echo("  integrations - External system integrations")
    click.echo("  info      - Show this information")

if __name__ == "__main__":
    cli()
