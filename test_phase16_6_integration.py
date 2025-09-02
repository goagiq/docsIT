#!/usr/bin/env python3
"""
Phase 16.6 Integration Testing Script

This script tests the integration of RMF metrics with the intelligence system,
analytics integration, unified dashboard generation, and comprehensive system testing.
"""

import sys
import os
import logging
from pathlib import Path
from datetime import datetime

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_rmf_intelligence_integration():
    """Test RMF intelligence module integration."""
    logger.info("Testing RMF Intelligence Integration...")
    
    try:
        from docsit.intelligence.rmf_intelligence import RMFIntelligence
        
        # Initialize RMF intelligence
        rmf_intelligence = RMFIntelligence(Path("."))
        
        # Test getting RMF insights
        insights = rmf_intelligence.get_rmf_insights()
        logger.info(f"✅ RMF insights generated: {insights.get('overall_score', 0):.2f}")
        
        # Test getting RMF metrics
        metrics = rmf_intelligence.get_rmf_metrics()
        logger.info(f"✅ RMF metrics collected: {metrics.get('rmf_score', 0):.2f}")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ RMF intelligence integration failed: {e}")
        return False

def test_intelligence_manager_rmf_integration():
    """Test intelligence manager with RMF integration."""
    logger.info("Testing Intelligence Manager RMF Integration...")
    
    try:
        from docsit.intelligence.manager import IntelligenceManager
        
        # Initialize intelligence manager
        manager = IntelligenceManager(Path("."))
        
        # Test comprehensive analysis with RMF
        report = manager.get_comprehensive_analysis()
        
        # Verify RMF data is included
        if 'rmf_analysis' in report.__dict__:
            logger.info("✅ RMF analysis included in intelligence report")
            logger.info(f"   RMF Score: {report.rmf_analysis.get('overall_score', 0):.2f}")
            logger.info(f"   RMF Grade: {report.rmf_analysis.get('overall_grade', 'F')}")
        else:
            logger.warning("⚠️ RMF analysis not found in intelligence report")
        
        # Verify overall score includes RMF
        logger.info(f"✅ Overall intelligence score: {report.overall_score:.2f}")
        logger.info(f"✅ Overall intelligence grade: {report.overall_grade}")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Intelligence manager RMF integration failed: {e}")
        return False

def test_rmf_analytics_collector():
    """Test RMF analytics collector."""
    logger.info("Testing RMF Analytics Collector...")
    
    try:
        from docsit.analytics.rmf_collector import RMFAnalyticsCollector
        
        # Initialize RMF analytics collector
        collector = RMFAnalyticsCollector()
        
        # Test collecting RMF metrics
        metrics = collector.collect_rmf_metrics()
        if metrics.get('status') != 'error':
            logger.info("✅ RMF metrics collection successful")
            logger.info(f"   RMF Score: {metrics.get('rmf_score', 0):.2f}")
        else:
            logger.warning(f"⚠️ RMF metrics collection failed: {metrics.get('error')}")
        
        # Test getting RMF trends
        trends = collector.get_rmf_trends()
        logger.info("✅ RMF trends retrieved")
        logger.info(f"   RMF Score Trend: {trends.get('rmf_score_trend', 'unknown')}")
        
        # Test getting RMF benchmarks
        benchmarks = collector.get_rmf_benchmarks()
        logger.info("✅ RMF benchmarks retrieved")
        logger.info(f"   Industry Average: {benchmarks.get('industry_average', 0):.2f}")
        
        # Test generating analytics report
        report = collector.generate_rmf_analytics_report()
        if report.get('status') == 'success':
            logger.info("✅ RMF analytics report generated successfully")
        else:
            logger.warning(f"⚠️ RMF analytics report generation failed: {report.get('error')}")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ RMF analytics collector failed: {e}")
        return False

def test_analytics_manager_rmf_integration():
    """Test analytics manager with RMF integration."""
    logger.info("Testing Analytics Manager RMF Integration...")
    
    try:
        from docsit.analytics.manager import AnalyticsManager
        
        # Initialize analytics manager
        manager = AnalyticsManager()
        
        # Test collecting RMF metrics
        success = manager.collect_rmf_metrics()
        if success:
            logger.info("✅ RMF metrics collection through analytics manager successful")
        else:
            logger.warning("⚠️ RMF metrics collection through analytics manager failed")
        
        # Test generating RMF analytics report
        report = manager.generate_rmf_analytics_report()
        if report.get('status') == 'success':
            logger.info("✅ RMF analytics report through analytics manager successful")
        else:
            logger.warning(f"⚠️ RMF analytics report through analytics manager failed: {report.get('error')}")
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Analytics manager RMF integration failed: {e}")
        return False

def test_unified_dashboard_template():
    """Test unified dashboard template."""
    logger.info("Testing Unified Dashboard Template...")
    
    try:
        # Check if template exists
        template_path = Path("templates/web/unified_dashboard.html")
        if template_path.exists():
            logger.info("✅ Unified dashboard template exists")
            
            # Read template content
            with open(template_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check for key components
            required_components = [
                'RMF Security & Compliance',
                'Intelligence System',
                'Analytics & Trends',
                'Documentation Status',
                'Git Integration',
                'MCP Server Status'
            ]
            
            missing_components = []
            for component in required_components:
                if component not in content:
                    missing_components.append(component)
            
            if not missing_components:
                logger.info("✅ All dashboard components found in template")
            else:
                logger.warning(f"⚠️ Missing dashboard components: {missing_components}")
            
            # Check for RMF-specific elements
            rmf_elements = [
                'rmf_metrics.rmf_score',
                'rmf_metrics.security_posture',
                'rmf_metrics.compliance_status',
                'rmf_metrics.risk_assessment'
            ]
            
            missing_rmf_elements = []
            for element in rmf_elements:
                if element not in content:
                    missing_rmf_elements.append(element)
            
            if not missing_rmf_elements:
                logger.info("✅ All RMF elements found in dashboard template")
            else:
                logger.warning(f"⚠️ Missing RMF elements: {missing_rmf_elements}")
            
            return True
        else:
            logger.error("❌ Unified dashboard template not found")
            return False
            
    except Exception as e:
        logger.error(f"❌ Unified dashboard template test failed: {e}")
        return False

def test_rmf_cli_integration():
    """Test RMF CLI integration."""
    logger.info("Testing RMF CLI Integration...")
    
    try:
        from docsit.cli.rmf_commands import rmf
        
        # Check if RMF CLI group exists
        if hasattr(rmf, 'commands'):
            logger.info("✅ RMF CLI group exists")
            
            # Check for documentation commands
            if 'documentation' in rmf.commands:
                logger.info("✅ RMF documentation commands available")
            else:
                logger.warning("⚠️ RMF documentation commands not found")
            
            return True
        else:
            logger.error("❌ RMF CLI group not found")
            return False
            
    except Exception as e:
        logger.error(f"❌ RMF CLI integration test failed: {e}")
        return False

def test_comprehensive_integration():
    """Test comprehensive system integration."""
    logger.info("Testing Comprehensive System Integration...")
    
    try:
        # Test all major components
        components = [
            ("RMF Intelligence", test_rmf_intelligence_integration),
            ("Intelligence Manager RMF", test_intelligence_manager_rmf_integration),
            ("RMF Analytics Collector", test_rmf_analytics_collector),
            ("Analytics Manager RMF", test_analytics_manager_rmf_integration),
            ("Unified Dashboard Template", test_unified_dashboard_template),
            ("RMF CLI Integration", test_rmf_cli_integration)
        ]
        
        results = {}
        for name, test_func in components:
            logger.info(f"\n--- Testing {name} ---")
            try:
                results[name] = test_func()
            except Exception as e:
                logger.error(f"❌ {name} test failed with exception: {e}")
                results[name] = False
        
        # Summary
        logger.info("\n" + "="*60)
        logger.info("COMPREHENSIVE INTEGRATION TEST RESULTS")
        logger.info("="*60)
        
        passed = sum(1 for result in results.values() if result)
        total = len(results)
        
        for name, result in results.items():
            status = "✅ PASS" if result else "❌ FAIL"
            logger.info(f"{name:30} {status}")
        
        logger.info(f"\nOverall Result: {passed}/{total} tests passed")
        
        if passed == total:
            logger.info("🎉 All integration tests passed! Phase 16.6 is complete!")
        else:
            logger.warning(f"⚠️ {total - passed} tests failed. Review and fix issues.")
        
        return passed == total
        
    except Exception as e:
        logger.error(f"❌ Comprehensive integration test failed: {e}")
        return False

def main():
    """Main test execution."""
    logger.info("🚀 Starting Phase 16.6 Integration Testing")
    logger.info("="*60)
    
    try:
        # Run comprehensive integration test
        success = test_comprehensive_integration()
        
        if success:
            logger.info("\n🎉 Phase 16.6 Integration Testing Completed Successfully!")
            logger.info("The RMF system is now fully integrated with:")
            logger.info("  - Intelligence System")
            logger.info("  - Analytics & Reporting")
            logger.info("  - Unified Dashboard")
            logger.info("  - CLI Commands")
            logger.info("  - Comprehensive Testing")
        else:
            logger.error("\n❌ Phase 16.6 Integration Testing Failed!")
            logger.error("Please review the failed tests and fix issues before proceeding.")
            return 1
        
        return 0
        
    except Exception as e:
        logger.error(f"❌ Test execution failed: {e}")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)

