# SKY 4.0 — Phase 2 status

## Implemented in this branch

- Ollama local chat adapter using `/api/chat`.
- OpenAI-compatible cloud chat adapter using `/chat/completions`.
- Authenticated `POST /api/v1/ai/chat` endpoint.
- Authenticated `GET /api/v1/ai/providers` configuration status endpoint; API key value is never returned.
- Local-first automatic routing.
- Explicit cloud opt-in for each request.
- Private classification blocks cloud processing, including fallback.
- Configurable model timeout and provider settings.
- Router unit tests for local-first and privacy/consent behavior.

## Not implemented yet

- Streaming responses and cancellation.
- Model discovery / local model inventory.
- Provider health probes.
- Conversation persistence and memory retrieval.
- Tool calling, agent execution and task worker.
- Dashboard integration.
- Real provider integration tests and Android device validation.

## Validation

GitHub Actions CI is configured to run pytest. A passing run must be observed before this phase is marked verified. No live model provider credentials or inference test were run as part of repository editing.
