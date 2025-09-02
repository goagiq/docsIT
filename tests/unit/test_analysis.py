"""
Unit tests for the analysis rules system.
"""
import pytest
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from docsit.analysis.base import BaseAnalysisRule, AnalysisResult
from docsit.analysis.rules import DocstringPresenceRule, TypeHintRule, ComplexityRule


class TestAnalysisResult:
    """Test AnalysisResult dataclass."""
    
    def test_analysis_result_creation(self):
        """Test creating an AnalysisResult with required fields."""
        result = AnalysisResult(
            rule_name="TestRule",
            element_type="function",
            element_name="test_function",
            file_path="test.py",
            passed=True,
            message="Test passed"
        )
        
        assert result.rule_name == "TestRule"
        assert result.element_type == "function"
        assert result.element_name == "test_function"
        assert result.file_path == "test.py"
        assert result.passed is True
        assert result.message == "Test passed"
        assert result.line_number is None
        assert result.details == {}
    
    def test_analysis_result_with_optional_fields(self):
        """Test creating an AnalysisResult with optional fields."""
        result = AnalysisResult(
            rule_name="TestRule",
            element_type="function",
            element_name="test_function",
            file_path="test.py",
            line_number=42,
            passed=False,
            message="Test failed",
            details={"error": "Missing docstring"}
        )
        
        assert result.line_number == 42
        assert result.passed is False
        assert result.details["error"] == "Missing docstring"


class TestBaseAnalysisRule:
    """Test BaseAnalysisRule abstract base class."""
    
    def test_base_analysis_rule_creation(self):
        """Test creating a concrete BaseAnalysisRule."""
        class TestRule(BaseAnalysisRule):
            def apply(self, code_element):
                return AnalysisResult(
                    rule_name=self.name,
                    element_type="test",
                    element_name="test",
                    file_path="test.py",
                    passed=True,
                    message="Test rule applied"
                )
        
        rule = TestRule("TestRule", "A test rule", "info")
        assert rule.name == "TestRule"
        assert rule.description == "A test rule"
        assert rule.severity == "info"
    
    def test_base_analysis_rule_abstract_method(self):
        """Test that BaseAnalysisRule cannot be instantiated directly."""
        with pytest.raises(TypeError):
            BaseAnalysisRule("TestRule", "A test rule")


class TestDocstringPresenceRule:
    """Test DocstringPresenceRule class."""
    
    def test_docstring_presence_rule_creation(self):
        """Test creating a DocstringPresenceRule."""
        rule = DocstringPresenceRule()
        assert rule.name == "DocstringPresence"
        assert rule.description == "Checks for the presence of a docstring."
        assert rule.severity == "warning"
    
    def test_docstring_presence_rule_with_docstring(self):
        """Test DocstringPresenceRule with a function that has a docstring."""
        rule = DocstringPresenceRule()
        code_element = {
            "type": "function",
            "name": "test_function",
            "file_path": "test.py",
            "line_number": 10,
            "docstring": "This is a docstring."
        }
        
        result = rule.apply(code_element)
        
        assert result.rule_name == "DocstringPresence"
        assert result.element_type == "function"
        assert result.element_name == "test_function"
        assert result.file_path == "test.py"
        assert result.line_number == 10
        assert result.passed is True
        assert "has a docstring" in result.message
        assert result.details["docstring_content"] == "This is a docstring."
    
    def test_docstring_presence_rule_without_docstring(self):
        """Test DocstringPresenceRule with a function that has no docstring."""
        rule = DocstringPresenceRule()
        code_element = {
            "type": "function",
            "name": "test_function",
            "file_path": "test.py",
            "line_number": 10,
            "docstring": ""
        }
        
        result = rule.apply(code_element)
        
        assert result.passed is False
        assert "missing a docstring" in result.message
        assert result.details["docstring_content"] == ""
    
    def test_docstring_presence_rule_with_none_docstring(self):
        """Test DocstringPresenceRule with a function that has None docstring."""
        rule = DocstringPresenceRule()
        code_element = {
            "type": "function",
            "name": "test_function",
            "file_path": "test.py",
            "line_number": 10,
            "docstring": None
        }
        
        result = rule.apply(code_element)
        
        assert result.passed is False
        assert "missing a docstring" in result.message


class TestTypeHintRule:
    """Test TypeHintRule class."""
    
    def test_type_hint_rule_creation(self):
        """Test creating a TypeHintRule."""
        rule = TypeHintRule()
        assert rule.name == "TypeHintPresence"
        assert rule.description == "Checks for the presence of type hints in function signatures."
        assert rule.severity == "warning"
    
    def test_type_hint_rule_with_complete_hints(self):
        """Test TypeHintRule with a function that has all type hints."""
        rule = TypeHintRule()
        code_element = {
            "type": "function",
            "name": "test_function",
            "file_path": "test.py",
            "line_number": 10,
            "parameters": [
                {"name": "param1", "annotation": "str"},
                {"name": "param2", "annotation": "int"}
            ],
            "returns": "str"
        }
        
        result = rule.apply(code_element)
        
        assert result.passed is True
        assert "has all required type hints" in result.message
        assert result.details["missing_hints"] == []
    
    def test_type_hint_rule_with_missing_hints(self):
        """Test TypeHintRule with a function that has missing type hints."""
        rule = TypeHintRule()
        code_element = {
            "type": "function",
            "name": "test_function",
            "file_path": "test.py",
            "line_number": 10,
            "parameters": [
                {"name": "param1", "annotation": "str"},
                {"name": "param2", "annotation": None}
            ],
            "returns": None
        }
        
        result = rule.apply(code_element)
        
        assert result.passed is False
        assert "missing type hints" in result.message
        assert "parameter 'param2'" in result.details["missing_hints"]
        assert "return value" in result.details["missing_hints"]
    
    def test_type_hint_rule_not_applicable(self):
        """Test TypeHintRule with a non-function element."""
        rule = TypeHintRule()
        code_element = {
            "type": "class",
            "name": "TestClass",
            "file_path": "test.py",
            "line_number": 10
        }
        
        result = rule.apply(code_element)
        
        assert result.passed is True
        assert "not applicable" in result.message


class TestComplexityRule:
    """Test ComplexityRule class."""
    
    def test_complexity_rule_creation(self):
        """Test creating a ComplexityRule with default max complexity."""
        rule = ComplexityRule()
        assert rule.name == "CodeComplexity"
        assert rule.description == "Checks if code complexity exceeds 10."
        assert rule.severity == "warning"
        assert rule.max_complexity == 10
    
    def test_complexity_rule_creation_custom_max(self):
        """Test creating a ComplexityRule with custom max complexity."""
        rule = ComplexityRule(max_complexity=5)
        assert rule.max_complexity == 5
        assert "exceeds 5" in rule.description
    
    def test_complexity_rule_within_limits(self):
        """Test ComplexityRule with complexity within limits."""
        rule = ComplexityRule(max_complexity=10)
        code_element = {
            "type": "function",
            "name": "test_function",
            "file_path": "test.py",
            "line_number": 10,
            "complexity": 5
        }
        
        result = rule.apply(code_element)
        
        assert result.passed is True
        assert "within limits" in result.message
        assert result.details["complexity"] == 5
        assert result.details["max_complexity"] == 10
    
    def test_complexity_rule_exceeds_limits(self):
        """Test ComplexityRule with complexity exceeding limits."""
        rule = ComplexityRule(max_complexity=10)
        code_element = {
            "type": "function",
            "name": "test_function",
            "file_path": "test.py",
            "line_number": 10,
            "complexity": 15
        }
        
        result = rule.apply(code_element)
        
        assert result.passed is False
        assert "exceeding limit" in result.message
        assert result.details["complexity"] == 15
        assert result.details["max_complexity"] == 10
    
    def test_complexity_rule_no_complexity_data(self):
        """Test ComplexityRule with no complexity data (defaults to 0)."""
        rule = ComplexityRule(max_complexity=10)
        code_element = {
            "type": "function",
            "name": "test_function",
            "file_path": "test.py",
            "line_number": 10
        }
        
        result = rule.apply(code_element)
        
        assert result.passed is True
        assert result.details["complexity"] == 0
