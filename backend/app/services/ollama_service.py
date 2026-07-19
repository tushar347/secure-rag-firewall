from __future__ import annotations

import os
from typing import Any

import requests


class OllamaService:
    SUPPORTED_MODELS = [
        {"key": "gemma3", "label": "Gemma3", "aliases": ["gemma3", "gemma3:latest"]},
        {"key": "qwen3", "label": "Qwen3", "aliases": ["qwen3", "qwen3:latest"]},
        {"key": "llama3.1", "label": "Llama3.1", "aliases": ["llama3.1", "llama3.1:latest"]},
        {"key": "deepseek-r1", "label": "DeepSeek-R1", "aliases": ["deepseek-r1", "deepseek-r1:latest"]},
    ]

    def __init__(self, base_url: str | None = None, timeout_seconds: int | None = None) -> None:
        self.base_url = (base_url or os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")).rstrip("/")
        self.timeout_seconds = timeout_seconds or int(os.getenv("OLLAMA_TIMEOUT_SECONDS", "20"))
        self.default_model = os.getenv("OLLAMA_DEFAULT_MODEL") or self.SUPPORTED_MODELS[0]["aliases"][0]

    def _make_url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def _request_json(self, path: str, payload: dict[str, Any] | None = None, *, method: str = "GET") -> tuple[dict[str, Any] | None, str | None]:
        try:
            response = requests.request(
                method,
                self._make_url(path),
                json=payload,
                timeout=self.timeout_seconds,
            )
            response.raise_for_status()
            return response.json(), None
        except requests.RequestException as exc:
            return None, f"Ollama service unavailable at {self.base_url}: {exc}"

    def _normalize_model_name(self, raw_name: str | None) -> str | None:
        if not raw_name:
            return None
        normalized = raw_name.strip().lower()
        if not normalized:
            return None
        for entry in self.SUPPORTED_MODELS:
            for alias in entry["aliases"]:
                if normalized == alias.lower() or normalized.startswith(alias.lower() + ":"):
                    return alias
            if normalized == entry["key"].lower():
                return entry["aliases"][0]
        return normalized

    def _alias_matches_installed(self, alias: str, installed_names: list[str]) -> bool:
        alias_lower = alias.lower()
        return any(alias_lower == name.lower() or alias_lower.startswith(name.lower() + ":") for name in installed_names if name)

    def select_model(self, requested_model: str | None = None, installed_names: list[str] | None = None) -> str:
        if requested_model:
            normalized = self._normalize_model_name(requested_model)
            if normalized:
                return normalized

        if installed_names:
            normalized_names = [name.strip() for name in installed_names if str(name).strip()]
            for name in normalized_names:
                lowered_name = name.lower()
                for entry in self.SUPPORTED_MODELS:
                    for alias in entry["aliases"]:
                        if lowered_name == alias.lower() or lowered_name.startswith(alias.lower() + ":"):
                            return name

            for entry in self.SUPPORTED_MODELS:
                for alias in entry["aliases"]:
                    if self._alias_matches_installed(alias, normalized_names):
                        return alias

        if self.default_model:
            normalized_default = self._normalize_model_name(self.default_model)
            if normalized_default:
                return normalized_default

        return self.SUPPORTED_MODELS[0]["aliases"][0]

    def list_models(self) -> dict[str, Any]:
        payload, error = self._request_json("/api/tags")
        if error:
            return {
                "status": "offline",
                "message": error,
                "available": False,
                "base_url": self.base_url,
                "supported_models": [
                    {
                        "key": entry["key"],
                        "label": entry["label"],
                        "aliases": entry["aliases"],
                        "available": False,
                    }
                    for entry in self.SUPPORTED_MODELS
                ],
            }

        installed_names = []
        if isinstance(payload, dict):
            models = payload.get("models") or []
            if isinstance(models, list):
                installed_names = [str(model.get("name") or "") for model in models if isinstance(model, dict)]

        supported_models = []
        for entry in self.SUPPORTED_MODELS:
            available = any(
                any(alias.lower() in name.lower() for alias in entry["aliases"]) for name in installed_names if name
            )
            supported_models.append(
                {
                    "key": entry["key"],
                    "label": entry["label"],
                    "aliases": entry["aliases"],
                    "available": available,
                }
            )

        return {
            "status": "ok",
            "message": "Ollama models discovered locally.",
            "available": True,
            "base_url": self.base_url,
            "installed_models": installed_names,
            "supported_models": supported_models,
        }

    def infer(
        self,
        prompt: str,
        *,
        model: str | None = None,
        system_prompt: str | None = None,
        options: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if not prompt or not prompt.strip():
            return {
                "status": "error",
                "message": "A prompt is required.",
                "model": self.select_model(model),
                "text": "",
            }

        selected_model = self.select_model(model)
        payload: dict[str, Any] = {
            "model": selected_model,
            "prompt": prompt,
            "stream": False,
        }
        if system_prompt:
            payload["system"] = system_prompt
        if options:
            payload["options"] = options

        response_payload, error = self._request_json("/api/generate", payload, method="POST")
        if error:
            return {
                "status": "error",
                "message": error,
                "model": selected_model,
                "text": "",
            }

        text = ""
        if isinstance(response_payload, dict):
            text = response_payload.get("response", "") or ""

        return {
            "status": "ok",
            "message": "Inference completed locally via Ollama.",
            "model": selected_model,
            "text": text,
            "raw": response_payload,
        }


ollama_service = OllamaService()
