from typing import Type, Dict, List
from .base import BaseTemplate
from .markdown import MarkdownTemplate
from .html import HTMLTemplate
from .pdf import PDFTemplate

class TemplateRegistry:
    """
    Manages the registration and retrieval of available template types.
    """
    _templates: Dict[str, Type[BaseTemplate]] = {}

    @classmethod
    def register_template(cls, name: str, template_class: Type[BaseTemplate]):
        """
        Registers a new template class with a given name.
        """
        if not issubclass(template_class, BaseTemplate):
            raise ValueError("Registered class must inherit from BaseTemplate")
        cls._templates[name.lower()] = template_class

    @classmethod
    def get_template_class(cls, name: str) -> Type[BaseTemplate]:
        """
        Retrieves a registered template class by name.
        """
        template_class = cls._templates.get(name.lower())
        if not template_class:
            raise ValueError(f"Template type '{name}' not registered.")
        return template_class

    @classmethod
    def list_templates(cls) -> List[str]:
        """
        Lists all registered template names.
        """
        return list(cls._templates.keys())

# Register default templates
TemplateRegistry.register_template("markdown", MarkdownTemplate)
TemplateRegistry.register_template("html", HTMLTemplate)
TemplateRegistry.register_template("pdf", PDFTemplate)