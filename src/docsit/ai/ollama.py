import httpx
import json
from typing import Dict, Any, List, Optional

class OllamaClient:
    """
    Client for interacting with a locally hosted Ollama instance.
    """
    def __init__(self, base_url: str = "http://localhost:11434", default_model: str = "llama2"):
        self.base_url = base_url
        self.default_model = default_model
        self.client = httpx.AsyncClient(base_url=self.base_url, timeout=300.0) # Increased timeout

    async def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Helper for making HTTP requests."""
        try:
            response = await self.client.request(method, endpoint, **kwargs)
            response.raise_for_status()
            return response.json()
        except httpx.RequestError as exc:
            raise ConnectionError(f"An error occurred while requesting {exc.request.url!r}: {exc}")
        except httpx.HTTPStatusError as exc:
            raise ValueError(f"Error response {exc.response.status_code} while requesting {exc.request.url!r}: {exc.response.text}")

    async def list_models(self) -> List[Dict[str, Any]]:
        """Lists available models."""
        response = await self._request("GET", "/api/tags")
        return response.get("models", [])

    async def generate(self, prompt: str, model: Optional[str] = None, stream: bool = False, **kwargs) -> Dict[str, Any]:
        """Generates a response from the model."""
        payload = {
            "model": model or self.default_model,
            "prompt": prompt,
            "stream": stream,
            **kwargs
        }
        return await self._request("POST", "/api/generate", json=payload)

    async def chat(self, messages: List[Dict[str, str]], model: Optional[str] = None, stream: bool = False, **kwargs) -> Dict[str, Any]:
        """Engages in a chat conversation with the model."""
        payload = {
            "model": model or self.default_model,
            "messages": messages,
            "stream": stream,
            **kwargs
        }
        return await self._request("POST", "/api/chat", json=payload)

    async def pull_model(self, model_name: str, stream: bool = False) -> Dict[str, Any]:
        """Pulls a model from Ollama registry."""
        payload = {
            "name": model_name,
            "stream": stream
        }
        return await self._request("POST", "/api/pull", json=payload)

    async def get_model_info(self, model_name: str) -> Dict[str, Any]:
        """Gets information about a specific model."""
        payload = {"name": model_name}
        return await self._request("POST", "/api/show", json=payload)

    async def close(self):
        """Closes the underlying HTTP client."""
        await self.client.aclose()
