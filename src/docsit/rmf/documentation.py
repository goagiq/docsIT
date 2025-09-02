"""
RMF Documentation Generator for docsIT.

This module provides RMF-specific documentation generation capabilities
that integrate with the main docsIT documentation system.
"""

import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from jinja2 import Environment, FileSystemLoader, Template

from .models import Requirement, SecurityControl, RiskAssessment
from .knowledge_graph import KnowledgeGraphEngine
from .security_controls import SecurityControlManager
from .compliance import ComplianceEngine
from .predictive_monitoring import PredictiveRiskMonitoring

logger = logging.getLogger(__name__)


class RMFDocumentationGenerator:
    """RMF-specific documentation generator."""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the RMF documentation generator."""
        self.config = config or {}
        self.output_dir = Path(self.config.get('rmf_output_dir', 'docs/rmf'))
        self.template_dir = Path(self.config.get('rmf_template_dir', 'templates/rmf'))
        
        # Initialize Jinja2 environment
        self.jinja_env = Environment(
            loader=FileSystemLoader(str(self.template_dir)),
            trim_blocks=True,
            lstrip_blocks=True
        )
        
        # Initialize RMF components
        try:
            self.kg_engine = KnowledgeGraphEngine()
            self.sc_manager = SecurityControlManager()
            self.compliance_engine = ComplianceEngine()
            self.monitoring = PredictiveRiskMonitoring()
        except Exception as e:
            logger.warning(f"Could not initialize RMF components: {e}")
            self.kg_engine = None
            self.sc_manager = None
            self.compliance_engine = None
            self.monitoring = None
        
        # Ensure output directory exists
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_requirement_documentation(self, requirement: Requirement) -> Dict[str, Any]:
        """Generate documentation for a single requirement."""
        try:
            template = self.jinja_env.get_template('requirement.md')
            
            # Render the template
            content = template.render(requirement=requirement)
            
            # Generate output filename
            filename = f"requirement_{requirement.id.replace(' ', '_').lower()}.md"
            output_path = self.output_dir / filename
            
            # Write the content
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            logger.info(f"Generated requirement documentation: {output_path}")
            
            return {
                'status': 'success',
                'output_path': str(output_path),
                'requirement_id': requirement.id,
                'filename': filename
            }
            
        except Exception as e:
            logger.error(f"Error generating requirement documentation: {e}")
            return {
                'status': 'error',
                'error': str(e),
                'requirement_id': requirement.id
            }
    
    def generate_compliance_report(self, system_name: str, 
                                 report_period: str = "Current Period") -> Dict[str, Any]:
        """Generate a comprehensive compliance report."""
        try:
            if not self.compliance_engine:
                return {'status': 'error', 'error': 'Compliance engine not available'}
            
            template = self.jinja_env.get_template('compliance_report.md')
            
            # Gather compliance data
            compliance_data = self._gather_compliance_data(system_name)
            
            # Render the template
            content = template.render(
                system_name=system_name,
                report_period=report_period,
                report_date=datetime.now(),
                report_id=f"COMP_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                **compliance_data
            )
            
            # Generate output filename
            filename = f"compliance_report_{datetime.now().strftime('%Y%m%d')}.md"
            output_path = self.output_dir / filename
            
            # Write the content
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            logger.info(f"Generated compliance report: {output_path}")
            
            return {
                'status': 'success',
                'output_path': str(output_path),
                'filename': filename,
                'system_name': system_name
            }
            
        except Exception as e:
            logger.error(f"Error generating compliance report: {e}")
            return {
                'status': 'error',
                'error': str(e),
                'system_name': system_name
            }
    
    def generate_rmf_dashboard(self, system_name: str) -> Dict[str, Any]:
        """Generate an RMF dashboard HTML file."""
        try:
            template = self.jinja_env.get_template('web/rmf_dashboard.html')
            
            # Gather dashboard data
            dashboard_data = self._gather_dashboard_data(system_name)
            
            # Render the template
            content = template.render(
                system_name=system_name,
                dashboard_id=f"DASH_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                last_updated=datetime.now(),
                **dashboard_data
            )
            
            # Generate output filename
            filename = f"rmf_dashboard_{system_name.lower().replace(' ', '_')}.html"
            output_path = self.output_dir / filename
            
            # Write the content
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            logger.info(f"Generated RMF dashboard: {output_path}")
            
            return {
                'status': 'success',
                'output_path': str(output_path),
                'filename': filename,
                'system_name': system_name
            }
            
        except Exception as e:
            logger.error(f"Error generating RMF dashboard: {e}")
            return {
                'status': 'error',
                'error': str(e),
                'system_name': system_name
            }
    
    def generate_all_requirement_docs(self) -> Dict[str, Any]:
        """Generate documentation for all requirements."""
        try:
            if not self.kg_engine:
                return {'status': 'error', 'error': 'Knowledge graph engine not available'}
            
            # Get all requirements
            requirements = self.kg_engine.get_all_requirements()
            
            if not requirements:
                return {'status': 'success', 'message': 'No requirements found', 'generated': 0}
            
            # Generate documentation for each requirement
            results = []
            for requirement in requirements:
                result = self.generate_requirement_documentation(requirement)
                results.append(result)
            
            # Count successful generations
            successful = sum(1 for r in results if r['status'] == 'success')
            failed = len(results) - successful
            
            logger.info(f"Generated documentation for {successful} requirements, {failed} failed")
            
            return {
                'status': 'success',
                'total_requirements': len(requirements),
                'successful': successful,
                'failed': failed,
                'results': results
            }
            
        except Exception as e:
            logger.error(f"Error generating all requirement docs: {e}")
            return {
                'status': 'error',
                'error': str(e)
            }
    
    def _gather_compliance_data(self, system_name: str) -> Dict[str, Any]:
        """Gather compliance data for reporting."""
        try:
            # This would integrate with the actual compliance engine
            # For now, return sample data structure
            return {
                'overall_compliance_score': 85.5,
                'overall_risk_level': 'medium',
                'authorization_status': 'authorized',
                'compliant_controls_count': 42,
                'total_controls_count': 50,
                'partially_compliant_count': 5,
                'non_compliant_count': 3,
                'critical_issues_count': 1,
                'compliance_by_standard': [
                    {
                        'name': 'nist_sp_800_53',
                        'compliance_score': 87.0,
                        'status': 'compliant',
                        'implemented_count': 35,
                        'total_count': 40,
                        'control_families': [
                            {
                                'name': 'Access Control (AC)',
                                'compliance_score': 90.0,
                                'implemented_count': 9,
                                'total_count': 10
                            }
                        ],
                        'top_issues': [
                            {
                                'description': 'AC-2 not fully implemented',
                                'severity': 'medium'
                            }
                        ]
                    }
                ],
                'implementation_status': {
                    'implemented': 42,
                    'partially_implemented': 5,
                    'not_implemented': 3,
                    'effective': 38
                },
                'control_family_breakdown': [
                    {
                        'name': 'Access Control (AC)',
                        'total_controls': 10,
                        'implemented_controls': 9,
                        'compliance_rate': 90.0,
                        'key_controls': [
                            {
                                'control_id': 'AC-1',
                                'control_title': 'Access Control Policy and Procedures',
                                'status': 'implemented'
                            }
                        ]
                    }
                ],
                'risk_profile': {
                    'overall_score': 6.5,
                    'level': 'medium',
                    'trend': 'decreasing'
                },
                'risk_distribution': [
                    {'name': 'Low', 'count': 15, 'percentage': 30.0},
                    {'name': 'Medium', 'count': 25, 'percentage': 50.0},
                    {'name': 'High', 'count': 8, 'percentage': 16.0},
                    {'name': 'Critical', 'count': 2, 'percentage': 4.0}
                ],
                'high_risk_requirements': [
                    {
                        'title': 'Secure Data Transmission',
                        'id': 'REQ-001',
                        'risk_score': 8.5,
                        'risk_level': 'high',
                        'criticality': 'high',
                        'status': 'in_progress',
                        'next_assessment': datetime.now()
                    }
                ],
                'monitoring_status': {
                    'monitored_count': 45,
                    'total_count': 50,
                    'active_alerts': 2,
                    'last_check': datetime.now(),
                    'alerts': [
                        {
                            'severity': 'warning',
                            'message': 'Risk score increased for REQ-001',
                            'requirement_id': 'REQ-001'
                        }
                    ],
                    'performance_metrics': [
                        {'name': 'Response Time', 'value': 150, 'unit': 'ms'},
                        {'name': 'Uptime', 'value': 99.8, 'unit': '%'}
                    ]
                },
                'critical_actions': [
                    {
                        'priority': 'high',
                        'requirement_id': 'REQ-001',
                        'requirement_title': 'Secure Data Transmission',
                        'issue_description': 'Implement additional encryption controls',
                        'deadline': datetime.now(),
                        'responsible_party': 'Security Team',
                        'estimated_effort': '2 weeks'
                    }
                ],
                'upcoming_assessments': [
                    {
                        'requirement_id': 'REQ-002',
                        'requirement_title': 'User Authentication',
                        'date': datetime.now()
                    }
                ],
                'compliance_trends': [
                    {'period': 'Q1 2024', 'compliance_score': 82.0, 'change': '+', 'change_amount': 3.0},
                    {'period': 'Q2 2024', 'compliance_score': 85.5, 'change': '+', 'change_amount': 3.5}
                ],
                'risk_trends': [
                    {'period': 'Q1 2024', 'risk_score': 7.2, 'change': '-', 'change_amount': 0.8},
                    {'period': 'Q2 2024', 'risk_score': 6.5, 'change': '-', 'change_amount': 0.7}
                ],
                'immediate_recommendations': [
                    {
                        'title': 'Implement AC-2 controls',
                        'priority': 'high',
                        'impact': 'high',
                        'effort': 'medium',
                        'description': 'Complete implementation of access control account management'
                    }
                ],
                'short_term_recommendations': [
                    {
                        'title': 'Enhance monitoring coverage',
                        'priority': 'medium',
                        'impact': 'medium',
                        'effort': 'low',
                        'description': 'Extend continuous monitoring to all critical requirements'
                    }
                ],
                'long_term_recommendations': [
                    {
                        'title': 'Automate compliance assessment',
                        'priority': 'medium',
                        'impact': 'high',
                        'effort': 'high',
                        'description': 'Implement automated tools for continuous compliance monitoring'
                    }
                ],
                'compliance_standards': [
                    {
                        'name': 'NIST SP 800-53',
                        'version': 'Rev 5',
                        'last_updated': datetime.now(),
                        'scope': 'Information Systems',
                        'requirements_count': 40
                    }
                ],
                'risk_methodology': {
                    'calculation_method': 'NIST Risk Management Framework',
                    'scoring_scale': '0-10 (10 = highest risk)',
                    'assessment_frequency': 'Quarterly',
                    'review_process': 'Annual comprehensive review'
                },
                'monitoring_config': {
                    'frequency': 'Daily',
                    'alert_thresholds': ['High Risk (>7.0)', 'Medium Risk (>5.0)'],
                    'notification_channels': ['Email', 'Dashboard', 'Logs'],
                    'escalation_procedures': 'Automated escalation to security team'
                }
            }
        except Exception as e:
            logger.error(f"Error gathering compliance data: {e}")
            return {}
    
    def _gather_dashboard_data(self, system_name: str) -> Dict[str, Any]:
        """Gather data for the RMF dashboard."""
        try:
            # This would integrate with the actual RMF components
            # For now, return sample data structure
            return {
                'overall_compliance_score': 85.5,
                'overall_risk_level': 'medium',
                'overall_risk_score': 6.5,
                'risk_trend': 'decreasing',
                'total_controls': 50,
                'implemented_controls': 42,
                'effective_controls': 38,
                'control_coverage': 84.0,
                'authorization_status': 'authorized',
                'authorization_expiry': datetime.now(),
                'alerts': [
                    {
                        'severity': 'warning',
                        'message': 'Risk score increased for REQ-001',
                        'requirement_id': 'REQ-001'
                    }
                ],
                'compliance_by_standard': [
                    {
                        'name': 'nist_sp_800_53',
                        'compliance_score': 87.0,
                        'status': 'compliant',
                        'implemented_count': 35,
                        'total_count': 40
                    }
                ],
                'control_family_breakdown': [
                    {
                        'name': 'Access Control (AC)',
                        'total_controls': 10,
                        'implemented_controls': 9,
                        'compliance_rate': 90.0
                    }
                ],
                'risk_distribution': [
                    {'name': 'Low', 'count': 15, 'percentage': 30.0},
                    {'name': 'Medium', 'count': 25, 'percentage': 50.0},
                    {'name': 'High', 'count': 8, 'percentage': 16.0},
                    {'name': 'Critical', 'count': 2, 'percentage': 4.0}
                ],
                'high_risk_requirements': [
                    {
                        'title': 'Secure Data Transmission',
                        'risk_score': 8.5,
                        'risk_level': 'high',
                        'criticality': 'high',
                        'status': 'in_progress',
                        'next_assessment': datetime.now()
                    }
                ],
                'monitoring_status': {
                    'monitored_count': 45,
                    'total_count': 50,
                    'active_alerts': 2,
                    'last_check': datetime.now(),
                    'performance_metrics': [
                        {'name': 'Response Time', 'value': 150, 'unit': 'ms'},
                        {'name': 'Uptime', 'value': 99.8, 'unit': '%'}
                    ]
                },
                'critical_actions': [
                    {
                        'priority': 'high',
                        'requirement_title': 'Secure Data Transmission',
                        'requirement_id': 'REQ-001'
                    }
                ],
                'upcoming_assessments': [
                    {
                        'requirement_title': 'User Authentication',
                        'date': datetime.now()
                    }
                ]
            }
        except Exception as e:
            logger.error(f"Error gathering dashboard data: {e}")
            return {}
    
    def enhance_existing_docs_with_rmf(self, module_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Enhance existing module documentation with RMF information."""
        try:
            if not self.kg_engine:
                return module_analysis
            
            # Extract module information
            module_name = module_analysis.get('name', '')
            module_path = module_analysis.get('path', '')
            
            # Look up RMF information for this module
            rmf_info = self._get_module_rmf_info(module_name, module_path)
            
            if rmf_info:
                module_analysis['module_rmf_info'] = rmf_info
                
                # Enhance function information
                for function in module_analysis.get('functions', []):
                    function['rmf_info'] = self._get_function_rmf_info(
                        module_name, function['name']
                    )
                
                # Enhance class information
                for class_info in module_analysis.get('classes', []):
                    class_info['rmf_info'] = self._get_class_rmf_info(
                        module_name, class_info['name']
                    )
                    
                    # Enhance method information
                    for method in class_info.get('methods', []):
                        method['rmf_info'] = self._get_method_rmf_info(
                            module_name, class_info['name'], method['name']
                        )
            
            return module_analysis
            
        except Exception as e:
            logger.error(f"Error enhancing module with RMF info: {e}")
            return module_analysis
    
    def _get_module_rmf_info(self, module_name: str, module_path: str) -> Optional[Dict[str, Any]]:
        """Get RMF information for a module."""
        try:
            # This would query the knowledge graph for module-level RMF information
            # For now, return sample data
            return {
                'security_level': 'secret',
                'criticality': 'high',
                'risk_level': 'medium',
                'security_controls': [
                    {
                        'control_id': 'AC-1',
                        'control_title': 'Access Control Policy and Procedures',
                        'implementation_status': 'implemented'
                    }
                ],
                'compliance_status': {
                    'score': 85.0,
                    'status': 'compliant',
                    'last_assessment': datetime.now()
                },
                'risk_assessment': {
                    'risk_score': 6.5,
                    'risk_level': 'medium',
                    'trend': 'decreasing',
                    'next_assessment': datetime.now()
                },
                'external_references': {
                    'NIST': 'https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final',
                    'DoD': 'https://www.esd.whs.mil/Portals/54/Documents/DD/issuances/dodi/851001p.pdf'
                }
            }
        except Exception as e:
            logger.error(f"Error getting module RMF info: {e}")
            return None
    
    def _get_function_rmf_info(self, module_name: str, function_name: str) -> Optional[Dict[str, Any]]:
        """Get RMF information for a function."""
        try:
            # This would query the knowledge graph for function-level RMF information
            # For now, return sample data
            return {
                'security_impact': 'medium',
                'data_classification': 'secret',
                'access_control': 'role_based'
            }
        except Exception as e:
            logger.error(f"Error getting function RMF info: {e}")
            return None
    
    def _get_class_rmf_info(self, module_name: str, class_name: str) -> Optional[Dict[str, Any]]:
        """Get RMF information for a class."""
        try:
            # This would query the knowledge graph for class-level RMF information
            # For now, return sample data
            return {
                'security_classification': 'secret',
                'criticality_level': 'high',
                'data_handling': 'encrypted'
            }
        except Exception as e:
            logger.error(f"Error getting class RMF info: {e}")
            return None
    
    def _get_method_rmf_info(self, module_name: str, class_name: str, method_name: str) -> Optional[Dict[str, Any]]:
        """Get RMF information for a method."""
        try:
            # This would query the knowledge graph for method-level RMF information
            # For now, return sample data
            return {
                'security_level': 'secret',
                'access_requirements': ['top_secret_clearance', 'need_to_know']
            }
        except Exception as e:
            logger.error(f"Error getting method RMF info: {e}")
            return None


def create_rmf_documentation_generator(config: Optional[Dict[str, Any]] = None) -> Optional[RMFDocumentationGenerator]:
    """Create and return an RMF documentation generator instance if available."""
    try:
        return RMFDocumentationGenerator(config)
    except Exception as e:
        logger.warning(f"Could not create RMF documentation generator: {e}")
        return None
