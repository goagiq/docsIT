import click
import asyncio
import os
from typing import Optional, List, Dict, Any

from ..templates.loader import TemplateLoader
from ..templates.base import TemplateContext
from ..templates.registry import TemplateRegistry
from ..analysis.rules import DocstringPresenceRule, TypeHintRule, ComplexityRule
from ..ai.ollama import OllamaClient
from ..ai.enhancer import AIEnhancer

@click.group()
def phase6():
    """Commands for docsIT Phase 6 features: Templates, Analysis, AI."""
    pass

@phase6.group()
def template():
    """Manage and render documentation templates."""
    pass

@template.command("list")
def list_templates():
    """List all registered template types."""
    click.echo("Registered Template Types:")
    for t_type in TemplateRegistry.list_templates():
        click.echo(f"- {t_type}")

@template.command("render")
@click.option("--type", "template_type", required=True, help="Type of template (e.g., markdown, html, pdf).")
@click.option("--name", "template_name", required=True, help="Name of the template file (e.g., default.md).")
@click.option("--output", "output_path", required=True, help="Path to save the rendered output.")
@click.option("--data-file", "data_file", type=click.Path(exists=True), help="Path to a JSON/YAML file containing context data.")
@click.option("--base-dir", "base_template_dir", default="templates", help="Base directory for templates.")
def render_template(template_type: str, template_name: str, output_path: str, data_file: Optional[str], base_template_dir: str):
    """Render a specific template with provided data."""
    loader = TemplateLoader(base_template_dir=base_template_dir)
    context_data: Dict[str, Any] = {}

    if data_file:
        # For simplicity, assume JSON for now. Expand to YAML later.
        import json
        with open(data_file, "r", encoding="utf-8") as f:
            context_data = json.load(f)

    # Create a dummy context for now, will be populated by actual analysis later
    context = TemplateContext(
        project_name=context_data.get("project_name", "docsIT Project"),
        version=context_data.get("version", "0.1.0"),
        custom_data=context_data # Pass all loaded data as custom_data
    )

    try:
        loader.render_and_save(template_type, template_name, context, output_path)
        click.echo(f"Successfully rendered '{template_name}' ({template_type}) to '{output_path}'")
    except Exception as e:
        click.echo(f"Error rendering template: {e}", err=True)

@phase6.group()
def analyze():
    """Apply code analysis rules."""
    pass

@analyze.command("docstrings")
@click.argument("file_path", type=click.Path(exists=True))
def check_docstrings(file_path: str):
    """Check docstring presence in a file (dummy implementation)."""
    click.echo(f"Running DocstringPresenceRule on {file_path}...")
    rule = DocstringPresenceRule()
    # This is a dummy call. In a real scenario, the AST parser would provide code_element.
    dummy_code_element = {
        "type": "function",
        "name": "my_function",
        "file_path": file_path,
        "line_number": 10,
        "docstring": "This is a docstring."
    }
    result = rule.apply(dummy_code_element)
    click.echo(f"Result for '{result.element_name}': {'PASSED' if result.passed else 'FAILED'} - {result.message}")

    dummy_code_element_no_doc = {
        "type": "function",
        "name": "another_function",
        "file_path": file_path,
        "line_number": 20,
        "docstring": ""
    }
    result_no_doc = rule.apply(dummy_code_element_no_doc)
    click.echo(f"Result for '{result_no_doc.element_name}': {'PASSED' if result_no_doc.passed else 'FAILED'} - {result_no_doc.message}")


@phase6.group()
def ai():
    """AI-powered documentation features using Ollama."""
    pass

@ai.command("list-models")
@click.option("--ollama-url", default="http://localhost:11434", help="Ollama API base URL.")
def list_ollama_models(ollama_url: str):
    """List available Ollama models."""
    async def _list():
        client = OllamaClient(base_url=ollama_url)
        try:
            models = await client.list_models()
            if models:
                click.echo("Available Ollama Models:")
                for model in models:
                    click.echo(f"- {model['name']} (size: {model['size'] / (1024**3):.2f} GB)")
            else:
                click.echo("No Ollama models found.")
        except Exception as e:
            click.echo(f"Error connecting to Ollama or listing models: {e}", err=True)
        finally:
            await client.close()
    asyncio.run(_list())

@ai.command("generate-docstring")
@click.option("--code", required=True, help="Code snippet to generate docstring for.")
@click.option("--type", "element_type", default="function", help="Type of code element (e.g., function, class).")
@click.option("--name", "element_name", default="unknown", help="Name of the code element.")
@click.option("--ollama-url", default="http://localhost:11434", help="Ollama API base URL.")
@click.option("--model", default="llama2", help="Ollama model to use.")
@click.option("--temperature", type=float, default=0.7, help="Sampling temperature for generation.")
def generate_docstring_cmd(code: str, element_type: str, element_name: str, ollama_url: str, model: str, temperature: float):
    """Generate a docstring for a given code snippet using Ollama."""
    async def _generate():
        client = OllamaClient(base_url=ollama_url, default_model=model)
        enhancer = AIEnhancer(client, {"model": model, "temperature": temperature})
        try:
            docstring = await enhancer.generate_docstring(code, element_type, element_name)
            if docstring:
                click.echo("\nGenerated Docstring:\n")
                click.echo(docstring)
            else:
                click.echo("Failed to generate docstring.")
        except Exception as e:
            click.echo(f"Error during docstring generation: {e}", err=True)
        finally:
            await client.close()
    asyncio.run(_generate())

# Add other AI commands as needed (e.g., suggest-improvements, generate-summary)