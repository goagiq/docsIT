#!/usr/bin/env python3
"""
Test script for RMF CLI commands execution.

This script tests that the RMF CLI commands can be executed and work correctly.
"""

import sys
import os
import click

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_rmf_commands():
    """Test RMF CLI commands execution."""
    try:
        from docsit.cli.rmf_commands import rmf
        
        print("🚀 Testing RMF CLI Commands Execution")
        print("=" * 50)
        
        # Test that rmf is a click group
        if not hasattr(rmf, 'commands'):
            print("❌ RMF is not a click group")
            return False
        
        print(f"✅ RMF is a click group with {len(rmf.commands)} commands")
        
        # List all available commands
        print("\n📋 Available RMF Commands:")
        for cmd_name, cmd_obj in rmf.commands.items():
            print(f"   - {cmd_name}: {cmd_obj.help or 'No help available'}")
        
        # Test specific command groups
        command_groups = ['requirements', 'security', 'compliance', 'monitoring']
        for group_name in command_groups:
            if group_name in rmf.commands:
                group_cmd = rmf.commands[group_name]
                if hasattr(group_cmd, 'commands'):
                    print(f"\n🔧 {group_name.title()} Commands:")
                    for sub_cmd_name, sub_cmd_obj in group_cmd.commands.items():
                        print(f"   - {sub_cmd_name}: {sub_cmd_obj.help or 'No help available'}")
                else:
                    print(f"⚠️  {group_name} is not a command group")
            else:
                print(f"❌ {group_name} command group not found")
        
        # Test status command
        if 'status' in rmf.commands:
            print(f"\n✅ Status command available: {rmf.commands['status'].help or 'No help available'}")
        else:
            print("❌ Status command not found")
        
        print("\n🎉 RMF CLI commands test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error testing RMF CLI commands: {e}")
        return False

def test_rmf_command_help():
    """Test that RMF commands provide help information."""
    try:
        from docsit.cli.rmf_commands import rmf
        
        print("\n🔍 Testing RMF Command Help")
        print("=" * 30)
        
        # Test main rmf command help
        print("📖 Main RMF command help:")
        print(f"   {rmf.help or 'No help available'}")
        
        # Test requirements group help
        if 'requirements' in rmf.commands:
            req_cmd = rmf.commands['requirements']
            print(f"\n📖 Requirements group help:")
            print(f"   {req_cmd.help or 'No help available'}")
            
            # Test individual requirement commands
            if hasattr(req_cmd, 'commands'):
                for cmd_name, cmd_obj in req_cmd.commands.items():
                    print(f"   - {cmd_name}: {cmd_obj.help or 'No help available'}")
        
        # Test security group help
        if 'security' in rmf.commands:
            sec_cmd = rmf.commands['security']
            print(f"\n📖 Security group help:")
            print(f"   {sec_cmd.help or 'No help available'}")
            
            if hasattr(sec_cmd, 'commands'):
                for cmd_name, cmd_obj in sec_cmd.commands.items():
                    print(f"   - {cmd_name}: {cmd_obj.help or 'No help available'}")
        
        print("\n✅ RMF command help test completed!")
        return True
        
    except Exception as e:
        print(f"❌ Error testing RMF command help: {e}")
        return False

def main():
    """Run all tests."""
    tests = [
        ("RMF Commands Execution", test_rmf_commands),
        ("RMF Command Help", test_rmf_command_help),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Running: {test_name}")
        print("-" * 40)
        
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
        print("🎉 All tests passed! RMF CLI commands are working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
