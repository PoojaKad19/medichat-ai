"""LLM client for local Ollama llama3.1"""
# from typing import List
# import requests


# class LLMClient:
#     def __init__(self, host: str = "http://localhost:11434", model: str = "llama3.1") -> None:
#         self.endpoint = f"{host}/api/chat"
#         self.model = model

#     def generate(self, prompt: str, context: List[str]) -> str:
#         payload = {
#             "model": self.model,
#             "messages": [
#                 {
#                     "role": "user",
#                     "content": f"Context:\n{chr(10).join(context)}\n\nClinician Query:\n{prompt}",
#                 }
#             ],
#             "stream": False,
#         }
#         try:
#             response = requests.post(self.endpoint, json=payload, timeout=60)
#             response.raise_for_status()
#             data = response.json()
#             return data.get("message", {}).get("content", "[No response]")
#         except requests.RequestException as exc:  # pragma: no cover
#             return f"[Ollama error: {exc}]"

from typing import List
import ollama


class LLMClient:
    def __init__(self, host: str = "http://localhost:11434", model: str = "llama3.1") -> None:
        self.client = ollama.Client(host=host)
        self.model = model

    def generate(self, prompt: str, context: List[str]) -> str:
        try:
            response = self.client.chat(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": f"Context:\n{chr(10).join(context)}\n\nClinician Query:\n{prompt}",
                    }
                ],
                stream=False,
            )
            return response.message.content
        except Exception as exc:
            return f"[Ollama error: {exc}]"
