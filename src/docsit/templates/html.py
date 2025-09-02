import os
from jinja2 import Environment, FileSystemLoader
from .base import BaseTemplate, TemplateContext

class HTMLTemplate(BaseTemplate):
    """
    A template class for generating HTML documentation.
    Uses Jinja2 for rendering.
    """
    def __init__(self, template_name: str, template_path: str, search_paths: list[str]):
        super().__init__(template_name, template_path)
        self.env = Environment(
            loader=FileSystemLoader(search_paths),
            trim_blocks=True,
            lstrip_blocks=True
        )
        self.template = self.env.get_template(template_name)

    def render(self, context: TemplateContext) -> str:
        """
        Renders the HTML template with the given context.
        """
        return self.template.render(context.custom_data) # Pass custom_data directly for now

    def save(self, content: str, output_path: str):
        """
        Saves the rendered HTML content to an .html file.
        """
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
