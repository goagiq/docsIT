#!/usr/bin/env python3
"""
Reset Neo4j database for testing purposes.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def reset_database():
    """Reset the entire Neo4j database."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        print("🧹 Resetting Neo4j database...")
        print("=" * 50)
        
        with kg_engine.driver.session() as session:
            # Delete all nodes and relationships
            query = "MATCH (n) DETACH DELETE n"
            session.run(query)
            print("✅ All nodes and relationships deleted")
            
            # Verify database is empty
            query = "MATCH (n) RETURN count(n) as count"
            result = session.run(query)
            count = result.single()['count']
            print(f"✅ Database now contains {count} nodes")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Database reset failed: {e}")
        return False

def main():
    """Reset the database."""
    print("🚀 Neo4j Database Reset")
    print("=" * 50)
    
    if reset_database():
        print("\n✅ Database reset completed successfully!")
        print("🎯 You can now run the version control tests again.")
        return 0
    else:
        print("\n❌ Database reset failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())
