"""
Tests for docsIT core functionality.

This module tests the core documentation engine components.
"""

import pytest
from pathlib import Path
from docsit.core import CodeAnalyzer, DocumentationGenerator, ToolcardGenerator


def test_code_analyzer_initialization():
    """Test CodeAnalyzer initialization."""
    analyzer = CodeAnalyzer()
    assert analyzer is not None
    assert analyzer.include_private is False
    assert analyzer.parse_docstrings is True
    assert analyzer.parse_type_hints is True


def test_code_analyzer_with_config():
    """Test CodeAnalyzer with custom configuration."""
    config = {
        'include_private': True,
        'parse_docstrings': False,
        'parse_type_hints': False
    }
    analyzer = CodeAnalyzer(config)
    assert analyzer.include_private is True
    assert analyzer.parse_docstrings is False
    assert analyzer.parse_type_hints is False


def test_code_analyzer_analyze_directory():
    """Test analyzing a directory."""
    analyzer = CodeAnalyzer()
    result = analyzer.analyze_path("src/")
    
    assert result['type'] == 'directory'
    assert 'modules' in result
    assert 'summary' in result
    assert result['summary']['total_modules'] > 0
    assert result['summary']['total_functions'] > 0


def test_code_analyzer_analyze_file():
    """Test analyzing a single file."""
    analyzer = CodeAnalyzer()
    result = analyzer.analyze_path("src/docsit/__init__.py")
    
    assert result['type'] == 'file'
    assert 'functions' in result
    assert 'classes' in result
    assert 'imports' in result


def test_documentation_generator_initialization():
    """Test DocumentationGenerator initialization."""
    generator = DocumentationGenerator()
    assert generator is not None
    assert generator.output_dir == Path('docs')
    assert generator.default_template == 'detailed'


def test_documentation_generator_with_config():
    """Test DocumentationGenerator with custom configuration."""
    config = {
        'output_dir': 'custom-docs',
        'default_template': 'minimal'
    }
    generator = DocumentationGenerator(config)
    assert generator.output_dir == Path('custom-docs')
    assert generator.default_template == 'minimal'


def test_documentation_generator_generate():
    """Test documentation generation."""
    generator = DocumentationGenerator({'output_dir': 'test-docs'})
    result = generator.generate_documentation("src/")
    
    assert 'type' in result
    assert 'output_dir' in result
    assert result['total_modules'] > 0


def test_toolcard_generator_initialization():
    """Test ToolcardGenerator initialization."""
    generator = ToolcardGenerator()
    assert generator is not None
    assert generator.output_dir == Path('docs/toolcards')
    assert generator.default_template == 'toolcard/default.md'


def test_toolcard_generator_with_config():
    """Test ToolcardGenerator with custom configuration."""
    config = {
        'output_dir': 'custom-toolcards',
        'default_template': 'custom-template.md'
    }
    generator = ToolcardGenerator(config)
    assert generator.output_dir == Path('custom-toolcards')
    assert generator.default_template == 'custom-template.md'


def test_toolcard_generator_generate():
    """Test toolcard generation."""
    generator = ToolcardGenerator({'output_dir': 'test-toolcards'})
    result = generator.generate_toolcard("test.function")
    
    assert 'function_path' in result
    assert 'content' in result
    assert 'output_path' in result
    assert 'toolcard_data' in result


def test_toolcard_generator_parse_function_path():
    """Test function path parsing."""
    generator = ToolcardGenerator()
    
    # Test module.function
    result = generator._parse_function_path("module.function")
    assert result['module'] == 'module'
    assert result['function'] == 'function'
    assert result['class'] is None
    
    # Test module.Class.method
    result = generator._parse_function_path("module.Class.method")
    assert result['module'] == 'module'
    assert result['class'] == 'Class'
    assert result['function'] == 'method'


def test_toolcard_generator_invalid_path():
    """Test toolcard generator with invalid function path."""
    generator = ToolcardGenerator()
    result = generator.generate_toolcard("invalid")
    
    assert 'error' in result
    assert 'Invalid function path' in result['error']


def test_integration_workflow():
    """Test complete workflow: analyze -> generate docs -> generate toolcard."""
    # Step 1: Analyze codebase
    analyzer = CodeAnalyzer()
    analysis = analyzer.analyze_path("src/")
    assert analysis['type'] == 'directory'
    assert analysis['summary']['total_modules'] > 0
    
    # Step 2: Generate documentation
    generator = DocumentationGenerator({'output_dir': 'test-integration'})
    docs_result = generator.generate_documentation("src/")
    assert docs_result['total_modules'] > 0
    
    # Step 3: Generate toolcard
    toolcard_gen = ToolcardGenerator({'output_dir': 'test-integration/toolcards'})
    toolcard_result = toolcard_gen.generate_toolcard("test.function")
    assert 'content' in toolcard_result


if __name__ == "__main__":
    pytest.main([__file__])
