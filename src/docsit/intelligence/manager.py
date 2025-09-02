"""
Intelligence Manager Module

Coordinates all intelligence modules to provide comprehensive project insights
and recommendations.
"""

import logging
import time
from pathlib import Path
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from datetime import datetime

from .project_intelligence import ProjectIntelligence
from .code_quality_intelligence import CodeQualityIntelligence
from .documentation_intelligence import DocumentationIntelligence
from .mcp_intelligence import MCPIntelligence
from .git_intelligence import GitIntelligence
from .testing_intelligence import TestingIntelligence
from .maintenance_intelligence import MaintenanceIntelligence
from .ui_intelligence import UIIntelligence
from .rmf_intelligence import RMFIntelligence

logger = logging.getLogger(__name__)

@dataclass
class IntelligenceReport:
    """Comprehensive intelligence report combining all modules."""
    project_health: Dict[str, Any]
    code_quality: Dict[str, Any]
    documentation: Dict[str, Any]
    mcp_analysis: Dict[str, Any]
    git_workflow: Dict[str, Any]
    testing_strategy: Dict[str, Any]
    maintenance_needs: Dict[str, Any]
    ui_ux: Dict[str, Any]
    rmf_analysis: Dict[str, Any]
    overall_score: float
    overall_grade: str
    priority_recommendations: List[str]
    summary: str
    analysis_time: float  # Time taken for analysis in seconds

class IntelligenceManager:
    """Manages all intelligence modules and provides unified insights."""
    
    def __init__(self, project_path: Path):
        self.project_path = project_path
        self.modules = {
            "project": ProjectIntelligence(project_path),
            "code_quality": CodeQualityIntelligence(project_path),
            "documentation": DocumentationIntelligence(project_path),
            "mcp": MCPIntelligence(project_path),
            "git": GitIntelligence(project_path),
            "testing": TestingIntelligence(project_path),
            "maintenance": MaintenanceIntelligence(project_path),
            "ui": UIIntelligence(project_path),
            "rmf": RMFIntelligence(project_path)
        }
        
    def get_comprehensive_analysis(self) -> IntelligenceReport:
        """Get comprehensive analysis from all intelligence modules."""
        start_time = time.time()
        logger.info(f"🚀 Starting comprehensive intelligence analysis for: {self.project_path}")
        
        try:
            # Run all intelligence analyses with progress tracking
            logger.info("🏗️ Running project health analysis...")
            project_health = self.modules["project"].get_project_insights()
            
            logger.info("🔍 Running code quality analysis...")
            code_quality = self.modules["code_quality"].get_quality_insights()
            
            logger.info("📚 Running documentation analysis...")
            documentation = self.modules["documentation"].get_documentation_insights()
            
            # Placeholder analyses for modules not yet fully implemented
            logger.info("🔧 Running MCP analysis...")
            mcp_analysis = {"status": "Analysis not yet implemented"}
            
            logger.info("📦 Running git workflow analysis...")
            git_workflow = {"status": "Analysis not yet implemented"}
            
            logger.info("🧪 Running testing strategy analysis...")
            testing_strategy = {"status": "Analysis not yet implemented"}
            
            logger.info("🔧 Running maintenance needs analysis...")
            maintenance_needs = {"status": "Analysis not yet implemented"}
            
            logger.info("🎨 Running UI/UX analysis...")
            ui_ux = {"status": "Analysis not yet implemented"}
            
            logger.info("🛡️ Running RMF analysis...")
            rmf_analysis = self.modules["rmf"].get_rmf_insights()
            
            # Calculate overall score
            logger.info("🧮 Calculating overall score...")
            overall_score = self._calculate_overall_score(
                project_health, code_quality, documentation, rmf_analysis
            )
            
            # Calculate overall grade
            overall_grade = self._calculate_overall_grade(overall_score)
            
            # Generate priority recommendations
            logger.info("💡 Generating priority recommendations...")
            priority_recommendations = self._generate_priority_recommendations(
                project_health, code_quality, documentation, rmf_analysis
            )
            
            # Generate summary
            logger.info("📋 Generating summary...")
            summary = self._generate_summary(
                project_health, code_quality, documentation, rmf_analysis, overall_score, overall_grade
            )
            
            analysis_time = time.time() - start_time
            
            logger.info(f"✅ Comprehensive intelligence analysis completed in {analysis_time:.2f} seconds")
            logger.info(f"🎯 Overall Intelligence Score: {overall_score:.2f} ({overall_grade})")
            
            return IntelligenceReport(
                project_health=project_health,
                code_quality=code_quality,
                documentation=documentation,
                mcp_analysis=mcp_analysis,
                git_workflow=git_workflow,
                testing_strategy=testing_strategy,
                maintenance_needs=maintenance_needs,
                ui_ux=ui_ux,
                rmf_analysis=rmf_analysis,
                overall_score=overall_score,
                overall_grade=overall_grade,
                priority_recommendations=priority_recommendations,
                summary=summary,
                analysis_time=analysis_time
            )
            
        except Exception as e:
            logger.error(f"Error during comprehensive analysis: {e}")
            return self._create_error_report(str(e))
    
    def _calculate_overall_score(self, project_health: Dict[str, Any],
                                code_quality: Dict[str, Any],
                                documentation: Dict[str, Any],
                                rmf_analysis: Dict[str, Any]) -> float:
        """Calculate overall project score from all intelligence modules."""
        scores = []
        
        if "health_score" in project_health:
            scores.append(project_health["health_score"])
        
        if "overall_score" in code_quality:
            scores.append(code_quality["overall_score"])
        
        if "overall_coverage" in documentation:
            scores.append(documentation["overall_coverage"])
        
        if "overall_score" in rmf_analysis:
            scores.append(rmf_analysis["overall_score"])
        
        if not scores:
            return 0.0
        
        return sum(scores) / len(scores)
    
    def _calculate_overall_grade(self, score: float) -> str:
        """Calculate overall letter grade from score."""
        if score >= 0.9:
            return "A"
        elif score >= 0.8:
            return "B"
        elif score >= 0.7:
            return "C"
        elif score >= 0.6:
            return "D"
        else:
            return "F"
    
    def _generate_priority_recommendations(self, project_health: Dict[str, Any],
                                         code_quality: Dict[str, Any],
                                         documentation: Dict[str, Any],
                                         rmf_analysis: Dict[str, Any]) -> List[str]:
        """Generate priority recommendations from all modules."""
        recommendations = []
        
        # Project health recommendations
        if "recommendations" in project_health:
            for rec in project_health["recommendations"][:2]:  # Top 2
                if "priority" in rec and rec["priority"] in ["critical", "high"]:
                    recommendations.append(f"[PROJECT] {rec['title']}")
        
        # Code quality recommendations
        if "recommendations" in code_quality:
            for rec in code_quality["recommendations"][:2]:  # Top 2
                recommendations.append(f"[CODE] {rec}")
        
        # Documentation recommendations
        if "recommendations" in documentation:
            for rec in documentation["recommendations"][:2]:  # Top 2
                recommendations.append(f"[DOCS] {rec}")
        
        # RMF recommendations
        if "recommendations" in rmf_analysis:
            for rec in rmf_analysis["recommendations"][:2]:  # Top 2
                if "priority" in rec and rec["priority"] in ["critical", "high"]:
                    recommendations.append(f"[RMF] {rec['title']}")
        
        # Ensure we have at least some recommendations
        if not recommendations:
            recommendations.append("Continue maintaining current project standards")
        
        return recommendations[:5]  # Limit to top 5
    
    def _generate_summary(self, project_health: Dict[str, Any],
                          code_quality: Dict[str, Any],
                          documentation: Dict[str, Any],
                          rmf_analysis: Dict[str, Any],
                          overall_score: float,
                          overall_grade: str) -> str:
        """Generate comprehensive project summary."""
        summary_parts = []
        
        # Project overview
        if "project_name" in project_health:
            summary_parts.append(f"Project: {project_health['project_name']}")
        
        # Overall assessment
        summary_parts.append(f"Overall Grade: {overall_score:.2f} ({overall_grade})")
        
        # Key metrics
        if "health_score" in project_health:
            summary_parts.append(f"Project Health: {project_health['health_score']:.2f}")
        
        if "overall_score" in code_quality:
            summary_parts.append(f"Code Quality: {code_quality['overall_score']:.2f}")
        
        if "overall_coverage" in documentation:
            summary_parts.append(f"Documentation: {documentation['overall_coverage']:.2f}")
        
        if "overall_score" in rmf_analysis:
            summary_parts.append(f"RMF Score: {rmf_analysis['overall_score']:.2f}")
        
        # Issues summary
        total_issues = 0
        if "total_issues" in code_quality:
            total_issues += code_quality["total_issues"]
        if "total_gaps" in documentation:
            total_issues += documentation["total_gaps"]
        
        if total_issues > 0:
            summary_parts.append(f"Total Issues: {total_issues}")
        
        return " | ".join(summary_parts)
    
    def _create_error_report(self, error_message: str) -> IntelligenceReport:
        """Create an error report when analysis fails."""
        error_data = {
            "status": "Error",
            "error": error_message,
            "summary": f"Analysis failed: {error_message}"
        }
        
        return IntelligenceReport(
            project_health=error_data,
            code_quality=error_data,
            documentation=error_data,
            mcp_analysis=error_data,
            git_workflow=error_data,
            testing_strategy=error_data,
            maintenance_needs=error_data,
            ui_ux=error_data,
            overall_score=0.0,
            overall_grade="F",
            priority_recommendations=["Fix analysis errors and retry"],
            summary=f"Analysis failed: {error_message}",
            analysis_time=0.0 # No time for error report
        )
    
    def get_quick_insights(self) -> Dict[str, Any]:
        """Get quick insights without running full analysis."""
        try:
            # Quick project health check
            project_health = self.modules["project"].get_project_insights()
            
            return {
                "project_name": project_health.get("project_name", "Unknown"),
                "health_score": project_health.get("health_score", 0.0),
                "grade": project_health.get("grade", "F"),
                "status": "Quick analysis completed"
            }
            
        except Exception as e:
            logger.error(f"Error during quick analysis: {e}")
            return {
                "status": "Error",
                "error": str(e)
            }
    
    def get_project_insights(self) -> Dict[str, Any]:
        """Get comprehensive project insights for dashboard display."""
        try:
            logger.info(f"Getting project insights for: {self.project_path}")
            
            # Get insights from key modules
            project_health = self.modules["project"].get_project_insights()
            code_quality = self.modules["code_quality"].get_quality_insights()
            documentation = self.modules["documentation"].get_documentation_insights()
            rmf_analysis = self.modules["rmf"].get_rmf_insights()
            
            # Calculate overall score
            overall_score = self._calculate_overall_score(
                project_health, code_quality, documentation, rmf_analysis
            )
            
            # Calculate overall grade
            overall_grade = self._calculate_overall_grade(overall_score)
            
            # Generate priority recommendations
            priority_recommendations = self._generate_priority_recommendations(
                project_health, code_quality, documentation, rmf_analysis
            )
            
            # Generate summary
            summary = self._generate_summary(
                project_health, code_quality, documentation, rmf_analysis, overall_score, overall_grade
            )
            
            return {
                "project_health": project_health,
                "code_quality": code_quality,
                "documentation": documentation,
                "rmf_analysis": rmf_analysis,
                "overall_score": overall_score,
                "overall_grade": overall_grade,
                "priority_recommendations": priority_recommendations,
                "summary": summary,
                "last_updated": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error getting project insights: {e}")
            return {
                "status": "Error",
                "error": str(e),
                "overall_score": 0.0,
                "overall_grade": "F",
                "last_updated": datetime.now().isoformat()
            }
    
    def run_specific_analysis(self, module_name: str) -> Dict[str, Any]:
        """Run analysis for a specific intelligence module."""
        if module_name not in self.modules:
            return {"error": f"Unknown module: {module_name}"}
        
        try:
            module = self.modules[module_name]
            
            if module_name == "project":
                return module.get_project_insights()
            elif module_name == "code_quality":
                return module.get_quality_insights()
            elif module_name == "documentation":
                return module.get_documentation_insights()
            else:
                return {"status": f"Analysis for {module_name} not yet implemented"}
                
        except Exception as e:
            logger.error(f"Error running {module_name} analysis: {e}")
            return {"error": str(e)}
