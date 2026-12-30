"""Create and keep the local Ollama models used by this project available."""

from __future__ import annotations

import json
import os
import subprocess
import urllib.error
import urllib.request
from pathlib import Path
from threading import Lock
from typing import Any


class OllamaModels:
    """Singleton manager for the chat and embedding models.

    Constructing this class ensures that both models exist and are loaded in
    the local Ollama server. Set ``OLLAMA_HOST`` to use a non-default server.
    """

    CHAT_MODEL = "customer-deepseek"
    EMBEDDING_MODEL = "customer-embedding-2048"
    _instance: OllamaModels | None = None
    _instance_lock = Lock()

    def __new__(cls) -> OllamaModels:
        with cls._instance_lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
        return cls._instance

    def __init__(self) -> None:
        with self._instance_lock:
            if self._initialized:
                return
            self._host = os.environ.get("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
            self._ensure_model(self.CHAT_MODEL, "ModelFile.customer")
            self._ensure_model(self.EMBEDDING_MODEL, "ModelFile.embedding")
            self._ensure_loaded(self.CHAT_MODEL, "generate", {"prompt": ""})
            self._ensure_loaded(
                self.EMBEDDING_MODEL,
                "embed",
                {"input": "warmup", "dimensions": 2048},
            )
            self._initialized = True

    def _request(self, endpoint: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        data = None if payload is None else json.dumps(payload).encode("utf-8")
        request = urllib.request.Request(
            f"{self._host}/api/{endpoint}",
            data=data,
            headers={"Content-Type": "application/json"} if data is not None else {},
            method="POST" if data is not None else "GET",
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Could not reach Ollama at {self._host}: {exc}") from exc

    def _ensure_model(self, model: str, modelfile_name: str) -> None:
        modelfile = Path(__file__).resolve().parent.parent / "model_files" / modelfile_name
        desired_base = next(
            line.split(maxsplit=1)[1]
            for line in modelfile.read_text(encoding="utf-8").splitlines()
            if line.strip().upper().startswith("FROM ")
        )
        tags = self._request("tags").get("models", [])
        exists = any(item.get("name", "").split(":", 1)[0] == model for item in tags)
        if exists:
            details = self._request("show", {"model": model})
            current_modelfile = details.get("modelfile", "")
            if f"FROM {desired_base}" in current_modelfile:
                return

        subprocess.run(["ollama", "create", model, "-f", str(modelfile)], check=True)

    def _ensure_loaded(self, model: str, endpoint: str, input_payload: dict[str, Any]) -> None:
        running = self._request("ps").get("models", [])
        if any(item.get("name", "").split(":", 1)[0] == model for item in running):
            return
        self._request(endpoint, {"model": model, **input_payload, "keep_alive": -1})


models = OllamaModels()
