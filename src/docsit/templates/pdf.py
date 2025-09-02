"""
PDF template implementation for docsIT.

This module provides PDF-specific template functionality
with support for page layout, styling, and print optimization.
"""

from typing import Dict, Any, List, Optional
from pathlib import Path
import logging

from .base import BaseTemplate, TemplateContext

logger = logging.getLogger(__name__)


class PDFTemplate(BaseTemplate):
    """PDF template implementation."""
    
    def __init__(self, name: str, template_path: Optional[Path] = None):
        """Initialize the PDF template.
        
        Args:
            name: Template name
            template_path: Path to template files
        """
        super().__init__(name, template_path)
        self.template_content = ""
        self.page_settings = {
            'page_size': 'A4',
            'margins': {'top': 1, 'right': 1, 'bottom': 1, 'left': 1},
            'font_family': 'Arial',
            'font_size': 11,
            'line_height': 1.2
        }
        self._load_template()
    
    def _load_template(self) -> None:
        """Load template content from file if path is provided."""
        if self.template_path and self.template_path.exists():
            try:
                with open(self.template_path, 'r', encoding='utf-8') as f:
                    self.template_content = f.read()
                logger.info(f"Loaded template content from {self.template_path}")
            except Exception as e:
                logger.error(f"Error loading template from {self.template_path}: {e}")
                self.template_content = self._get_default_template()
        else:
            self.template_content = self._get_default_template()
    
    def _get_default_template(self) -> str:
        """Get the default PDF template."""
        return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ project_name }} - Documentation</title>
    <style>
        @page {
            size: {{ page_settings.page_size }};
            margin: {{ page_settings.margins.top }}in {{ page_settings.margins.right }}in {{ page_settings.margins.bottom }}in {{ page_settings.margins.left }}in;
        }
        
        body {
            font-family: {{ page_settings.font_family }}, sans-serif;
            font-size: {{ page_settings.font_size }}pt;
            line-height: {{ page_settings.line_height }};
            color: #333;
            margin: 0;
            padding: 0;
        }
        
        .header {
            text-align: center;
            margin-bottom: 2rem;
            border-bottom: 2px solid #333;
            padding-bottom: 1rem;
        }
        
        .header h1 {
            font-size: 24pt;
            margin: 0 0 0.5rem 0;
            color: #2c3e50;
        }
        
        .header .description {
            font-size: 12pt;
            color: #666;
            margin: 0;
        }
        
        .header .version {
            font-size: 10pt;
            color: #888;
            margin-top: 0.5rem;
        }
        
        h1 {
            font-size: 18pt;
            color: #2c3e50;
            margin-top: 2rem;
            margin-bottom: 1rem;
            page-break-before: always;
        }
        
        h1:first-child {
            page-break-before: avoid;
        }
        
        h2 {
            font-size: 14pt;
            color: #34495e;
            margin-top: 1.5rem;
            margin-bottom: 0.8rem;
        }
        
        h3 {
            font-size: 12pt;
            color: #2c3e50;
            margin-top: 1.2rem;
            margin-bottom: 0.6rem;
        }
        
        h4 {
            font-size: 11pt;
            color: #7f8c8d;
            margin-top: 1rem;
            margin-bottom: 0.5rem;
        }
        
        p {
            margin-bottom: 0.8rem;
            text-align: justify;
        }
        
        .toc {
            margin: 2rem 0;
        }
        
        .toc h2 {
            page-break-before: always;
        }
        
        .toc ul {
            list-style: none;
            padding-left: 0;
        }
        
        .toc li {
            margin-bottom: 0.3rem;
        }
        
        .toc a {
            text-decoration: none;
            color: #333;
        }
        
        .toc a::after {
            content: leader('.') ' ' target-counter(attr(href), page);
        }
        
        .module, .function, .class {
            margin-bottom: 1.5rem;
            padding: 1rem;
            border: 1px solid #ddd;
            border-radius: 4px;
            background: #f9f9f9;
            page-break-inside: avoid;
        }
        
        .code-block {
            background: #f4f4f4;
            border: 1px solid #ddd;
            border-radius: 4px;
            padding: 1rem;
            margin: 1rem 0;
            font-family: 'Courier New', monospace;
            font-size: 9pt;
            overflow-wrap: break-word;
            page-break-inside: avoid;
        }
        
        code {
            font-family: 'Courier New', monospace;
            font-size: 9pt;
            background: #f0f0f0;
            padding: 0.1rem 0.3rem;
            border-radius: 2px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 1rem 0;
            page-break-inside: avoid;
        }
        
        th, td {
            border: 1px solid #ddd;
            padding: 0.5rem;
            text-align: left;
            vertical-align: top;
        }
        
        th {
            background: #f0f0f0;
            font-weight: bold;
        }
        
        .params-table, .attrs-table {
            font-size: 10pt;
        }
        
        .commit {
            margin-bottom: 1rem;
            padding: 0.8rem;
            border: 1px solid #ddd;
            border-radius: 4px;
            background: #f9f9f9;
        }
        
        .commit h4 {
            margin: 0 0 0.5rem 0;
            color: #2c3e50;
        }
        
        .commit p {
            margin: 0.2rem 0;
            font-size: 10pt;
            color: #666;
        }
        
        .footer {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            text-align: center;
            font-size: 8pt;
            color: #666;
            border-top: 1px solid #ddd;
            padding: 0.5rem;
        }
        
        @media print {
            .no-print {
                display: none;
            }
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>{{ project_name }}</h1>
        {% if project_description %}
        <p class="description">{{ project_description }}</p>
        {% endif %}
        {% if version %}
        <p class="version">Version: {{ version }}</p>
        {% endif %}
    </div>

    <div class="toc">
        <h2>Table of Contents</h2>
        <ul>
            <li><a href="#overview">Overview</a></li>
            <li><a href="#modules">Modules</a></li>
            {% if functions %}
            <li><a href="#functions">Functions</a></li>
            {% endif %}
            {% if classes %}
            <li><a href="#classes">Classes</a></li>
            {% endif %}
            {% if git_info %}
            <li><a href="#git-info">Git Information</a></li>
            {% endif %}
        </ul>
    </div>

    <section id="overview">
        <h1>Overview</h1>
        <p>This document provides comprehensive documentation for the {{ project_name }} project.</p>
    </section>

    <section id="modules">
        <h1>Modules</h1>
        {% for module in modules %}
        <div class="module">
            <h2>{{ module.name }}</h2>
            {% if module.description %}
            <p>{{ module.description }}</p>
            {% endif %}
            <p><strong>File:</strong> <code>{{ module.file_path }}</code></p>
            
            {% if module.functions %}
            <h3>Functions</h3>
            <ul>
                {% for func in module.functions %}
                <li><strong>{{ func.name }}</strong>: {{ func.description or "No description available" }}</li>
                {% endfor %}
            </ul>
            {% endif %}

            {% if module.classes %}
            <h3>Classes</h3>
            <ul>
                {% for cls in module.classes %}
                <li><strong>{{ cls.name }}</strong>: {{ cls.description or "No description available" }}</li>
                {% endfor %}
            </ul>
            {% endif %}
        </div>
        {% endfor %}
    </section>

    {% if functions %}
    <section id="functions">
        <h1>Functions</h1>
        {% for func in functions %}
        <div class="function">
            <h2>{{ func.name }}</h2>
            {% if func.description %}
            <p>{{ func.description }}</p>
            {% endif %}
            <p><strong>Module:</strong> <code>{{ func.module }}</code></p>
            <p><strong>File:</strong> <code>{{ func.file_path }}</code></p>
            
            <div class="code-block">
                <pre><code>{{ func.signature }}</code></pre>
            </div>

            {% if func.parameters %}
            <h3>Parameters</h3>
            <table class="params-table">
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Type</th>
                        <th>Description</th>
                    </tr>
                </thead>
                <tbody>
                    {% for param in func.parameters %}
                    <tr>
                        <td><code>{{ param.name }}</code></td>
                        <td><code>{{ param.type }}</code></td>
                        <td>{{ param.description or "No description" }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% endif %}

            {% if func.returns %}
            <h3>Returns</h3>
            <p><strong>Type:</strong> <code>{{ func.returns.type }}</code></p>
            <p><strong>Description:</strong> {{ func.returns.description or "No description" }}</p>
            {% endif %}

            {% if func.examples %}
            <h3>Examples</h3>
            {% for example in func.examples %}
            <div class="code-block">
                <pre><code>{{ example }}</code></pre>
            </div>
            {% endfor %}
            {% endif %}
        </div>
        {% endfor %}
    </section>
    {% endif %}

    {% if classes %}
    <section id="classes">
        <h1>Classes</h1>
        {% for cls in classes %}
        <div class="class">
            <h2>{{ cls.name }}</h2>
            {% if cls.description %}
            <p>{{ cls.description }}</p>
            {% endif %}
            <p><strong>Module:</strong> <code>{{ cls.module }}</code></p>
            <p><strong>File:</strong> <code>{{ cls.file_path }}</code></p>
            
            {% if cls.inheritance %}
            <p><strong>Inherits from:</strong> {{ cls.inheritance | join(', ') }}</p>
            {% endif %}

            {% if cls.methods %}
            <h3>Methods</h3>
            <ul>
                {% for method in cls.methods %}
                <li><strong>{{ method.name }}</strong>: {{ method.description or "No description available" }}</li>
                {% endfor %}
            </ul>
            {% endif %}

            {% if cls.attributes %}
            <h3>Attributes</h3>
            <table class="attrs-table">
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Type</th>
                        <th>Description</th>
                    </tr>
                </thead>
                <tbody>
                    {% for attr in cls.attributes %}
                    <tr>
                        <td><code>{{ attr.name }}</code></td>
                        <td><code>{{ attr.type }}</code></td>
                        <td>{{ attr.description or "No description" }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% endif %}
        </div>
        {% endfor %}
    </section>
    {% endif %}

    {% if git_info %}
    <section id="git-info">
        <h1>Git Information</h1>
        <p><strong>Repository:</strong> {{ git_info.remote_url or "Local repository" }}</p>
        <p><strong>Current Branch:</strong> {{ git_info.current_branch or "Unknown" }}</p>
        {% if git_info.last_commit %}
        <p><strong>Last Commit:</strong> {{ git_info.last_commit[:8] }} - {{ git_info.last_commit_date }}</p>
        {% endif %}

        {% if commit_history %}
        <h2>Recent Commits</h2>
        {% for commit in commit_history[:10] %}
        <div class="commit">
            <h3>{{ commit.hash[:8] }} - {{ commit.message }}</h3>
            <p><strong>Author:</strong> {{ commit.author }}</p>
            <p><strong>Date:</strong> {{ commit.date }}</p>
        </div>
        {% endfor %}
        {% endif %}
    </section>
    {% endif %}

    <div class="footer">
        Generated by docsIT - {{ project_name }} Documentation
    </div>
</body>
</html>"""
    
    def render(self, context: TemplateContext) -> str:
        """Render the PDF template with the given context.
        
        Args:
            context: Template context data
            
        Returns:
            Rendered HTML content optimized for PDF conversion
        """
        if not self.validate_context(context):
            return ""
        
        try:
            # Start with template content
            content = self.template_content
            
            # Process inheritance - get content from parent if needed
            if self.parent_template:
                parent_content = self.parent_template.render(context)
                content = self._merge_with_parent(content, parent_content)
            
            # Process template variables and blocks
            content = self._process_variables(content, context)
            content = self._process_blocks(content)
            content = self._process_conditionals(content, context)
            content = self._process_loops(content, context)
            
            # Clean up any remaining template syntax
            content = self._clean_template_syntax(content)
            
            return content
            
        except Exception as e:
            logger.error(f"Error rendering PDF template: {e}")
            return f"<html><body><h1>Error</h1><p>Error rendering template: {e}</p></body></html>"
    
    def _merge_with_parent(self, content: str, parent_content: str) -> str:
        """Merge current template with parent template content."""
        # For PDF templates, we can merge page settings and styles
        return content
    
    def _process_variables(self, content: str, context: TemplateContext) -> str:
        """Process template variables."""
        import re
        
        def replace_variable(match):
            var_name = match.group(1).strip()
            
            # Check template variables first
            if var_name in self.variables:
                return str(self.variables[var_name])
            
            # Check context attributes
            if hasattr(context, var_name):
                value = getattr(context, var_name)
                if value is not None:
                    return str(value)
            
            # Check custom data
            if var_name in context.custom_data:
                return str(context.custom_data[var_name])
            
            return match.group(0)  # Return original if not found
        
        content = re.sub(r'\{\{\s*([^}]+)\s*\}\}', replace_variable, content)
        return content
    
    def _process_blocks(self, content: str) -> str:
        """Process template blocks."""
        import re
        
        def replace_block(match):
            block_name = match.group(1).strip()
            block_content = self.get_block(block_name)
            return block_content if block_content else match.group(0)
        
        content = re.sub(r'{%\s*block\s+(\w+)\s*%}', replace_block, content)
        return content
    
    def _process_conditionals(self, content: str, context: TemplateContext) -> str:
        """Process conditional statements."""
        import re
        
        def process_if(match):
            condition = match.group(1).strip()
            if_content = match.group(2)
            
            if self._evaluate_condition(condition, context):
                return if_content
            return ""
        
        content = re.sub(r'{%\s*if\s+([^%]+)\s*%}(.*?){%\s*endif\s*%}', 
                        process_if, content, flags=re.DOTALL)
        
        def process_if_else(match):
            condition = match.group(1).strip()
            if_content = match.group(2)
            else_content = match.group(3)
            
            if self._evaluate_condition(condition, context):
                return if_content
            return else_content
        
        content = re.sub(r'{%\s*if\s+([^%]+)\s*%}(.*?){%\s*else\s*%}(.*?){%\s*endif\s*%}', 
                        process_if_else, content, flags=re.DOTALL)
        
        return content
    
    def _process_loops(self, content: str, context: TemplateContext) -> str:
        """Process loop statements."""
        import re
        
        def process_for(match):
            loop_var = match.group(1).strip()
            iterable_name = match.group(2).strip()
            loop_content = match.group(3)
            
            iterable = self._get_iterable(iterable_name, context)
            if not iterable:
                return ""
            
            result = ""
            for item in iterable:
                temp_context = self._create_loop_context(context, loop_var, item)
                result += self._process_variables(loop_content, temp_context)
            
            return result
        
        content = re.sub(r'{%\s*for\s+(\w+)\s+in\s+(\w+)\s*%}(.*?){%\s*endfor\s*%}', 
                        process_for, content, flags=re.DOTALL)
        
        return content
    
    def _evaluate_condition(self, condition: str, context: TemplateContext) -> bool:
        """Evaluate a conditional expression."""
        if condition in ['modules', 'functions', 'classes', 'git_info', 'commit_history']:
            value = getattr(context, condition, None)
            return value is not None and len(value) > 0 if isinstance(value, list) else value is not None
        
        if condition.startswith('not '):
            var_name = condition[4:].strip()
            value = getattr(context, var_name, None)
            return value is None or (isinstance(value, list) and len(value) == 0)
        
        return False
    
    def _get_iterable(self, name: str, context: TemplateContext) -> List[Any]:
        """Get an iterable from context."""
        if hasattr(context, name):
            value = getattr(context, name)
            if isinstance(value, list):
                return value
        return []
    
    def _create_loop_context(self, context: TemplateContext, var_name: str, item: Any) -> TemplateContext:
        """Create a context for loop iteration."""
        new_context = TemplateContext(
            project_name=context.project_name,
            project_description=context.project_description,
            version=context.version,
            modules=context.modules,
            functions=context.functions,
            classes=context.classes,
            git_info=context.git_info,
            commit_history=context.commit_history,
            config=context.config,
            custom_data=context.custom_data.copy()
        )
        
        new_context.custom_data[var_name] = item
        return new_context
    
    def _clean_template_syntax(self, content: str) -> str:
        """Clean up any remaining template syntax."""
        import re
        content = re.sub(r'{%[^%]*%}', '', content)
        content = re.sub(r'{{[^}]*}}', '', content)
        return content.strip()
    
    def get_output_extension(self) -> str:
        """Get the file extension for PDF templates.
        
        Returns:
            '.html' extension (for PDF conversion)
        """
        return '.html'
    
    def set_page_size(self, size: str) -> None:
        """Set the page size.
        
        Args:
            size: Page size (e.g., 'A4', 'Letter', 'Legal')
        """
        self.page_settings['page_size'] = size
    
    def set_margins(self, top: float, right: float, bottom: float, left: float) -> None:
        """Set page margins.
        
        Args:
            top: Top margin in inches
            right: Right margin in inches
            bottom: Bottom margin in inches
            left: Left margin in inches
        """
        self.page_settings['margins'] = {
            'top': top,
            'right': right,
            'bottom': bottom,
            'left': left
        }
    
    def set_font(self, family: str, size: int) -> None:
        """Set the font family and size.
        
        Args:
            family: Font family name
            size: Font size in points
        """
        self.page_settings['font_family'] = family
        self.page_settings['font_size'] = size
    
    def set_line_height(self, height: float) -> None:
        """Set the line height.
        
        Args:
            height: Line height multiplier
        """
        self.page_settings['line_height'] = height
    
    def add_page_break(self, element: str) -> str:
        """Add a page break before an element.
        
        Args:
            element: HTML element
            
        Returns:
            Element with page break CSS
        """
        return f'<div style="page-break-before: always;">{element}</div>'
    
    def add_print_optimization(self) -> None:
        """Add print optimization CSS."""
        print_css = """
        @media print {
            * {
                -webkit-print-color-adjust: exact !important;
                color-adjust: exact !important;
            }
            
            body {
                font-size: 10pt;
                line-height: 1.3;
            }
            
            h1, h2, h3, h4, h5, h6 {
                page-break-after: avoid;
            }
            
            .code-block, pre, table {
                page-break-inside: avoid;
            }
            
            .module, .function, .class {
                page-break-inside: avoid;
            }
        }
        """
        # This would be added to the template's CSS section
        pass
