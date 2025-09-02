"""
MCP Template System Integration Manager

This module integrates the MCP template system with docsIT, providing:
- Project analysis for MCP integration
- Intelligent template selection
- Unified workflow for docs + MCP generation
- Smart customization based on existing codebase
"""

import os
import json
import shutil
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

@dataclass
class ProjectAnalysis:
    """Analysis results for a project."""
    has_fastapi: bool
    has_existing_main: bool
    has_existing_deployment: bool
    dependencies: List[str]
    project_type: str
    complexity_score: float
    recommended_approach: str
    estimated_setup_time: str
    integration_difficulty: str

@dataclass
class MCPIntegrationPlan:
    """Plan for MCP server integration."""
    approach: str
    template_files: List[str]
    customizations: Dict[str, Any]
    integration_steps: List[str]
    estimated_time: str
    success_rate: str

class MCPIntegrationManager:
    """Manages MCP template system integration with docsIT."""
    
    def __init__(self, project_path: str):
        self.project_path = Path(project_path)
        self.templates_dir = Path(__file__).parent.parent.parent.parent / "templates"
        self.analysis = None
        self.integration_plan = None
        
    def analyze_project(self) -> ProjectAnalysis:
        """Analyze project to determine best MCP integration approach."""
        logger.info(f"Analyzing project at {self.project_path}")
        
        # Check for existing FastAPI structure
        has_fastapi = self._detect_fastapi_structure()
        has_existing_main = self._check_existing_main()
        has_existing_deployment = self._check_existing_deployment()
        
        # Analyze dependencies
        dependencies = self._analyze_dependencies()
        
        # Determine project type and complexity
        project_type = self._determine_project_type()
        complexity_score = self._calculate_complexity_score()
        
        # Recommend approach
        recommended_approach = self._recommend_approach(
            has_fastapi, has_existing_main, has_existing_deployment, complexity_score
        )
        
        # Calculate estimates
        estimated_setup_time = self._estimate_setup_time(recommended_approach, complexity_score)
        integration_difficulty = self._assess_integration_difficulty(recommended_approach, complexity_score)
        
        self.analysis = ProjectAnalysis(
            has_fastapi=has_fastapi,
            has_existing_main=has_existing_main,
            has_existing_deployment=has_existing_deployment,
            dependencies=dependencies,
            project_type=project_type,
            complexity_score=complexity_score,
            recommended_approach=recommended_approach,
            estimated_setup_time=estimated_setup_time,
            integration_difficulty=integration_difficulty
        )
        
        logger.info(f"Project analysis complete: {recommended_approach}")
        return self.analysis
    
    def _detect_fastapi_structure(self) -> bool:
        """Detect if project has FastAPI structure."""
        # Check for common FastAPI files
        fastapi_indicators = [
            "main.py",
            "app.py",
            "deployment.py",
            "requirements.txt",
            "pyproject.toml"
        ]
        
        fastapi_files = [f for f in fastapi_indicators if (self.project_path / f).exists()]
        
        # Check for FastAPI imports in Python files
        python_files = list(self.project_path.rglob("*.py"))
        fastapi_imports = 0
        
        for py_file in python_files[:10]:  # Check first 10 Python files
            try:
                content = py_file.read_text()
                if "fastapi" in content.lower() or "from fastapi" in content:
                    fastapi_imports += 1
            except Exception:
                continue
        
        return len(fastapi_files) >= 2 or fastapi_imports >= 1
    
    def _check_existing_main(self) -> bool:
        """Check if project has existing main.py."""
        main_files = [
            "main.py",
            "app.py",
            "server.py"
        ]
        return any((self.project_path / f).exists() for f in main_files)
    
    def _check_existing_deployment(self) -> bool:
        """Check if project has existing deployment structure."""
        deployment_indicators = [
            "deployment.py",
            "api.py",
            "endpoints.py",
            "routes.py"
        ]
        return any((self.project_path / f).exists() for f in deployment_indicators)
    
    def _analyze_dependencies(self) -> List[str]:
        """Analyze project dependencies."""
        dependencies = []
        
        # Check requirements.txt
        req_file = self.project_path / "requirements.txt"
        if req_file.exists():
            try:
                content = req_file.read_text()
                for line in content.split('\n'):
                    line = line.strip()
                    if line and not line.startswith('#') and '==' in line:
                        package = line.split('==')[0].strip()
                        dependencies.append(package)
            except Exception as e:
                logger.warning(f"Could not read requirements.txt: {e}")
        
        # Check pyproject.toml
        pyproject_file = self.project_path / "pyproject.toml"
        if pyproject_file.exists():
            try:
                content = pyproject_file.read_text()
                if "fastapi" in content.lower():
                    dependencies.append("fastapi")
                if "uvicorn" in content.lower():
                    dependencies.append("uvicorn")
                if "pydantic" in content.lower():
                    dependencies.append("pydantic")
            except Exception as e:
                logger.warning(f"Could not read pyproject.toml: {e}")
        
        return dependencies
    
    def _determine_project_type(self) -> str:
        """Determine the type of project."""
        if self._detect_fastapi_structure():
            return "FastAPI Web Application"
        elif (self.project_path / "setup.py").exists() or (self.project_path / "pyproject.toml").exists():
            return "Python Package"
        elif (self.project_path / "manage.py").exists():
            return "Django Application"
        elif (self.project_path / "flask_app.py").exists():
            return "Flask Application"
        else:
            return "Generic Python Project"
    
    def _calculate_complexity_score(self) -> float:
        """Calculate project complexity score (0.0 - 1.0)."""
        score = 0.0
        
        # Count Python files
        python_files = list(self.project_path.rglob("*.py"))
        score += min(len(python_files) / 100.0, 0.3)  # Max 0.3 for file count
        
        # Check for complex structures
        if (self.project_path / "src").exists():
            score += 0.1
        if (self.project_path / "tests").exists():
            score += 0.1
        if (self.project_path / "docs").exists():
            score += 0.1
        
        # Check for configuration files
        config_files = ["config.py", "settings.py", ".env", "docker-compose.yml"]
        score += min(len([f for f in config_files if (self.project_path / f).exists()]) * 0.05, 0.2)
        
        # Check for database files
        db_files = ["models.py", "database.py", "db.py", "alembic.ini"]
        if any((self.project_path / f).exists() for f in db_files):
            score += 0.1
        
        return min(score, 1.0)
    
    def _recommend_approach(self, has_fastapi: bool, has_main: bool, 
                           has_deployment: bool, complexity: float) -> str:
        """Recommend the best MCP integration approach."""
        if has_fastapi and has_main and has_deployment:
            if complexity < 0.5:
                return "integrate_with_existing"
            else:
                return "enhance_existing"
        elif has_fastapi and (has_main or has_deployment):
            return "enhance_existing"
        elif has_fastapi:
            return "new_mcp_server"
        else:
            if complexity < 0.3:
                return "new_mcp_server"
            else:
                return "hybrid_approach"
    
    def _estimate_setup_time(self, approach: str, complexity: float) -> str:
        """Estimate setup time based on approach and complexity."""
        base_times = {
            "integrate_with_existing": 15,
            "enhance_existing": 30,
            "new_mcp_server": 45,
            "hybrid_approach": 60
        }
        
        base_time = base_times.get(approach, 45)
        complexity_multiplier = 1 + (complexity * 0.5)
        estimated_minutes = int(base_time * complexity_multiplier)
        
        if estimated_minutes < 60:
            return f"{estimated_minutes} minutes"
        else:
            hours = estimated_minutes // 60
            minutes = estimated_minutes % 60
            return f"{hours}h {minutes}m"
    
    def _assess_integration_difficulty(self, approach: str, complexity: float) -> str:
        """Assess the difficulty of integration."""
        if approach == "integrate_with_existing" and complexity < 0.3:
            return "Easy"
        elif approach in ["integrate_with_existing", "enhance_existing"] and complexity < 0.6:
            return "Medium"
        elif approach == "new_mcp_server":
            return "Easy"
        else:
            return "Hard"
    
    def create_integration_plan(self) -> MCPIntegrationPlan:
        """Create integration plan based on project analysis."""
        if not self.analysis:
            raise ValueError("Project analysis must be performed first")
        
        logger.info(f"Creating integration plan for approach: {self.analysis.recommended_approach}")
        
        # Determine template files needed
        template_files = self._select_template_files()
        
        # Create customizations
        customizations = self._create_customizations()
        
        # Define integration steps
        integration_steps = self._define_integration_steps()
        
        # Calculate estimates
        estimated_time = self.analysis.estimated_setup_time
        success_rate = self._calculate_success_rate()
        
        self.integration_plan = MCPIntegrationPlan(
            approach=self.analysis.recommended_approach,
            template_files=template_files,
            customizations=customizations,
            integration_steps=integration_steps,
            estimated_time=estimated_time,
            success_rate=success_rate
        )
        
        return self.integration_plan
    
    def _select_template_files(self) -> List[str]:
        """Select which template files are needed."""
        base_files = ["deployment.py", "main.py", "requirements.txt"]
        
        if self.analysis.recommended_approach == "integrate_with_existing":
            return ["deployment.py"]  # Only need deployment.py for integration
        elif self.analysis.recommended_approach == "enhance_existing":
            return ["deployment.py", "main.py"]  # May need to modify both
        else:
            return base_files  # Need all files for new server
    
    def _create_customizations(self) -> Dict[str, Any]:
        """Create customizations based on project analysis."""
        customizations = {
            "project_name": self.project_path.name,
            "project_type": self.analysis.project_type,
            "has_existing_fastapi": self.analysis.has_fastapi,
            "dependencies": self.analysis.dependencies,
            "complexity_level": "low" if self.analysis.complexity_score < 0.3 else "medium" if self.analysis.complexity_score < 0.7 else "high"
        }
        
        # Add project-specific customizations
        if self.analysis.has_fastapi:
            customizations["integration_mode"] = "enhance"
            customizations["preserve_existing"] = True
        else:
            customizations["integration_mode"] = "new"
            customizations["preserve_existing"] = False
        
        return customizations
    
    def _define_integration_steps(self) -> List[str]:
        """Define the steps needed for integration."""
        steps = []
        
        if self.analysis.recommended_approach == "integrate_with_existing":
            steps = [
                "Analyze existing FastAPI structure",
                "Generate MCP wrapper functions",
                "Add MCP endpoints to existing app",
                "Update requirements.txt",
                "Test MCP integration"
            ]
        elif self.analysis.recommended_approach == "enhance_existing":
            steps = [
                "Backup existing files",
                "Generate enhanced deployment.py",
                "Update main.py with MCP mounting",
                "Add MCP wrapper functions",
                "Test enhanced server"
            ]
        else:
            steps = [
                "Create project structure",
                "Generate MCP server files",
                "Customize for project needs",
                "Install dependencies",
                "Test MCP server"
            ]
        
        return steps
    
    def _calculate_success_rate(self) -> str:
        """Calculate estimated success rate."""
        base_rate = 95  # Base success rate for template system
        
        # Adjust based on complexity and approach
        if self.analysis.complexity_score > 0.7:
            base_rate -= 10
        if self.analysis.recommended_approach == "integrate_with_existing":
            base_rate += 5
        elif self.analysis.recommended_approach == "hybrid_approach":
            base_rate -= 5
        
        return f"{max(base_rate, 80)}%"
    
    def generate_mcp_server(self, output_dir: Optional[str] = None) -> Path:
        """Generate MCP server based on integration plan."""
        if not self.integration_plan:
            raise ValueError("Integration plan must be created first")
        
        output_dir = Path(output_dir) if output_dir else self.project_path
        
        logger.info(f"Generating MCP server in {output_dir}")
        
        # Create output directory if it doesn't exist
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Copy and customize template files
        for template_file in self.integration_plan.template_files:
            self._process_template_file(template_file, output_dir)
        
        # Create additional files
        self._create_additional_files(output_dir)
        
        logger.info(f"MCP server generation complete in {output_dir}")
        return output_dir
    
    def _process_template_file(self, template_file: str, output_dir: Path):
        """Process a single template file."""
        template_path = self.templates_dir / template_file
        output_path = output_dir / template_file
        
        if not template_path.exists():
            logger.warning(f"Template file {template_file} not found")
            return
        
        try:
            # Read template content
            content = template_path.read_text()
            
            # Apply customizations
            customized_content = self._apply_customizations(content)
            
            # Write customized file
            output_path.write_text(customized_content)
            logger.info(f"Generated {template_file}")
            
        except Exception as e:
            logger.error(f"Failed to process template {template_file}: {e}")
    
    def _apply_customizations(self, content: str) -> str:
        """Apply customizations to template content."""
        if not self.integration_plan:
            return content
        
        customizations = self.integration_plan.customizations
        
        # Replace placeholders
        replacements = {
            "Your MCP Server": customizations["project_name"],
            "MCP Server with FastAPI integration": f"{customizations['project_name']} - MCP Server with FastAPI integration",
            "Your Project Name": customizations["project_name"],
            "Your description": f"MCP Server for {customizations['project_name']}"
        }
        
        for old, new in replacements.items():
            content = content.replace(old, new)
        
        return content
    
    def _create_additional_files(self, output_dir: Path):
        """Create additional files needed for the project."""
        # Create .env file
        env_content = f"""# MCP Server Configuration for {self.project_path.name}
PORT=8400
HOST=127.0.0.1
DEBUG=true
LOG_LEVEL=info

# Project-specific configuration
PROJECT_NAME={self.project_path.name}
PROJECT_TYPE={self.analysis.project_type}
"""
        (output_dir / ".env").write_text(env_content)
        
        # Create README.md
        readme_content = self._generate_readme()
        (output_dir / "README.md").write_text(readme_content)
        
        # Create startup scripts
        self._create_startup_scripts(output_dir)
    
    def _generate_readme(self) -> str:
        """Generate README.md content."""
        return f"""# {self.project_path.name} - MCP Server

This MCP server was generated using docsIT's MCP Template System.

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the server:**
   ```bash
   python main.py
   ```

3. **Test MCP server:**
   ```bash
   curl -X POST "http://127.0.0.1:8400/tool/analyze_codebase?path=."
   ```

## Project Analysis

- **Project Type**: {self.analysis.project_type}
- **Complexity**: {self.analysis.complexity_score:.2f}
- **Integration Approach**: {self.analysis.recommended_approach}
- **Estimated Setup Time**: {self.analysis.estimated_setup_time}
- **Success Rate**: {self.integration_plan.success_rate if self.integration_plan else "N/A"}

## Available Endpoints

- **REST API**: http://127.0.0.1:8400/api
- **MCP Endpoint**: http://127.0.0.1:8400/mcp
- **HTTP Tools**: http://127.0.0.1:8400/tool
- **API Docs**: http://127.0.0.1:8400/api/docs

## Integration Details

This MCP server was generated using the **{self.integration_plan.approach if self.integration_plan else "N/A"}** approach.

### Integration Steps
{chr(10).join(f"- {step}" for step in self.integration_plan.integration_steps) if self.integration_plan else "- Analysis required"}

## Customization

The server has been pre-configured for your project. You can:
1. Modify `deployment.py` to add your custom tools
2. Update `main.py` to change server configuration
3. Add your business logic to the existing structure

## Support

For issues and questions, refer to the docsIT MCP Template System documentation.
"""
    
    def _create_startup_scripts(self, output_dir: Path):
        """Create startup scripts for the project."""
        project_name = self.project_path.name
        
        # Windows batch file
        startup_bat = f"""@echo off
echo Starting {project_name} MCP Server...
echo.
echo Activating virtual environment...
if exist venv\\Scripts\\activate.bat (
    call venv\\Scripts\\activate.bat
) else (
    echo No virtual environment found, using system Python
)
echo.
echo Starting server...
python main.py
pause
"""
        (output_dir / "start_server.bat").write_text(startup_bat)
        
        # Unix/Linux/macOS shell script
        startup_sh = f"""#!/bin/bash
echo "Starting {project_name} MCP Server..."
echo ""
echo "Activating virtual environment..."
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    echo "No virtual environment found, using system Python"
fi
echo ""
echo "Starting server..."
python main.py
"""
        startup_sh_path = output_dir / "start_server.sh"
        startup_sh_path.write_text(startup_sh)
        
        # Make shell script executable
        try:
            os.chmod(startup_sh_path, 0o755)
        except Exception:
            pass  # Windows doesn't support chmod
    
    def get_summary(self) -> Dict[str, Any]:
        """Get a summary of the integration plan."""
        if not self.analysis or not self.integration_plan:
            return {"error": "Analysis and integration plan must be completed first"}
        
        return {
            "project": {
                "name": self.project_path.name,
                "type": self.analysis.project_type,
                "complexity": f"{self.analysis.complexity_score:.2f}",
                "has_fastapi": self.analysis.has_fastapi
            },
            "recommendation": {
                "approach": self.analysis.recommended_approach,
                "reasoning": self._get_recommendation_reasoning(),
                "success_rate": self.integration_plan.success_rate
            },
            "implementation": {
                "estimated_time": self.analysis.estimated_setup_time,
                "difficulty": self.analysis.integration_difficulty,
                "files_needed": self.integration_plan.template_files,
                "steps": self.integration_plan.integration_steps
            }
        }
    
    def _get_recommendation_reasoning(self) -> str:
        """Get reasoning for the recommended approach."""
        if self.analysis.recommended_approach == "integrate_with_existing":
            return "Your project already has a well-structured FastAPI application. We can integrate MCP functionality by adding wrapper functions and endpoints."
        elif self.analysis.recommended_approach == "enhance_existing":
            return "Your project has FastAPI structure but could benefit from enhanced MCP integration. We'll improve the existing setup while adding MCP capabilities."
        elif self.analysis.recommended_approach == "new_mcp_server":
            return "Your project doesn't have FastAPI structure yet. We'll create a new MCP server that you can customize for your specific needs."
        else:
            return "Your project has complex requirements. We'll use a hybrid approach that combines the best of multiple integration strategies."
