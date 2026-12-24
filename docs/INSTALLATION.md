# NEXUS SKY 4.0 — Installation (Core + Hybrid AI)

## Scope and status

This installs the authenticated control-plane MVP and hybrid model inference adapter. It supports local Ollama chat and an optional OpenAI-compatible cloud chat endpoint. Task records are queued but are not executed by agents. Model responses do not receive shell, filesystem, GitHub-write, payment, messaging or deployment tools.

## Requirements

- Python 3.11 or newer (3.12 recommended)
- Git
- Optional: Ollama for local inference
- Optional: Docker Engine and Docker Compose

## Linux / macOS

```bash
git clone https://github.com/roman181/NexusSky.git
cd NexusSky
git checkout feature/sky-4.0-core
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Add optional settings from `.env.hybrid.example` to `.env`. Set different long random values for `NEXUS_API_TOKEN` and `NEXUS_OWNER_TOKEN`. Never commit `.env` or provider keys.

## Local Ollama

Install and start Ollama separately, then pull a model matching `NEXUS_LOCAL_MODEL` (default `qwen2.5:7b`):

```bash
ollama pull qwen2.5:7b
ollama serve
```

The default endpoint is `http://127.0.0.1:11434`. On Android/Termux, local model runtime support depends on device resources and the installed Ollama-compatible runtime; model weights are not installed automatically by this repository.

## Optional cloud provider

Set `NEXUS_CLOUD_BASE_URL` to an OpenAI-compatible API base ending in `/v1`, plus `NEXUS_CLOUD_MODEL` and `NEXUS_CLOUD_API_KEY`. Keep the key only in local `.env` or a secret manager.

Cloud use is opt-in per request. Private-classified prompts are blocked from cloud processing even when fallback is requested. Automatic mode uses local first; cloud fallback requires `allow_cloud=true` and a non-private classification.

## Start locally

```bash
PYTHONPATH=backend uvicorn nexus_sky.main:app --host 127.0.0.1 --port 8765
```

Open http://127.0.0.1:8765/docs. Health is public; model and task endpoints require the API bearer token. Approval decisions require the separate owner token.

## Android / Termux

```bash
bash scripts/install-termux.sh
```

Set both tokens in `.env`, add optional model settings, then start with the command above. Keep the API bound to 127.0.0.1 unless a separately reviewed authenticated remote-access setup is configured.

## Docker Compose

```bash
cp .env.example .env
# Edit .env and set unique random tokens
docker compose up --build -d
docker compose logs -f
```

For Ollama running on the host, configure a host-reachable Ollama URL appropriate to your Docker platform. Container localhost is not the host.

## Tests

```bash
PYTHONPATH=backend pytest -q
```

## Security notes

- Never expose port 8765 directly to the public internet.
- Use distinct, high-entropy API and owner tokens.
- Tasks are stored as queued requests only; no worker executes them.
- Approval decisions are recorded but do not trigger execution.
- Cloud model use requires explicit per-request opt-in; private data is never routed to cloud.
- This MVP is not a production multi-user authentication system. Add identity, TLS, rate limiting, secret management, database migrations, provider allowlists and runtime-side policy enforcement before remote or privileged use.
