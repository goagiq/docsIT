"""
Intelligence CLI Commands

Provides CLI commands for running intelligent project analysis
and getting AI-powered recommendations.
"""

import click
import json
from pathlib import Path
from typing import Optional

from ..intelligence import IntelligenceManager


@click.group()
def intelligence():
    """Intelligence commands for AI-powered project analysis."""
    pass


@intelligence.command()
@click.option('--project-path', '-p', default='.', 
              help='Path to the project to analyze')
@click.option('--output', '-o', 
              help='Output file for the report (JSON format)')
@click.option('--format', '-f', 'output_format', 
              type=click.Choice(['json', 'text', 'summary']), 
              default='summary', help='Output format')
def analyze(project_path: str, output: Optional[str], output_format: str):
    """Run comprehensive intelligence analysis on a project."""
    project_dir = Path(project_path).resolve()
    
    if not project_dir.exists():
        click.echo(f"Error: Project path {project_dir} does not exist", err=True)
        return
    
    click.echo(f"🔍 Starting comprehensive intelligence analysis for: {project_dir.name}")
    
    try:
        # Initialize intelligence manager
        manager = IntelligenceManager(project_dir)
        
        # Run comprehensive analysis
        with click.progressbar(length=100, label='Analyzing project') as bar:
            bar.update(25)
            report = manager.get_comprehensive_analysis()
            bar.update(75)
        
        # Output results
        if output_format == 'json':
            _output_json(report, output)
        elif output_format == 'text':
            _output_text(report)
        else:
            _output_summary(report)
            
        if output:
            click.echo(f"\n✅ Analysis complete! Full report saved to: {output}")
        else:
            click.echo("\n✅ Analysis complete!")
            
    except Exception as e:
        click.echo(f"❌ Error during analysis: {e}", err=True)


@intelligence.command()
@click.option('--project-path', '-p', default='.', 
              help='Path to the project to analyze')
@click.option('--module', '-m', 
              type=click.Choice(['project', 'code_quality', 'documentation', 
                               'mcp', 'git', 'testing', 'maintenance', 'ui']),
              help='Specific intelligence module to run')
def quick(project_path: str, module: Optional[str]):
    """Get quick project insights without full analysis."""
    project_dir = Path(project_path).resolve()
    
    if not project_dir.exists():
        click.echo(f"Error: Project path {project_dir} does not exist", err=True)
        return
    
    click.echo(f"⚡ Getting quick insights for: {project_dir.name}")
    
    try:
        manager = IntelligenceManager(project_dir)
        
        if module:
            # Run specific module analysis
            click.echo(f"Running {module} analysis...")
            result = manager.run_specific_analysis(module)
            _output_module_result(module, result)
        else:
            # Get quick insights
            insights = manager.get_quick_insights()
            _output_quick_insights(insights)
            
    except Exception as e:
        click.echo(f"❌ Error getting insights: {e}", err=True)


@intelligence.command()
@click.option('--project-path', '-p', default='.', 
              help='Path to the project to analyze')
def health(project_path: str):
    """Check project health and get recommendations."""
    project_dir = Path(project_path).resolve()
    
    if not project_dir.exists():
        click.echo(f"Error: Project path {project_dir} does not exist", err=True)
        return
    
    click.echo(f"🏥 Checking project health for: {project_dir.name}")
    
    try:
        manager = IntelligenceManager(project_dir)
        
        # Run project health analysis
        result = manager.run_specific_analysis('project')
        
        if 'error' in result:
            click.echo(f"❌ Error: {result['error']}", err=True)
            return
        
        _output_project_health(result)
        
    except Exception as e:
        click.echo(f"❌ Error checking health: {e}", err=True)


@intelligence.command()
@click.option('--project-path', '-p', default='.', 
              help='Path to the project to analyze')
def quality(project_path: str):
    """Analyze code quality and get improvement suggestions."""
    project_dir = Path(project_path).resolve()
    
    if not project_dir.exists():
        click.echo(f"Error: Project path {project_dir} does not exist", err=True)
        return
    
    click.echo(f"🔍 Analyzing code quality for: {project_dir.name}")
    
    try:
        manager = IntelligenceManager(project_dir)
        
        # Run code quality analysis
        result = manager.run_specific_analysis('code_quality')
        
        if 'error' in result:
            click.echo(f"❌ Error: {result['error']}", err=True)
            return
        
        _output_code_quality(result)
        
    except Exception as e:
        click.echo(f"❌ Error analyzing code quality: {e}", err=True)


@intelligence.command()
@click.option('--project-path', '-p', default='.', 
              help='Path to the project to analyze')
def docs(project_path: str):
    """Analyze documentation coverage and identify gaps."""
    project_dir = Path(project_path).resolve()
    
    if not project_dir.exists():
        click.echo(f"Error: Project path {project_dir} does not exist", err=True)
        return
    
    click.echo(f"📚 Analyzing documentation for: {project_dir.name}")
    
    try:
        manager = IntelligenceManager(project_dir)
        
        # Run documentation analysis
        result = manager.run_specific_analysis('documentation')
        
        if 'error' in result:
            click.echo(f"❌ Error: {result['error']}", err=True)
            return
        
        _output_documentation_analysis(result)
        
    except Exception as e:
        click.echo(f"❌ Error analyzing documentation: {e}", err=True)


def _output_json(report, output_file: Optional[str]):
    """Output report in JSON format."""
    report_dict = {
        "overall_score": report.overall_score,
        "overall_grade": report.overall_grade,
        "summary": report.summary,
        "priority_recommendations": report.priority_recommendations,
        "project_health": report.project_health,
        "code_quality": report.code_quality,
        "documentation": report.documentation
    }
    
    if output_file:
        with open(output_file, 'w') as f:
            json.dump(report_dict, f, indent=2)
    else:
        click.echo(json.dumps(report_dict, indent=2))


def _output_text(report):
    """Output report in human-readable text format."""
    click.echo("\n" + "="*60)
    click.echo("INTELLIGENCE ANALYSIS REPORT")
    click.echo("="*60)
    
    click.echo(f"\n📊 OVERALL ASSESSMENT")
    click.echo(f"Score: {report.overall_score:.2f}")
    click.echo(f"Grade: {report.overall_grade}")
    click.echo(f"Summary: {report.summary}")
    
    click.echo(f"\n🎯 PRIORITY RECOMMENDATIONS")
    for i, rec in enumerate(report.priority_recommendations, 1):
        click.echo(f"{i}. {rec}")
    
    click.echo(f"\n🏥 PROJECT HEALTH")
    _output_project_health(report.project_health)
    
    click.echo(f"\n🔍 CODE QUALITY")
    _output_code_quality(report.code_quality)
    
    click.echo(f"\n📚 DOCUMENTATION")
    _output_documentation_analysis(report.documentation)


def _output_summary(report):
    """Output a concise summary of the analysis."""
    click.echo("\n" + "="*50)
    click.echo("INTELLIGENCE ANALYSIS SUMMARY")
    click.echo("="*50)
    
    click.echo(f"\n📊 Overall Grade: {report.overall_score:.2f} ({report.overall_grade})")
    click.echo(f"📝 Summary: {report.summary}")
    
    click.echo(f"\n🎯 Top Recommendations:")
    for i, rec in enumerate(report.priority_recommendations[:3], 1):
        click.echo(f"   {i}. {rec}")
    
    click.echo(f"\n💡 Run 'docsit intelligence analyze --format text' for detailed report")


def _output_module_result(module_name: str, result: dict):
    """Output results from a specific module."""
    if 'error' in result:
        click.echo(f"❌ {module_name.title()} analysis failed: {result['error']}")
        return
    
    click.echo(f"\n📊 {module_name.title().replace('_', ' ')} Analysis Results:")
    
    if module_name == 'project':
        _output_project_health(result)
    elif module_name == 'code_quality':
        _output_code_quality(result)
    elif module_name == 'documentation':
        _output_documentation_analysis(result)
    else:
        click.echo(f"Status: {result.get('status', 'Unknown')}")


def _output_quick_insights(insights: dict):
    """Output quick insights."""
    if 'error' in insights:
        click.echo(f"❌ Quick analysis failed: {insights['error']}")
        return
    
    click.echo(f"\n⚡ Quick Insights:")
    click.echo(f"Project: {insights.get('project_name', 'Unknown')}")
    click.echo(f"Health Score: {insights.get('health_score', 0.0):.2f}")
    click.echo(f"Grade: {insights.get('grade', 'F')}")
    click.echo(f"Status: {insights.get('status', 'Unknown')}")


def _output_project_health(health_data: dict):
    """Output project health information."""
    if 'error' in health_data:
        click.echo(f"❌ Health check failed: {health_data['error']}")
        return
    
    click.echo(f"Health Score: {health_data.get('health_score', 0.0):.2f}")
    click.echo(f"Grade: {health_data.get('grade', 'F')}")
    
    if 'strengths' in health_data and health_data['strengths']:
        click.echo(f"✅ Strengths: {', '.join(health_data['strengths'])}")
    
    if 'weaknesses' in health_data and health_data['weaknesses']:
        click.echo(f"⚠️  Areas for improvement: {', '.join(health_data['weaknesses'])}")
    
    if 'recommendations' in health_data and health_data['recommendations']:
        click.echo(f"💡 Recommendations:")
        for rec in health_data['recommendations'][:3]:
            click.echo(f"   • {rec.get('title', rec)}")


def _output_code_quality(quality_data: dict):
    """Output code quality information."""
    if 'error' in quality_data:
        click.echo(f"❌ Code quality analysis failed: {quality_data['error']}")
        return
    
    click.echo(f"Quality Score: {quality_data.get('overall_score', 0.0):.2f}")
    click.echo(f"Grade: {quality_data.get('grade', 'F')}")
    click.echo(f"Total Issues: {quality_data.get('total_issues', 0)}")
    
    if 'issues_by_severity' in quality_data:
        severity = quality_data['issues_by_severity']
        click.echo(f"Issues by Severity:")
        for sev, count in severity.items():
            if count > 0:
                click.echo(f"   {sev.title()}: {count}")
    
    if 'recommendations' in quality_data and quality_data['recommendations']:
        click.echo(f"💡 Recommendations:")
        for rec in quality_data['recommendations'][:3]:
            click.echo(f"   • {rec}")


def _output_documentation_analysis(docs_data: dict):
    """Output documentation analysis information."""
    if 'error' in docs_data:
        click.echo(f"❌ Documentation analysis failed: {docs_data['error']}")
        return
    
    click.echo(f"Coverage Score: {docs_data.get('overall_coverage', 0.0):.2f}")
    click.echo(f"Grade: {docs_data.get('grade', 'F')}")
    click.echo(f"Total Gaps: {docs_data.get('total_gaps', 0)}")
    
    if 'gaps_by_category' in docs_data:
        categories = docs_data['gaps_by_category']
        click.echo(f"Gaps by Category:")
        for cat, count in categories.items():
            if count > 0:
                click.echo(f"   {cat.replace('_', ' ').title()}: {count}")
    
    if 'recommendations' in docs_data and docs_data['recommendations']:
        click.echo(f"💡 Recommendations:")
        for rec in docs_data['recommendations'][:3]:
            click.echo(f"   • {rec}")


def register_intelligence_commands(cli):
    """Register intelligence commands with the main CLI."""
    cli.add_command(intelligence)
