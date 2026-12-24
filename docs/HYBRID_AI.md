# Hybrid AI Engine

## Supported provider protocols

- Local: Ollama `POST /api/chat` (non-streaming).
- Cloud: OpenAI-compatible `POST /v1/chat/completions`.

## Configuration

Set the following environment variables in the untracked `.env` file:

- `NEXUS_OLLAMA_BASE_URL` (default `http://127.0.0.1:11434`)
- `NEXUS_LOCAL_MODEL` (default `qwen2.5:7b`)
- `NEXUS_CLOUD_BASE_URL` (provider base URL ending at `/v1`)
- `NEXUS_CLOUD_MODEL`
- `NEXUS_CLOUD_API_KEY`
- `NEXUS_MODEL_TIMEOUT_SECONDS` (default 90)

Never commit provider API keys. The health endpoint does not expose secrets.

## Routing and privacy

- `mode=auto` uses local Ollama first.
- Cloud fallback is disabled unless the request explicitly sets `allow_cloud=true`.
- Requests classified `private` are never sent to cloud, even with explicit fallback permission.
- `mode=cloud` requires explicit `allow_cloud=true`, a configured provider, and non-private classification.
- `mode=local` never falls back to cloud.
- The API returns a provider error if no permitted provider is available.

## API

Authenticated endpoint: `POST /api/v1/ai/chat`.

Example request:

```json
{
  "messages": [{"role": "user", "content": "Erkläre die Projektstruktur."}],
  "mode": "auto",
  "classification": "private",
  "allow_cloud": false
}
```

This integration performs model inference only. It does not grant models shell, filesystem, GitHub-write, payment, messaging or deployment tools. Those require separate least-privilege tool adapters and approval gates.
