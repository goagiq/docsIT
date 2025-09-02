from typing import Dict, Any, List, Optional
from .ollama import OllamaClient

class AIEnhancer:
    """
    Provides AI-enhanced documentation capabilities using Ollama.
    """
    def __init__(self, ollama_client: OllamaClient, config: Dict[str, Any]):
        self.ollama_client = ollama_client
        self.config = config
        self.default_model = config.get("model", ollama_client.default_model)
        self.temperature = config.get("temperature", 0.7)

    async def generate_docstring(self, code_snippet: str, element_type: str, element_name: str) -> Optional[str]:
        """
        Generates a docstring for a given code snippet using Ollama.
        """
        prompt = (
            f"Generate a concise and informative docstring for the following Python {element_type} "
            f"named '{element_name}'. Focus on its purpose, arguments, and return value. "
            f"The docstring should follow Google style if applicable, or a clear standard Python style.\n\n"
            f"Code:\n```python\n{code_snippet}\n```\n\nDocstring:"
        )
        try:
            response = await self.ollama_client.generate(
                prompt=prompt,
                model=self.default_model,
                temperature=self.temperature,
                options={"num_predict": 500} # Limit response length
            )
            return response.get("response", "").strip()
        except Exception as e:
            print(f"Error generating docstring with Ollama: {e}")
            return None

    async def suggest_improvements(self, existing_doc: str, code_snippet: str) -> Optional[str]:
        """
        Suggests improvements for an existing docstring or documentation section.
        """
        prompt = (
            f"Review the following Python code and its existing documentation. "
            f"Suggest improvements to make the documentation more clear, complete, and accurate. "
            f"If the documentation is good, state that. Focus on clarity, examples, and missing details.\n\n"
            f"Code:\n```python\n{code_snippet}\n```\n\n"
            f"Existing Documentation:\n```\n{existing_doc}\n```\n\n"
            f"Suggestions:"
        )
        try:
            response = await self.ollama_client.generate(
                prompt=prompt,
                model=self.default_model,
                temperature=self.temperature,
                options={"num_predict": 1000}
            )
            return response.get("response", "").strip()
        except Exception as e:
            print(f"Error suggesting improvements with Ollama: {e}")
            return None

    async def generate_summary(self, text: str, max_length: int = 200) -> Optional[str]:
        """
        Generates a concise summary of a given text.
        """
        prompt = (
            f"Summarize the following text concisely, keeping it under {max_length} words. "
            f"Focus on the main points and key information.\n\n"
            f"Text:\n```\n{text}\n```\n\n"
            f"Summary:"
        )
        try:
            response = await self.ollama_client.generate(
                prompt=prompt,
                model=self.default_model,
                temperature=self.temperature,
                options={"num_predict": max_length * 2} # Allow more tokens for generation
            )
            return response.get("response", "").strip()
        except Exception as e:
            print(f"Error generating summary with Ollama: {e}")
            return None

    async def generate_toolcard_description(self, signature: str, docstring: str) -> Optional[str]:
        """
        Generates a toolcard description based on a function signature and docstring.
        """
        prompt = (
            f"Based on the following Python function signature and docstring, "
            f"create a concise toolcard description (1-2 sentences) that explains its primary purpose "
            f"and what it does. Focus on user-facing utility.\n\n"
            f"Signature: `{signature}`\n"
            f"Docstring:\n```\n{docstring}\n```\n\n"
            f"Toolcard Description:"
        )
        try:
            response = await self.ollama_client.generate(
                prompt=prompt,
                model=self.default_model,
                temperature=self.temperature,
                options={"num_predict": 100}
            )
            return response.get("response", "").strip()
        except Exception as e:
            print(f"Error generating toolcard description with Ollama: {e}")
            return None
