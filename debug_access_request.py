#!/usr/bin/env python3
"""
Debug script to check AccessRequest nodes in the database.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def debug_access_requests():
    """Check what's in the AccessRequest nodes."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        print("🔍 Checking AccessRequest nodes in database...")
        print("=" * 50)
        
        with kg_engine.driver.session() as session:
            # Check for AccessRequest nodes
            query = "MATCH (ar:AccessRequest) RETURN ar LIMIT 3"
            result = session.run(query)
            requests = list(result)
            
            if requests:
                print(f"Found {len(requests)} AccessRequest nodes:")
                for i, record in enumerate(requests):
                    ar = record["ar"]
                    print(f"\nRequest {i+1}:")
                    print(f"  ID: {ar.get('request_id', 'N/A')}")
                    print(f"  Requester: {ar.get('requester_id', 'N/A')}")
                    print(f"  Boundary: {ar.get('boundary_id', 'N/A')}")
                    print(f"  Requested Access Level: {ar.get('requested_access_level', 'N/A')}")
                    print(f"  Status: {ar.get('status', 'N/A')}")
                    print(f"  Justification: {ar.get('justification', 'N/A')}")
                    print(f"  Business Need: {ar.get('business_need', 'N/A')}")
                    print(f"  All properties: {list(ar.keys())}")
            else:
                print("No AccessRequest nodes found")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Debug failed: {e}")
        return False

def main():
    """Run the debug script."""
    print("🚀 Access Request Debug")
    print("=" * 50)
    
    if debug_access_requests():
        print("\n✅ Debug completed successfully!")
        return 0
    else:
        print("\n❌ Debug failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())
