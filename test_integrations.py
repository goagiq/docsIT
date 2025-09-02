#!/usr/bin/env python3
"""
Test Script for External System Integrations

This script demonstrates the functionality of the external system integrations
including CI/CD, project management, and external API integrations.
"""

import json
from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from docsit.integrations import IntegrationManager
from docsit.integrations.base import IntegrationConfig
from docsit.integrations.external_apis import RateLimitConfig, WebhookConfig


def test_integration_manager():
    """Test the main integration manager."""
    print("🧪 Testing Integration Manager")
    print("=" * 40)
    
    # Initialize manager
    manager = IntegrationManager()
    
    # Get summary
    summary = manager.get_integration_summary()
    print(f"📊 Integration Summary:")
    print(f"  Total Integrations: {summary['total_integrations']}")
    print(f"  Enabled: {summary['enabled_integrations']}")
    print(f"  Disabled: {summary['disabled_integrations']}")
    print(f"  CI/CD: {summary['ci_cd_integrations']}")
    print(f"  Project Management: {summary['project_mgmt_integrations']}")
    print(f"  External API: {'Available' if summary['external_api_available'] else 'Not Available'}")
    print()
    
    return manager


def test_ci_cd_integrations(manager):
    """Test CI/CD integrations."""
    print("🚀 Testing CI/CD Integrations")
    print("=" * 35)
    
    # Add GitHub Actions integration (mock)
    github_config = IntegrationConfig(
        name="github_actions",
        api_key="mock_token",
        enabled=True
    )
    
    # Add GitLab CI integration (mock)
    gitlab_config = IntegrationConfig(
        name="gitlab_ci",
        api_key="mock_token",
        base_url="https://gitlab.com",
        enabled=True
    )
    
    # Add integrations
    manager.add_integration("github_actions", "github_actions", api_key="mock_token")
    manager.add_integration("gitlab_ci", "gitlab_ci", api_key="mock_token", base_url="https://gitlab.com")
    
    # Test connections
    results = manager.test_all_integrations()
    print("🔗 Connection Test Results:")
    for name, success in results.items():
        status = "✅ Connected" if success else "❌ Failed"
        print(f"  {name}: {status}")
    
    print()
    
    # Get CI/CD manager
    cicd_manager = manager.get_ci_cd_manager()
    print(f"📋 CI/CD Integrations: {len(cicd_manager.integrations)}")
    for name in cicd_manager.integrations:
        print(f"  - {name}")
    
    print()


def test_project_management_integrations(manager):
    """Test project management integrations."""
    print("📋 Testing Project Management Integrations")
    print("=" * 45)
    
    # Add Jira integration (mock)
    jira_config = IntegrationConfig(
        name="jira",
        api_key="user:token",
        base_url="https://your-domain.atlassian.net",
        enabled=True
    )
    
    # Add Trello integration (mock)
    trello_config = IntegrationConfig(
        name="trello",
        api_key="key:token",
        enabled=True
    )
    
    # Add integrations
    manager.add_integration("jira", "jira", api_key="user:token", base_url="https://your-domain.atlassian.net")
    manager.add_integration("trello", "trello", api_key="key:token")
    
    # Get project management manager
    pm_manager = manager.get_project_mgmt_manager()
    print(f"📋 Project Management Integrations: {len(pm_manager.integrations)}")
    for name in pm_manager.integrations:
        print(f"  - {name}")
    
    print()


def test_external_api_integration(manager):
    """Test external API integration."""
    print("🌐 Testing External API Integration")
    print("=" * 35)
    
    # Add external API integration
    manager.add_integration("external_api", "external_api")
    
    # Get external API manager
    api_manager = manager.get_external_api_manager()
    if api_manager:
        print("✅ External API integration available")
        
        # Test webhook manager
        webhook_config = WebhookConfig(
            endpoint="/webhook/test",
            secret="test_secret",
            events=["push", "pull_request"]
        )
        api_manager.webhook_manager.register_webhook("test_webhook", webhook_config)
        
        print(f"📡 Webhooks registered: {len(api_manager.webhook_manager.webhooks)}")
        
        # Test API gateway
        def test_handler(**kwargs):
            return {"message": "Hello from test handler"}
        
        rate_limit_config = RateLimitConfig(requests_per_minute=10)
        api_manager.api_gateway.add_route("/test", "GET", test_handler, rate_limit_config)
        
        print(f"🛣️  API routes registered: {len(api_manager.api_gateway.routes)}")
        
        # Generate documentation
        openapi_spec = api_manager.generate_api_docs("openapi")
        markdown_docs = api_manager.generate_api_docs("markdown")
        
        print(f"📚 OpenAPI spec generated: {len(json.dumps(openapi_spec))} characters")
        print(f"📚 Markdown docs generated: {len(markdown_docs)} characters")
        
    else:
        print("❌ External API integration not available")
    
    print()


def test_integration_operations(manager):
    """Test various integration operations."""
    print("⚙️  Testing Integration Operations")
    print("=" * 35)
    
    # Test status retrieval
    print("📊 Integration Statuses:")
    statuses = manager.get_all_statuses()
    for name, status in statuses.items():
        print(f"  {name}: {status.get('status', 'unknown')}")
    
    print()
    
    # Test configuration updates
    print("🔧 Testing Configuration Updates:")
    success = manager.update_integration_config("github_actions", timeout=60)
    print(f"  Update timeout: {'✅ Success' if success else '❌ Failed'}")
    
    # Test enable/disable
    print("🔄 Testing Enable/Disable:")
    success = manager.disable_integration("github_actions")
    print(f"  Disable github_actions: {'✅ Success' if success else '❌ Failed'}")
    
    success = manager.enable_integration("github_actions")
    print(f"  Enable github_actions: {'✅ Success' if success else '❌ Failed'}")
    
    print()


def main():
    """Main test function."""
    print("🚀 docsIT External System Integrations Test")
    print("=" * 50)
    print()
    
    try:
        # Test integration manager
        manager = test_integration_manager()
        
        # Test CI/CD integrations
        test_ci_cd_integrations(manager)
        
        # Test project management integrations
        test_project_management_integrations(manager)
        
        # Test external API integration
        test_external_api_integration(manager)
        
        # Test integration operations
        test_integration_operations(manager)
        
        # Final summary
        print("🎯 Final Integration Summary")
        print("=" * 30)
        final_summary = manager.get_integration_summary()
        print(f"Total Integrations: {final_summary['total_integrations']}")
        print(f"Enabled: {final_summary['enabled_integrations']}")
        print(f"Disabled: {final_summary['disabled_integrations']}")
        print(f"CI/CD: {final_summary['ci_cd_integrations']}")
        print(f"Project Management: {final_summary['project_mgmt_integrations']}")
        print(f"External API: {'Available' if final_summary['external_api_available'] else 'Not Available'}")
        
        print("\n✅ All integration tests completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
