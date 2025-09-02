from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

@dataclass
class AnalysisResult:
    """
    Represents the result of an analysis rule applied to a code element.
    """
    rule_name: str
    element_type: str  # e.g., "module", "class", "function", "method"
    element_name: str
    file_path: str
    line_number: Optional[int] = None
    passed: bool = False
    message: str = ""
    details: Dict[str, Any] = field(default_factory=dict)

class BaseAnalysisRule(ABC):
    """
    Abstract base class for all code analysis rules.
    """
    def __init__(self, name: str, description: str, severity: str = "info"):
        self.name = name
        self.description = description
        self.severity = severity

    @abstractmethod
    def apply(self, code_element: Dict[str, Any]) -> AnalysisResult:
        """
        Applies the analysis rule to a given code element (e.g., a parsed function, class, or module).
        The `code_element` dictionary should contain relevant information extracted by the AST parser.
        """
        pass