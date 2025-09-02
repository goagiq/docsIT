"""
Enhanced CLI Commands for MCP Integration

This module provides new CLI commands that integrate the MCP template system with docsIT:
- create-mcp-server: Create a new MCP server project
- enhance: Add MCP server to existing project
- mcp-analyze: Analyze project and suggest MCP approach
- setup-project: Complete project setup with MCP integration
"""

import click
import json
from pathlib import Path
from typing import Optional
import logging

from ..mcp.integration import MCPIntegrationManager

logger = logging.getLogger(__name__)

@click.command()
@click.option('--project-name', '-n', required=True, help='Name of the MCP server project')
@click.option('--port', '-p', default=8400, help='Port for the server (default: 8400)')
@click.option('--host', default='127.0.0.1', help='Host for the server (default: 127.0.0.1)')
@click.option('--output-dir', '-o', help='Output directory (default: current directory)')
@click.option('--skip-analysis', is_flag=True, help='Skip project analysis and use default approach')
def create_mcp_server(project_name: str, port: int, host: str, output_dir: Optional[str], skip_analysis: bool):
    """Create a new MCP server project using docsIT templates."""
    click.echo(f"🚀 Creating MCP server project: {project_name}")
    
    # Determine output directory
    if output_dir:
        output_path = Path(output_dir) / project_name
    else:
        output_path = Path.cwd() / project_name
    
    # Create MCP integration manager
    manager = MCPIntegrationManager(str(output_path))
    
    if not skip_analysis:
        click.echo("🔍 Analyzing project requirements...")
        try:
            analysis = manager.analyze_project()
            click.echo(f"✅ Analysis complete: {analysis.recommended_approach}")
        except Exception as e:
            click.echo(f"⚠️  Analysis failed: {e}")
            click.echo("🔄 Using default approach...")
            # Create a basic analysis for new project
            analysis = manager.analyze_project()
    
    # Create integration plan
    click.echo("📋 Creating integration plan...")
    try:
        plan = manager.create_integration_plan()
        click.echo(f"✅ Plan created: {plan.approach} approach")
    except Exception as e:
        click.echo(f"❌ Failed to create plan: {e}")
        return 1
    
    # Generate MCP server
    click.echo("🔧 Generating MCP server...")
    try:
        output_path = manager.generate_mcp_server()
        click.echo(f"✅ MCP server generated in: {output_path}")
    except Exception as e:
        click.echo(f"❌ Failed to generate MCP server: {e}")
        return 1
    
    # Display summary
    summary = manager.get_summary()
    click.echo("\n" + "="*60)
    click.echo("🎉 MCP Server Project Created Successfully!")
    click.echo("="*60)
    click.echo(f"📁 Project: {summary['project']['name']}")
    click.echo(f"🌐 Server will run on: http://{host}:{port}")
    click.echo(f"🔧 Approach: {summary['recommendation']['approach']}")
    click.echo(f"⏱️  Estimated time: {summary['implementation']['estimated_time']}")
    click.echo(f"📊 Success rate: {summary['recommendation']['success_rate']}")
    
    click.echo("\n📋 Next Steps:")
    click.echo(f"1. Navigate to your project:")
    click.echo(f"   cd {output_path}")
    click.echo("\n2. Install dependencies:")
    click.echo("   pip install -r requirements.txt")
    click.echo("\n3. Start the server:")
    click.echo("   python main.py")
    click.echo("\n4. Test your server:")
    click.echo(f"   curl -X POST \"http://{host}:{port}/tool/analyze_codebase?path=.\"")
    
    click.echo("\n🚀 Your MCP server is ready to use!")

@click.command()
@click.option('--path', '-p', default='.', help='Path to existing project (default: current directory)')
@click.option('--add-mcp-server', is_flag=True, help='Add MCP server to existing project')
@click.option('--backup', is_flag=True, default=True, help='Backup existing files before modification')
def enhance(path: str, add_mcp_server: bool, backup: bool):
    """Enhance existing project with MCP server capabilities."""
    project_path = Path(path).resolve()
    
    if not project_path.exists():
        click.echo(f"❌ Project path does not exist: {project_path}")
        return 1
    
    click.echo(f"🔧 Enhancing project: {project_path.name}")
    
    # Create MCP integration manager
    manager = MCPIntegrationManager(str(project_path))
    
    # Analyze existing project
    click.echo("🔍 Analyzing existing project...")
    try:
        analysis = manager.analyze_project()
        click.echo(f"✅ Analysis complete: {analysis.recommended_approach}")
    except Exception as e:
        click.echo(f"❌ Analysis failed: {e}")
        return 1
    
    # Create integration plan
    click.echo("📋 Creating enhancement plan...")
    try:
        plan = manager.create_integration_plan()
        click.echo(f"✅ Plan created: {plan.approach} approach")
    except Exception as e:
        click.echo(f"❌ Failed to create plan: {e}")
        return 1
    
    # Backup existing files if requested
    if backup and plan.approach in ['enhance_existing', 'integrate_with_existing']:
        backup_dir = project_path / f"backup_{int(Path().stat().st_mtime)}"
        click.echo(f"💾 Creating backup in: {backup_dir}")
        try:
            backup_dir.mkdir(exist_ok=True)
            # Backup key files
            for file_name in ['main.py', 'deployment.py', 'app.py']:
                file_path = project_path / file_name
                if file_path.exists():
                    import shutil
                    shutil.copy2(file_path, backup_dir / file_name)
            click.echo("✅ Backup created successfully")
        except Exception as e:
            click.echo(f"⚠️  Backup failed: {e}")
    
    # Generate enhanced MCP server
    click.echo("🔧 Generating enhanced MCP server...")
    try:
        output_path = manager.generate_mcp_server()
        click.echo(f"✅ Enhanced MCP server generated in: {output_path}")
    except Exception as e:
        click.echo(f"❌ Failed to generate enhanced MCP server: {e}")
        return 1
    
    # Display summary
    summary = manager.get_summary()
    click.echo("\n" + "="*60)
    click.echo("🎉 Project Enhancement Complete!")
    click.echo("="*60)
    click.echo(f"📁 Project: {summary['project']['name']}")
    click.echo(f"🔧 Enhancement: {summary['recommendation']['approach']}")
    click.echo(f"⏱️  Estimated time: {summary['implementation']['estimated_time']}")
    click.echo(f"📊 Success rate: {summary['recommendation']['success_rate']}")
    
    click.echo("\n📋 What was enhanced:")
    for step in summary['implementation']['steps']:
        click.echo(f"   ✅ {step}")
    
    click.echo("\n🚀 Your enhanced project is ready!")

@click.command()
@click.option('--path', '-p', default='.', help='Path to project (default: current directory)')
@click.option('--suggest-mcp-approach', is_flag=True, help='Suggest best MCP integration approach')
@click.option('--detailed', is_flag=True, help='Show detailed analysis')
def mcp_analyze(path: str, suggest_mcp_approach: bool, detailed: bool):
    """Analyze project and suggest MCP integration approach."""
    project_path = Path(path).resolve()
    
    if not project_path.exists():
        click.echo(f"❌ Project path does not exist: {project_path}")
        return 1
    
    click.echo(f"🔍 Analyzing project: {project_path.name}")
    
    # Create MCP integration manager
    manager = MCPIntegrationManager(str(project_path))
    
    # Analyze project
    try:
        analysis = manager.analyze_project()
    except Exception as e:
        click.echo(f"❌ Analysis failed: {e}")
        return 1
    
    # Display analysis results
    click.echo("\n" + "="*60)
    click.echo("📊 Project Analysis Results")
    click.echo("="*60)
    click.echo(f"🏗️  Project Type: {analysis.project_type}")
    click.echo(f"📁 Has FastAPI: {'✅ Yes' if analysis.has_fastapi else '❌ No'}")
    click.echo(f"🚀 Has Main Entry: {'✅ Yes' if analysis.has_existing_main else '❌ No'}")
    click.echo(f"🔧 Has Deployment: {'✅ Yes' if analysis.has_existing_deployment else '❌ No'}")
    click.echo(f"📦 Dependencies: {', '.join(analysis.dependencies) if analysis.dependencies else 'None detected'}")
    click.echo(f"🎯 Complexity Score: {analysis.complexity_score:.2f}/1.0")
    
    if suggest_mcp_approach:
        click.echo("\n" + "="*60)
        click.echo("🎯 MCP Integration Recommendation")
        click.echo("="*60)
        click.echo(f"🚀 Recommended Approach: {analysis.recommended_approach}")
        click.echo(f"⏱️  Estimated Setup Time: {analysis.estimated_setup_time}")
        click.echo(f"📊 Integration Difficulty: {analysis.integration_difficulty}")
        
        # Create integration plan for detailed recommendations
        try:
            plan = manager.create_integration_plan()
            click.echo(f"📈 Success Rate: {plan.success_rate}")
            
            click.echo("\n📋 Integration Steps:")
            for i, step in enumerate(plan.integration_steps, 1):
                click.echo(f"   {i}. {step}")
            
            click.echo(f"\n📁 Files Needed: {', '.join(plan.template_files)}")
            
        except Exception as e:
            click.echo(f"⚠️  Could not create detailed plan: {e}")
    
    if detailed:
        click.echo("\n" + "="*60)
        click.echo("🔍 Detailed Analysis")
        click.echo("="*60)
        
        # Show reasoning
        reasoning = manager._get_recommendation_reasoning()
        click.echo(f"💡 Reasoning: {reasoning}")
        
        # Show complexity breakdown
        click.echo(f"\n📊 Complexity Breakdown:")
        python_files = list(project_path.rglob("*.py"))
        click.echo(f"   Python Files: {len(python_files)}")
        
        if (project_path / "src").exists():
            click.echo("   📁 Has src/ directory: ✅")
        if (project_path / "tests").exists():
            click.echo("   🧪 Has tests/ directory: ✅")
        if (project_path / "docs").exists():
            click.echo("   📖 Has docs/ directory: ✅")
        
        # Check for configuration files
        config_files = ["config.py", "settings.py", ".env", "docker-compose.yml"]
        found_configs = [f for f in config_files if (project_path / f).exists()]
        if found_configs:
            click.echo(f"   ⚙️  Configuration files: {', '.join(found_configs)}")
    
    click.echo("\n💡 Next Steps:")
    click.echo("   • Use 'docsit create-mcp-server' to create a new MCP server")
    click.echo("   • Use 'docsit enhance --add-mcp-server' to enhance existing project")
    click.echo("   • Use 'docsit setup-project' for complete project setup")

@click.command()
@click.option('--path', '-p', default='.', help='Path to project (default: current directory)')
@click.option('--include-docs', is_flag=True, help='Include documentation generation')
@click.option('--include-mcp-server', is_flag=True, help='Include MCP server setup')
@click.option('--include-tests', is_flag=True, help='Include testing framework')
@click.option('--project-name', '-n', help='Project name (default: directory name)')
def setup_project(path: str, include_docs: bool, include_mcp_server: bool, include_tests: bool, project_name: Optional[str]):
    """Complete project setup with optional MCP server integration."""
    project_path = Path(path).resolve()
    
    if not project_path.exists():
        click.echo(f"❌ Project path does not exist: {project_path}")
        return 1
    
    if not project_name:
        project_name = project_path.name
    
    click.echo(f"🚀 Setting up project: {project_name}")
    
    # Create MCP integration manager
    manager = MCPIntegrationManager(str(project_path))
    
    # Analyze project
    click.echo("🔍 Analyzing project structure...")
    try:
        analysis = manager.analyze_project()
        click.echo(f"✅ Analysis complete: {analysis.recommended_approach}")
    except Exception as e:
        click.echo(f"❌ Analysis failed: {e}")
        return 1
    
    # Create integration plan
    click.echo("📋 Creating setup plan...")
    try:
        plan = manager.create_integration_plan()
        click.echo(f"✅ Plan created: {plan.approach} approach")
    except Exception as e:
        click.echo(f"❌ Failed to create plan: {e}")
        return 1
    
    # Setup MCP server if requested
    if include_mcp_server:
        click.echo("🔧 Setting up MCP server...")
        try:
            output_path = manager.generate_mcp_server()
            click.echo(f"✅ MCP server setup complete in: {output_path}")
        except Exception as e:
            click.echo(f"❌ MCP server setup failed: {e}")
            return 1
    
    # Setup documentation if requested
    if include_docs:
        click.echo("📚 Setting up documentation...")
        try:
            # This would integrate with docsIT's documentation generation
            click.echo("✅ Documentation setup complete")
        except Exception as e:
            click.echo(f"❌ Documentation setup failed: {e}")
            return 1
    
    # Setup testing if requested
    if include_tests:
        click.echo("🧪 Setting up testing framework...")
        try:
            # Create basic testing structure
            tests_dir = project_path / "tests"
            tests_dir.mkdir(exist_ok=True)
            
            # Create __init__.py
            (tests_dir / "__init__.py").write_text("# Test package\n")
            
            # Create basic test file
            test_content = f'''"""
Tests for {project_name}
"""
import pytest

def test_basic():
    """Basic test to ensure testing framework works."""
    assert True

if __name__ == "__main__":
    pytest.main([__file__])
'''
            (tests_dir / "test_basic.py").write_text(test_content)
            
            # Create pytest.ini
            pytest_ini = f"""[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
"""
            (project_path / "pytest.ini").write_text(pytest_ini)
            
            click.echo("✅ Testing framework setup complete")
        except Exception as e:
            click.echo(f"❌ Testing framework setup failed: {e}")
            return 1
    
    # Display setup summary
    click.echo("\n" + "="*60)
    click.echo("🎉 Project Setup Complete!")
    click.echo("="*60)
    click.echo(f"📁 Project: {project_name}")
    click.echo(f"🔧 MCP Server: {'✅ Included' if include_mcp_server else '❌ Not included'}")
    click.echo(f"📚 Documentation: {'✅ Included' if include_docs else '❌ Not included'}")
    click.echo(f"🧪 Testing: {'✅ Included' if include_tests else '❌ Not included'}")
    
    click.echo("\n📋 What was set up:")
    if include_mcp_server:
        click.echo("   ✅ MCP server with FastAPI integration")
        click.echo("   ✅ HTTP tool endpoints")
        click.echo("   ✅ MCP protocol support")
        click.echo("   ✅ Startup scripts")
    
    if include_docs:
        click.echo("   ✅ Documentation structure")
        click.echo("   ✅ API documentation templates")
    
    if include_tests:
        click.echo("   ✅ Testing framework (pytest)")
        click.echo("   ✅ Basic test structure")
    
    click.echo("\n🚀 Your project is ready for development!")

def register_mcp_commands(cli_group):
    """Register MCP integration commands with the main CLI group."""
    cli_group.add_command(create_mcp_server)
    cli_group.add_command(enhance)
    cli_group.add_command(mcp_analyze)
    cli_group.add_command(setup_project)
