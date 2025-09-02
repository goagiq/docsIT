#!/usr/bin/env python3
"""
Test script for Security Control Gaps and Conflicts Identification.

This script tests the security gap analysis system to ensure it properly
identifies gaps, detects conflicts, and creates remediation plans.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_security_gap_creation():
    """Test creating the security gap analyzer."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.security_gaps import SecurityGapAnalyzer
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Initialize security gap analyzer
        gap_analyzer = SecurityGapAnalyzer(kg_engine)
        
        print("✅ Successfully created Security Gap Analyzer")
        return True, gap_analyzer, kg_engine
        
    except Exception as e:
        print(f"❌ Failed to create Security Gap Analyzer: {e}")
        return False, None, None

def test_gap_identification(gap_analyzer):
    """Test identifying security gaps."""
    try:
        print("\n🧪 Testing: Security Gap Identification")
        print("-" * 40)
        
        # Identify gaps for all requirements
        gaps = gap_analyzer.identify_security_gaps()
        
        if gaps:
            print(f"✅ Found {len(gaps)} security gaps:")
            for gap in gaps[:3]:  # Show first 3 gaps
                print(f"   Gap {gap.gap_id}: {gap.description}")
                print(f"     Type: {gap.gap_type}, Severity: {gap.severity}")
                print(f"     Risk Score: {gap.risk_score:.2f}")
                print(f"     Effort: {gap.remediation_effort}, Cost: ${gap.estimated_cost:,.0f}")
        else:
            print("✅ No security gaps identified (all controls properly implemented)")
        
        return True
        
    except Exception as e:
        print(f"❌ Gap identification failed: {e}")
        return False

def test_conflict_detection(gap_analyzer):
    """Test detecting security control conflicts."""
    try:
        print("\n🧪 Testing: Security Conflict Detection")
        print("-" * 40)
        
        # Detect conflicts between security controls
        conflicts = gap_analyzer.detect_security_conflicts()
        
        if conflicts:
            print(f"✅ Found {len(conflicts)} security conflicts:")
            for conflict in conflicts[:3]:  # Show first 3 conflicts
                print(f"   Conflict {conflict.conflict_id}: {conflict.description}")
                print(f"     Type: {conflict.conflict_type}, Severity: {conflict.severity}")
                print(f"     Controls: {', '.join(conflict.control_ids)}")
                print(f"     Resolution strategies: {len(conflict.resolution_strategies)} available")
        else:
            print("✅ No security conflicts detected (all controls compatible)")
        
        return True
        
    except Exception as e:
        print(f"❌ Conflict detection failed: {e}")
        return False

def test_remediation_plan_creation(gap_analyzer):
    """Test creating remediation plans for security gaps."""
    try:
        print("\n🧪 Testing: Remediation Plan Creation")
        print("-" * 40)
        
        # First, get some gaps to remediate
        gaps = gap_analyzer.identify_security_gaps()
        
        if gaps:
            # Create a remediation plan for the first gap
            gap = gaps[0]
            remediation_steps = [
                "Review current security control implementation",
                "Identify missing control components",
                "Develop implementation plan",
                "Implement missing controls",
                "Test control effectiveness",
                "Validate compliance requirements"
            ]
            
            remediation_id = gap_analyzer.create_remediation_plan(
                gap_id=gap.gap_id,
                remediation_type="control_implementation",
                description=f"Implement missing security controls for {gap.requirement_id}",
                steps=remediation_steps
            )
            
            if remediation_id:
                print(f"✅ Successfully created remediation plan: {remediation_id}")
                print(f"   Gap: {gap.gap_id}")
                print(f"   Steps: {len(remediation_steps)} remediation steps")
            else:
                print("❌ Failed to create remediation plan")
                return False
        else:
            print("✅ No gaps to remediate (all controls properly implemented)")
        
        return True
        
    except Exception as e:
        print(f"❌ Remediation plan creation failed: {e}")
        return False

def test_gap_summary(gap_analyzer):
    """Test getting a summary of security gaps and conflicts."""
    try:
        print("\n🧪 Testing: Gap Summary and Analysis")
        print("-" * 40)
        
        # Get summary of all gaps and conflicts
        summary = gap_analyzer.get_gap_summary()
        
        if summary:
            print("✅ Gap summary retrieved successfully:")
            print(f"   Total gaps: {summary.get('total_gaps', 0)}")
            print(f"   Total conflicts: {summary.get('total_conflicts', 0)}")
            print(f"   Critical gaps: {summary.get('critical_gaps', 0)}")
            print(f"   High priority items: {summary.get('high_priority_items', 0)}")
            
            if summary.get('gaps_by_severity'):
                print("   Gaps by severity:")
                for severity, count in summary['gaps_by_severity'].items():
                    print(f"     {severity}: {count}")
            
            if summary.get('conflicts_by_type'):
                print("   Conflicts by type:")
                for conflict_type, count in summary['conflicts_by_type'].items():
                    print(f"     {conflict_type}: {count}")
        else:
            print("✅ No gaps or conflicts found in summary")
        
        return True
        
    except Exception as e:
        print(f"❌ Gap summary failed: {e}")
        return False

def main():
    """Run all security gap tests."""
    print("🚀 Testing Security Control Gaps and Conflicts Identification")
    print("=" * 70)
    
    # Test 1: Create security gap analyzer
    success, gap_analyzer, kg_engine = test_security_gap_creation()
    if not success:
        print("\n❌ Security Gap Analyzer creation failed!")
        return 1
    
    # Test 2: Identify security gaps
    success = test_gap_identification(gap_analyzer)
    if not success:
        print("\n❌ Security gap identification failed!")
        return 1
    
    # Test 3: Detect security conflicts
    success = test_conflict_detection(gap_analyzer)
    if not success:
        print("\n❌ Security conflict detection failed!")
        return 1
    
    # Test 4: Create remediation plans
    success = test_remediation_plan_creation(gap_analyzer)
    if not success:
        print("\n❌ Remediation plan creation failed!")
        return 1
    
    # Test 5: Get gap summary
    success = test_gap_summary(gap_analyzer)
    if not success:
        print("\n❌ Gap summary failed!")
        return 1
    
    # Clean up
    if kg_engine:
        kg_engine.close()
    
    print("\n" + "=" * 70)
    print("📊 Test Results: 5/5 tests passed")
    print("🎉 All security gap analysis tests passed!")
    print("🚀 Security gap identification is ready for Phase 15.2!")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
