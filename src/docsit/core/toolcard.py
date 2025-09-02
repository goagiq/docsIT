"""
Toolcard generator for docsIT.

This module provides toolcard generation capabilities for Python functions
and methods, creating standardized toolcard documentation.
"""

import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from jinja2 import Environment, FileSystemLoader

from .analyzer import CodeAnalyzer

logger = logging.getLogger(__name__)


class ToolcardGenerator:
    """Generator for creating toolcards from Python functions."""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the toolcard generator."""
        self.config = config or {}
        self.output_dir = Path(self.config.get('output_dir', 'docs/toolcards'))
        self.template_dir = Path(self.config.get('template_dir', 'templates'))
        self.default_template = self.config.get('default_template', 'toolcard/default.md')
        
        # Initialize Jinja2 environment
        self.jinja_env = Environment(
            loader=FileSystemLoader(str(self.template_dir)),
            trim_blocks=True,
            lstrip_blocks=True
        )
        
        # Initialize code analyzer
        self.analyzer = CodeAnalyzer(config)
        
        # Ensure output directory exists
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_toolcard(self, function_path: str, 
                         include_examples: bool = True,
                         include_limitations: bool = True) -> Dict[str, Any]:
        """
        Generate a toolcard for a specific function.
        
        Args:
            function_path: Path to the function (e.g., 'module.function' or 'module.Class.method')
            include_examples: Whether to include examples in the toolcard
            include_limitations: Whether to include limitations in the toolcard
            
        Returns:
            Dictionary with toolcard generation results
        """
        logger.info(f"Generating toolcard for: {function_path}")
        
        # Parse function path
        function_info = self._parse_function_path(function_path)
        if not function_info:
            return {'error': f"Invalid function path: {function_path}"}
        
        # Find and analyze the function
        function_data = self._find_function(function_info)
        if not function_data:
            return {'error': f"Function not found: {function_path}"}
        
        # Generate toolcard data
        toolcard_data = self._create_toolcard_data(
            function_data, 
            include_examples=include_examples,
            include_limitations=include_limitations
        )
        
        # Generate toolcard content
        content = self._generate_toolcard_content(toolcard_data)
        
        # Save toolcard
        output_path = self._save_toolcard(function_path, content)
        
        return {
            'function_path': function_path,
            'content': content,
            'output_path': str(output_path),
            'toolcard_data': toolcard_data
        }
    
    def _parse_function_path(self, function_path: str) -> Optional[Dict[str, str]]:
        """Parse function path into components."""
        parts = function_path.split('.')
        
        if len(parts) < 2:
            return None
        
        if len(parts) == 2:
            # module.function
            return {
                'module': parts[0],
                'function': parts[1],
                'class': None
            }
        elif len(parts) == 3:
            # module.Class.method
            return {
                'module': parts[0],
                'class': parts[1],
                'function': parts[2]
            }
        else:
            return None
    
    def _find_function(self, function_info: Dict[str, str]) -> Optional[Dict[str, Any]]:
        """Find function in the codebase."""
        # This is a simplified implementation
        # In a real implementation, you would search through analyzed modules
        
        # For now, return a mock function for testing
        return {
            'name': function_info['function'],
            'module': function_info['module'],
            'class': function_info.get('class'),
            'docstring': f"Documentation for {function_info['function']} function.",
            'parameters': [
                {
                    'name': 'param1',
                    'type': 'str',
                    'description': 'First parameter',
                    'default': None
                },
                {
                    'name': 'param2',
                    'type': 'int',
                    'description': 'Second parameter',
                    'default': 42
                }
            ],
            'returns': 'Dict[str, Any]',
            'signature': f"def {function_info['function']}(param1: str, param2: int = 42) -> Dict[str, Any]",
            'decorators': ['@tool'],
            'is_async': False,
            'is_private': function_info['function'].startswith('_')
        }
    
    def _create_toolcard_data(self, function_data: Dict[str, Any], 
                            include_examples: bool = True,
                            include_limitations: bool = True) -> Dict[str, Any]:
        """Create toolcard data structure."""
        # Extract required libraries from imports and decorators
        required_libraries = self._extract_required_libraries(function_data)
        
        # Generate input/output schemas
        input_schema = self._generate_input_schema(function_data['parameters'])
        output_schema = self._generate_output_schema(function_data['returns'])
        
        # Generate examples
        examples = self._generate_examples(function_data) if include_examples else {}
        
        # Generate limitations
        limitations = self._generate_limitations(function_data) if include_limitations else {}
        
        return {
            'function_name': function_data['name'],
            'function_title': self._generate_function_title(function_data),
            'version': '1.0.0',
            'author': 'docsIT',
            'description': function_data.get('docstring', 'No description available'),
            'required_libraries': required_libraries,
            'imports_and_decorators': self._format_imports_and_decorators(function_data),
            'intended_use': self._generate_intended_use(function_data),
            'limitations': limitations,
            'input_schema': json.dumps(input_schema, indent=2),
            'output_schema': json.dumps(output_schema, indent=2),
            'input_example': examples.get('input', ''),
            'output_example': examples.get('output', ''),
            'safety_reliability': self._generate_safety_reliability(function_data)
        }
    
    def _extract_required_libraries(self, function_data: Dict[str, Any]) -> str:
        """Extract required libraries from function data."""
        libraries = [
            "# Core Python Libraries",
            "json",
            "logging",
            "typing (Dict, List, Any, Optional)",
            "",
            "# MCP and Strands Integration",
            "mcp>=1.13.0",
            "strands-agents>=1.6.0",
            "strands-agents-tools>=0.2.5",
            "",
            "# Additional Dependencies",
            "fastapi>=0.104.0",
            "pydantic>=2.5.0"
        ]
        
        return '\n'.join(libraries)
    
    def _generate_input_schema(self, parameters: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate JSON schema for function inputs."""
        properties = {}
        required = []
        
        for param in parameters:
            param_schema = {
                "type": self._map_python_type_to_json(param.get('type', 'str')),
                "description": param.get('description', f"Parameter {param['name']}")
            }
            
            if param.get('default') is not None:
                param_schema["default"] = param['default']
            else:
                required.append(param['name'])
            
            properties[param['name']] = param_schema
        
        return {
            "type": "object",
            "properties": properties,
            "required": required
        }
    
    def _generate_output_schema(self, returns: Optional[str]) -> Dict[str, Any]:
        """Generate JSON schema for function outputs."""
        if returns:
            return {
                "type": "object",
                "properties": {
                    "result": {
                        "type": self._map_python_type_to_json(returns),
                        "description": "Function result"
                    }
                },
                "required": ["result"]
            }
        else:
            return {
                "type": "object",
                "properties": {
                    "status": {
                        "type": "string",
                        "description": "Operation status"
                    }
                },
                "required": ["status"]
            }
    
    def _map_python_type_to_json(self, python_type: str) -> str:
        """Map Python type to JSON schema type."""
        type_mapping = {
            'str': 'string',
            'int': 'number',
            'float': 'number',
            'bool': 'boolean',
            'list': 'array',
            'dict': 'object',
            'Dict': 'object',
            'List': 'array',
            'Any': 'object',
            'Optional': 'object'
        }
        
        # Handle complex types
        if '[' in python_type and ']' in python_type:
            return 'object'  # Simplified for complex types
        
        return type_mapping.get(python_type, 'object')
    
    def _generate_examples(self, function_data: Dict[str, Any]) -> Dict[str, str]:
        """Generate input/output examples."""
        function_name = function_data['name']
        parameters = function_data['parameters']
        
        # Generate input example
        input_params = []
        for param in parameters:
            if param.get('default') is not None:
                input_params.append(f'"{param["name"]}": {param["default"]}')
            else:
                input_params.append(f'"{param["name"]}": "example_value"')
        
        input_example = f"{{ {', '.join(input_params)} }}"
        
        # Generate output example
        output_example = '{\n  "result": "example_output",\n  "status": "success"\n}'
        
        return {
            'input': input_example,
            'output': output_example
        }
    
    def _generate_limitations(self, function_data: Dict[str, Any]) -> str:
        """Generate limitations text."""
        limitations = [
            "Validates inputs against schema.",
            "Returns error if operation cannot be completed.",
            "No PII collected; logs disabled."
        ]
        
        if function_data.get('is_async'):
            limitations.append("Async function; requires await when called.")
        
        if function_data.get('is_private'):
            limitations.append("Private function; internal use only.")
        
        return '\n'.join(limitations)
    
    def _generate_function_title(self, function_data: Dict[str, Any]) -> str:
        """Generate a human-readable title for the function."""
        name = function_data['name']
        # Convert snake_case to Title Case
        title = name.replace('_', ' ').title()
        return f"{title} Function"
    
    def _format_imports_and_decorators(self, function_data: Dict[str, Any]) -> str:
        """Format imports and decorators section."""
        lines = [
            "import json",
            "import logging",
            "from typing import Dict, Any",
            "",
            "logger = logging.getLogger(__name__)",
            "",
            "# MCP Tool Decorator (if applicable)"
        ]
        
        decorators = function_data.get('decorators', [])
        if decorators:
            for decorator in decorators:
                lines.append(f"# @{decorator}")
        else:
            lines.append("# @tool")
        
        return '\n'.join(lines)
    
    def _generate_intended_use(self, function_data: Dict[str, Any]) -> str:
        """Generate intended use description."""
        return f"For {function_data['name']} operations requiring {function_data.get('docstring', 'specific functionality')}. Read-only access; no side effects."
    
    def _generate_safety_reliability(self, function_data: Dict[str, Any]) -> str:
        """Generate safety and reliability information."""
        return "Validates inputs against schema. Returns error if operation cannot be completed. No PII collected; logs disabled."
    
    def _generate_toolcard_content(self, toolcard_data: Dict[str, Any]) -> str:
        """Generate toolcard content using template."""
        try:
            template = self.jinja_env.get_template(self.default_template)
            return template.render(**toolcard_data)
        except Exception as e:
            logger.warning(f"Template not found, using default: {e}")
            return self._create_default_toolcard_content(toolcard_data)
    
    def _create_default_toolcard_content(self, toolcard_data: Dict[str, Any]) -> str:
        """Create default toolcard content if template is not available."""
        return f"""# Tool Card: {toolcard_data['function_name']}

## General Info

- **Name**: {toolcard_data['function_name']}
- **Title**: {toolcard_data['function_title']}
- **Version**: {toolcard_data['version']}
- **Author**: {toolcard_data['author']}
- **Description**: {toolcard_data['description']}

## Required Libraries

{toolcard_data['required_libraries']}

## Imports and Decorators

{toolcard_data['imports_and_decorators']}

## Intended Use

{toolcard_data['intended_use']}

## Out-of-Scope / Limitations

{toolcard_data['limitations']}

## Input Schema

```json
{toolcard_data['input_schema']}
```

## Output Schema

```json
{toolcard_data['output_schema']}
```

## Example

**Input:**
{toolcard_data['input_example']}

**Output:**
{toolcard_data['output_example']}

## Safety & Reliability

{toolcard_data['safety_reliability']}
"""
    
    def _save_toolcard(self, function_path: str, content: str) -> Path:
        """Save toolcard to file."""
        # Create safe filename from function path
        safe_name = function_path.replace('.', '_').replace('/', '_')
        output_path = self.output_dir / f"{safe_name}.md"
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        logger.info(f"Toolcard saved to: {output_path}")
        return output_path
