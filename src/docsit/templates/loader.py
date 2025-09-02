import os
from typing import Optional
from .base import BaseTemplate, TemplateContext
from .registry import TemplateRegistry

class TemplateLoader:
    """
    Loads and instantiates documentation templates.
    """
    def __init__(self, base_template_dir: str = "templates"):
        self.base_template_dir = base_template_dir

    def load_template(self, template_type: str, template_name: str) -> BaseTemplate:
        """
        Loads and returns an instance of the specified template.

        Args:
            template_type (str): The type of the template (e.g., "markdown", "html", "pdf").
            template_name (str): The specific template file name (e.g., "default.md", "module.html").

        Returns:
            BaseTemplate: An instance of the requested template.

        Raises:
            ValueError: If the template type is not registered or the template file is not found.
        """
        template_class = TemplateRegistry.get_template_class(template_type)

        # Determine search paths for Jinja2
        # This allows templates to include/extend other templates from the base_template_dir
        search_paths = [self.base_template_dir]
        # Add the directory of the specific template if it's in a subfolder
        template_full_path = os.path.join(self.base_template_dir, template_name)
        if os.path.dirname(template_name) and os.path.isdir(os.path.join(self.base_template_dir, os.path.dirname(template_name))):
            search_paths.append(os.path.join(self.base_template_dir, os.path.dirname(template_name)))

        # For Markdown and HTML templates, pass search_paths for Jinja2 Environment
        if template_type.lower() in ["markdown", "html"]:
            return template_class(template_name, template_full_path, search_paths)
        else:
            # For other template types (like PDF), search_paths might not be directly applicable
            return template_class(template_name, template_full_path)

    def render_and_save(self, template_type: str, template_name: str, context: TemplateContext, output_path: str):
        """
        Loads, renders, and saves a template.
        """
        template = self.load_template(template_type, template_name)
        rendered_content = template.render(context)
        template.save(rendered_content, output_path)