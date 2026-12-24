from .providers import ProviderError, cloud_chat, ollama_chat
from .schemas import ChatRequest
from ..config import settings


async def route_chat(request: ChatRequest) -> dict:
    messages = [message.model_dump() for message in request.messages]
    local_ready = bool(settings.ollama_base_url and settings.local_model)
    cloud_ready = bool(settings.cloud_base_url and settings.cloud_model and settings.cloud_api_key)

    if request.mode == "cloud":
        if not request.allow_cloud:
            raise ProviderError("Cloud use requires allow_cloud=true for this request")
        if request.classification == "private":
            raise ProviderError("Private data is blocked from cloud processing")
        if not cloud_ready:
            raise ProviderError("Cloud provider is not configured")
        return await cloud_chat(messages, request.temperature)

    if not local_ready:
        if request.mode == "auto" and request.allow_cloud and request.classification != "private" and cloud_ready:
            return await cloud_chat(messages, request.temperature)
        raise ProviderError("Local provider is not configured; no permitted fallback is available")

    try:
        result = await ollama_chat(messages, request.temperature)
        result["routing"] = "local-first"
        return result
    except ProviderError:
        if request.mode == "auto" and request.allow_cloud and request.classification != "private" and cloud_ready:
            result = await cloud_chat(messages, request.temperature)
            result["routing"] = "local-fallback-to-cloud"
            return result
        raise
