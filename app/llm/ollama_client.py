import os
import httpx
from app.llm.base import LLMClient


class OllamaClient(LLMClient):

    def __init__(self, model: str = "qwen3:1.7b", base_url: str | None = None):
        self.model = model
        self.base_url = base_url or os.getenv(
            "OLLAMA_BASE_URL",
            "http://localhost:11434"
        )

    def generate(self, prompt: str) -> str:
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        try:
            response = httpx.post(url, json=payload, timeout=180.0)
            response.raise_for_status()
            result = response.json()
            answer = result["response"]
            return answer.strip()

        except httpx.TimeoutException as error:
            raise TimeoutError("Ollama took too long to respond.") from error

        except httpx.HTTPError as error:
            raise ConnectionError("Could not communicate with Ollama.") from error