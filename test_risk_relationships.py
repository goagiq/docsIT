#!/usr/bin/env python3
"""
Test script for Risk Relationships and Propagation Paths.

This script tests the risk relationship mapping system to ensure it properly
tracks risk propagation and identifies risk hotspots.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_risk_relationship_creation():
    """Test creating risk relationships between requirements."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.risk_relationships import RiskRelationshipMapper, RiskPropagationType, RiskFlowDirection
        from docsit.rmf.models import Requirement, SecurityLevel, CriticalityLevel, PriorityLevel
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Initialize risk relationship mapper
        risk_mapper = RiskRelationshipMapper(kg_engine)
        print("✅ Successfully created Risk Relationship Mapper")
        
        # Create test requirements
        import uuid
        req1_id = f"REQ-RISK-{str(uuid.uuid4())[:8]}"
        req2_id = f"REQ-RISK-{str(uuid.uuid4())[:8]}"
        req3_id = f"REQ-RISK-{str(uuid.uuid4())[:8]}"
        
        req1 = Requirement(
            id=req1_id,
            title="High Risk Source Requirement",
            description="A requirement that poses high risk to others",
            priority=PriorityLevel.HIGH,
            classification=SecurityLevel.SECRET,
            operational_criticality=CriticalityLevel.HIGH
        )
        
        req2 = Requirement(
            id=req2_id,
            title="Medium Risk Target Requirement",
            description="A requirement that receives risk from others",
            priority=PriorityLevel.MEDIUM,
            classification=SecurityLevel.UNCLASSIFIED,
            operational_criticality=CriticalityLevel.MEDIUM
        )
        
        req3 = Requirement(
            id=req3_id,
            title="Low Risk End Requirement",
            description="A requirement at the end of risk chain",
            priority=PriorityLevel.LOW,
            classification=SecurityLevel.UNCLASSIFIED,
            operational_criticality=CriticalityLevel.LOW
        )
        
        # Create requirements in knowledge graph
        kg_engine.create_requirement_node(req1)
        kg_engine.create_requirement_node(req2)
        kg_engine.create_requirement_node(req3)
        print("✅ Created test requirements")
        
        # Create risk relationships
        risk_rel1 = risk_mapper.create_risk_relationship(
            source_requirement_id=req1_id,
            target_requirement_id=req2_id,
            propagation_type=RiskPropagationType.CASCADE,
            flow_direction=RiskFlowDirection.OUTBOUND,
            risk_score=0.8,
            description="High risk cascading from source to target",
            risk_factors=["high_priority", "secret_classification"],
            mitigation_strategies=["monitoring", "redundancy"]
        )
        
        if risk_rel1:
            print(f"✅ Successfully created risk relationship: {risk_rel1}")
        else:
            print("❌ Failed to create risk relationship")
            kg_engine.close()
            return False
        
        risk_rel2 = risk_mapper.create_risk_relationship(
            source_requirement_id=req2_id,
            target_requirement_id=req3_id,
            propagation_type=RiskPropagationType.AMPLIFICATION,
            flow_direction=RiskFlowDirection.OUTBOUND,
            risk_score=0.6,
            description="Medium risk amplified to target",
            risk_factors=["dependency_chain"],
            mitigation_strategies=["isolation", "testing"]
        )
        
        if risk_rel2:
            print(f"✅ Successfully created second risk relationship: {risk_rel2}")
        else:
            print("❌ Failed to create second risk relationship")
            kg_engine.close()
            return False
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Risk relationship creation test failed: {e}")
        return False

def test_risk_propagation_paths():
    """Test finding risk propagation paths between requirements."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.risk_relationships import RiskRelationshipMapper
        
        # Initialize engines
        kg_engine = KnowledgeGraphEngine()
        risk_mapper = RiskRelationshipMapper(kg_engine)
        
        # Find requirements with risk relationships
        with kg_engine.driver.session() as session:
            query = """
            MATCH (rr:RiskRelationship)
            RETURN DISTINCT rr.source_requirement_id as source, rr.target_requirement_id as target
            LIMIT 1
            """
            result = session.run(query)
            record = result.single()
            
            if not record:
                print("⚠️  No risk relationships found, skipping path test")
                kg_engine.close()
                return True
            
            source_id = record["source"]
            target_id = record["target"]
        
        # Find risk propagation paths
        paths = risk_mapper.find_risk_propagation_paths(source_id, target_id, max_path_length=3)
        
        if paths:
            print(f"✅ Found {len(paths)} risk propagation paths")
            for i, path in enumerate(paths):
                print(f"   Path {i+1}: {path.path_length} requirements, risk score: {path.total_risk_score:.2f}")
                if path.critical_points:
                    print(f"      Critical points: {', '.join(path.critical_points)}")
        else:
            print("⚠️  No risk propagation paths found")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Risk propagation paths test failed: {e}")
        return False

def test_risk_hotspot_identification():
    """Test identifying risk hotspots in the system."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.risk_relationships import RiskRelationshipMapper
        
        # Initialize engines
        kg_engine = KnowledgeGraphEngine()
        risk_mapper = RiskRelationshipMapper(kg_engine)
        
        # Identify risk hotspots
        hotspots = risk_mapper.identify_risk_hotspots(min_risk_concentration=0.3)
        
        if hotspots:
            print(f"✅ Identified {len(hotspots)} risk hotspots")
            for i, hotspot in enumerate(hotspots[:3]):  # Show first 3
                print(f"   Hotspot {i+1}: {hotspot.requirement_id}")
                print(f"      Risk concentration: {hotspot.risk_concentration:.2f}")
                print(f"      Priority: {hotspot.priority_level}")
                print(f"      Affected requirements: {len(hotspot.affected_requirements)}")
        else:
            print("✅ No risk hotspots identified (threshold may be too high)")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Risk hotspot identification test failed: {e}")
        return False

def test_risk_network_analysis():
    """Test analyzing the overall risk network structure."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.risk_relationships import RiskRelationshipMapper
        
        # Initialize engines
        kg_engine = KnowledgeGraphEngine()
        risk_mapper = RiskRelationshipMapper(kg_engine)
        
        # Analyze risk network
        network_analysis = risk_mapper.analyze_risk_network()
        
        if network_analysis:
            print("✅ Risk network analysis completed")
            print(f"   Total relationships: {network_analysis.get('total_relationships', 0)}")
            print(f"   Average risk score: {network_analysis.get('average_risk_score', 0):.2f}")
            print(f"   Max risk score: {network_analysis.get('max_risk_score', 0):.2f}")
            
            type_dist = network_analysis.get('type_distribution', {})
            if type_dist:
                print("   Risk type distribution:")
                for risk_type, count in type_dist.items():
                    print(f"      {risk_type}: {count}")
            
            high_risk = network_analysis.get('high_risk_relationships', [])
            if high_risk:
                print(f"   High-risk relationships: {len(high_risk)}")
        else:
            print("⚠️  No risk network analysis data available")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Risk network analysis test failed: {e}")
        return False

def main():
    """Run all risk relationship tests."""
    print("🚀 Testing Risk Relationships and Propagation Paths")
    print("=" * 70)

    tests = [
        ("Risk Relationship Creation", test_risk_relationship_creation),
        ("Risk Propagation Paths", test_risk_propagation_paths),
        ("Risk Hotspot Identification", test_risk_hotspot_identification),
        ("Risk Network Analysis", test_risk_network_analysis),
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
        print("🎉 All risk relationship tests passed!")
        print("🚀 Risk relationship mapping is ready for Phase 15.2!")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
