from typing import Dict, Any
from .base import BaseAnalysisRule, AnalysisResult

class DocstringPresenceRule(BaseAnalysisRule):
    """
    Checks if a docstring is present for a given code element.
    """
    def __init__(self):
        super().__init__(
            name="DocstringPresence",
            description="Checks for the presence of a docstring.",
            severity="warning"
        )

    def apply(self, code_element: Dict[str, Any]) -> AnalysisResult:
        docstring = code_element.get("docstring")
        element_type = code_element.get("type", "unknown")
        element_name = code_element.get("name", "unknown")
        file_path = code_element.get("file_path", "N/A")
        line_number = code_element.get("line_number")

        passed = bool(docstring and docstring.strip())
        message = f"{element_type} '{element_name}' has a docstring." if passed \
            else f"{element_type} '{element_name}' is missing a docstring."

        return AnalysisResult(
            rule_name=self.name,
            element_type=element_type,
            element_name=element_name,
            file_path=file_path,
            line_number=line_number,
            passed=passed,
            message=message,
            details={"docstring_content": docstring}
        )

class TypeHintRule(BaseAnalysisRule):
    """
    Checks if type hints are present for function parameters and return values.
    """
    def __init__(self):
        super().__init__(
            name="TypeHintPresence",
            description="Checks for the presence of type hints in function signatures.",
            severity="warning"
        )

    def apply(self, code_element: Dict[str, Any]) -> AnalysisResult:
        element_type = code_element.get("type", "unknown")
        element_name = code_element.get("name", "unknown")
        file_path = code_element.get("file_path", "N/A")
        line_number = code_element.get("line_number")

        if element_type not in ["function", "method"]:
            return AnalysisResult(
                rule_name=self.name,
                element_type=element_type,
                element_name=element_name,
                file_path=file_path,
                line_number=line_number,
                passed=True, # Rule not applicable
                message=f"Type hint rule not applicable to {element_type} '{element_name}'.",
                details={}
            )

        parameters = code_element.get("parameters", [])
        return_type = code_element.get("returns")

        missing_hints = []
        for param in parameters:
            if not param.get("annotation"):
                missing_hints.append(f"parameter '{param['name']}'")

        if not return_type:
            missing_hints.append("return value")

        passed = not bool(missing_hints)
        message = (
            f"Function '{element_name}' has all required type hints." if passed
            else f"Function '{element_name}' is missing type hints for: {', '.join(missing_hints)}."
        )

        return AnalysisResult(
            rule_name=self.name,
            element_type=element_type,
            element_name=element_name,
            file_path=file_path,
            line_number=line_number,
            passed=passed,
            message=message,
            details={"missing_hints": missing_hints}
        )

class ComplexityRule(BaseAnalysisRule):
    """
    Placeholder for a rule that checks code complexity (e.g., cyclomatic complexity).
    """
    def __init__(self, max_complexity: int = 10):
        super().__init__(
            name="CodeComplexity",
            description=f"Checks if code complexity exceeds {max_complexity}.",
            severity="warning"
        )
        self.max_complexity = max_complexity

    def apply(self, code_element: Dict[str, Any]) -> AnalysisResult:
        element_type = code_element.get("type", "unknown")
        element_name = code_element.get("name", "unknown")
        file_path = code_element.get("file_path", "N/A")
        line_number = code_element.get("line_number")
        complexity = code_element.get("complexity", 0) # Assume complexity is provided by analyzer

        passed = complexity <= self.max_complexity
        message = (
            f"{element_type} '{element_name}' has complexity {complexity}, which is within limits." if passed
            else f"{element_type} '{element_name}' has complexity {complexity}, exceeding limit of {self.max_complexity}."
        )

        return AnalysisResult(
            rule_name=self.name,
            element_type=element_type,
            element_name=element_name,
            file_path=file_path,
            line_number=line_number,
            passed=passed,
            message=message,
            details={"complexity": complexity, "max_complexity": self.max_complexity}
        )
