#!/usr/bin/env python3
"""
Test script for Authorization Boundaries and Access Controls.

This script tests the authorization boundary management system to ensure it properly
manages boundaries, access controls, and monitors violations.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_authorization_boundary_creation():
    """Test creating authorization boundaries."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.authorization_boundaries import (
            AuthorizationBoundaryManager, BoundaryType, BoundaryStatus,
            SecurityLevel, CriticalityLevel
        )
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Initialize authorization boundary manager
        boundary_manager = AuthorizationBoundaryManager(kg_engine)
        
        print("✅ Successfully created Authorization Boundary Manager")
        return True, boundary_manager, kg_engine
        
    except Exception as e:
        print(f"❌ Failed to create Authorization Boundary Manager: {e}")
        return False, None, None

def test_boundary_creation(boundary_manager):
    """Test creating authorization boundaries."""
    try:
        from docsit.rmf.authorization_boundaries import BoundaryType, BoundaryStatus, SecurityLevel, CriticalityLevel
        
        print("\n🧪 Testing: Authorization Boundary Creation")
        print("-" * 40)
        
        # Create a system boundary
        system_boundary_id = boundary_manager.create_authorization_boundary(
            boundary_type=BoundaryType.SYSTEM_BOUNDARY,
            name="ARMS Core System Boundary",
            description="Protects the core ARMS system components",
            security_level=SecurityLevel.SECRET,
            criticality_level=CriticalityLevel.HIGH,
            scope_description="Core system components including knowledge graph, RMF modules, and API endpoints"
        )
        
        if system_boundary_id:
            print(f"✅ Successfully created system boundary: {system_boundary_id}")
        else:
            print("❌ Failed to create system boundary")
            return False
        
        # Create a requirement boundary
        requirement_boundary_id = boundary_manager.create_authorization_boundary(
            boundary_type=BoundaryType.REQUIREMENT_BOUNDARY,
            name="High-Security Requirements Boundary",
            description="Protects high-security requirement data",
            security_level=SecurityLevel.TOP_SECRET,
            criticality_level=CriticalityLevel.CRITICAL,
            scope_description="Requirements with TOP SECRET classification and critical operational impact"
        )
        
        if requirement_boundary_id:
            print(f"✅ Successfully created requirement boundary: {requirement_boundary_id}")
        else:
            print("❌ Failed to create requirement boundary")
            return False
        
        return True, system_boundary_id, requirement_boundary_id
        
    except Exception as e:
        print(f"❌ Boundary creation failed: {e}")
        return False, None, None

def test_access_control_policies(boundary_manager, system_boundary_id):
    """Test creating access control policies."""
    try:
        print("\n🧪 Testing: Access Control Policy Creation")
        print("-" * 40)
        
        from docsit.rmf.authorization_boundaries import AccessLevel
        
        # Create a restrictive policy
        restrictive_policy_id = boundary_manager.create_access_control_policy(
            boundary_id=system_boundary_id,
            policy_name="Restrictive Access Policy",
            description="Only authorized personnel with specific roles can access",
            default_access_level=AccessLevel.NO_ACCESS,
            enforcement_priority=1
        )
        
        if restrictive_policy_id:
            print(f"✅ Successfully created restrictive policy: {restrictive_policy_id}")
        else:
            print("❌ Failed to create restrictive policy")
            return False
        
        # Create a permissive policy for read access
        permissive_policy_id = boundary_manager.create_access_control_policy(
            boundary_id=system_boundary_id,
            policy_name="Read-Only Access Policy",
            description="General read access for authorized users",
            default_access_level=AccessLevel.READ_ONLY,
            enforcement_priority=2
        )
        
        if permissive_policy_id:
            print(f"✅ Successfully created permissive policy: {permissive_policy_id}")
        else:
            print("❌ Failed to create permissive policy")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Access control policy creation failed: {e}")
        return False

def test_access_requests(boundary_manager, system_boundary_id):
    """Test creating and managing access requests."""
    try:
        print("\n🧪 Testing: Access Request Management")
        print("-" * 40)
        
        from docsit.rmf.authorization_boundaries import AccessLevel
        
        # Create an access request
        request_id = boundary_manager.request_access(
            requester_id="USER-001",
            boundary_id=system_boundary_id,
            requested_access_level=AccessLevel.READ_ONLY,
            justification="Need to review system configuration for compliance audit",
            business_need="Annual compliance audit requirement",
            requested_duration="2 weeks"
        )
        
        if request_id:
            print(f"✅ Successfully created access request: {request_id}")
        else:
            print("❌ Failed to create access request")
            return False
        
        # Approve the access request
        approval_success = boundary_manager.approve_access_request(
            request_id=request_id,
            approver_id="ADMIN-001",
            approval_notes="Approved for compliance audit purposes"
        )
        
        if approval_success:
            print(f"✅ Successfully approved access request: {request_id}")
        else:
            print("❌ Failed to approve access request")
            return False
        
        # Create another request and deny it
        denied_request_id = boundary_manager.request_access(
            requester_id="USER-002",
            boundary_id=system_boundary_id,
            requested_access_level=AccessLevel.FULL_ACCESS,
            justification="Need full access for development work",
            business_need="System development and testing"
        )
        
        if denied_request_id:
            print(f"✅ Successfully created access request: {denied_request_id}")
            
            # Deny the request
            denial_success = boundary_manager.deny_access_request(
                request_id=denied_request_id,
                approver_id="ADMIN-001",
                denial_notes="Full access not approved for development work. Use development environment instead."
            )
            
            if denial_success:
                print(f"✅ Successfully denied access request: {denied_request_id}")
            else:
                print("❌ Failed to deny access request")
                return False
        else:
            print("❌ Failed to create access request for denial test")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Access request management failed: {e}")
        return False

def test_boundary_violations(boundary_manager, system_boundary_id):
    """Test recording and managing boundary violations."""
    try:
        print("\n🧪 Testing: Boundary Violation Management")
        print("-" * 40)
        
        # Record a boundary violation
        violation_id = boundary_manager.record_boundary_violation(
            boundary_id=system_boundary_id,
            violator_id="USER-003",
            violation_type="unauthorized_access_attempt",
            description="User attempted to access system boundary without proper authorization",
            severity="medium",
            impact_assessment="Limited impact - access was blocked by system controls"
        )
        
        if violation_id:
            print(f"✅ Successfully recorded boundary violation: {violation_id}")
        else:
            print("❌ Failed to record boundary violation")
            return False
        
        # Record another violation with higher severity
        high_severity_violation_id = boundary_manager.record_boundary_violation(
            boundary_id=system_boundary_id,
            violator_id="USER-004",
            violation_type="privilege_escalation_attempt",
            description="User attempted to escalate privileges beyond approved level",
            severity="high",
            impact_assessment="Significant impact - potential security breach attempt"
        )
        
        if high_severity_violation_id:
            print(f"✅ Successfully recorded high-severity violation: {high_severity_violation_id}")
        else:
            print("❌ Failed to record high-severity violation")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Boundary violation management failed: {e}")
        return False

def test_access_permission_checking(boundary_manager, system_boundary_id):
    """Test checking access permissions."""
    try:
        print("\n🧪 Testing: Access Permission Checking")
        print("-" * 40)
        
        from docsit.rmf.authorization_boundaries import AccessLevel
        
        # Test access permission for approved user
        has_access, reason = boundary_manager.check_access_permission(
            user_id="USER-001",
            boundary_id=system_boundary_id,
            requested_access=AccessLevel.READ_ONLY
        )
        
        if has_access:
            print(f"✅ Access permission check passed: {reason}")
        else:
            print(f"❌ Access permission check failed: {reason}")
            return False
        
        # Test access permission for user without approval
        has_access, reason = boundary_manager.check_access_permission(
            user_id="USER-005",
            boundary_id=system_boundary_id,
            requested_access=AccessLevel.READ_ONLY
        )
        
        if not has_access:
            print(f"✅ Access permission correctly denied: {reason}")
        else:
            print(f"❌ Access permission incorrectly granted: {reason}")
            return False
        
        # Test access permission for higher level than approved
        has_access, reason = boundary_manager.check_access_permission(
            user_id="USER-001",
            boundary_id=system_boundary_id,
            requested_access=AccessLevel.FULL_ACCESS
        )
        
        if not has_access:
            print(f"✅ Higher access level correctly denied: {reason}")
        else:
            print(f"❌ Higher access level incorrectly granted: {reason}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Access permission checking failed: {e}")
        return False

def test_boundary_summary(boundary_manager):
    """Test getting boundary summary and analysis."""
    try:
        print("\n🧪 Testing: Boundary Summary and Analysis")
        print("-" * 40)
        
        # Get summary of all boundaries and access controls
        summary = boundary_manager.get_boundary_summary()
        
        if summary:
            print("✅ Boundary summary retrieved successfully:")
            print(f"   Total boundaries: {summary.get('total_boundaries', 0)}")
            print(f"   Total access requests: {summary.get('total_access_requests', 0)}")
            print(f"   Total violations: {summary.get('total_violations', 0)}")
            print(f"   Active boundaries: {summary.get('active_boundaries', 0)}")
            print(f"   Pending requests: {summary.get('pending_requests', 0)}")
            print(f"   Open violations: {summary.get('open_violations', 0)}")
            
            if summary.get('boundaries_by_type'):
                print("   Boundaries by type:")
                for boundary_type, status_counts in summary['boundaries_by_type'].items():
                    print(f"     {boundary_type}:")
                    for status, count in status_counts.items():
                        print(f"       {status}: {count}")
            
            if summary.get('access_requests_by_status'):
                print("   Access requests by status:")
                for status, count in summary['access_requests_by_status'].items():
                    print(f"     {status}: {count}")
            
            if summary.get('violations_by_severity'):
                print("   Violations by severity:")
                for severity, count in summary['violations_by_severity'].items():
                    print(f"     {severity}: {count}")
        else:
            print("✅ No boundaries or access controls found in summary")
        
        return True
        
    except Exception as e:
        print(f"❌ Boundary summary failed: {e}")
        return False

def main():
    """Run all authorization boundary tests."""
    print("🚀 Testing Authorization Boundaries and Access Controls")
    print("=" * 70)
    
    # Test 1: Create authorization boundary manager
    success, boundary_manager, kg_engine = test_authorization_boundary_creation()
    if not success:
        print("\n❌ Authorization Boundary Manager creation failed!")
        return 1
    
    # Test 2: Create authorization boundaries
    success, system_boundary_id, requirement_boundary_id = test_boundary_creation(boundary_manager)
    if not success:
        print("\n❌ Authorization boundary creation failed!")
        return 1
    
    # Test 3: Create access control policies
    success = test_access_control_policies(boundary_manager, system_boundary_id)
    if not success:
        print("\n❌ Access control policy creation failed!")
        return 1
    
    # Test 4: Manage access requests
    success = test_access_requests(boundary_manager, system_boundary_id)
    if not success:
        print("\n❌ Access request management failed!")
        return 1
    
    # Test 5: Manage boundary violations
    success = test_boundary_violations(boundary_manager, system_boundary_id)
    if not success:
        print("\n❌ Boundary violation management failed!")
        return 1
    
    # Test 6: Check access permissions
    success = test_access_permission_checking(boundary_manager, system_boundary_id)
    if not success:
        print("\n❌ Access permission checking failed!")
        return 1
    
    # Test 7: Get boundary summary
    success = test_boundary_summary(boundary_manager)
    if not success:
        print("\n❌ Boundary summary failed!")
        return 1
    
    # Clean up
    if kg_engine:
        kg_engine.close()
    
    print("\n" + "=" * 70)
    print("📊 Test Results: 7/7 tests passed")
    print("🎉 All authorization boundary tests passed!")
    print("🚀 Authorization boundaries and access controls are ready for Phase 15.3!")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
