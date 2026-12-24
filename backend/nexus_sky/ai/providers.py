import httpx
from typing import Any

from ..config import settings


class ProviderError(RuntimeError):
    pass


async def ollama_chat(messages: list[dict[str, str]], temperature: float) -> dict[str, Any]:
    payload = {
        "model": settings.local_model,
        "messages": messages,
        "stream": False,
        "options": {"temperature": temperature},
    }
    try:
        async with httpx.AsyncClient(timeout=settings.model_timeout_seconds) as client:
            response = await client.post(f"{settings.ollama_base_url.rstrip('/')}/api/chat", json=payload)
            response.raise_for_status()
            data = response.json()
        message = data.get("message", {})
        content = message.get("content")
        if not isinstance(content, str) or not content.strip():
            raise ProviderError("Local model returned no message content")
        return {"provider": "ollama", "model": data.get("model", settings.local_model), "content": content, "done": data.get("done", True)}
    except (httpx.HTTPError, ValueError) as exc:
        raise ProviderError(f"Local model request failed: {type(exc).__name__}") from exc


async def cloud_chat(messages: list[dict[str, str]], temperature: float) -> dict[str, Any]:
    if not settings.cloud_api_key or not settings.cloud_base_url or not settings.cloud_model:
        raise ProviderError("Cloud provider is not configured")
    payload = {"model": settings.cloud_model, "messages": messages, "temperature": temperature, "stream": False}
    headers = {"Authorization": f"Bearer {settings.cloud_api_key}", "Content-Type": "application/json"}
    try:
        async with httpx.AsyncClient(timeout=settings.model_timeout_seconds) as client:
            response = await client.post(f"{settings.cloud_base_url.rstrip('/')}/chat/completions", json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
        choices = data.get("choices") or []
        message = choices[0].get("message", {}) if choices else {}
        content = message.get("content")
        if not isinstance(content, str) or not content.strip():
            raise ProviderError("Cloud model returned no message content")
        return {"provider": "cloud", "model": data.get("model", settings.cloud_model), "content": content}
    except (httpx.HTTPError, ValueError) as exc:
        raise ProviderError(f"Cloud model request failed: {type(exc).__name__}") from exc
