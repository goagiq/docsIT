"""
Unit tests for the AI integration system.
"""
import pytest
import sys
from pathlib import Path
from unittest.mock import AsyncMock, Mock, patch

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from docsit.ai.ollama import OllamaClient
from docsit.ai.enhancer import AIEnhancer


class TestOllamaClient:
    """Test OllamaClient class."""
    
    def test_ollama_client_creation(self):
        """Test creating an OllamaClient instance."""
        client = OllamaClient()
        assert client.base_url == "http://localhost:11434"
        assert client.default_model == "llama2"
    
    def test_ollama_client_creation_custom_params(self):
        """Test creating an OllamaClient with custom parameters."""
        client = OllamaClient(
            base_url="http://custom:11434",
            default_model="custom-model"
        )
        assert client.base_url == "http://custom:11434"
        assert client.default_model == "custom-model"
    
    @pytest.mark.asyncio
    async def test_ollama_client_list_models(self):
        """Test listing available models."""
        client = OllamaClient()
        
        # Mock the HTTP response
        mock_response = {
            "models": [
                {"name": "llama2", "size": 1000000000},
                {"name": "codellama", "size": 2000000000}
            ]
        }
        
        with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = mock_response
            
            models = await client.list_models()
            
            assert len(models) == 2
            assert models[0]["name"] == "llama2"
            assert models[1]["name"] == "codellama"
            mock_request.assert_called_once_with("GET", "/api/tags")
    
    @pytest.mark.asyncio
    async def test_ollama_client_generate(self):
        """Test generating text with Ollama."""
        client = OllamaClient()
        
        mock_response = {
            "response": "This is a generated response",
            "done": True
        }
        
        with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = mock_response
            
            result = await client.generate("Test prompt")
            
            assert result["response"] == "This is a generated response"
            mock_request.assert_called_once_with(
                "POST", 
                "/api/generate", 
                json={
                    "model": "llama2",
                    "prompt": "Test prompt",
                    "stream": False
                }
            )
    
    @pytest.mark.asyncio
    async def test_ollama_client_generate_custom_model(self):
        """Test generating text with a custom model."""
        client = OllamaClient()
        
        mock_response = {"response": "Custom model response", "done": True}
        
        with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = mock_response
            
            result = await client.generate("Test prompt", model="custom-model")
            
            assert result["response"] == "Custom model response"
            mock_request.assert_called_once_with(
                "POST",
                "/api/generate",
                json={
                    "model": "custom-model",
                    "prompt": "Test prompt",
                    "stream": False
                }
            )
    
    @pytest.mark.asyncio
    async def test_ollama_client_chat(self):
        """Test chat functionality."""
        client = OllamaClient()
        
        messages = [
            {"role": "user", "content": "Hello"},
            {"role": "assistant", "content": "Hi there!"}
        ]
        
        mock_response = {"message": {"content": "How can I help?"}, "done": True}
        
        with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = mock_response
            
            result = await client.chat(messages)
            
            assert result["message"]["content"] == "How can I help?"
            mock_request.assert_called_once_with(
                "POST",
                "/api/chat",
                json={
                    "model": "llama2",
                    "messages": messages,
                    "stream": False
                }
            )
    
    @pytest.mark.asyncio
    async def test_ollama_client_pull_model(self):
        """Test pulling a model."""
        client = OllamaClient()
        
        mock_response = {"status": "success"}
        
        with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = mock_response
            
            result = await client.pull_model("new-model")
            
            assert result["status"] == "success"
            mock_request.assert_called_once_with(
                "POST",
                "/api/pull",
                json={
                    "name": "new-model",
                    "stream": False
                }
            )
    
    @pytest.mark.asyncio
    async def test_ollama_client_get_model_info(self):
        """Test getting model information."""
        client = OllamaClient()
        
        mock_response = {
            "name": "llama2",
            "size": 1000000000,
            "details": {"format": "gguf"}
        }
        
        with patch.object(client, '_request', new_callable=AsyncMock) as mock_request:
            mock_request.return_value = mock_response
            
            result = await client.get_model_info("llama2")
            
            assert result["name"] == "llama2"
            assert result["size"] == 1000000000
            mock_request.assert_called_once_with(
                "POST",
                "/api/show",
                json={"name": "llama2"}
            )
    
    @pytest.mark.asyncio
    async def test_ollama_client_close(self):
        """Test closing the client."""
        client = OllamaClient()
        
        with patch.object(client.client, 'aclose', new_callable=AsyncMock) as mock_close:
            await client.close()
            mock_close.assert_called_once()


class TestAIEnhancer:
    """Test AIEnhancer class."""
    
    def test_ai_enhancer_creation(self):
        """Test creating an AIEnhancer instance."""
        mock_client = Mock()
        config = {"model": "llama2", "temperature": 0.7}
        
        enhancer = AIEnhancer(mock_client, config)
        
        assert enhancer.ollama_client == mock_client
        assert enhancer.config == config
        assert enhancer.default_model == "llama2"
        assert enhancer.temperature == 0.7
    
    def test_ai_enhancer_creation_default_config(self):
        """Test creating an AIEnhancer with default config values."""
        mock_client = Mock()
        mock_client.default_model = "default-model"
        config = {}
        
        enhancer = AIEnhancer(mock_client, config)
        
        assert enhancer.default_model == "default-model"
        assert enhancer.temperature == 0.7
    
    @pytest.mark.asyncio
    async def test_generate_docstring(self):
        """Test generating a docstring."""
        mock_client = Mock()
        mock_client.generate = AsyncMock(return_value={"response": "Generated docstring"})
        
        config = {"model": "llama2", "temperature": 0.7}
        enhancer = AIEnhancer(mock_client, config)
        
        result = await enhancer.generate_docstring(
            "def test_func():\n    pass",
            "function",
            "test_func"
        )
        
        assert result == "Generated docstring"
        mock_client.generate.assert_called_once()
        
        # Check the call arguments
        call_args = mock_client.generate.call_args
        assert call_args[1]["model"] == "llama2"
        assert call_args[1]["temperature"] == 0.7
        assert "test_func" in call_args[1]["prompt"]
        assert "function" in call_args[1]["prompt"]
    
    @pytest.mark.asyncio
    async def test_generate_docstring_error(self):
        """Test generating a docstring with an error."""
        mock_client = Mock()
        mock_client.generate = AsyncMock(side_effect=Exception("API Error"))
        
        config = {"model": "llama2", "temperature": 0.7}
        enhancer = AIEnhancer(mock_client, config)
        
        with patch('builtins.print') as mock_print:
            result = await enhancer.generate_docstring(
                "def test_func():\n    pass",
                "function",
                "test_func"
            )
            
            assert result is None
            mock_print.assert_called_once()
            assert "Error generating docstring with Ollama" in str(mock_print.call_args)
    
    @pytest.mark.asyncio
    async def test_suggest_improvements(self):
        """Test suggesting improvements for documentation."""
        mock_client = Mock()
        mock_client.generate = AsyncMock(return_value={"response": "Add more examples"})
        
        config = {"model": "llama2", "temperature": 0.7}
        enhancer = AIEnhancer(mock_client, config)
        
        result = await enhancer.suggest_improvements(
            "Basic documentation",
            "def test_func():\n    pass"
        )
        
        assert result == "Add more examples"
        mock_client.generate.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_generate_summary(self):
        """Test generating a summary."""
        mock_client = Mock()
        mock_client.generate = AsyncMock(return_value={"response": "This is a summary"})
        
        config = {"model": "llama2", "temperature": 0.7}
        enhancer = AIEnhancer(mock_client, config)
        
        result = await enhancer.generate_summary("Long text content", max_length=100)
        
        assert result == "This is a summary"
        mock_client.generate.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_generate_toolcard_description(self):
        """Test generating a toolcard description."""
        mock_client = Mock()
        mock_client.generate = AsyncMock(return_value={"response": "This function does X"})
        
        config = {"model": "llama2", "temperature": 0.7}
        enhancer = AIEnhancer(mock_client, config)
        
        result = await enhancer.generate_toolcard_description(
            "def test_func(param: str) -> int:",
            "A function that processes strings"
        )
        
        assert result == "This function does X"
        mock_client.generate.assert_called_once()
        
        # Check the call arguments
        call_args = mock_client.generate.call_args
        assert "test_func" in call_args[1]["prompt"]
        assert "param: str" in call_args[1]["prompt"]
        assert "A function that processes strings" in call_args[1]["prompt"]
