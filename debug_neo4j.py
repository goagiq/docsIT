#!/usr/bin/env python3
"""
Debug script to check Neo4j database contents and identify constraint violations.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def check_database_contents():
    """Check what's currently in the Neo4j database."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        print("🔍 Checking Neo4j database contents...")
        print("=" * 50)
        
        with kg_engine.driver.session() as session:
            # Check for existing requirements
            print("\n📋 Existing Requirements:")
            query = "MATCH (r:Requirement) RETURN r.id, r.title LIMIT 10"
            result = session.run(query)
            requirements = list(result)
            
            if requirements:
                for req in requirements:
                    print(f"   ID: {req['r.id']}, Title: {req['r.title']}")
            else:
                print("   No requirements found")
            
            # Check for existing change records
            print("\n📝 Existing Change Records:")
            query = "MATCH (c:ChangeRecord) RETURN c.change_id, c.requirement_id, c.change_type LIMIT 10"
            result = session.run(query)
            changes = list(result)
            
            if changes:
                for change in changes:
                    print(f"   Change ID: {change['c.change_id']}")
                    print(f"     Requirement: {change['c.requirement_id']}")
                    print(f"     Type: {change['c.change_type']}")
            else:
                print("   No change records found")
            
            # Check for existing version history
            print("\n📚 Existing Version History:")
            query = "MATCH (vh:VersionHistory) RETURN vh.requirement_id, vh.current_version, vh.total_changes LIMIT 10"
            result = session.run(query)
            histories = list(result)
            
            if histories:
                for hist in histories:
                    print(f"   Requirement: {hist['vh.requirement_id']}")
                    print(f"     Version: {hist['vh.current_version']}, Changes: {hist['vh.total_changes']}")
            else:
                print("   No version history found")
            
            # Check for any constraint violations
            print("\n⚠️  Checking for potential constraint issues...")
            query = "MATCH (r:Requirement) RETURN count(r) as total_reqs"
            result = session.run(query)
            total_reqs = result.single()['total_reqs']
            print(f"   Total requirements: {total_reqs}")
            
            # Check for duplicate IDs
            query = """
            MATCH (r:Requirement)
            WITH r.id as req_id, collect(r) as nodes
            WHERE size(nodes) > 1
            RETURN req_id, size(nodes) as count
            """
            result = session.run(query)
            duplicates = list(result)
            
            if duplicates:
                print("   ⚠️  DUPLICATE IDs FOUND:")
                for dup in duplicates:
                    print(f"     ID: {dup['req_id']}, Count: {dup['count']}")
            else:
                print("   ✅ No duplicate IDs found")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Database check failed: {e}")
        return False

def cleanup_test_data():
    """Clean up any test data that might be causing conflicts."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        print("\n🧹 Cleaning up test data...")
        print("=" * 50)
        
        with kg_engine.driver.session() as session:
            # Remove test requirements (those starting with REQ-VC-)
            query = "MATCH (r:Requirement) WHERE r.id STARTS WITH 'REQ-VC-' RETURN count(r) as count"
            result = session.run(query)
            count = result.single()['count']
            print(f"   Found {count} test requirements to remove")
            
            if count > 0:
                # Remove related change records first
                query = """
                MATCH (r:Requirement)-[:RECORDS_CHANGE]-(c:ChangeRecord)
                WHERE r.id STARTS WITH 'REQ-VC-'
                DELETE c
                """
                session.run(query)
                print("   ✅ Removed related change records")
                
                # Remove version history
                query = """
                MATCH (vh:VersionHistory)-[:TRACKS_VERSION]-(r:Requirement)
                WHERE r.id STARTS WITH 'REQ-VC-'
                DELETE vh
                """
                session.run(query)
                print("   ✅ Removed version history")
                
                # Remove all relationships from test requirements first (more comprehensive)
                query = """
                MATCH (r:Requirement)-[rel]-(other)
                WHERE r.id STARTS WITH 'REQ-VC-'
                DELETE rel
                """
                session.run(query)
                print("   ✅ Removed outgoing relationships")
                
                query = """
                MATCH (other)-[rel]-(r:Requirement)
                WHERE r.id STARTS WITH 'REQ-VC-'
                DELETE rel
                """
                session.run(query)
                print("   ✅ Removed incoming relationships")
                
                # Now remove test requirements
                query = "MATCH (r:Requirement) WHERE r.id STARTS WITH 'REQ-VC-' DELETE r"
                session.run(query)
                print("   ✅ Removed test requirements")
            
            # Remove any orphaned change records
            query = """
            MATCH (c:ChangeRecord)
            WHERE NOT EXISTS((c)-[:RECORDS_CHANGE]->())
            RETURN count(c) as count
            """
            result = session.run(query)
            orphaned_count = result.single()['count']
            
            if orphaned_count > 0:
                query = """
                MATCH (c:ChangeRecord)
                WHERE NOT EXISTS((c)-[:RECORDS_CHANGE]->())
                DELETE c
                """
                session.run(query)
                print(f"   ✅ Removed {orphaned_count} orphaned change records")
            
            # Remove any orphaned version history
            query = """
            MATCH (vh:VersionHistory)
            WHERE NOT EXISTS((vh)-[:TRACKS_VERSION]->())
            RETURN count(vh) as count
            """
            result = session.run(query)
            orphaned_vh_count = result.single()['count']
            
            if orphaned_vh_count > 0:
                query = """
                MATCH (vh:VersionHistory)
                WHERE NOT EXISTS((vh)-[:TRACKS_VERSION]->())
                DELETE vh
                """
                session.run(query)
                print(f"   ✅ Removed {orphaned_vh_count} orphaned version history records")
        
        kg_engine.close()
        return True
        
    except Exception as e:
        print(f"❌ Cleanup failed: {e}")
        return False

def main():
    """Run database debugging and cleanup."""
    print("🚀 Neo4j Database Debug and Cleanup")
    print("=" * 50)
    
    # First check what's in the database
    if not check_database_contents():
        print("❌ Failed to check database contents")
        return 1
    
    # Then clean up any test data
    if not cleanup_test_data():
        print("❌ Failed to cleanup test data")
        return 1
    
    print("\n✅ Database debugging and cleanup completed successfully!")
    print("🎯 You can now run the version control tests again.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
