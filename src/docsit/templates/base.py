from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

@dataclass
class TemplateContext:
    """
    Context data passed to the template for rendering.
    """
    project_name: str
    version: str
    description: Optional[str] = None
    modules: List[Dict[str, Any]] = field(default_factory=list)
    api_endpoints: List[Dict[str, Any]] = field(default_factory=list)
    mcp_servers: List[Dict[str, Any]] = field(default_factory=list)
    toolcards: List[Dict[str, Any]] = field(default_factory=list)
    git_info: Optional[Dict[str, Any]] = None
    analysis_results: List[Dict[str, Any]] = field(default_factory=list)
    ollama_suggestions: List[Dict[str, Any]] = field(default_factory=list)
    mermaid_diagrams: List[Dict[str, Any]] = field(default_factory=list)
    custom_data: Dict[str, Any] = field(default_factory=dict)

class BaseTemplate(ABC):
    """
    Abstract base class for all documentation templates.
    """

    def __init__(self, template_name: str, template_path: str):
        self.template_name = template_name
        self.template_path = template_path

    @abstractmethod
    def render(self, context: TemplateContext) -> str:
        """
        Renders the template with the given context.
        """
        pass

    @abstractmethod
    def save(self, content: str, output_path: str):
        """
        Saves the rendered content to a specified output path.
        """
        pass