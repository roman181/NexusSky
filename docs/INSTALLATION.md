# NEXUS SKY 4.0 — Installation (Core MVP)

## Scope and status

This installs the first control-plane MVP: health endpoint, read-only agent registry, queued task records, approval records, owner-only approval decisions and an audit log. It does **not** execute agents, shell commands, model requests or HORUS runtime actions. The existing dashboard remains a demo until it is connected to this API.

## Requirements

- Python 3.11 or newer (3.12 recommended)
- Git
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

Edit `.env` and set two different long random values for `NEXUS_API_TOKEN` and `NEXUS_OWNER_TOKEN`. Do not commit `.env`.

Start locally (loopback only):

```PYTHONPATH=backend uvicorn nexus_sky.main:app --host 127.0.0.1 --port 8765 --reload```

Open http://127.0.0.1:8765/docs. Health is public; other endpoints require the API bearer token. Approval decisions require the separate owner token.

## Android / Termux

Clone the repository, checkout the feature branch, then run:

```bash
bash scripts/install-termux.sh
```

Set both tokens in `.env`, then run the same uvicorn command shown above. Keep the host at 127.0.0.1 unless a separately reviewed, authenticated remote-access setup is configured.

## Docker Compose

```bash
cp .env.example .env
# Edit .env and set unique random tokens
docker compose up --build -d
docker compose logs -f
```

The Compose port is bound to 127.0.0.1. Persistent SQLite data is stored in the named `nexus_data` volume.

## Tests

```PYTHONPATH=backend pytest -q```

## Security notes

- Never expose port 8765 directly to the public internet.
- Use distinct, high-entropy API and owner tokens.
- Tasks are stored as queued requests only; no worker executes them.
- Approval decisions are recorded but do not trigger execution.
- This MVP is not a production multi-user authentication system. Add identity, TLS, rate limiting, secret management, migration tooling and runtime-side policy enforcement before remote or privileged use.
