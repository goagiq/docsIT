"""
RMF MCP Tools for docsIT.

This module provides MCP tools for Risk Management Framework operations,
allowing AI assistants to interact with the RMF system.
"""

import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

# Import RMF modules
try:
    from ..rmf.models import (
        Requirement, SecurityLevel, CriticalityLevel, PriorityLevel,
        SecurityCategorization, ImpactLevel
    )
    from ..rmf.knowledge_graph import KnowledgeGraphEngine
    from ..rmf.security_controls import SecurityControlManager
    from ..rmf.risk_assessment import RiskAssessmentEngine
    from ..rmf.authorization import AuthorizationManager
    from ..rmf.compliance import ComplianceEngine
    from ..rmf.predictive_monitoring import PredictiveRiskMonitoring
    RMF_AVAILABLE = True
except ImportError as e:
    logging.warning(f"RMF modules not available: {e}")
    RMF_AVAILABLE = False

logger = logging.getLogger(__name__)


class RMFMCPServer:
    """RMF MCP Server providing tools for AI assistant interaction."""
    
    def __init__(self):
        """Initialize RMF MCP Server."""
        if not RMF_AVAILABLE:
            raise ImportError("RMF modules are not available")
        
        self.kg_engine = KnowledgeGraphEngine()
        self.sc_manager = SecurityControlManager()
        self.risk_engine = RiskAssessmentEngine()
        self.auth_manager = AuthorizationManager()
        self.compliance_engine = ComplianceEngine()
        self.monitoring = PredictiveRiskMonitoring()
        
        logger.info("RMF MCP Server initialized successfully")
    
    def get_tools(self) -> List[Dict[str, Any]]:
        """Get list of available RMF MCP tools."""
        return [
            {
                "name": "rmf_create_requirement",
                "description": "Create a new requirement in the RMF system",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "description": "Requirement title"},
                        "description": {"type": "string", "description": "Requirement description"},
                        "priority": {
                            "type": "string", 
                            "enum": ["low", "medium", "high", "critical"],
                            "description": "Requirement priority level"
                        },
                        "classification": {
                            "type": "string",
                            "enum": ["unclassified", "secret", "top_secret", "sci"],
                            "description": "Security classification level"
                        },
                        "criticality": {
                            "type": "string",
                            "enum": ["low", "medium", "high", "critical"],
                            "description": "Operational criticality level"
                        },
                        "tags": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Tags for the requirement"
                        }
                    },
                    "required": ["title", "description"]
                }
            },
            {
                "name": "rmf_get_requirement",
                "description": "Get requirement details by ID",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "requirement_id": {
                            "type": "string",
                            "description": "Requirement ID to retrieve"
                        }
                    },
                    "required": ["requirement_id"]
                }
            },
            {
                "name": "rmf_list_requirements",
                "description": "List requirements with optional filtering",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "priority": {
                            "type": "string",
                            "enum": ["low", "medium", "high", "critical"],
                            "description": "Filter by priority"
                        },
                        "classification": {
                            "type": "string",
                            "enum": ["unclassified", "secret", "top_secret", "sci"],
                            "description": "Filter by classification"
                        },
                        "tags": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Filter by tags"
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Maximum number of requirements to return"
                        }
                    }
                }
            },
            {
                "name": "rmf_update_requirement",
                "description": "Update an existing requirement",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "requirement_id": {
                            "type": "string",
                            "description": "Requirement ID to update"
                        },
                        "title": {"type": "string", "description": "New title"},
                        "description": {"type": "string", "description": "New description"},
                        "priority": {
                            "type": "string",
                            "enum": ["low", "medium", "high", "critical"]
                        },
                        "classification": {
                            "type": "string",
                            "enum": ["unclassified", "secret", "top_secret", "sci"]
                        },
                        "criticality": {
                            "type": "string",
                            "enum": ["low", "medium", "high", "critical"]
                        },
                        "tags": {
                            "type": "array",
                            "items": {"type": "string"}
                        }
                    },
                    "required": ["requirement_id"]
                }
            },
            {
                "name": "rmf_delete_requirement",
                "description": "Delete a requirement from the RMF system",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "requirement_id": {
                            "type": "string",
                            "description": "Requirement ID to delete"
                        }
                    },
                    "required": ["requirement_id"]
                }
            },
            {
                "name": "rmf_assess_security_control",
                "description": "Assess a security control for compliance",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "control_id": {
                            "type": "string",
                            "description": "Security control ID (e.g., AC-1)"
                        },
                        "system_id": {
                            "type": "string",
                            "description": "System ID for assessment"
                        }
                    },
                    "required": ["control_id"]
                }
            },
            {
                "name": "rmf_check_compliance",
                "description": "Check compliance with specified standards",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "standard": {
                            "type": "string",
                            "enum": ["dodaf", "naf", "rmf", "nist", "all"],
                            "description": "Compliance standard to check"
                        },
                        "format": {
                            "type": "string",
                            "enum": ["summary", "detailed", "json"],
                            "description": "Output format"
                        }
                    }
                }
            },
            {
                "name": "rmf_assess_risk",
                "description": "Perform risk assessment for requirements or systems",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "requirement_id": {
                            "type": "string",
                            "description": "Specific requirement ID to assess"
                        },
                        "system_id": {
                            "type": "string",
                            "description": "System ID for assessment"
                        },
                        "format": {
                            "type": "string",
                            "enum": ["summary", "detailed", "json"],
                            "description": "Output format"
                        }
                    }
                }
            },
            {
                "name": "rmf_monitor_risk",
                "description": "Monitor risk levels and generate alerts",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "system_id": {
                            "type": "string",
                            "description": "System ID to monitor"
                        },
                        "continuous": {
                            "type": "boolean",
                            "description": "Enable continuous monitoring"
                        },
                        "interval": {
                            "type": "integer",
                            "description": "Monitoring interval in seconds"
                        }
                    }
                }
            },
            {
                "name": "rmf_get_alerts",
                "description": "Get risk alerts with optional filtering",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "severity": {
                            "type": "string",
                            "enum": ["low", "medium", "high", "critical", "all"],
                            "description": "Alert severity level"
                        },
                        "active_only": {
                            "type": "boolean",
                            "description": "Show only active alerts"
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Maximum number of alerts to return"
                        }
                    }
                }
            },
            {
                "name": "rmf_get_system_status",
                "description": "Get RMF system status and health information",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "detailed": {
                            "type": "boolean",
                            "description": "Show detailed status information"
                        }
                    }
                }
            }
        ]
    
    def execute_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Execute an RMF MCP tool with the given arguments."""
        try:
            if tool_name == "rmf_create_requirement":
                return self._create_requirement(arguments)
            elif tool_name == "rmf_get_requirement":
                return self._get_requirement(arguments)
            elif tool_name == "rmf_list_requirements":
                return self._list_requirements(arguments)
            elif tool_name == "rmf_update_requirement":
                return self._update_requirement(arguments)
            elif tool_name == "rmf_delete_requirement":
                return self._delete_requirement(arguments)
            elif tool_name == "rmf_assess_security_control":
                return self._assess_security_control(arguments)
            elif tool_name == "rmf_check_compliance":
                return self._check_compliance(arguments)
            elif tool_name == "rmf_assess_risk":
                return self._assess_risk(arguments)
            elif tool_name == "rmf_monitor_risk":
                return self._monitor_risk(arguments)
            elif tool_name == "rmf_get_alerts":
                return self._get_alerts(arguments)
            elif tool_name == "rmf_get_system_status":
                return self._get_system_status(arguments)
            else:
                return {
                    "success": False,
                    "error": f"Unknown tool: {tool_name}"
                }
        except Exception as e:
            logger.error(f"Error executing RMF tool {tool_name}: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def _create_requirement(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new requirement."""
        try:
            # Parse arguments
            title = args.get("title")
            description = args.get("description")
            priority = PriorityLevel(args.get("priority", "medium"))
            classification = SecurityLevel(args.get("classification", "unclassified"))
            criticality = CriticalityLevel(args.get("criticality", "medium"))
            tags = args.get("tags", [])
            
            # Create requirement
            requirement = Requirement(
                id=f"REQ_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                title=title,
                description=description,
                priority=priority,
                classification=classification,
                operational_criticality=criticality,
                tags=tags,
                created_date=datetime.now(),
                modified_date=datetime.now()
            )
            
            # Store in knowledge graph
            result = self.kg_engine.create_requirement(requirement)
            
            if result.get('success'):
                return {
                    "success": True,
                    "requirement_id": requirement.id,
                    "message": "Requirement created successfully",
                    "requirement": {
                        "id": requirement.id,
                        "title": requirement.title,
                        "priority": requirement.priority.value,
                        "classification": requirement.classification.value,
                        "criticality": requirement.operational_criticality.value,
                        "created_date": requirement.created_date.isoformat()
                    }
                }
            else:
                return {
                    "success": False,
                    "error": result.get('error', 'Unknown error')
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Error creating requirement: {e}"
            }
    
    def _get_requirement(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Get requirement details by ID."""
        try:
            requirement_id = args.get("requirement_id")
            if not requirement_id:
                return {
                    "success": False,
                    "error": "requirement_id is required"
                }
            
            requirement = self.kg_engine.get_requirement(requirement_id)
            if not requirement:
                return {
                    "success": False,
                    "error": f"Requirement {requirement_id} not found"
                }
            
            return {
                "success": True,
                "requirement": {
                    "id": requirement.id,
                    "title": requirement.title,
                    "description": requirement.description,
                    "priority": requirement.priority.value,
                    "classification": requirement.classification.value,
                    "criticality": requirement.operational_criticality.value,
                    "tags": requirement.tags,
                    "created_date": requirement.created_date.isoformat(),
                    "modified_date": requirement.modified_date.isoformat()
                }
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Error getting requirement: {e}"
            }
    
    def _list_requirements(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """List requirements with optional filtering."""
        try:
            # Build filters
            filters = {}
            if "priority" in args:
                filters['priority'] = PriorityLevel(args["priority"])
            if "classification" in args:
                filters['classification'] = SecurityLevel(args["classification"])
            if "tags" in args:
                filters['tags'] = args["tags"]
            
            # Get requirements
            requirements = self.kg_engine.list_requirements(filters)
            
            # Apply limit if specified
            limit = args.get("limit")
            if limit and len(requirements) > limit:
                requirements = requirements[:limit]
            
            # Format requirements for output
            formatted_requirements = []
            for req in requirements:
                formatted_requirements.append({
                    "id": req.id,
                    "title": req.title,
                    "priority": req.priority.value,
                    "classification": req.classification.value,
                    "criticality": req.operational_criticality.value,
                    "created_date": req.created_date.isoformat()
                })
            
            return {
                "success": True,
                "requirements": formatted_requirements,
                "total_count": len(formatted_requirements)
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Error listing requirements: {e}"
            }
    
    def _update_requirement(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing requirement."""
        try:
            requirement_id = args.get("requirement_id")
            if not requirement_id:
                return {
                    "success": False,
                    "error": "requirement_id is required"
                }
            
            # Get existing requirement
            requirement = self.kg_engine.get_requirement(requirement_id)
            if not requirement:
                return {
                    "success": False,
                    "error": f"Requirement {requirement_id} not found"
                }
            
            # Update fields
            if "title" in args:
                requirement.title = args["title"]
            if "description" in args:
                requirement.description = args["description"]
            if "priority" in args:
                requirement.priority = PriorityLevel(args["priority"])
            if "classification" in args:
                requirement.classification = SecurityLevel(args["classification"])
            if "criticality" in args:
                requirement.operational_criticality = CriticalityLevel(args["criticality"])
            if "tags" in args:
                requirement.tags = args["tags"]
            
            requirement.modified_date = datetime.now()
            
            # Update requirement
            result = self.kg_engine.update_requirement(requirement)
            
            if result.get('success'):
                return {
                    "success": True,
                    "message": f"Requirement {requirement_id} updated successfully",
                    "requirement": {
                        "id": requirement.id,
                        "title": requirement.title,
                        "modified_date": requirement.modified_date.isoformat()
                    }
                }
            else:
                return {
                    "success": False,
                    "error": result.get('error', 'Unknown error')
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Error updating requirement: {e}"
            }
    
    def _delete_requirement(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Delete a requirement."""
        try:
            requirement_id = args.get("requirement_id")
            if not requirement_id:
                return {
                    "success": False,
                    "error": "requirement_id is required"
                }
            
            result = self.kg_engine.delete_requirement(requirement_id)
            
            if result.get('success'):
                return {
                    "success": True,
                    "message": f"Requirement {requirement_id} deleted successfully"
                }
            else:
                return {
                    "success": False,
                    "error": result.get('error', 'Unknown error')
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Error deleting requirement: {e}"
            }
    
    def _assess_security_control(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Assess a security control."""
        try:
            control_id = args.get("control_id")
            system_id = args.get("system_id")
            
            if not control_id:
                return {
                    "success": False,
                    "error": "control_id is required"
                }
            
            result = self.sc_manager.assess_control(control_id)
            
            if result.get('success'):
                return {
                    "success": True,
                    "control_id": control_id,
                    "assessment_result": result.get('assessment_result'),
                    "findings": result.get('findings', []),
                    "recommendations": result.get('recommendations', [])
                }
            else:
                return {
                    "success": False,
                    "error": result.get('error', 'Unknown error')
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Error assessing security control: {e}"
            }
    
    def _check_compliance(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Check compliance with specified standards."""
        try:
            standard = args.get("standard", "all")
            output_format = args.get("format", "summary")
            
            result = self.compliance_engine.check_compliance(standard)
            
            if result.get('success'):
                compliance_data = result.get('compliance_data', {})
                
                # Format output based on requested format
                if output_format == "json":
                    return {
                        "success": True,
                        "compliance_data": compliance_data,
                        "format": "json"
                    }
                elif output_format == "detailed":
                    return {
                        "success": True,
                        "compliance_data": compliance_data,
                        "format": "detailed",
                        "summary": self._format_compliance_summary(compliance_data)
                    }
                else:  # summary
                    return {
                        "success": True,
                        "compliance_data": compliance_data,
                        "format": "summary",
                        "summary": self._format_compliance_summary(compliance_data)
                    }
            else:
                return {
                    "success": False,
                    "error": result.get('error', 'Unknown error')
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Error checking compliance: {e}"
            }
    
    def _assess_risk(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Perform risk assessment."""
        try:
            requirement_id = args.get("requirement_id")
            system_id = args.get("system_id")
            output_format = args.get("format", "summary")
            
            if requirement_id:
                result = self.risk_engine.assess_requirement_risk(requirement_id)
            elif system_id:
                result = self.risk_engine.assess_system_risk(system_id)
            else:
                result = self.risk_engine.assess_all_risks()
            
            if result.get('success'):
                risk_data = result.get('risk_data', {})
                
                if output_format == "json":
                    return {
                        "success": True,
                        "risk_data": risk_data,
                        "format": "json"
                    }
                elif output_format == "detailed":
                    return {
                        "success": True,
                        "risk_data": risk_data,
                        "format": "detailed",
                        "summary": self._format_risk_summary(risk_data)
                    }
                else:  # summary
                    return {
                        "success": True,
                        "risk_data": risk_data,
                        "format": "summary",
                        "summary": self._format_risk_summary(risk_data)
                    }
            else:
                return {
                    "success": False,
                    "error": result.get('error', 'Unknown error')
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Error assessing risk: {e}"
            }
    
    def _monitor_risk(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Monitor risk levels."""
        try:
            system_id = args.get("system_id")
            continuous = args.get("continuous", False)
            interval = args.get("interval", 300)
            
            if system_id:
                result = self.monitoring.monitor_system_risk(system_id)
            else:
                result = self.monitoring.monitor_all_risks()
            
            if result.get('success'):
                monitoring_data = result.get('monitoring_data', {})
                
                return {
                    "success": True,
                    "monitoring_data": monitoring_data,
                    "continuous": continuous,
                    "interval": interval,
                    "alerts": monitoring_data.get('alerts', []),
                    "risk_summary": monitoring_data.get('risk_summary', {})
                }
            else:
                return {
                    "success": False,
                    "error": result.get('error', 'Unknown error')
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Error monitoring risk: {e}"
            }
    
    def _get_alerts(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Get risk alerts."""
        try:
            severity = args.get("severity", "all")
            active_only = args.get("active_only", False)
            limit = args.get("limit")
            
            result = self.monitoring.get_alerts(severity, active_only)
            
            if result.get('success'):
                alerts = result.get('alerts', [])
                
                # Apply limit if specified
                if limit and len(alerts) > limit:
                    alerts = alerts[:limit]
                
                return {
                    "success": True,
                    "alerts": alerts,
                    "total_count": len(alerts),
                    "severity_filter": severity,
                    "active_only": active_only
                }
            else:
                return {
                    "success": False,
                    "error": result.get('error', 'Unknown error')
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Error getting alerts: {e}"
            }
    
    def _get_system_status(self, args: Dict[str, Any]) -> Dict[str, Any]:
        """Get RMF system status."""
        try:
            detailed = args.get("detailed", False)
            
            status_info = {}
            
            # Check knowledge graph
            try:
                kg_status = self.kg_engine.get_status()
                status_info["knowledge_graph"] = {
                    "healthy": kg_status.get('healthy', False),
                    "details": kg_status.get('details') if detailed else None
                }
            except Exception as e:
                status_info["knowledge_graph"] = {
                    "healthy": False,
                    "error": str(e)
                }
            
            # Check security controls
            try:
                sc_status = self.sc_manager.get_status()
                status_info["security_controls"] = {
                    "healthy": sc_status.get('healthy', False),
                    "details": sc_status.get('details') if detailed else None
                }
            except Exception as e:
                status_info["security_controls"] = {
                    "healthy": False,
                    "error": str(e)
                }
            
            # Check risk assessment
            try:
                risk_status = self.risk_engine.get_status()
                status_info["risk_assessment"] = {
                    "healthy": risk_status.get('healthy', False),
                    "details": risk_status.get('details') if detailed else None
                }
            except Exception as e:
                status_info["risk_assessment"] = {
                    "healthy": False,
                    "error": str(e)
                }
            
            # Check compliance
            try:
                compliance_status = self.compliance_engine.get_status()
                status_info["compliance"] = {
                    "healthy": compliance_status.get('healthy', False),
                    "details": compliance_status.get('details') if detailed else None
                }
            except Exception as e:
                status_info["compliance"] = {
                    "healthy": False,
                    "error": str(e)
                }
            
            # Check monitoring
            try:
                monitoring_status = self.monitoring.get_status()
                status_info["monitoring"] = {
                    "healthy": monitoring_status.get('healthy', False),
                    "details": monitoring_status.get('details') if detailed else None
                }
            except Exception as e:
                status_info["monitoring"] = {
                    "healthy": False,
                    "error": str(e)
                }
            
            # Calculate overall health
            healthy_components = sum(1 for comp in status_info.values() if comp.get('healthy', False))
            total_components = len(status_info)
            overall_health = healthy_components / total_components if total_components > 0 else 0
            
            return {
                "success": True,
                "overall_health": overall_health,
                "healthy_components": healthy_components,
                "total_components": total_components,
                "components": status_info,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Error getting system status: {e}"
            }
    
    def _format_compliance_summary(self, compliance_data: Dict[str, Any]) -> str:
        """Format compliance data as summary text."""
        try:
            summary_parts = []
            
            for standard, data in compliance_data.items():
                if isinstance(data, dict):
                    score = data.get('compliance_score', 0)
                    status = "PASS" if score >= 80 else "PARTIAL" if score >= 60 else "FAIL"
                    summary_parts.append(f"{standard.upper()}: {status} ({score}%)")
            
            return "\n".join(summary_parts) if summary_parts else "No compliance data available"
            
        except Exception as e:
            return f"Error formatting compliance summary: {e}"
    
    def _format_risk_summary(self, risk_data: Any) -> str:
        """Format risk data as summary text."""
        try:
            if isinstance(risk_data, list):
                summary_parts = []
                for risk in risk_data:
                    risk_level = risk.get('risk_level', 'unknown')
                    risk_score = risk.get('risk_score', 'N/A')
                    req_id = risk.get('requirement_id', 'N/A')
                    summary_parts.append(f"{req_id}: {risk_level} ({risk_score})")
                return "\n".join(summary_parts) if summary_parts else "No risk data available"
            else:
                overall_level = risk_data.get('overall_risk_level', 'N/A')
                overall_score = risk_data.get('overall_risk_score', 'N/A')
                return f"Overall Risk: {overall_level} ({overall_score})"
                
        except Exception as e:
            return f"Error formatting risk summary: {e}"


# Factory function to create RMF MCP Server
def create_rmf_mcp_server() -> Optional[RMFMCPServer]:
    """Create and return an RMF MCP Server instance if available."""
    try:
        return RMFMCPServer()
    except ImportError:
        logger.warning("RMF MCP Server not available - RMF modules not installed")
        return None
    except Exception as e:
        logger.error(f"Error creating RMF MCP Server: {e}")
        return None
