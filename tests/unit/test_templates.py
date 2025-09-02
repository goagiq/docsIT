"""
Unit tests for the template system.
"""
import pytest
import tempfile
import os
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from docsit.templates.base import BaseTemplate, TemplateContext
from docsit.templates.markdown import MarkdownTemplate
from docsit.templates.html import HTMLTemplate
from docsit.templates.registry import TemplateRegistry
from docsit.templates.loader import TemplateLoader


class TestTemplateContext:
    """Test TemplateContext dataclass."""
    
    def test_template_context_creation(self):
        """Test creating a TemplateContext with required fields."""
        context = TemplateContext(
            project_name="Test Project",
            version="1.0.0"
        )
        assert context.project_name == "Test Project"
        assert context.version == "1.0.0"
        assert context.description is None
        assert context.modules == []
        assert context.api_endpoints == []
        assert context.custom_data == {}
    
    def test_template_context_with_optional_fields(self):
        """Test creating a TemplateContext with optional fields."""
        context = TemplateContext(
            project_name="Test Project",
            version="1.0.0",
            description="A test project",
            modules=[{"name": "test_module", "path": "test.py"}],
            custom_data={"key": "value"}
        )
        assert context.description == "A test project"
        assert len(context.modules) == 1
        assert context.custom_data["key"] == "value"


class TestTemplateRegistry:
    """Test TemplateRegistry class."""
    
    def test_register_template(self):
        """Test registering a template class."""
        # Create a mock template class
        class MockTemplate(BaseTemplate):
            def render(self, context):
                return "mock"
            def save(self, content, output_path):
                pass
        
        # Register the template
        TemplateRegistry.register_template("mock", MockTemplate)
        
        # Verify it's registered
        assert "mock" in TemplateRegistry.list_templates()
        
        # Test getting the template class
        template_class = TemplateRegistry.get_template_class("mock")
        assert template_class == MockTemplate
    
    def test_get_nonexistent_template(self):
        """Test getting a non-existent template raises ValueError."""
        with pytest.raises(ValueError, match="Template type 'nonexistent' not registered"):
            TemplateRegistry.get_template_class("nonexistent")
    
    def test_register_invalid_template(self):
        """Test registering a non-BaseTemplate class raises ValueError."""
        class NotATemplate:
            pass
        
        with pytest.raises(ValueError, match="Registered class must inherit from BaseTemplate"):
            TemplateRegistry.register_template("invalid", NotATemplate)
    
    def test_list_templates(self):
        """Test listing all registered templates."""
        templates = TemplateRegistry.list_templates()
        assert "markdown" in templates
        assert "html" in templates
        assert "pdf" in templates


class TestMarkdownTemplate:
    """Test MarkdownTemplate class."""
    
    def test_markdown_template_creation(self):
        """Test creating a MarkdownTemplate instance."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a simple template file
            template_path = Path(temp_dir) / "test.md"
            template_path.write_text("# {{ project_name }}\n\n{{ description }}")
            
            template = MarkdownTemplate(
                template_name="test.md",
                template_path=str(template_path),
                search_paths=[temp_dir]
            )
            
            assert template.template_name == "test.md"
            assert template.template_path == str(template_path)
    
    def test_markdown_template_render(self):
        """Test rendering a MarkdownTemplate."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a simple template file
            template_path = Path(temp_dir) / "test.md"
            template_path.write_text("# {{ project_name }}\n\n{{ description }}")
            
            template = MarkdownTemplate(
                template_name="test.md",
                template_path=str(template_path),
                search_paths=[temp_dir]
            )
            
            context = TemplateContext(
                project_name="Test Project",
                version="1.0.0",
                custom_data={
                    "project_name": "Test Project",
                    "description": "A test project"
                }
            )
            
            result = template.render(context)
            assert "# Test Project" in result
            assert "A test project" in result
    
    def test_markdown_template_save(self):
        """Test saving rendered content to file."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a template file first
            template_path = Path(temp_dir) / "test.md"
            template_path.write_text("# {{ project_name }}")
            
            template = MarkdownTemplate(
                template_name="test.md",
                template_path=str(template_path),
                search_paths=[temp_dir]
            )
            
            output_path = Path(temp_dir) / "output.md"
            content = "# Test Content"
            
            template.save(content, str(output_path))
            
            assert output_path.exists()
            assert output_path.read_text() == content


class TestHTMLTemplate:
    """Test HTMLTemplate class."""
    
    def test_html_template_creation(self):
        """Test creating an HTMLTemplate instance."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a template file first
            template_path = Path(temp_dir) / "test.html"
            template_path.write_text("<html>{{ project_name }}</html>")
            
            template = HTMLTemplate(
                template_name="test.html",
                template_path=str(template_path),
                search_paths=[temp_dir]
            )
            
            assert template.template_name == "test.html"
    
    def test_html_template_save(self):
        """Test saving HTML content to file."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a template file first
            template_path = Path(temp_dir) / "test.html"
            template_path.write_text("<html>{{ project_name }}</html>")
            
            template = HTMLTemplate(
                template_name="test.html",
                template_path=str(template_path),
                search_paths=[temp_dir]
            )
            
            output_path = Path(temp_dir) / "output.html"
            content = "<html><body><h1>Test</h1></body></html>"
            
            template.save(content, str(output_path))
            
            assert output_path.exists()
            assert output_path.read_text() == content


class TestTemplateLoader:
    """Test TemplateLoader class."""
    
    def test_template_loader_creation(self):
        """Test creating a TemplateLoader instance."""
        loader = TemplateLoader(base_template_dir="templates")
        assert loader.base_template_dir == "templates"
    
    def test_load_markdown_template(self):
        """Test loading a markdown template."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a template file
            template_path = Path(temp_dir) / "test.md"
            template_path.write_text("# {{ project_name }}")
            
            loader = TemplateLoader(base_template_dir=temp_dir)
            template = loader.load_template("markdown", "test.md")
            
            assert isinstance(template, MarkdownTemplate)
            assert template.template_name == "test.md"
    
    def test_load_html_template(self):
        """Test loading an HTML template."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a template file
            template_path = Path(temp_dir) / "test.html"
            template_path.write_text("<html>{{ project_name }}</html>")
            
            loader = TemplateLoader(base_template_dir=temp_dir)
            template = loader.load_template("html", "test.html")
            
            assert isinstance(template, HTMLTemplate)
            assert template.template_name == "test.html"
    
    def test_load_nonexistent_template_type(self):
        """Test loading a non-existent template type raises ValueError."""
        loader = TemplateLoader()
        with pytest.raises(ValueError, match="Template type 'nonexistent' not registered"):
            loader.load_template("nonexistent", "test.txt")
    
    def test_render_and_save(self):
        """Test the render_and_save method."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create a template file
            template_path = Path(temp_dir) / "test.md"
            template_path.write_text("# {{ project_name }}")
            
            loader = TemplateLoader(base_template_dir=temp_dir)
            
            context = TemplateContext(
                project_name="Test Project",
                version="1.0.0",
                custom_data={"project_name": "Test Project"}
            )
            
            output_path = Path(temp_dir) / "output.md"
            loader.render_and_save("markdown", "test.md", context, str(output_path))
            
            assert output_path.exists()
            content = output_path.read_text()
            assert "# Test Project" in content
