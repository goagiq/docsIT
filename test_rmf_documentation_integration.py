#!/usr/bin/env python3
"""
Test script for RMF Documentation Integration.

This script tests the RMF documentation templates and integration
with the existing docsIT documentation system.
"""

import sys
import os
import tempfile
import shutil
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_rmf_templates_exist():
    """Test that RMF templates exist."""
    print("Testing RMF templates...")
    
    template_files = [
        'templates/rmf/requirement.md',
        'templates/rmf/compliance_report.md',
        'templates/web/rmf_dashboard.html'
    ]
    
    missing_templates = []
    for template_file in template_files:
        if not os.path.exists(template_file):
            missing_templates.append(template_file)
    
    if missing_templates:
        print(f"❌ Missing templates: {missing_templates}")
        return False
    else:
        print("✅ All RMF templates exist")
        return True

def test_rmf_documentation_generator():
    """Test RMF documentation generator creation."""
    print("\nTesting RMF documentation generator...")
    
    try:
        from docsit.rmf.documentation import create_rmf_documentation_generator
        
        # Test with default config
        generator = create_rmf_documentation_generator()
        if generator:
            print("✅ RMF documentation generator created successfully")
            return True
        else:
            print("❌ RMF documentation generator creation failed")
            return False
            
    except ImportError as e:
        print(f"❌ Could not import RMF documentation generator: {e}")
        return False
    except Exception as e:
        print(f"❌ Error creating RMF documentation generator: {e}")
        return False

def test_rmf_template_rendering():
    """Test RMF template rendering with sample data."""
    print("\nTesting RMF template rendering...")
    
    try:
        from docsit.rmf.documentation import create_rmf_documentation_generator
        from docsit.rmf.models import (
            Requirement, SecurityLevel, CriticalityLevel, PriorityLevel,
            SecurityCategorization, ImpactLevel, Stakeholder
        )
        from datetime import datetime
        
        # Create sample requirement data
        stakeholder = Stakeholder(
            id="STK-001",
            name="John Doe",
            role="Security Officer",
            clearance_level=SecurityLevel.SECRET,
            contact_info={"email": "john.doe@example.com"},
            responsibilities=["Security oversight", "Compliance monitoring"]
        )
        
        security_categorization = SecurityCategorization(
            confidentiality_level=ImpactLevel.MODERATE,
            integrity_level=ImpactLevel.MODERATE,
            availability_level=ImpactLevel.LOW,
            overall_impact=ImpactLevel.MODERATE,
            categorized_by="Security Team",
            justification="Moderate impact on confidentiality and integrity"
        )
        
        requirement = Requirement(
            id="REQ-001",
            title="Secure Data Transmission",
            description="Implement secure data transmission protocols for sensitive information",
            priority=PriorityLevel.HIGH,
            classification=SecurityLevel.SECRET,
            operational_criticality=CriticalityLevel.HIGH,
            stakeholders=[stakeholder],
            security_categorization=security_categorization,
            tags=["security", "encryption", "data-protection"]
        )
        
        # Create generator
        generator = create_rmf_documentation_generator()
        if not generator:
            print("❌ Could not create RMF documentation generator")
            return False
        
        # Test requirement documentation generation
        result = generator.generate_requirement_documentation(requirement)
        
        if result.get('status') == 'success':
            print("✅ Requirement documentation generated successfully")
            print(f"   Output: {result.get('output_path')}")
            return True
        else:
            print(f"❌ Requirement documentation generation failed: {result.get('error')}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing template rendering: {e}")
        return False

def test_rmf_compliance_report():
    """Test RMF compliance report generation."""
    print("\nTesting RMF compliance report generation...")
    
    try:
        from docsit.rmf.documentation import create_rmf_documentation_generator
        
        generator = create_rmf_documentation_generator()
        if not generator:
            print("❌ Could not create RMF documentation generator")
            return False
        
        # Test compliance report generation
        result = generator.generate_compliance_report("Test System")
        
        if result.get('status') == 'success':
            print("✅ Compliance report generated successfully")
            print(f"   Output: {result.get('output_path')}")
            return True
        else:
            print(f"❌ Compliance report generation failed: {result.get('error')}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing compliance report: {e}")
        return False

def test_rmf_dashboard():
    """Test RMF dashboard generation."""
    print("\nTesting RMF dashboard generation...")
    
    try:
        from docsit.rmf.documentation import create_rmf_documentation_generator
        
        generator = create_rmf_documentation_generator()
        if not generator:
            print("❌ Could not create RMF documentation generator")
            return False
        
        # Test dashboard generation
        result = generator.generate_rmf_dashboard("Test System")
        
        if result.get('status') == 'success':
            print("✅ RMF dashboard generated successfully")
            print(f"   Output: {result.get('output_path')}")
            return True
        else:
            print(f"❌ Dashboard generation failed: {result.get('error')}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing dashboard: {e}")
        return False

def test_core_generator_integration():
    """Test integration with core documentation generator."""
    print("\nTesting core generator integration...")
    
    try:
        from docsit.core.generator import DocumentationGenerator
        
        # Test that RMF generator is initialized
        config = {'output_dir': 'test_output', 'template_dir': 'templates'}
        generator = DocumentationGenerator(config)
        
        if hasattr(generator, 'rmf_generator'):
            print("✅ RMF generator integrated with core generator")
            return True
        else:
            print("❌ RMF generator not integrated with core generator")
            return False
            
    except Exception as e:
        print(f"❌ Error testing core generator integration: {e}")
        return False

def test_enhanced_module_template():
    """Test enhanced module template with RMF information."""
    print("\nTesting enhanced module template...")
    
    try:
        # Check if the enhanced template exists
        template_path = 'templates/detailed/module.md'
        if not os.path.exists(template_path):
            print("❌ Enhanced module template not found")
            return False
        
        # Read template content
        with open(template_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check for RMF-specific content
        rmf_indicators = [
            'module_rmf_info',
            'security_categorization',
            'security_controls',
            'compliance_status',
            'risk_assessment'
        ]
        
        missing_indicators = []
        for indicator in rmf_indicators:
            if indicator not in content:
                missing_indicators.append(indicator)
        
        if missing_indicators:
            print(f"❌ Enhanced template missing RMF indicators: {missing_indicators}")
            return False
        else:
            print("✅ Enhanced module template contains RMF information")
            return True
            
    except Exception as e:
        print(f"❌ Error testing enhanced template: {e}")
        return False

def test_cli_documentation_commands():
    """Test CLI documentation commands."""
    print("\nTesting CLI documentation commands...")
    
    try:
        from docsit.cli.rmf_commands import rmf
        
        # Check if documentation group exists
        if hasattr(rmf, 'commands') and 'documentation' in rmf.commands:
            print("✅ RMF documentation CLI commands available")
            return True
        else:
            print("❌ RMF documentation CLI commands not found")
            return False
            
    except Exception as e:
        print(f"❌ Error testing CLI commands: {e}")
        return False

def cleanup_test_output():
    """Clean up test output files."""
    print("\nCleaning up test output...")
    
    test_dirs = ['test_output', 'docs/rmf']
    
    for test_dir in test_dirs:
        if os.path.exists(test_dir):
            try:
                shutil.rmtree(test_dir)
                print(f"✅ Cleaned up {test_dir}")
            except Exception as e:
                print(f"⚠️  Could not clean up {test_dir}: {e}")

def main():
    """Run all tests."""
    print("RMF Documentation Integration Test Suite")
    print("=" * 50)
    
    tests = [
        test_rmf_templates_exist,
        test_rmf_documentation_generator,
        test_rmf_template_rendering,
        test_rmf_compliance_report,
        test_rmf_dashboard,
        test_core_generator_integration,
        test_enhanced_module_template,
        test_cli_documentation_commands
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! RMF documentation integration is working correctly.")
        return 0
    else:
        print("❌ Some tests failed. Please check the output above for details.")
        return 1

if __name__ == "__main__":
    try:
        exit_code = main()
    finally:
        cleanup_test_output()
    
    sys.exit(exit_code)
