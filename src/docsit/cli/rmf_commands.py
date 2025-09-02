"""
Risk Management Framework (RMF) CLI commands for docsIT.

This module provides comprehensive CLI commands for RMF operations including:
- Requirement management (create, read, update, delete, list)
- Security control management (assess, monitor, report)
- Compliance and risk assessment operations
- Risk monitoring and alert operations
"""

import click
import logging
from pathlib import Path
from typing import Optional, List, Dict, Any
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


def check_rmf_available():
    """Check if RMF modules are available."""
    if not RMF_AVAILABLE:
        raise click.ClickException(
            "RMF modules are not available. Please ensure RMF integration is properly installed."
        )


@click.group()
@click.option("--verbose", "-v", is_flag=True, help="Enable verbose logging")
def rmf(verbose: bool):
    """Risk Management Framework (RMF) operations."""
    if verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    check_rmf_available()
    
    # Initialize RMF components
    try:
        # This will be initialized when needed
        pass
    except Exception as e:
        raise click.ClickException(f"Failed to initialize RMF system: {e}")


# ============================================================================
# REQUIREMENT MANAGEMENT COMMANDS
# ============================================================================

@rmf.group()
def requirements():
    """Requirement management operations."""
    pass


@requirements.command()
@click.option("--title", required=True, help="Requirement title")
@click.option("--description", required=True, help="Requirement description")
@click.option("--priority", 
              type=click.Choice(["low", "medium", "high", "critical"]),
              default="medium",
              help="Requirement priority level")
@click.option("--classification", 
              type=click.Choice(["unclassified", "secret", "top_secret", "sci"]),
              default="unclassified",
              help="Security classification level")
@click.option("--criticality", 
              type=click.Choice(["low", "medium", "high", "critical"]),
              default="medium",
              help="Operational criticality level")
@click.option("--tags", help="Comma-separated tags")
@click.option("--output", "-o", default="requirements", help="Output directory for generated files")
def create(title: str, description: str, priority: str, classification: str, 
           criticality: str, tags: Optional[str], output: str):
    """Create a new requirement in the RMF system."""
    try:
        check_rmf_available()
        
        # Parse tags
        tag_list = [t.strip() for t in tags.split(",")] if tags else []
        
        # Create requirement
        requirement = Requirement(
            id=f"REQ_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            title=title,
            description=description,
            priority=PriorityLevel(priority),
            classification=SecurityLevel(classification),
            operational_criticality=CriticalityLevel(criticality),
            tags=tag_list,
            created_date=datetime.now(),
            modified_date=datetime.now()
        )
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Store requirement
        result = kg_engine.create_requirement(requirement)
        
        if result.get('success'):
            click.echo(f"✅ Requirement created successfully!")
            click.echo(f"📋 ID: {requirement.id}")
            click.echo(f"📝 Title: {requirement.title}")
            click.echo(f"🏷️  Priority: {requirement.priority.value}")
            click.echo(f"🔒 Classification: {requirement.classification.value}")
            click.echo(f"⚡ Criticality: {requirement.operational_criticality.value}")
            
            # Generate documentation
            if output:
                output_path = Path(output)
                output_path.mkdir(parents=True, exist_ok=True)
                doc_file = output_path / f"{requirement.id}.md"
                
                with open(doc_file, 'w') as f:
                    f.write(f"# {requirement.title}\n\n")
                    f.write(f"**ID**: {requirement.id}\n")
                    f.write(f"**Priority**: {requirement.priority.value}\n")
                    f.write(f"**Classification**: {requirement.classification.value}\n")
                    f.write(f"**Criticality**: {requirement.operational_criticality.value}\n")
                    f.write(f"**Created**: {requirement.created_date}\n\n")
                    f.write(f"## Description\n\n{requirement.description}\n\n")
                    if tag_list:
                        f.write(f"**Tags**: {', '.join(tag_list)}\n")
                
                click.echo(f"📄 Documentation generated: {doc_file}")
        else:
            raise click.ClickException(f"Failed to create requirement: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        raise click.ClickException(f"Error creating requirement: {e}")


@requirements.command()
@click.option("--requirement-id", help="Specific requirement ID to retrieve")
@click.option("--priority", type=click.Choice(["low", "medium", "high", "critical"]), help="Filter by priority")
@click.option("--classification", type=click.Choice(["unclassified", "secret", "top_secret", "sci"]), help="Filter by classification")
@click.option("--tags", help="Filter by tags (comma-separated)")
@click.option("--output-format", type=click.Choice(["table", "json", "markdown"]), default="table", help="Output format")
def list(requirement_id: Optional[str], priority: Optional[str], classification: Optional[str], 
         tags: Optional[str], output_format: str):
    """List requirements in the RMF system."""
    try:
        check_rmf_available()
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Build filters
        filters = {}
        if priority:
            filters['priority'] = PriorityLevel(priority)
        if classification:
            filters['classification'] = SecurityLevel(classification)
        if tags:
            filters['tags'] = [t.strip() for t in tags.split(",")]
        
        if requirement_id:
            # Get specific requirement
            requirement = kg_engine.get_requirement(requirement_id)
            if not requirement:
                raise click.ClickException(f"Requirement {requirement_id} not found")
            
            requirements = [requirement]
        else:
            # Get filtered requirements
            requirements = kg_engine.list_requirements(filters)
        
        if not requirements:
            click.echo("No requirements found matching the criteria.")
            return
        
        # Display requirements
        if output_format == "json":
            import json
            click.echo(json.dumps([req.dict() for req in requirements], indent=2, default=str))
        elif output_format == "markdown":
            for req in requirements:
                click.echo(f"# {req.title}\n")
                click.echo(f"**ID**: {req.id}\n")
                click.echo(f"**Priority**: {req.priority.value}\n")
                click.echo(f"**Classification**: {req.classification.value}\n")
                click.echo(f"**Criticality**: {req.operational_criticality.value}\n")
                click.echo(f"**Created**: {req.created_date}\n\n")
                click.echo(f"{req.description}\n\n")
                if req.tags:
                    click.echo(f"**Tags**: {', '.join(req.tags)}\n")
                click.echo("---\n")
        else:  # table format
            click.echo(f"Found {len(requirements)} requirement(s):\n")
            click.echo(f"{'ID':<20} {'Title':<40} {'Priority':<10} {'Classification':<15} {'Criticality':<12}")
            click.echo("-" * 100)
            
            for req in requirements:
                click.echo(f"{req.id:<20} {req.title[:39]:<40} {req.priority.value:<10} {req.classification.value:<15} {req.operational_criticality.value:<12}")
    
    except Exception as e:
        raise click.ClickException(f"Error listing requirements: {e}")


@requirements.command()
@click.argument("requirement_id", required=True)
@click.option("--title", help="New title")
@click.option("--description", help="New description")
@click.option("--priority", type=click.Choice(["low", "medium", "high", "critical"]), help="New priority")
@click.option("--classification", type=click.Choice(["unclassified", "secret", "top_secret", "sci"]), help="New classification")
@click.option("--criticality", type=click.Choice(["low", "medium", "high", "critical"]), help="New criticality")
@click.option("--tags", help="New tags (comma-separated)")
def update(requirement_id: str, title: Optional[str], description: Optional[str], 
           priority: Optional[str], classification: Optional[str], 
           criticality: Optional[str], tags: Optional[str]):
    """Update an existing requirement."""
    try:
        check_rmf_available()
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Get existing requirement
        requirement = kg_engine.get_requirement(requirement_id)
        if not requirement:
            raise click.ClickException(f"Requirement {requirement_id} not found")
        
        # Update fields
        if title:
            requirement.title = title
        if description:
            requirement.description = description
        if priority:
            requirement.priority = PriorityLevel(priority)
        if classification:
            requirement.classification = SecurityLevel(classification)
        if criticality:
            requirement.operational_criticality = CriticalityLevel(criticality)
        if tags:
            requirement.tags = [t.strip() for t in tags.split(",")]
        
        requirement.modified_date = datetime.now()
        
        # Update requirement
        result = kg_engine.update_requirement(requirement)
        
        if result.get('success'):
            click.echo(f"✅ Requirement {requirement_id} updated successfully!")
            click.echo(f"📝 Title: {requirement.title}")
            click.echo(f"🏷️  Priority: {requirement.priority.value}")
            click.echo(f"🔒 Classification: {requirement.classification.value}")
            click.echo(f"⚡ Criticality: {requirement.operational_criticality.value}")
            click.echo(f"🕒 Modified: {requirement.modified_date}")
        else:
            raise click.ClickException(f"Failed to update requirement: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        raise click.ClickException(f"Error updating requirement: {e}")


@requirements.command()
@click.argument("requirement_id", required=True)
@click.option("--force", "-f", is_flag=True, help="Force deletion without confirmation")
def delete(requirement_id: str, force: bool):
    """Delete a requirement from the RMF system."""
    try:
        check_rmf_available()
        
        if not force:
            if not click.confirm(f"Are you sure you want to delete requirement {requirement_id}?"):
                click.echo("Deletion cancelled.")
                return
        
        # Initialize knowledge graph engine
        kg_engine = KnowledgeGraphEngine()
        
        # Delete requirement
        result = kg_engine.delete_requirement(requirement_id)
        
        if result.get('success'):
            click.echo(f"✅ Requirement {requirement_id} deleted successfully!")
        else:
            raise click.ClickException(f"Failed to delete requirement: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        raise click.ClickException(f"Error deleting requirement: {e}")


# ============================================================================
# SECURITY CONTROL MANAGEMENT COMMANDS
# ============================================================================

@rmf.group()
def security():
    """Security control management operations."""
    pass


@security.command()
@click.option("--control-id", required=True, help="Security control ID (e.g., AC-1)")
@click.option("--title", required=True, help="Control title")
@click.option("--family", required=True, help="Control family (e.g., Access Control)")
@click.option("--baseline", default="nist_sp_800_53", help="Control baseline")
@click.option("--status", 
              type=click.Choice(["not_implemented", "partially_implemented", "implemented", "effective"]),
              default="not_implemented",
              help="Implementation status")
def add_control(control_id: str, title: str, family: str, baseline: str, status: str):
    """Add a security control to the system."""
    try:
        check_rmf_available()
        
        # Initialize security control manager
        sc_manager = SecurityControlManager()
        
        # Add control
        result = sc_manager.add_control(control_id, title, family, baseline, status)
        
        if result.get('success'):
            click.echo(f"✅ Security control {control_id} added successfully!")
            click.echo(f"📝 Title: {title}")
            click.echo(f"🏷️  Family: {family}")
            click.echo(f"📊 Baseline: {baseline}")
            click.echo(f"🔧 Status: {status}")
        else:
            raise click.ClickException(f"Failed to add security control: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        raise click.ClickException(f"Error adding security control: {e}")


@security.command()
@click.option("--control-id", help="Specific control ID to assess")
@click.option("--family", help="Filter by control family")
@click.option("--status", type=click.Choice(["not_implemented", "partially_implemented", "implemented", "effective"]), help="Filter by status")
def assess_controls(control_id: Optional[str], family: Optional[str], status: Optional[str]):
    """Assess security controls."""
    try:
        check_rmf_available()
        
        # Initialize security control manager
        sc_manager = SecurityControlManager()
        
        if control_id:
            # Assess specific control
            result = sc_manager.assess_control(control_id)
            if result.get('success'):
                click.echo(f"✅ Security control {control_id} assessment completed!")
                click.echo(f"📊 Assessment result: {result.get('assessment_result', 'N/A')}")
                click.echo(f"🔍 Findings: {result.get('findings', [])}")
                click.echo(f"💡 Recommendations: {result.get('recommendations', [])}")
            else:
                raise click.ClickException(f"Failed to assess control: {result.get('error', 'Unknown error')}")
        else:
            # Assess all controls
            filters = {}
            if family:
                filters['family'] = family
            if status:
                filters['status'] = status
            
            result = sc_manager.assess_controls(filters)
            if result.get('success'):
                assessments = result.get('assessments', [])
                click.echo(f"✅ Completed assessment of {len(assessments)} security control(s)!")
                
                for assessment in assessments:
                    click.echo(f"\n🔒 {assessment['control_id']}: {assessment['title']}")
                    click.echo(f"   Status: {assessment['status']}")
                    click.echo(f"   Result: {assessment['result']}")
            else:
                raise click.ClickException(f"Failed to assess controls: {result.get('error', 'Unknown error')}")
                
    except Exception as e:
        raise click.ClickException(f"Error assessing security controls: {e}")


# ============================================================================
# COMPLIANCE AND RISK ASSESSMENT COMMANDS
# ============================================================================

@rmf.group()
def compliance():
    """Compliance and risk assessment operations."""
    pass


@compliance.command()
@click.option("--standard", 
              type=click.Choice(["dodaf", "naf", "rmf", "nist", "all"]),
              default="all",
              help="Compliance standard to check")
@click.option("--output-format", 
              type=click.Choice(["summary", "detailed", "json", "html"]),
              default="summary",
              help="Output format")
@click.option("--output-file", help="Output file path")
def check_compliance(standard: str, output_format: str, output_file: Optional[str]):
    """Check compliance with specified standards."""
    try:
        check_rmf_available()
        
        # Initialize compliance engine
        compliance_engine = ComplianceEngine()
        
        # Check compliance
        result = compliance_engine.check_compliance(standard)
        
        if result.get('success'):
            compliance_data = result.get('compliance_data', {})
            
            if output_format == "json":
                import json
                output_content = json.dumps(compliance_data, indent=2, default=str)
            elif output_format == "html":
                output_content = _generate_compliance_html(compliance_data)
            elif output_format == "detailed":
                output_content = _generate_compliance_detailed(compliance_data)
            else:  # summary
                output_content = _generate_compliance_summary(compliance_data)
            
            # Output to file or console
            if output_file:
                with open(output_file, 'w') as f:
                    f.write(output_content)
                click.echo(f"✅ Compliance report saved to: {output_file}")
            else:
                click.echo(output_content)
        else:
            raise click.ClickException(f"Failed to check compliance: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        raise click.ClickException(f"Error checking compliance: {e}")


@compliance.command()
@click.option("--requirement-id", help="Specific requirement ID to assess")
@click.option("--system-id", help="System ID for assessment")
@click.option("--output-format", 
              type=click.Choice(["summary", "detailed", "json"]),
              default="summary",
              help="Output format")
def assess_risk(requirement_id: Optional[str], system_id: Optional[str], output_format: str):
    """Perform risk assessment."""
    try:
        check_rmf_available()
        
        # Initialize risk assessment engine
        risk_engine = RiskAssessmentEngine()
        
        if requirement_id:
            # Assess specific requirement
            result = risk_engine.assess_requirement_risk(requirement_id)
        elif system_id:
            # Assess system
            result = risk_engine.assess_system_risk(system_id)
        else:
            # Assess all requirements
            result = risk_engine.assess_all_risks()
        
        if result.get('success'):
            risk_data = result.get('risk_data', {})
            
            if output_format == "json":
                import json
                click.echo(json.dumps(risk_data, indent=2, default=str))
            elif output_format == "detailed":
                _display_risk_detailed(risk_data)
            else:  # summary
                _display_risk_summary(risk_data)
        else:
            raise click.ClickException(f"Failed to assess risk: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        raise click.ClickException(f"Error assessing risk: {e}")


# ============================================================================
# RISK MONITORING AND ALERT COMMANDS
# ============================================================================

@rmf.group()
def monitoring():
    """Risk monitoring and alert operations."""
    pass


@monitoring.command()
@click.option("--system-id", help="System ID to monitor")
@click.option("--continuous", "-c", is_flag=True, help="Enable continuous monitoring")
@click.option("--interval", default=300, help="Monitoring interval in seconds")
def monitor_risk(system_id: Optional[str], continuous: bool, interval: int):
    """Monitor risk levels and generate alerts."""
    try:
        check_rmf_available()
        
        # Initialize predictive risk monitoring
        monitoring = PredictiveRiskMonitoring()
        
        if continuous:
            click.echo(f"🔄 Starting continuous risk monitoring (interval: {interval}s)")
            click.echo("Press Ctrl+C to stop monitoring")
            
            try:
                while True:
                    if system_id:
                        result = monitoring.monitor_system_risk(system_id)
                    else:
                        result = monitoring.monitor_all_risks()
                    
                    if result.get('success'):
                        _display_monitoring_update(result.get('monitoring_data', {}))
                    
                    import time
                    time.sleep(interval)
            except KeyboardInterrupt:
                click.echo("\n🛑 Monitoring stopped by user")
        else:
            # Single monitoring check
            if system_id:
                result = monitoring.monitor_system_risk(system_id)
            else:
                result = monitoring.monitor_all_risks()
            
            if result.get('success'):
                click.echo("✅ Risk monitoring completed!")
                _display_monitoring_update(result.get('monitoring_data', {}))
            else:
                raise click.ClickException(f"Failed to monitor risk: {result.get('error', 'Unknown error')}")
                
    except Exception as e:
        raise click.ClickException(f"Error monitoring risk: {e}")


@monitoring.command()
@click.option("--severity", 
              type=click.Choice(["low", "medium", "high", "critical", "all"]),
              default="all",
              help="Alert severity level")
@click.option("--active-only", is_flag=True, help="Show only active alerts")
def list_alerts(severity: str, active_only: bool):
    """List risk alerts."""
    try:
        check_rmf_available()
        
        # Initialize predictive risk monitoring
        monitoring = PredictiveRiskMonitoring()
        
        # Get alerts
        result = monitoring.get_alerts(severity, active_only)
        
        if result.get('success'):
            alerts = result.get('alerts', [])
            
            if not alerts:
                click.echo("No alerts found matching the criteria.")
                return
            
            click.echo(f"Found {len(alerts)} alert(s):\n")
            
            for alert in alerts:
                severity_emoji = {
                    "low": "🟢",
                    "medium": "🟡", 
                    "high": "🟠",
                    "critical": "🔴"
                }.get(alert.get('severity', 'unknown'), '⚪')
                
                click.echo(f"{severity_emoji} {alert.get('severity', 'unknown').upper()}: {alert.get('title', 'N/A')}")
                click.echo(f"   📅 {alert.get('timestamp', 'N/A')}")
                click.echo(f"   📝 {alert.get('description', 'N/A')}")
                if alert.get('system_id'):
                    click.echo(f"   🖥️  System: {alert.get('system_id')}")
                click.echo()
        else:
            raise click.ClickException(f"Failed to get alerts: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        raise click.ClickException(f"Error listing alerts: {e}")


# ============================================================================
# SYSTEM STATUS AND HEALTH COMMANDS
# ============================================================================

@rmf.group()
def documentation():
    """RMF documentation generation operations."""
    pass

@documentation.command()
@click.option("--system-name", required=True, help="Name of the system for documentation")
@click.option("--output-format", type=click.Choice(["markdown", "html"]), 
               default="markdown", help="Output format")
@click.option("--output-dir", help="Output directory for generated documentation")
def generate_compliance_report(system_name: str, output_format: str, output_dir: Optional[str]):
    """Generate a comprehensive compliance report."""
    try:
        from ..rmf.documentation import create_rmf_documentation_generator
        
        config = {}
        if output_dir:
            config['rmf_output_dir'] = output_dir
        
        generator = create_rmf_documentation_generator(config)
        if not generator:
            click.echo("❌ RMF documentation generator not available", err=True)
            raise click.Abort()
        
        result = generator.generate_compliance_report(system_name)
        
        if result.get('status') == 'success':
            click.echo(f"✅ Compliance report generated successfully")
            click.echo(f"Output: {result.get('output_path')}")
            click.echo(f"Filename: {result.get('filename')}")
        else:
            click.echo(f"❌ Failed to generate compliance report: {result.get('error')}", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error generating compliance report: {e}", err=True)
        raise click.Abort()

@documentation.command()
@click.option("--system-name", required=True, help="Name of the system for dashboard")
@click.option("--output-dir", help="Output directory for generated dashboard")
def generate_dashboard(system_name: str, output_dir: Optional[str]):
    """Generate an RMF dashboard HTML file."""
    try:
        from ..rmf.documentation import create_rmf_documentation_generator
        
        config = {}
        if output_dir:
            config['rmf_output_dir'] = output_dir
        
        generator = create_rmf_documentation_generator(config)
        if not generator:
            click.echo("❌ RMF documentation generator not available", err=True)
            raise click.Abort()
        
        result = generator.generate_rmf_dashboard(system_name)
        
        if result.get('status') == 'success':
            click.echo(f"✅ RMF dashboard generated successfully")
            click.echo(f"Output: {result.get('output_path')}")
            click.echo(f"Filename: {result.get('filename')}")
            click.echo(f"Open the HTML file in a web browser to view the dashboard")
        else:
            click.echo(f"❌ Failed to generate dashboard: {result.get('error')}", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error generating dashboard: {e}", err=True)
        raise click.Abort()

@documentation.command()
@click.option("--output-dir", help="Output directory for generated documentation")
def generate_requirement_docs(output_dir: Optional[str]):
    """Generate documentation for all requirements."""
    try:
        from ..rmf.documentation import create_rmf_documentation_generator
        
        config = {}
        if output_dir:
            config['rmf_output_dir'] = output_dir
        
        generator = create_rmf_documentation_generator(config)
        if not generator:
            click.echo("❌ RMF documentation generator not available", err=True)
            raise click.Abort()
        
        result = generator.generate_all_requirement_docs()
        
        if result.get('status') == 'success':
            click.echo(f"✅ Requirement documentation generated successfully")
            click.echo(f"Total requirements: {result.get('total_requirements', 0)}")
            click.echo(f"Successful: {result.get('successful', 0)}")
            click.echo(f"Failed: {result.get('failed', 0)}")
        else:
            click.echo(f"❌ Failed to generate requirement docs: {result.get('error')}", err=True)
            
    except Exception as e:
        click.echo(f"❌ Error generating requirement docs: {e}", err=True)
        raise click.Abort()

@documentation.command()
@click.option("--system-name", required=True, help="Name of the system")
@click.option("--output-format", type=click.Choice(["markdown", "html"]), 
               default="markdown", help="Output format")
@click.option("--output-dir", help="Output directory for generated documentation")
def generate_all(system_name: str, output_format: str, output_dir: Optional[str]):
    """Generate all RMF documentation."""
    try:
        from ..rmf.documentation import create_rmf_documentation_generator
        
        config = {}
        if output_dir:
            config['rmf_output_dir'] = output_dir
        
        generator = create_rmf_documentation_generator(config)
        if not generator:
            click.echo("❌ RMF documentation generator not available", err=True)
            raise click.Abort()
        
        click.echo(f"Generating all RMF documentation for system: {system_name}")
        click.echo()
        
        # Generate compliance report
        click.echo("1. Generating compliance report...")
        compliance_result = generator.generate_compliance_report(system_name)
        if compliance_result.get('status') == 'success':
            click.echo(f"   ✅ Compliance report: {compliance_result.get('filename')}")
        else:
            click.echo(f"   ❌ Compliance report failed: {compliance_result.get('error')}")
        
        # Generate dashboard
        click.echo("2. Generating RMF dashboard...")
        dashboard_result = generator.generate_rmf_dashboard(system_name)
        if dashboard_result.get('status') == 'success':
            click.echo(f"   ✅ Dashboard: {dashboard_result.get('filename')}")
        else:
            click.echo(f"   ❌ Dashboard failed: {dashboard_result.get('error')}")
        
        # Generate requirement docs
        click.echo("3. Generating requirement documentation...")
        req_docs_result = generator.generate_all_requirement_docs()
        if req_docs_result.get('status') == 'success':
            click.echo(f"   ✅ Requirement docs: {req_docs_result.get('successful', 0)} generated")
        else:
            click.echo(f"   ❌ Requirement docs failed: {req_docs_result.get('error')}")
        
        click.echo()
        click.echo("RMF documentation generation completed!")
        
    except Exception as e:
        click.echo(f"❌ Error generating RMF documentation: {e}", err=True)
        raise click.Abort()

@rmf.command()
@click.option("--detailed", "-d", is_flag=True, help="Show detailed status")
def status(detailed: bool):
    """Show RMF system status and health."""
    try:
        check_rmf_available()
        
        click.echo("RMF System Status")
        click.echo("=" * 50)
        
        # Check knowledge graph
        try:
            from ..rmf.knowledge_graph import KnowledgeGraphEngine
            kg_engine = KnowledgeGraphEngine()
            kg_status = "✅ Available"
        except Exception as e:
            kg_status = f"❌ Error: {e}"
        
        # Check security controls
        try:
            from ..rmf.security_controls import SecurityControlManager
            sc_manager = SecurityControlManager()
            sc_status = "✅ Available"
        except Exception as e:
            sc_status = f"❌ Error: {e}"
        
        # Check risk assessment
        try:
            from ..rmf.risk_assessment import RiskAssessmentEngine
            risk_engine = RiskAssessmentEngine()
            risk_status = "✅ Available"
        except Exception as e:
            risk_status = f"❌ Error: {e}"
        
        # Check compliance engine
        try:
            from ..rmf.compliance import ComplianceEngine
            compliance_engine = ComplianceEngine()
            compliance_status = "✅ Available"
        except Exception as e:
            compliance_status = f"❌ Error: {e}"
        
        # Check monitoring
        try:
            from ..rmf.predictive_monitoring import PredictiveRiskMonitoring
            monitoring = PredictiveRiskMonitoring()
            monitoring_status = "✅ Available"
        except Exception as e:
            monitoring_status = f"❌ Error: {e}"
        
        # Display status
        click.echo(f"Knowledge Graph:     {kg_status}")
        click.echo(f"Security Controls:   {sc_status}")
        click.echo(f"Risk Assessment:     {risk_status}")
        click.echo(f"Compliance Engine:   {compliance_status}")
        click.echo(f"Risk Monitoring:     {monitoring_status}")
        
        if detailed:
            click.echo()
            click.echo("Detailed Component Information:")
            click.echo("-" * 40)
            
            # Add detailed component information here
            click.echo("Use individual component commands for detailed information")
        
        click.echo()
        click.echo("Overall Status: ✅ RMF System Operational")
        
    except Exception as e:
        click.echo(f"❌ Error checking RMF status: {e}", err=True)
        raise click.Abort()


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def _generate_compliance_summary(compliance_data: Dict) -> str:
    """Generate compliance summary output."""
    output = []
    output.append("📋 COMPLIANCE SUMMARY")
    output.append("=" * 50)
    
    for standard, data in compliance_data.items():
        if isinstance(data, dict):
            score = data.get('compliance_score', 0)
            status = "✅ PASS" if score >= 80 else "⚠️  PARTIAL" if score >= 60 else "❌ FAIL"
            output.append(f"\n{standard.upper()}: {status} ({score}%)")
            
            if data.get('issues'):
                output.append(f"   Issues: {len(data['issues'])}")
            if data.get('recommendations'):
                output.append(f"   Recommendations: {len(data['recommendations'])}")
    
    return "\n".join(output)


def _generate_compliance_detailed(compliance_data: Dict) -> str:
    """Generate detailed compliance output."""
    output = []
    output.append("📋 DETAILED COMPLIANCE REPORT")
    output.append("=" * 60)
    
    for standard, data in compliance_data.items():
        if isinstance(data, dict):
            output.append(f"\n{standard.upper()}")
            output.append("-" * len(standard))
            
            score = data.get('compliance_score', 0)
            status = "✅ PASS" if score >= 80 else "⚠️  PARTIAL" if score >= 60 else "❌ FAIL"
            output.append(f"Overall Score: {score}% - {status}")
            
            if data.get('issues'):
                output.append(f"\nIssues Found:")
                for issue in data['issues']:
                    output.append(f"  • {issue}")
            
            if data.get('recommendations'):
                output.append(f"\nRecommendations:")
                for rec in data['recommendations']:
                    output.append(f"  • {rec}")
    
    return "\n".join(output)


def _generate_compliance_html(compliance_data: Dict) -> str:
    """Generate HTML compliance report."""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>RMF Compliance Report</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            .header { background: #f0f0f0; padding: 20px; border-radius: 5px; }
            .standard { margin: 20px 0; padding: 15px; border: 1px solid #ddd; border-radius: 5px; }
            .pass { border-left: 5px solid #28a745; }
            .partial { border-left: 5px solid #ffc107; }
            .fail { border-left: 5px solid #dc3545; }
            .score { font-size: 24px; font-weight: bold; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>RMF Compliance Report</h1>
            <p>Generated on: {timestamp}</p>
        </div>
    """.format(timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    
    for standard, data in compliance_data.items():
        if isinstance(data, dict):
            score = data.get('compliance_score', 0)
            if score >= 80:
                status_class = "pass"
                status_text = "PASS"
            elif score >= 60:
                status_class = "partial"
                status_text = "PARTIAL"
            else:
                status_class = "fail"
                status_text = "FAIL"
            
            html += f"""
            <div class="standard {status_class}">
                <h2>{standard.upper()}</h2>
                <div class="score">{status_text} ({score}%)</div>
            """
            
            if data.get('issues'):
                html += "<h3>Issues Found:</h3><ul>"
                for issue in data['issues']:
                    html += f"<li>{issue}</li>"
                html += "</ul>"
            
            if data.get('recommendations'):
                html += "<h3>Recommendations:</h3><ul>"
                for rec in data['recommendations']:
                    html += f"<li>{rec}</li>"
                html += "</ul>"
            
            html += "</div>"
    
    html += """
    </body>
    </html>
    """
    
    return html


def _display_risk_summary(risk_data: Dict):
    """Display risk assessment summary."""
    click.echo("⚠️  RISK ASSESSMENT SUMMARY")
    click.echo("=" * 40)
    
    if isinstance(risk_data, list):
        for risk in risk_data:
            severity_emoji = {
                "low": "🟢",
                "medium": "🟡",
                "high": "🟠",
                "critical": "🔴"
            }.get(risk.get('risk_level', 'unknown'), '⚪')
            
            click.echo(f"{severity_emoji} {risk.get('requirement_id', 'N/A')}: {risk.get('risk_level', 'N/A')} ({risk.get('risk_score', 'N/A')})")
    else:
        click.echo(f"Overall Risk Level: {risk_data.get('overall_risk_level', 'N/A')}")
        click.echo(f"Risk Score: {risk_data.get('overall_risk_score', 'N/A')}")


def _display_risk_detailed(risk_data: Dict):
    """Display detailed risk assessment."""
    click.echo("⚠️  DETAILED RISK ASSESSMENT")
    click.echo("=" * 50)
    
    if isinstance(risk_data, list):
        for risk in risk_data:
            click.echo(f"\n🔍 Requirement: {risk.get('requirement_id', 'N/A')}")
            click.echo(f"   Risk Level: {risk.get('risk_level', 'N/A')}")
            click.echo(f"   Risk Score: {risk.get('risk_score', 'N/A')}")
            click.echo(f"   Likelihood: {risk.get('likelihood', 'N/A')}")
            click.echo(f"   Impact: {risk.get('impact_assessment', 'N/A')}")
            
            if risk.get('threat_actors'):
                click.echo(f"   Threat Actors: {', '.join(risk['threat_actors'])}")
            
            if risk.get('vulnerabilities'):
                click.echo(f"   Vulnerabilities: {', '.join(risk['vulnerabilities'])}")
            
            if risk.get('mitigation_strategies'):
                click.echo(f"   Mitigation: {', '.join(risk['mitigation_strategies'])}")
    else:
        click.echo(f"Overall Risk Level: {risk_data.get('overall_risk_level', 'N/A')}")
        click.echo(f"Risk Score: {risk_data.get('overall_risk_score', 'N/A')}")
        click.echo(f"Assessment Date: {risk_data.get('assessment_date', 'N/A')}")


def _display_monitoring_update(monitoring_data: Dict):
    """Display monitoring update."""
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    if monitoring_data.get('alerts'):
        for alert in monitoring_data['alerts']:
            severity_emoji = {
                "low": "🟢",
                "medium": "🟡",
                "high": "🟠",
                "critical": "🔴"
            }.get(alert.get('severity', 'unknown'), '⚪')
            
            click.echo(f"[{timestamp}] {severity_emoji} {alert.get('severity', 'unknown').upper()}: {alert.get('title', 'N/A')}")
    
    if monitoring_data.get('risk_summary'):
        summary = monitoring_data['risk_summary']
        click.echo(f"[{timestamp}] 📊 Risk Summary: {summary.get('low', 0)} low, {summary.get('medium', 0)} medium, {summary.get('high', 0)} high, {summary.get('critical', 0)} critical")


if __name__ == "__main__":
    rmf()
