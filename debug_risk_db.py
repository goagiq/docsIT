#!/usr/bin/env python3
"""
Debug script to check RiskRelationship nodes in the database.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def debug_risk_database():
    """Check what's in the RiskRelationship nodes."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        print("🔍 Checking RiskRelationship nodes in database...")
        print("=" * 50)
        
        with kg_engine.driver.session() as session:
            # Check for RiskRelationship nodes
            query = "MATCH (rr:RiskRelationship) RETURN rr LIMIT 3"
            result = session.run(query)
            relationships = list(result)
            
            if relationships:
                print(f"Found {len(relationships)} RiskRelationship nodes:")
                for i, record in enumerate(relationships):
                    rr = record["rr"]
                    print(f"\nRelationship {i+1}:")
                    print(f"  ID: {rr.get('relationship_id', 'N/A')}")
                    print(f"  Source: {rr.get('source_requirement_id', 'N/A')}")
                    print(f"  Target: {rr.get('target_requirement_id', 'N/A')}")
                    print(f"  Risk Score: {rr.get('risk_score', 'N/A')} (type: {type(rr.get('risk_score', 'N/A'))})")
                    print(f"  Propagation Type: {rr.get('propagation_type', 'N/A')}")
                    print(f"  Flow Direction: {rr.get('flow_direction', 'N/A')}")
                    print(f"  All properties: {list(rr.keys())}")
            else:
                print("No RiskRelationship nodes found")
            
            # Check for PROPAGATES_RISK relationships
            query = "MATCH ()-[rel:PROPAGATES_RISK]->() RETURN rel LIMIT 3"
            result = session.run(query)
            rels = list(result)
            
            if rels:
                print(f"\nFound {len(rels)} PROPAGATES_RISK relationships:")
                for i, record in enumerate(rels):
                    rel = record["rel"]
                    print(f"\nRelationship {i+1}:")
                    print(f"  Type: {rel.type}")
                    print(f"  Properties: {dict(rel)}")
            else:
                print("\nNo PROPAGATES_RISK relationships found")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Debug failed: {e}")
        return False

def main():
    """Run the debug script."""
    print("🚀 Risk Database Debug")
    print("=" * 50)
    
    if debug_risk_database():
        print("\n✅ Debug completed successfully!")
        return 0
    else:
        print("\n❌ Debug failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())
