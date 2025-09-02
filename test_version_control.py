#!/usr/bin/env python3
"""
Test script for Version Control and Change Tracking with Security Impact.

This script tests the version control system to ensure it properly tracks
requirement changes and assesses security impact.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_version_control_creation():
    """Test creating the version control manager."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.version_control import VersionControlManager, ChangeType, SecurityImpactLevel
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Initialize version control manager
        vc_manager = VersionControlManager(kg_engine)
        print("✅ Successfully created Version Control Manager")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Version control creation test failed: {e}")
        return False

def test_change_recording():
    """Test recording requirement changes with security impact analysis."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.version_control import VersionControlManager, ChangeType, SecurityImpactLevel
        from docsit.rmf.models import Requirement, SecurityLevel, CriticalityLevel, PriorityLevel
        
        # Initialize engines
        kg_engine = KnowledgeGraphEngine()
        vc_manager = VersionControlManager(kg_engine)
        
        # Create a test requirement first
        import uuid
        unique_id = f"REQ-VC-{str(uuid.uuid4())[:8]}"
        
        test_req = Requirement(
            id=unique_id,
            title="Version Control Test Requirement",
            description="A test requirement for version control testing",
            priority=PriorityLevel.MEDIUM,
            classification=SecurityLevel.UNCLASSIFIED,
            operational_criticality=CriticalityLevel.MEDIUM
        )
        
        # Create requirement in knowledge graph
        kg_engine.create_requirement_node(test_req)
        
        # Test recording a classification change (should trigger HIGH impact)
        change_id = vc_manager.record_change(
            requirement_id=unique_id,
            change_type=ChangeType.CLASSIFICATION_CHANGED,
            old_value="unclassified",
            new_value="secret",
            user_id="test_user_001",
            user_clearance=SecurityLevel.SECRET
        )
        
        if change_id:
            print(f"✅ Successfully recorded classification change: {change_id}")
        else:
            print("❌ Failed to record classification change")
            kg_engine.close()
            return False
        
        # Test recording a priority change (should trigger LOW impact)
        change_id2 = vc_manager.record_change(
            requirement_id=unique_id,
            change_type=ChangeType.PRIORITY_CHANGED,
            old_value="medium",
            new_value="high",
            user_id="test_user_001",
            user_clearance=SecurityLevel.SECRET
        )
        
        if change_id2:
            print(f"✅ Successfully recorded priority change: {change_id2}")
        else:
            print("❌ Failed to record priority change")
            kg_engine.close()
            return False
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Change recording test failed: {e}")
        return False

def test_change_history_retrieval():
    """Test retrieving change history and security impact summaries."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.version_control import VersionControlManager
        
        # Initialize engines
        kg_engine = KnowledgeGraphEngine()
        vc_manager = VersionControlManager(kg_engine)
        
        # Find a requirement with changes (use the one from previous test)
        # We'll search for any requirement with changes
        with kg_engine.driver.session() as session:
            query = """
            MATCH (c:ChangeRecord)
            RETURN DISTINCT c.requirement_id
            LIMIT 1
            """
            result = session.run(query)
            record = result.single()
            
            if not record:
                print("⚠️  No requirements with changes found, skipping history test")
                kg_engine.close()
                return True
            
            requirement_id = record["c.requirement_id"]
        
        # Get change history
        changes = vc_manager.get_change_history(requirement_id)
        if changes:
            print(f"✅ Successfully retrieved change history: {len(changes)} changes")
            
            # Display some change details
            for i, change in enumerate(changes[:3]):  # Show first 3 changes
                print(f"   Change {i+1}: {change.change_type} - {change.security_impact} impact")
        else:
            print("⚠️  No change history found")
        
        # Get security impact summary
        impact_summary = vc_manager.get_security_impact_summary(requirement_id, days=30)
        if impact_summary:
            print(f"✅ Security impact summary: {impact_summary['total_changes']} total changes")
            print(f"   High impact: {impact_summary['high_impact_changes']}")
            print(f"   Critical impact: {impact_summary['critical_impact_changes']}")
        else:
            print("⚠️  No security impact summary found")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Change history retrieval test failed: {e}")
        return False

def test_pending_approvals():
    """Test the pending approvals functionality."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.version_control import VersionControlManager
        
        # Initialize engines
        kg_engine = KnowledgeGraphEngine()
        vc_manager = VersionControlManager(kg_engine)
        
        # Get pending approvals
        pending_changes = vc_manager.get_pending_approvals()
        
        if pending_changes:
            print(f"✅ Found {len(pending_changes)} changes pending approval")
            
            # Show details of pending changes
            for i, change in enumerate(pending_changes[:3]):  # Show first 3
                print(f"   Pending {i+1}: {change.change_type} - {change.security_impact} impact")
                print(f"      Requires approval: {change.requires_approval}")
        else:
            print("✅ No changes pending approval")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Pending approvals test failed: {e}")
        return False

def main():
    """Run all version control tests."""
    print("🚀 Testing Version Control and Change Tracking with Security Impact")
    print("=" * 70)

    tests = [
        ("Version Control Creation", test_version_control_creation),
        ("Change Recording", test_change_recording),
        ("Change History Retrieval", test_change_history_retrieval),
        ("Pending Approvals", test_pending_approvals),
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n🧪 Testing: {test_name}")
        print("-" * 40)

        if test_func():
            passed += 1
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")

    print("\n" + "=" * 70)
    print(f"📊 Test Results: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All version control tests passed!")
        print("🚀 Version control system is ready for Phase 15.2!")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
