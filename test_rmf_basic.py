#!/usr/bin/env python3
"""
Basic test script for RMF system components.

This script tests the core RMF functionality to ensure the system works correctly.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_rmf_imports():
    """Test that RMF modules can be imported."""
    try:
        from docsit.rmf.models import (
            Requirement, SecurityCategorization, SecurityControl, 
            RiskAssessment, AuthorizationStatus
        )
        print("✅ Successfully imported RMF models")
        return True
    except ImportError as e:
        print(f"❌ Failed to import RMF models: {e}")
        return False

def test_security_controls():
    """Test security control management."""
    try:
        from docsit.rmf.security_controls import SecurityControlManager
        
        # Initialize manager
        manager = SecurityControlManager()
        print("✅ Security Control Manager initialized")
        
        # Test implementing a control
        control = manager.implement_control("AC-1", "test-system-001")
        print(f"✅ Implemented control: {control.control_id}")
        
        # Test getting system controls
        controls = manager.get_system_controls("test-system-001")
        print(f"✅ System controls: {len(controls)} controls found")
        
        return True
    except Exception as e:
        print(f"❌ Security controls test failed: {e}")
        return False

def test_risk_assessment():
    """Test risk assessment engine."""
    try:
        from docsit.rmf.risk_assessment import RiskAssessmentEngine
        from docsit.rmf.models import Requirement, SecurityLevel, CriticalityLevel, PriorityLevel
        
        # Create a test requirement
        test_req = Requirement(
            id="REQ-001",
            title="Test Requirement",
            description="A test requirement for testing",
            priority=PriorityLevel.HIGH,
            classification=SecurityLevel.SECRET,
            operational_criticality=CriticalityLevel.HIGH
        )
        
        # Initialize engine
        engine = RiskAssessmentEngine()
        print("✅ Risk Assessment Engine initialized")
        
        # Test risk assessment
        assessment = engine.assess_requirement_risk(test_req)
        print(f"✅ Risk assessment completed: {assessment.risk_level.value} (Score: {assessment.risk_score:.2f})")
        
        return True
    except Exception as e:
        print(f"❌ Risk assessment test failed: {e}")
        return False

def test_authorization():
    """Test authorization management."""
    try:
        from docsit.rmf.authorization import AuthorizationManager, AuthorityLevel, DecisionType
        
        # Initialize manager
        manager = AuthorizationManager()
        print("✅ Authorization Manager initialized")
        
        # Register an authority
        manager.register_authority(
            "AUTH-001", 
            "John Doe", 
            AuthorityLevel.AUTHORIZING_OFFICIAL,
            {"email": "john.doe@example.com", "phone": "555-0123"}
        )
        print("✅ Authority registered")
        
        # Test authorization request
        request_id = manager.request_authorization(
            "test-system-001",
            "requester@example.com",
            "System needs authorization for operational use",
            "Low risk, standard security controls implemented",
            AuthorityLevel.AUTHORIZING_OFFICIAL
        )
        print(f"✅ Authorization request created: {request_id}")
        
        return True
    except Exception as e:
        print(f"❌ Authorization test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🚀 Testing RMF System Components")
    print("=" * 50)
    
    tests = [
        ("RMF Imports", test_rmf_imports),
        ("Security Controls", test_security_controls),
        ("Risk Assessment", test_risk_assessment),
        ("Authorization", test_authorization),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🧪 Testing: {test_name}")
        print("-" * 30)
        
        if test_func():
            passed += 1
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! RMF system is working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
