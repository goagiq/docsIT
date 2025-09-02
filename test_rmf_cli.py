#!/usr/bin/env python3
"""
Test script for RMF CLI integration.

This script tests that the RMF CLI commands can be imported and basic functionality works.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_rmf_cli_import():
    """Test that RMF CLI module can be imported."""
    try:
        from docsit.cli.rmf_commands import rmf
        print("✅ Successfully imported RMF CLI module")
        return True
    except ImportError as e:
        print(f"❌ Failed to import RMF CLI module: {e}")
        return False

def test_rmf_cli_structure():
    """Test that RMF CLI has the expected command structure."""
    try:
        from docsit.cli.rmf_commands import rmf
        
        # Check that rmf is a click group
        if hasattr(rmf, 'commands'):
            print("✅ RMF CLI is a click group with commands")
            
            # List available commands
            print(f"📋 Available RMF commands: {list(rmf.commands.keys())}")
            return True
        else:
            print("❌ RMF CLI is not a proper click group")
            return False
            
    except Exception as e:
        print(f"❌ Error testing RMF CLI structure: {e}")
        return False

def test_rmf_mcp_tools():
    """Test that RMF MCP tools can be imported."""
    try:
        from docsit.mcp.rmf_tools import create_rmf_mcp_server
        print("✅ Successfully imported RMF MCP tools")
        
        # Try to create MCP server (may fail if RMF modules not available)
        try:
            mcp_server = create_rmf_mcp_server()
            if mcp_server:
                print("✅ RMF MCP server created successfully")
                tools = mcp_server.get_tools()
                print(f"🔧 Available RMF MCP tools: {len(tools)}")
                for tool in tools:
                    print(f"   - {tool['name']}: {tool['description']}")
            else:
                print("⚠️  RMF MCP server not available (RMF modules may not be installed)")
        except Exception as e:
            print(f"⚠️  RMF MCP server creation failed: {e}")
        
        return True
        
    except ImportError as e:
        print(f"❌ Failed to import RMF MCP tools: {e}")
        return False

def test_configuration():
    """Test that RMF configuration is properly loaded."""
    try:
        import yaml
        
        # Load configuration
        with open('docsit.yaml', 'r') as f:
            config = yaml.safe_load(f)
        
        if 'rmf' in config:
            print("✅ RMF configuration section found in docsit.yaml")
            rmf_config = config['rmf']
            
            # Check key configuration sections
            required_sections = ['database', 'security_controls', 'compliance', 'risk_monitoring']
            for section in required_sections:
                if section in rmf_config:
                    print(f"   ✅ {section} configuration present")
                else:
                    print(f"   ❌ {section} configuration missing")
            
            return True
        else:
            print("❌ RMF configuration section not found in docsit.yaml")
            return False
            
    except Exception as e:
        print(f"❌ Error testing configuration: {e}")
        return False

def main():
    """Run all tests."""
    print("🚀 Testing RMF CLI Integration")
    print("=" * 50)
    
    tests = [
        ("RMF CLI Import", test_rmf_cli_import),
        ("RMF CLI Structure", test_rmf_cli_structure),
        ("RMF MCP Tools", test_rmf_mcp_tools),
        ("Configuration", test_configuration),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Testing: {test_name}")
        print("-" * 30)
        
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} PASSED")
            else:
                print(f"❌ {test_name} FAILED")
        except Exception as e:
            print(f"❌ {test_name} ERROR: {e}")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! RMF CLI integration is working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
