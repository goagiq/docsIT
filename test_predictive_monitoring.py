#!/usr/bin/env python3
"""
Test script for Predictive Risk Monitoring and Alert Systems.

This script tests the predictive risk monitoring system to ensure it properly
monitors risks, detects anomalies, and creates alerts.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_predictive_monitoring_creation():
    """Test creating the predictive risk monitoring system."""
    try:
        from docsit.rmf.knowledge_graph import KnowledgeGraphEngine
        from docsit.rmf.predictive_monitoring import PredictiveRiskMonitoring
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Initialize predictive risk monitoring
        monitoring = PredictiveRiskMonitoring(kg_engine)
        
        print("✅ Successfully created Predictive Risk Monitoring System")
        return True, monitoring, kg_engine
        
    except Exception as e:
        print(f"❌ Failed to create Predictive Risk Monitoring System: {e}")
        return False, None, None

def test_risk_score_calculation(monitoring):
    """Test calculating risk scores for different entities."""
    try:
        print("\n🧪 Testing: Risk Score Calculation")
        print("-" * 40)
        
        # Test risk score calculation for different entity types
        test_entities = [
            ("TEST-REQ-001", "requirement"),
            ("TEST-SYS-001", "system"),
            ("TEST-CTRL-001", "security_control")
        ]
        
        for entity_id, entity_type in test_entities:
            risk_score = monitoring.calculate_risk_score(entity_id, entity_type)
            print(f"   {entity_type}: {entity_id} -> Risk Score: {risk_score:.3f}")
            
            # Validate risk score is within expected range
            if 0.0 <= risk_score <= 1.0:
                print(f"   ✅ Valid risk score for {entity_type}")
            else:
                print(f"   ❌ Invalid risk score for {entity_type}")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Risk score calculation failed: {e}")
        return False

def test_anomaly_detection(monitoring):
    """Test anomaly detection capabilities."""
    try:
        print("\n🧪 Testing: Anomaly Detection")
        print("-" * 40)
        
        # Test anomaly detection for a test entity
        test_entity_id = "TEST-REQ-002"
        test_entity_type = "requirement"
        
        # First, calculate initial risk score
        initial_score = monitoring.calculate_risk_score(test_entity_id, test_entity_type)
        print(f"   Initial risk score: {initial_score:.3f}")
        
        # Try to detect anomalies
        anomaly = monitoring.detect_anomalies(test_entity_id, test_entity_type)
        
        if anomaly:
            print(f"   ✅ Anomaly detected: {anomaly.anomaly_id}")
            print(f"      Severity: {anomaly.severity}")
            print(f"      Confidence: {anomaly.confidence:.3f}")
            print(f"      Deviation Score: {anomaly.deviation_score:.3f}")
        else:
            print("   ✅ No anomalies detected (expected for new entity)")
        
        return True
        
    except Exception as e:
        print(f"❌ Anomaly detection failed: {e}")
        return False

def test_risk_alert_creation(monitoring):
    """Test creating risk alerts."""
    try:
        print("\n🧪 Testing: Risk Alert Creation")
        print("-" * 40)
        
        from docsit.rmf.predictive_monitoring import AlertType, AlertPriority, RiskLevel
        
        # Create a test risk alert
        alert_id = monitoring.create_risk_alert(
            alert_type=AlertType.RISK_ESCALATION,
            priority=AlertPriority.HIGH,
            risk_level=RiskLevel.HIGH,
            title="Test Risk Alert",
            description="This is a test risk alert for testing purposes",
            source_entity="TEST-REQ-003",
            source_type="requirement",
            risk_score=0.75
        )
        
        if alert_id:
            print(f"   ✅ Successfully created risk alert: {alert_id}")
        else:
            print("   ❌ Failed to create risk alert")
            return False
        
        # Create another alert with different parameters
        alert_id2 = monitoring.create_risk_alert(
            alert_type=AlertType.THRESHOLD_BREACH,
            priority=AlertPriority.IMMEDIATE,
            risk_level=RiskLevel.CRITICAL,
            title="Critical Threshold Breach",
            description="Risk threshold has been breached",
            source_entity="TEST-SYS-002",
            source_type="system",
            risk_score=0.95
        )
        
        if alert_id2:
            print(f"   ✅ Successfully created critical alert: {alert_id2}")
        else:
            print("   ❌ Failed to create critical alert")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Risk alert creation failed: {e}")
        return False

def test_monitoring_summary(monitoring):
    """Test getting monitoring summary and analysis."""
    try:
        print("\n🧪 Testing: Monitoring Summary and Analysis")
        print("-" * 40)
        
        # Get summary of all monitoring activities
        summary = monitoring.get_monitoring_summary()
        
        if summary:
            print("✅ Monitoring summary retrieved successfully:")
            print(f"   Total alerts: {summary.get('total_alerts', 0)}")
            print(f"   Total anomalies: {summary.get('total_anomalies', 0)}")
            print(f"   Open alerts: {summary.get('open_alerts', 0)}")
            print(f"   Critical alerts: {summary.get('critical_alerts', 0)}")
            print(f"   High priority alerts: {summary.get('high_priority_alerts', 0)}")
            
            if summary.get('alerts_by_priority'):
                print("   Alerts by priority:")
                for priority, status_counts in summary['alerts_by_priority'].items():
                    print(f"     {priority}:")
                    for status, count in status_counts.items():
                        print(f"       {status}: {count}")
            
            if summary.get('anomalies_by_severity'):
                print("   Anomalies by severity:")
                for severity, count in summary['anomalies_by_severity'].items():
                    print(f"     {severity}: {count}")
        else:
            print("✅ No monitoring data found in summary")
        
        return True
        
    except Exception as e:
        print(f"❌ Monitoring summary failed: {e}")
        return False

def test_risk_thresholds(monitoring):
    """Test risk threshold functionality."""
    try:
        print("\n🧪 Testing: Risk Thresholds")
        print("-" * 40)
        
        # Check if risk thresholds are properly initialized
        thresholds = monitoring.risk_thresholds
        
        if thresholds:
            print("✅ Risk thresholds initialized:")
            for entity_type, levels in thresholds.items():
                print(f"   {entity_type}:")
                for level, threshold in levels.items():
                    print(f"     {level}: {threshold:.3f}")
        else:
            print("❌ Risk thresholds not initialized")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Risk threshold testing failed: {e}")
        return False

def test_comprehensive_monitoring(monitoring):
    """Test comprehensive monitoring workflow."""
    try:
        print("\n🧪 Testing: Comprehensive Monitoring Workflow")
        print("-" * 40)
        
        # Create a test entity and monitor it
        test_entity_id = "TEST-COMPREHENSIVE-001"
        test_entity_type = "requirement"
        
        # Step 1: Calculate initial risk score
        initial_score = monitoring.calculate_risk_score(test_entity_id, test_entity_type)
        print(f"   Step 1 - Initial risk score: {initial_score:.3f}")
        
        # Step 2: Check for anomalies
        anomaly = monitoring.detect_anomalies(test_entity_id, test_entity_type)
        if anomaly:
            print(f"   Step 2 - Anomaly detected: {anomaly.anomaly_id}")
        else:
            print("   Step 2 - No anomalies detected")
        
        # Step 3: Create alert if risk is high
        if initial_score > 0.7:
            alert_id = monitoring.create_risk_alert(
                alert_type="risk_escalation",
                priority="high",
                risk_level="high",
                title="High Risk Requirement Detected",
                description=f"Requirement {test_entity_id} has high risk score: {initial_score:.3f}",
                source_entity=test_entity_id,
                source_type=test_entity_type,
                risk_score=initial_score
            )
            if alert_id:
                print(f"   Step 3 - High risk alert created: {alert_id}")
            else:
                print("   Step 3 - Failed to create high risk alert")
        else:
            print("   Step 3 - Risk level acceptable, no alert needed")
        
        print("   ✅ Comprehensive monitoring workflow completed")
        return True
        
    except Exception as e:
        print(f"❌ Comprehensive monitoring workflow failed: {e}")
        return False

def main():
    """Run all predictive monitoring tests."""
    print("🚀 Testing Predictive Risk Monitoring and Alert Systems")
    print("=" * 70)
    
    # Test 1: Create predictive monitoring system
    success, monitoring, kg_engine = test_predictive_monitoring_creation()
    if not success:
        print("\n❌ Predictive Risk Monitoring System creation failed!")
        return 1
    
    # Test 2: Test risk score calculation
    success = test_risk_score_calculation(monitoring)
    if not success:
        print("\n❌ Risk score calculation failed!")
        return 1
    
    # Test 3: Test anomaly detection
    success = test_anomaly_detection(monitoring)
    if not success:
        print("\n❌ Anomaly detection failed!")
        return 1
    
    # Test 4: Test risk alert creation
    success = test_risk_alert_creation(monitoring)
    if not success:
        print("\n❌ Risk alert creation failed!")
        return 1
    
    # Test 5: Test monitoring summary
    success = test_monitoring_summary(monitoring)
    if not success:
        print("\n❌ Monitoring summary failed!")
        return 1
    
    # Test 6: Test risk thresholds
    success = test_risk_thresholds(monitoring)
    if not success:
        print("\n❌ Risk threshold testing failed!")
        return 1
    
    # Test 7: Test comprehensive monitoring workflow
    success = test_comprehensive_monitoring(monitoring)
    if not success:
        print("\n❌ Comprehensive monitoring workflow failed!")
        return 1
    
    # Clean up
    if kg_engine:
        kg_engine.close()
    
    print("\n" + "=" * 70)
    print("📊 Test Results: 7/7 tests passed")
    print("🎉 All predictive monitoring tests passed!")
    print("🚀 Predictive risk monitoring and alert systems are ready for Phase 15.4!")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
