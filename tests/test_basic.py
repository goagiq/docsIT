"""
Basic tests for docsIT project setup.
"""

import pytest
from pathlib import Path


def test_project_structure():
    """Test that the project structure is correct."""
    # Check that required directories exist
    assert Path("src").exists()
    assert Path("src/docsit").exists()
    assert Path("tests").exists()
    assert Path("docs").exists()
    assert Path("templates").exists()
    assert Path("logs").exists()
    assert Path("packages").exists()


def test_config_files():
    """Test that configuration files exist."""
    assert Path("pyproject.toml").exists()
    assert Path("docsit.yaml").exists()
    assert Path("README.md").exists()


def test_package_imports():
    """Test that the package can be imported."""
    try:
        import docsit
        assert docsit.__version__ == "0.1.0"
        assert docsit.__author__ == "docsIT Team"
    except ImportError:
        pytest.fail("docsit package could not be imported")


def test_mcp_server_import():
    """Test that MCP server can be imported."""
    try:
        from docsit.mcp.server import MCPServer
        assert MCPServer is not None
    except ImportError:
        pytest.fail("MCPServer could not be imported")


def test_cli_import():
    """Test that CLI can be imported."""
    try:
        from docsit.cli.main import cli
        assert cli is not None
    except ImportError:
        pytest.fail("CLI could not be imported")


if __name__ == "__main__":
    pytest.main([__file__])
