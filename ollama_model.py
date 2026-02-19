# ollama_model.py
from typing import List
import requests
from langchain_core.runnables import Runnable
from langchain_core.messages import HumanMessage, AIMessage
import json

class ChatOllama(Runnable):
    def __init__(self, model="llama3", base_url="http://localhost:11434", temperature=0.7, max_tokens=None):
        self.model = model
        self.base_url = base_url
        self.temperature = temperature
        self.max_tokens = max_tokens

    def invoke(self, input: List[HumanMessage], config=None) -> AIMessage:
        prompt = "\n".join([msg.content for msg in input if isinstance(msg, HumanMessage)])

        payload = {
            "model": self.model,
            "prompt": prompt,
            "temperature": self.temperature
        }

        if self.max_tokens:
            payload["max_tokens"] = self.max_tokens

        response = requests.post(
            f"{self.base_url}/api/generate",
            json=payload
        )
        # If the output is NDJSON (new-line delimited JSON), keep only the first line:
        text = response.text.strip().splitlines()[0]
        result = json.loads(text)
        return AIMessage(content=result.get("response", ""))