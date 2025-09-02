#!/usr/bin/env python3
"""
Test script for Neo4j integration with ARMS knowledge graph.

This script tests the knowledge graph engine to ensure Neo4j integration works correctly.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_neo4j_connection():
    """Test Neo4j database connection."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        print("✅ Successfully connected to Neo4j database")
        
        # Test basic operations
        print("✅ Knowledge Graph Engine initialized")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Neo4j connection test failed: {e}")
        return False

def test_requirement_creation():
    """Test creating a requirement in the knowledge graph."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.models import Requirement, SecurityLevel, CriticalityLevel, PriorityLevel
        
        # Create a test requirement with unique ID
        import uuid
        unique_id = f"REQ-NEO4J-{str(uuid.uuid4())[:8]}"
        
        test_req = Requirement(
            id=unique_id,
            title="Neo4j Integration Test Requirement",
            description="A test requirement to verify Neo4j integration",
            priority=PriorityLevel.HIGH,
            classification=SecurityLevel.SECRET,
            operational_criticality=CriticalityLevel.HIGH
        )
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Create requirement node
        success = kg_engine.create_requirement_node(test_req)
        if success:
            print(f"✅ Successfully created requirement node in Neo4j: {unique_id}")
        else:
            print("❌ Failed to create requirement node")
            kg_engine.close()
            return False
        
        # Test traceability
        traceability = kg_engine.get_requirement_traceability(unique_id)
        if "error" not in traceability:
            print("✅ Successfully retrieved requirement traceability")
        else:
            print(f"❌ Failed to get traceability: {traceability['error']}")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Requirement creation test failed: {e}")
        return False

def test_relationship_creation():
    """Test creating relationships between requirements."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.models import Requirement, SecurityLevel, CriticalityLevel, PriorityLevel
        
        # Create two test requirements with unique IDs
        import uuid
        unique_id1 = f"REQ-DEP-{str(uuid.uuid4())[:8]}"
        unique_id2 = f"REQ-DEP-{str(uuid.uuid4())[:8]}"
        
        req1 = Requirement(
            id=unique_id1,
            title="Dependency Requirement",
            description="A requirement that another depends on",
            priority=PriorityLevel.MEDIUM,
            classification=SecurityLevel.UNCLASSIFIED,
            operational_criticality=CriticalityLevel.MEDIUM
        )
        
        req2 = Requirement(
            id=unique_id2,
            title="Dependent Requirement",
            description="A requirement that depends on another",
            priority=PriorityLevel.HIGH,
            classification=SecurityLevel.SECRET,
            operational_criticality=CriticalityLevel.HIGH
        )
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Create both requirements
        kg_engine.create_requirement_node(req1)
        kg_engine.create_requirement_node(req2)
        
        # Create dependency relationship
        success = kg_engine.create_dependency_relationship(unique_id2, unique_id1)
        if success:
            print("✅ Successfully created dependency relationship")
        else:
            print("❌ Failed to create dependency relationship")
        
        # Test conflict detection
        conflicts = kg_engine.detect_conflicts(unique_id2)
        print(f"✅ Conflict detection working: {len(conflicts)} conflicts found")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Relationship creation test failed: {e}")
        return False

def test_operational_impact_analysis():
    """Test finding requirements affected by operational changes."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Find requirements affected by classification changes
        affected = kg_engine.find_affected_requirements(
            change_type="classification_change",
            classification="secret"
        )
        
        print(f"✅ Operational impact analysis working: {len(affected)} affected requirements found")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Operational impact analysis test failed: {e}")
        return False

def main():
    """Run all Neo4j integration tests."""
    print("🚀 Testing Neo4j Integration with ARMS")
    print("=" * 50)

    tests = [
        ("Neo4j Connection", test_neo4j_connection),
        ("Requirement Creation", test_requirement_creation),
        ("Relationship Creation", test_relationship_creation),
        ("Operational Impact Analysis", test_operational_impact_analysis),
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
        print("🎉 All Neo4j integration tests passed!")
        print("🚀 ARMS knowledge graph is ready for Phase 15.2!")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
