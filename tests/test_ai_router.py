import pytest
from fastapi.testclient import TestClient

from nexus_sky.ai import router
from nexus_sky.ai.providers import ProviderError
from nexus_sky.ai.schemas import ChatRequest
from nexus_sky.main import app


@pytest.mark.anyio
async def test_private_request_never_routes_to_cloud(monkeypatch):
    async def cloud(*args, **kwargs):
        raise AssertionError("cloud must not be called for private data")
    monkeypatch.setattr(router, "cloud_chat", cloud)
    monkeypatch.setattr(router.settings, "ollama_base_url", "")
    monkeypatch.setattr(router.settings, "local_model", "")
    request = ChatRequest(messages=[{"role": "user", "content": "secret"}], mode="auto", classification="private", allow_cloud=True)
    with pytest.raises(ProviderError, match="no permitted fallback"):
        await router.route_chat(request)


@pytest.mark.anyio
async def test_cloud_requires_explicit_opt_in(monkeypatch):
    async def cloud(*args, **kwargs):
        return {"provider": "cloud", "content": "ok"}
    monkeypatch.setattr(router, "cloud_chat", cloud)
    monkeypatch.setattr(router.settings, "cloud_base_url", "https://example.invalid/v1")
    monkeypatch.setattr(router.settings, "cloud_model", "test-model")
    monkeypatch.setattr(router.settings, "cloud_api_key", "test-key")
    request = ChatRequest(messages=[{"role": "user", "content": "hello"}], mode="cloud", classification="public", allow_cloud=False)
    with pytest.raises(ProviderError, match="allow_cloud=true"):
        await router.route_chat(request)


@pytest.mark.anyio
async def test_local_first_uses_local_provider(monkeypatch):
    async def local(*args, **kwargs):
        return {"provider": "ollama", "content": "local answer"}
    monkeypatch.setattr(router, "ollama_chat", local)
    monkeypatch.setattr(router.settings, "ollama_base_url", "http://127.0.0.1:11434")
    monkeypatch.setattr(router.settings, "local_model", "qwen2.5:7b")
    result = await router.route_chat(ChatRequest(messages=[{"role": "user", "content": "hello"}]))
    assert result["provider"] == "ollama"
    assert result["routing"] == "local-first"


def test_chat_endpoint_requires_api_token(monkeypatch):
    import os
    os.environ.setdefault("NEXUS_API_TOKEN", "test-api-token")
    with TestClient(app) as client:
        assert client.post("/api/v1/ai/chat", json={"messages": [{"role": "user", "content": "hello"}]}).status_code == 401
