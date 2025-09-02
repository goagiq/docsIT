"""
CLI Commands for External System Integrations

Provides command-line interface for managing CI/CD, project management,
and external API integrations.
"""

import click
import json
from typing import Dict, Any
from pathlib import Path

from ..integrations import IntegrationManager
from ..integrations.base import IntegrationConfig


@click.group()
def integrations():
    """Manage external system integrations."""
    pass


@integrations.command()
@click.option("--name", required=True, help="Integration name")
@click.option("--type", "integration_type", required=True, 
              type=click.Choice(["github_actions", "gitlab_ci", "jenkins", "azure_devops", 
                                "jira", "trello", "asana", "slack", "external_api"]),
              help="Integration type")
@click.option("--api-key", required=True, help="API key or token")
@click.option("--base-url", help="Base URL for the service")
@click.option("--timeout", default=30, help="Request timeout in seconds")
@click.option("--webhook-url", help="Webhook endpoint URL")
@click.option("--webhook-secret", help="Webhook secret for validation")
@click.option("--rate-limit", type=int, help="Rate limit per minute")
def add(name, integration_type, api_key, base_url, timeout, webhook_url, webhook_secret, rate_limit):
    """Add a new external system integration."""
    try:
        manager = IntegrationManager()
        
        config_kwargs = {
            "api_key": api_key,
            "timeout": timeout
        }
        
        if base_url:
            config_kwargs["base_url"] = base_url
        if webhook_url:
            config_kwargs["webhook_url"] = webhook_url
        if webhook_secret:
            config_kwargs["webhook_secret"] = webhook_secret
        if rate_limit:
            config_kwargs["rate_limit"] = rate_limit
        
        if manager.add_integration(name, integration_type, **config_kwargs):
            click.echo(f"✅ Integration '{name}' added successfully")
        else:
            click.echo(f"❌ Failed to add integration '{name}'")
            
    except Exception as e:
        click.echo(f"❌ Error: {e}")


@integrations.command()
@click.option("--name", required=True, help="Integration name")
def remove(name):
    """Remove an external system integration."""
    try:
        manager = IntegrationManager()
        
        if manager.remove_integration(name):
            click.echo(f"✅ Integration '{name}' removed successfully")
        else:
            click.echo(f"❌ Failed to remove integration '{name}'")
            
    except Exception as e:
        click.echo(f"❌ Error: {e}")


@integrations.command()
def list():
    """List all external system integrations."""
    try:
        manager = IntegrationManager()
        integrations = manager.list_integrations()
        
        if not integrations:
            click.echo("No integrations configured")
            return
        
        click.echo("📋 External System Integrations:")
        click.echo("=" * 50)
        
        for name in integrations:
            status = manager.get_integration_status(name)
            if status:
                status_icon = "🟢" if status.get("status") == "connected" else "🔴"
                click.echo(f"{status_icon} {name}: {status.get('status', 'unknown')}")
            else:
                click.echo(f"⚪ {name}: status unknown")
                
    except Exception as e:
        click.echo(f"❌ Error: {e}")


@integrations.command()
@click.option("--name", help="Test specific integration (omit to test all)")
def test(name):
    """Test connection to external system integrations."""
    try:
        manager = IntegrationManager()
        
        if name:
            # Test specific integration
            if manager.test_integration(name):
                click.echo(f"✅ Integration '{name}' connection successful")
            else:
                click.echo(f"❌ Integration '{name}' connection failed")
        else:
            # Test all integrations
            results = manager.test_all_integrations()
            
            if not results:
                click.echo("No integrations to test")
                return
            
            click.echo("🧪 Testing Integration Connections:")
            click.echo("=" * 40)
            
            for integration_name, success in results.items():
                status_icon = "✅" if success else "❌"
                status_text = "connected" if success else "failed"
                click.echo(f"{status_icon} {integration_name}: {status_text}")
                
    except Exception as e:
        click.echo(f"❌ Error: {e}")


@integrations.command()
@click.option("--name", help="Get status of specific integration (omit for all)")
@click.option("--format", "output_format", default="text", 
              type=click.Choice(["text", "json"]), help="Output format")
def status(name, output_format):
    """Get status of external system integrations."""
    try:
        manager = IntegrationManager()
        
        if name:
            # Get specific integration status
            status_data = manager.get_integration_status(name)
            if status_data:
                if output_format == "json":
                    click.echo(json.dumps(status_data, indent=2))
                else:
                    click.echo(f"📊 Status for '{name}':")
                    click.echo(f"  Status: {status_data.get('status', 'unknown')}")
                    click.echo(f"  Type: {status_data.get('integration', 'unknown')}")
                    click.echo(f"  Timestamp: {status_data.get('timestamp', 'unknown')}")
            else:
                click.echo(f"❌ Integration '{name}' not found")
        else:
            # Get all integration statuses
            statuses = manager.get_all_statuses()
            
            if not statuses:
                click.echo("No integrations configured")
                return
            
            if output_format == "json":
                click.echo(json.dumps(statuses, indent=2))
            else:
                click.echo("📊 Integration Statuses:")
                click.echo("=" * 30)
                
                for integration_name, status_data in statuses.items():
                    status_icon = "🟢" if status_data.get("status") == "connected" else "🔴"
                    click.echo(f"{status_icon} {integration_name}")
                    click.echo(f"    Status: {status_data.get('status', 'unknown')}")
                    click.echo(f"    Type: {status_data.get('integration', 'unknown')}")
                    click.echo()
                    
    except Exception as e:
        click.echo(f"❌ Error: {e}")


@integrations.command()
@click.option("--name", required=True, help="Integration name")
def enable(name):
    """Enable an external system integration."""
    try:
        manager = IntegrationManager()
        
        if manager.enable_integration(name):
            click.echo(f"✅ Integration '{name}' enabled successfully")
        else:
            click.echo(f"❌ Failed to enable integration '{name}'")
            
    except Exception as e:
        click.echo(f"❌ Error: {e}")


@integrations.command()
@click.option("--name", required=True, help="Integration name")
def disable(name):
    """Disable an external system integration."""
    try:
        manager = IntegrationManager()
        
        if manager.disable_integration(name):
            click.echo(f"✅ Integration '{name}' disabled successfully")
        else:
            click.echo(f"❌ Failed to disable integration '{name}'")
            
    except Exception as e:
        click.echo(f"❌ Error: {e}")


@integrations.command()
@click.option("--name", required=True, help="Integration name")
@click.option("--api-key", help="New API key")
@click.option("--base-url", help="New base URL")
@click.option("--timeout", type=int, help="New timeout value")
@click.option("--webhook-url", help="New webhook URL")
@click.option("--webhook-secret", help="New webhook secret")
@click.option("--rate-limit", type=int, help="New rate limit")
def update(name, api_key, base_url, timeout, webhook_url, webhook_secret, rate_limit):
    """Update configuration for an external system integration."""
    try:
        manager = IntegrationManager()
        
        update_kwargs = {}
        if api_key:
            update_kwargs["api_key"] = api_key
        if base_url:
            update_kwargs["base_url"] = base_url
        if timeout:
            update_kwargs["timeout"] = timeout
        if webhook_url:
            update_kwargs["webhook_url"] = webhook_url
        if webhook_secret:
            update_kwargs["webhook_secret"] = webhook_secret
        if rate_limit:
            update_kwargs["rate_limit"] = rate_limit
        
        if not update_kwargs:
            click.echo("❌ No configuration values provided to update")
            return
        
        if manager.update_integration_config(name, **update_kwargs):
            click.echo(f"✅ Integration '{name}' configuration updated successfully")
        else:
            click.echo(f"❌ Failed to update integration '{name}' configuration")
            
    except Exception as e:
        click.echo(f"❌ Error: {e}")


@integrations.command()
@click.option("--format", "output_format", default="text", 
              type=click.Choice(["text", "json"]), help="Output format")
def summary(output_format):
    """Get summary of all external system integrations."""
    try:
        manager = IntegrationManager()
        summary_data = manager.get_integration_summary()
        
        if output_format == "json":
            click.echo(json.dumps(summary_data, indent=2))
        else:
            click.echo("📈 Integration Summary:")
            click.echo("=" * 25)
            click.echo(f"Total Integrations: {summary_data['total_integrations']}")
            click.echo(f"Enabled: {summary_data['enabled_integrations']}")
            click.echo(f"Disabled: {summary_data['disabled_integrations']}")
            click.echo(f"CI/CD Integrations: {summary_data['ci_cd_integrations']}")
            click.echo(f"Project Management: {summary_data['project_mgmt_integrations']}")
            click.echo(f"External API: {'Available' if summary_data['external_api_available'] else 'Not Available'}")
            click.echo(f"Last Updated: {summary_data['last_updated']}")
            
            if summary_data.get('status_breakdown'):
                click.echo("\nStatus Breakdown:")
                for status, count in summary_data['status_breakdown'].items():
                    click.echo(f"  {status}: {count}")
                    
    except Exception as e:
        click.echo(f"❌ Error: {e}")


# CI/CD specific commands
@integrations.group()
def cicd():
    """Manage CI/CD integrations."""
    pass


@cicd.command()
@click.option("--name", required=True, help="Integration name")
@click.option("--repo", help="Repository name (GitHub) or project ID (GitLab)")
def workflows(name, repo):
    """Get workflows/pipelines for a CI/CD integration."""
    try:
        manager = IntegrationManager()
        cicd_manager = manager.get_ci_cd_manager()
        integration = cicd_manager.get_integration(name)
        
        if not integration:
            click.echo(f"❌ CI/CD integration '{name}' not found")
            return
        
        if not repo:
            click.echo("❌ Repository/project identifier required")
            return
        
        # Get workflows based on integration type
        if hasattr(integration, 'get_workflows'):
            workflows = integration.get_workflows(repo)
            if workflows:
                click.echo(f"📋 Workflows for {repo}:")
                for workflow in workflows:
                    click.echo(f"  - {workflow.get('name', 'Unknown')} (ID: {workflow.get('id', 'Unknown')})")
            else:
                click.echo(f"No workflows found for {repo}")
        elif hasattr(integration, 'get_pipelines'):
            pipelines = integration.get_pipelines(repo)
            if pipelines:
                click.echo(f"📋 Pipelines for {repo}:")
                for pipeline in pipelines:
                    click.echo(f"  - {pipeline.get('name', 'Unknown')} (ID: {pipeline.get('id', 'Unknown')})")
            else:
                click.echo(f"No pipelines found for {repo}")
        else:
            click.echo(f"❌ Integration '{name}' doesn't support workflow/pipeline listing")
            
    except Exception as e:
        click.echo(f"❌ Error: {e}")


# Project Management specific commands
@integrations.group()
def project():
    """Manage project management integrations."""
    pass


@project.command()
@click.option("--name", required=True, help="Integration name")
def projects(name):
    """Get projects from a project management integration."""
    try:
        manager = IntegrationManager()
        pm_manager = manager.get_project_mgmt_manager()
        integration = pm_manager.get_integration(name)
        
        if not integration:
            click.echo(f"❌ Project management integration '{name}' not found")
            return
        
        if hasattr(integration, 'get_projects'):
            projects = integration.get_projects()
            if projects:
                click.echo(f"📋 Projects from {name}:")
                for project in projects:
                    project_name = project.get('name', project.get('key', 'Unknown'))
                    click.echo(f"  - {project_name}")
            else:
                click.echo(f"No projects found in {name}")
        else:
            click.echo(f"❌ Integration '{name}' doesn't support project listing")
            
    except Exception as e:
        click.echo(f"❌ Error: {e}")


# External API specific commands
@integrations.group()
def api():
    """Manage external API integrations."""
    pass


@api.command()
@click.option("--format", "output_format", default="openapi", 
              type=click.Choice(["openapi", "markdown"]), help="Documentation format")
def docs(output_format):
    """Generate API documentation."""
    try:
        manager = IntegrationManager()
        api_manager = manager.get_external_api_manager()
        
        if not api_manager:
            click.echo("❌ External API integration not available")
            return
        
        docs_content = api_manager.generate_api_docs(output_format)
        
        if output_format == "openapi":
            click.echo(json.dumps(docs_content, indent=2))
        else:
            click.echo(docs_content)
            
    except Exception as e:
        click.echo(f"❌ Error: {e}")


@api.command()
def routes():
    """List all registered API routes."""
    try:
        manager = IntegrationManager()
        api_manager = manager.get_external_api_manager()
        
        if not api_manager:
            click.echo("❌ External API integration not available")
            return
        
        routes = api_manager.get_api_routes()
        
        if routes:
            click.echo("🛣️  Registered API Routes:")
            click.echo("=" * 30)
            for route in routes:
                method = route['method']
                path = route['path']
                rate_limited = " (Rate Limited)" if route['has_rate_limit'] else ""
                click.echo(f"{method.upper()} {path}{rate_limited}")
        else:
            click.echo("No API routes registered")
            
    except Exception as e:
        click.echo(f"❌ Error: {e}")
