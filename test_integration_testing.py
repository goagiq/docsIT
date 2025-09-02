#!/usr/bin/env python3
"""
Test script for System Integration and Testing.

This script tests the comprehensive testing framework to ensure it properly
runs unit tests, integration tests, performance tests, and security tests.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_integration_testing_creation():
    """Test creating the system integration tester."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.integration_testing import SystemIntegrationTester
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Initialize system integration tester
        tester = SystemIntegrationTester(kg_engine)
        
        print("✅ Successfully created System Integration Tester")
        return True, tester, kg_engine
        
    except Exception as e:
        print(f"❌ Failed to create System Integration Tester: {e}")
        return False, None, None

def test_test_suite_creation(tester):
    """Test creating test suites and test cases."""
    try:
        print("\n🧪 Testing: Test Suite Creation")
        print("-" * 40)
        
        # Create a test suite
        suite_id = tester.create_test_suite(
            suite_name="ARMS Integration Test Suite",
            description="Comprehensive testing suite for ARMS system"
        )
        
        if suite_id:
            print(f"   ✅ Successfully created test suite: {suite_id}")
        else:
            print("   ❌ Failed to create test suite")
            return False
        
        # Add test cases
        test_case_ids = []
        
        # Unit test case
        test_id = tester.add_test_case(
            test_name="Knowledge Graph Engine Test",
            test_type="unit_test",
            severity="critical",
            description="Test knowledge graph engine functionality",
            expected_result="Engine initializes and connects successfully"
        )
        test_case_ids.append(test_id)
        
        # Integration test case
        test_id = tester.add_test_case(
            test_name="Requirement Integration Test",
            test_type="integration_test",
            severity="high",
            description="Test requirement creation and relationship mapping",
            expected_result="Requirements can be created and linked successfully"
        )
        test_case_ids.append(test_id)
        
        # Performance test case
        test_id = tester.add_test_case(
            test_name="Performance Test",
            test_type="performance_test",
            severity="medium",
            description="Test system performance under load",
            expected_result="System maintains acceptable performance metrics"
        )
        test_case_ids.append(test_id)
        
        print(f"   ✅ Successfully added {len(test_case_ids)} test cases")
        return True
        
    except Exception as e:
        print(f"❌ Test suite creation failed: {e}")
        return False

def test_unit_tests(tester):
    """Test running unit tests."""
    try:
        print("\n🧪 Testing: Unit Tests")
        print("-" * 40)
        
        # Run unit tests
        results = tester.run_unit_tests()
        
        if results:
            print("✅ Unit tests completed successfully:")
            print(f"   Total tests: {results.get('total_tests', 0)}")
            print(f"   Passed: {results.get('passed', 0)}")
            print(f"   Failed: {results.get('failed', 0)}")
            print(f"   Errors: {results.get('errors', 0)}")
            print(f"   Execution time: {results.get('execution_time', 0):.2f} seconds")
            
            # Check if tests passed
            if results.get('passed', 0) > 0:
                print("   ✅ Unit tests are working")
                return True
            else:
                print("   ❌ No unit tests passed")
                return False
        else:
            print("   ❌ Unit tests failed to run")
            return False
        
    except Exception as e:
        print(f"❌ Unit tests failed: {e}")
        return False

def test_integration_tests(tester):
    """Test running integration tests."""
    try:
        print("\n🧪 Testing: Integration Tests")
        print("-" * 40)
        
        # Run integration tests
        results = tester.run_integration_tests()
        
        if results:
            print("✅ Integration tests completed successfully:")
            print(f"   Total tests: {results.get('total_tests', 0)}")
            print(f"   Passed: {results.get('passed', 0)}")
            print(f"   Failed: {results.get('failed', 0)}")
            print(f"   Errors: {results.get('errors', 0)}")
            print(f"   Execution time: {results.get('execution_time', 0):.2f} seconds")
            
            # Check if tests passed
            if results.get('passed', 0) > 0:
                print("   ✅ Integration tests are working")
                return True
            else:
                print("   ❌ No integration tests passed")
                return False
        else:
            print("   ❌ Integration tests failed to run")
            return False
        
    except Exception as e:
        print(f"❌ Integration tests failed: {e}")
        return False

def test_performance_tests(tester):
    """Test running performance tests."""
    try:
        print("\n🧪 Testing: Performance Tests")
        print("-" * 40)
        
        # Define performance test scenarios
        performance_scenarios = [
            {
                "name": "Requirement Creation Performance",
                "type": "requirement_creation",
                "num_requirements": 50,
                "batch_size": 5
            },
            {
                "name": "Relationship Query Performance",
                "type": "relationship_query",
                "query_type": "dependencies",
                "num_iterations": 25
            },
            {
                "name": "Risk Calculation Performance",
                "type": "risk_calculation",
                "num_entities": 25
            }
        ]
        
        # Run performance tests
        results = tester.run_performance_tests(performance_scenarios)
        
        if results:
            print("✅ Performance tests completed successfully:")
            print(f"   Total scenarios: {results.get('total_scenarios', 0)}")
            
            # Check individual scenarios
            scenarios = results.get('scenarios', [])
            successful_scenarios = 0
            
            for scenario in scenarios:
                if scenario.get('status') == 'completed':
                    successful_scenarios += 1
                    metrics = scenario.get('metrics', {})
                    print(f"   ✅ {scenario.get('name', 'Unknown')}: {metrics.get('throughput_ops_per_sec', 0):.2f} ops/sec")
                else:
                    print(f"   ❌ {scenario.get('name', 'Unknown')}: {scenario.get('error', 'Unknown error')}")
            
            # Check overall metrics
            overall_metrics = results.get('overall_metrics', {})
            if overall_metrics:
                print(f"   Overall execution time: {overall_metrics.get('total_execution_time', 0):.2f} seconds")
                print(f"   Average throughput: {overall_metrics.get('average_throughput', 0):.2f} ops/sec")
            
            if successful_scenarios > 0:
                print("   ✅ Performance tests are working")
                return True
            else:
                print("   ❌ No performance tests completed successfully")
                return False
        else:
            print("   ❌ Performance tests failed to run")
            return False
        
    except Exception as e:
        print(f"❌ Performance tests failed: {e}")
        return False

def test_security_tests(tester):
    """Test running security tests."""
    try:
        print("\n🧪 Testing: Security Tests")
        print("-" * 40)
        
        # Run security tests
        results = tester.run_security_tests()
        
        if results:
            print("✅ Security tests completed successfully:")
            print(f"   Total tests: {results.get('total_tests', 0)}")
            print(f"   Passed: {results.get('passed', 0)}")
            print(f"   Failed: {results.get('failed', 0)}")
            print(f"   Errors: {results.get('errors', 0)}")
            print(f"   Security score: {results.get('security_score', 0):.2f}")
            print(f"   Execution time: {results.get('execution_time', 0):.2f} seconds")
            
            # Check if tests passed
            if results.get('passed', 0) > 0:
                print("   ✅ Security tests are working")
                return True
            else:
                print("   ❌ No security tests passed")
                return False
        else:
            print("   ❌ Security tests failed to run")
            return False
        
    except Exception as e:
        print(f"❌ Security tests failed: {e}")
        return False

def test_comprehensive_report(tester):
    """Test generating comprehensive test report."""
    try:
        print("\n🧪 Testing: Comprehensive Test Report")
        print("-" * 40)
        
        # Generate comprehensive test report
        report = tester.generate_test_report()
        
        if report:
            print("✅ Comprehensive test report generated successfully:")
            print(f"   Report ID: {report.get('report_id', 'N/A')}")
            print(f"   Generated Date: {report.get('generated_date', 'N/A')}")
            
            # Check test summary
            test_summary = report.get('test_summary', {})
            if test_summary:
                print(f"   Total tests: {test_summary.get('total_tests', 0)}")
                print(f"   Total passed: {test_summary.get('total_passed', 0)}")
                print(f"   Total failed: {test_summary.get('total_failed', 0)}")
                print(f"   Overall success rate: {test_summary.get('overall_success_rate', 0):.2%}")
                print(f"   Security score: {test_summary.get('security_score', 0):.2f}")
            
            # Check recommendations
            recommendations = report.get('recommendations', [])
            if recommendations:
                print(f"   Recommendations: {len(recommendations)}")
                for i, rec in enumerate(recommendations[:3], 1):  # Show first 3
                    print(f"     {i}. {rec}")
                if len(recommendations) > 3:
                    print(f"     ... and {len(recommendations) - 3} more")
            
            print("   ✅ Comprehensive test report is working")
            return True
        else:
            print("   ❌ Failed to generate test report")
            return False
        
    except Exception as e:
        print(f"❌ Comprehensive test report failed: {e}")
        return False

def main():
    """Run all integration testing tests."""
    print("🚀 Testing System Integration and Testing Framework")
    print("=" * 70)
    
    # Test 1: Create integration tester
    success, tester, kg_engine = test_integration_testing_creation()
    if not success:
        print("\n❌ System Integration Tester creation failed!")
        return 1
    
    # Test 2: Test suite creation
    success = test_test_suite_creation(tester)
    if not success:
        print("\n❌ Test suite creation failed!")
        return 1
    
    # Test 3: Unit tests
    success = test_unit_tests(tester)
    if not success:
        print("\n❌ Unit tests failed!")
        return 1
    
    # Test 4: Integration tests
    success = test_integration_tests(tester)
    if not success:
        print("\n❌ Integration tests failed!")
        return 1
    
    # Test 5: Performance tests
    success = test_performance_tests(tester)
    if not success:
        print("\n❌ Performance tests failed!")
        return 1
    
    # Test 6: Security tests
    success = test_security_tests(tester)
    if not success:
        print("\n❌ Security tests failed!")
        return 1
    
    # Test 7: Comprehensive report
    success = test_comprehensive_report(tester)
    if not success:
        print("\n❌ Comprehensive test report failed!")
        return 1
    
    # Clean up
    if kg_engine:
        kg_engine.close()
    
    print("\n" + "=" * 70)
    print("📊 Test Results: 7/7 tests passed")
    print("🎉 All integration testing tests passed!")
    print("🚀 System integration and testing framework is ready for Phase 15.5!")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
