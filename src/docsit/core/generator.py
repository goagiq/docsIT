"""
Documentation generator for docsIT.

This module provides comprehensive documentation generation capabilities
for Python codebases using various templates and output formats.
"""

import logging
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from jinja2 import Environment, FileSystemLoader, Template

from .analyzer import CodeAnalyzer

logger = logging.getLogger(__name__)


class DocumentationGenerator:
    """Main documentation generator for Python codebases."""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the documentation generator."""
        self.config = config or {}
        self.output_dir = Path(self.config.get('output_dir', 'docs'))
        self.template_dir = Path(self.config.get('template_dir', 'templates'))
        self.default_template = self.config.get('default_template', 'detailed')
        
        # Initialize Jinja2 environment
        self.jinja_env = Environment(
            loader=FileSystemLoader(str(self.template_dir)),
            trim_blocks=True,
            lstrip_blocks=True
        )
        
        # Initialize code analyzer
        self.analyzer = CodeAnalyzer(config)
        
        # Initialize RMF documentation generator if available
        self.rmf_generator = None
        try:
            from ..rmf.documentation import create_rmf_documentation_generator
            self.rmf_generator = create_rmf_documentation_generator(config)
            if self.rmf_generator:
                logger.info("RMF documentation generator initialized")
        except ImportError:
            logger.debug("RMF documentation generator not available")
        
        # Ensure output directory exists
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_documentation(self, path: Union[str, Path], 
                             template: Optional[str] = None,
                             output_format: str = 'markdown',
                             include_rmf: bool = True) -> Dict[str, Any]:
        """
        Generate documentation for a codebase.
        
        Args:
            path: Path to the codebase
            template: Template to use (defaults to configured template)
            output_format: Output format ('markdown' or 'html')
            include_rmf: Whether to include RMF information in documentation
            
        Returns:
            Dictionary with generation results
        """
        logger.info(f"Generating documentation for: {path}")
        
        # Analyze the codebase
        analysis = self.analyzer.analyze_path(path)
        
        if 'error' in analysis:
            return {'error': analysis['error']}
        
        # Enhance with RMF information if requested and available
        if include_rmf and self.rmf_generator:
            try:
                if analysis['type'] == 'directory':
                    for module_name, module_analysis in analysis.get('modules', {}).items():
                        if 'error' not in module_analysis:
                            module_analysis = self.rmf_generator.enhance_existing_docs_with_rmf(module_analysis)
                            analysis['modules'][module_name] = module_analysis
                elif analysis['type'] == 'file':
                    analysis = self.rmf_generator.enhance_existing_docs_with_rmf(analysis)
                
                logger.info("Enhanced documentation with RMF information")
            except Exception as e:
                logger.warning(f"Could not enhance documentation with RMF info: {e}")
        
        # Use specified template or default
        template_name = template or self.default_template
        
        # Generate documentation based on analysis type
        if analysis['type'] == 'directory':
            return self._generate_directory_docs(analysis, template_name, output_format)
        elif analysis['type'] == 'file':
            return self._generate_file_docs(analysis, template_name, output_format)
        else:
            return {'error': f"Unknown analysis type: {analysis['type']}"}
    
    def generate_rmf_documentation(self, system_name: str, 
                                  output_format: str = 'markdown') -> Dict[str, Any]:
        """
        Generate RMF-specific documentation.
        
        Args:
            system_name: Name of the system for RMF documentation
            output_format: Output format ('markdown' or 'html')
            
        Returns:
            Dictionary with generation results
        """
        if not self.rmf_generator:
            return {'error': 'RMF documentation generator not available'}
        
        try:
            results = {}
            
            # Generate compliance report
            if output_format == 'markdown':
                compliance_result = self.rmf_generator.generate_compliance_report(system_name)
                results['compliance_report'] = compliance_result
            
            # Generate RMF dashboard
            dashboard_result = self.rmf_generator.generate_rmf_dashboard(system_name)
            results['dashboard'] = dashboard_result
            
            # Generate requirement documentation
            req_docs_result = self.rmf_generator.generate_all_requirement_docs()
            results['requirement_docs'] = req_docs_result
            
            return {
                'status': 'success',
                'system_name': system_name,
                'output_format': output_format,
                'results': results
            }
            
        except Exception as e:
            logger.error(f"Error generating RMF documentation: {e}")
            return {'error': str(e)}
    
    def _generate_directory_docs(self, analysis: Dict[str, Any], 
                               template_name: str, output_format: str) -> Dict[str, Any]:
        """Generate documentation for a directory/project."""
        logger.info(f"Generating directory documentation with template: {template_name}")
        
        # Create project overview
        project_docs = self._generate_project_overview(analysis, template_name, output_format)
        
        # Generate module documentation
        module_docs = []
        for module_name, module_analysis in analysis['modules'].items():
            if 'error' not in module_analysis:
                module_doc = self._generate_module_docs(module_analysis, template_name, output_format)
                module_docs.append({
                    'name': module_name,
                    'path': module_doc['output_path'],
                    'content': module_doc['content']
                })
        
        # Generate index page
        index_doc = self._generate_index_page(analysis, module_docs, template_name, output_format)
        
        return {
            'type': 'directory',
            'project_docs': project_docs,
            'module_docs': module_docs,
            'index_doc': index_doc,
            'total_modules': len(module_docs),
            'output_dir': str(self.output_dir)
        }
    
    def _generate_file_docs(self, analysis: Dict[str, Any], 
                           template_name: str, output_format: str) -> Dict[str, Any]:
        """Generate documentation for a single file."""
        logger.info(f"Generating file documentation with template: {template_name}")
        
        # Generate module documentation
        module_doc = self._generate_module_docs(analysis, template_name, output_format)
        
        return {
            'type': 'file',
            'module_doc': module_doc,
            'output_dir': str(self.output_dir)
        }
    
    def _generate_project_overview(self, analysis: Dict[str, Any], 
                                 template_name: str, output_format: str) -> Dict[str, Any]:
        """Generate project overview documentation."""
        try:
            # Use project overview template if available
            template = self.jinja_env.get_template(f'{template_name}/project.md')
        except:
            # Fallback to basic project template
            template = self.jinja_env.get_template('project.md')
        
        # Render template
        content = template.render(
            project_name=analysis.get('name', 'Unknown Project'),
            description=analysis.get('description', ''),
            modules=analysis.get('modules', {}),
            **analysis
        )
        
        # Generate output
        filename = f"project_overview.{output_format}"
        output_path = self.output_dir / filename
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return {
            'output_path': str(output_path),
            'content': content
        }
    
    def _generate_module_docs(self, analysis: Dict[str, Any], 
                            template_name: str, output_format: str) -> Dict[str, Any]:
        """Generate documentation for a module."""
        try:
            # Use module template
            template = self.jinja_env.get_template(f'{template_name}/module.md')
        except:
            # Fallback to basic module template
            template = self.jinja_env.get_template('module.md')
        
        # Render template
        content = template.render(
            module_name=analysis.get('name', 'Unknown Module'),
            module_description=analysis.get('description', ''),
            module_overview=analysis.get('overview', ''),
            functions=analysis.get('functions', []),
            classes=analysis.get('classes', []),
            constants=analysis.get('constants', []),
            imports=analysis.get('imports', ''),
            dependencies=analysis.get('dependencies', ''),
            **analysis
        )
        
        # Generate output filename
        module_name = analysis.get('name', 'module')
        filename = f"{module_name.replace('.', '_')}.{output_format}"
        output_path = self.output_dir / filename
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return {
            'output_path': str(output_path),
            'content': content
        }
    
    def _generate_index_page(self, analysis: Dict[str, Any], 
                           module_docs: List[Dict[str, Any]], 
                           template_name: str, output_format: str) -> Dict[str, Any]:
        """Generate index page for the project."""
        try:
            # Use index template if available
            template = self.jinja_env.get_template(f'{template_name}/index.md')
        except:
            # Fallback to basic index template
            template = self.jinja_env.get_template('index.md')
        
        # Render template
        content = template.render(
            project_name=analysis.get('name', 'Unknown Project'),
            description=analysis.get('description', ''),
            modules=module_docs,
            **analysis
        )
        
        # Generate output
        filename = f"index.{output_format}"
        output_path = self.output_dir / filename
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return {
            'output_path': str(output_path),
            'content': content
        }
