"""
Integration tests for CLI functionality.
"""
import pytest
import tempfile
import json
import os
from pathlib import Path
from click.testing import CliRunner
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from docsit.cli.main import cli


class TestCLIIntegration:
    """Test CLI integration functionality."""
    
    def setup_method(self):
        """Set up test environment."""
        self.runner = CliRunner()
    
    def test_cli_help(self):
        """Test CLI help command."""
        result = self.runner.invoke(cli, ['--help'])
        assert result.exit_code == 0
        assert "docsIT" in result.output
        assert "Python documentation generation tool" in result.output
    
    def test_cli_version(self):
        """Test CLI version command."""
        result = self.runner.invoke(cli, ['--version'])
        assert result.exit_code == 0
        assert "0.1.0" in result.output
    
    def test_phase6_template_list(self):
        """Test phase6 template list command."""
        result = self.runner.invoke(cli, ['phase6', 'template', 'list'])
        assert result.exit_code == 0
        assert "Registered Template Types:" in result.output
        assert "markdown" in result.output or "html" in result.output
    
    def test_phase6_template_render(self):
        """Test phase6 template render command."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create test data file
            test_data = {
                "project_name": "Test Project",
                "version": "1.0.0",
                "description": "A test project",
                "modules": [
                    {
                        "name": "test_module",
                        "path": "test.py",
                        "functions": ["test_func"],
                        "classes": ["TestClass"]
                    }
                ],
                "api_endpoints": [
                    {
                        "method": "GET",
                        "path": "/test",
                        "description": "Test endpoint"
                    }
                ]
            }
            
            data_file = Path(temp_dir) / "test_data.json"
            with open(data_file, 'w') as f:
                json.dump(test_data, f)
            
            # Create a simple template
            template_dir = Path(temp_dir) / "templates" / "test"
            template_dir.mkdir(parents=True)
            template_file = template_dir / "simple.md"
            template_file.write_text("# {{ project_name }}\n\n{{ description }}")
            
            # Test template rendering
            output_file = Path(temp_dir) / "output.md"
            result = self.runner.invoke(cli, [
                'phase6', 'template', 'render',
                '--type', 'markdown',
                '--name', 'test/simple.md',
                '--output', str(output_file),
                '--data-file', str(data_file),
                '--base-dir', str(Path(temp_dir) / "templates")
            ])
            
            assert result.exit_code == 0
            assert "Successfully rendered" in result.output
            assert output_file.exists()
            
            # Check output content
            content = output_file.read_text()
            assert "# Test Project" in content
            assert "A test project" in content
    
    def test_phase6_analyze_docstrings(self):
        """Test phase6 analyze docstrings command."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a test Python file
            test_file = Path(temp_dir) / "test.py"
            test_file.write_text('''
def documented_function():
    """This function has a docstring."""
    pass

def undocumented_function():
    pass
''')
            
            result = self.runner.invoke(cli, [
                'phase6', 'analyze', 'docstrings',
                str(test_file)
            ])
            
            assert result.exit_code == 0
            assert "Running DocstringPresenceRule" in result.output
            assert "PASSED" in result.output
            assert "FAILED" in result.output
    
    def test_phase6_ai_list_models(self):
        """Test phase6 ai list-models command."""
        result = self.runner.invoke(cli, [
            'phase6', 'ai', 'list-models'
        ])
        
        # The command should succeed and either show models or an error message
        assert result.exit_code == 0
        assert ("Available Ollama Models:" in result.output or 
                "Error" in result.output or 
                "Connection" in result.output or 
                "No Ollama models found" in result.output)
    
    def test_phase6_ai_generate_docstring(self):
        """Test phase6 ai generate-docstring command (will fail without Ollama)."""
        result = self.runner.invoke(cli, [
            'phase6', 'ai', 'generate-docstring',
            '--code', 'def test_func():\n    pass',
            '--name', 'test_func'
        ])
        
        # This will fail without Ollama running, but should not crash
        # The command might succeed with exit code 0 but show an error message
        assert "Error" in result.output or "Connection" in result.output or "Failed to generate docstring" in result.output
    
    def test_git_commands(self):
        """Test git commands integration."""
        result = self.runner.invoke(cli, ['git', '--help'])
        assert result.exit_code == 0
        assert "Git integration commands" in result.output
    
    def test_git_detect_command(self):
        """Test git detect command."""
        result = self.runner.invoke(cli, ['git', 'detect'])
        assert result.exit_code == 0
        assert "Git repository" in result.output or "Repository detected" in result.output or "No repository found" in result.output
    
    def test_serve_command_help(self):
        """Test serve command help."""
        result = self.runner.invoke(cli, ['serve', '--help'])
        assert result.exit_code == 0
        assert "Start the docsIT MCP server" in result.output
        assert "--host" in result.output
        assert "--port" in result.output
    
    def test_generate_command_help(self):
        """Test generate command help."""
        result = self.runner.invoke(cli, ['generate', '--help'])
        assert result.exit_code == 0
        assert "Generate documentation for a Python codebase" in result.output
    
    def test_analyze_command_help(self):
        """Test analyze command help."""
        result = self.runner.invoke(cli, ['analyze', '--help'])
        assert result.exit_code == 0
        assert "Analyze the structure of a Python codebase" in result.output
    
    def test_toolcard_command_help(self):
        """Test toolcard command help."""
        result = self.runner.invoke(cli, ['toolcard', '--help'])
        assert result.exit_code == 0
        assert "Generate a toolcard from a Python function" in result.output
