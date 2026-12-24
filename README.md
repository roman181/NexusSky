<div align="center">

<img src="assets/nexus-sky-banner.webp" alt="NEXUS SKY - One System. Multiple Minds. One Mission." width="100%">

# NEXUS SKY

### Autonomous AI Office & Agent Operating System

**One System. Multiple Minds. One Mission.**

[![Open Source](https://img.shields.io/badge/Open%20Source-Modular-39ff14?style=for-the-badge)](https://github.com/roman181/NexusSky)
[![Platform](https://img.shields.io/badge/Platform-Android%20%7C%20Linux-00d9ff?style=for-the-badge)](#planned-capabilities)
[![Powered by AI](https://img.shields.io/badge/Powered%20by-AI-8a5cff?style=for-the-badge)](#)

[**🚀 OPEN NEXUS SKY WEB UI**](./index.html)

</div>

---

<img src="assets/nexus-sky-overview.webp" alt="NEXUS SKY project overview" width="100%">

## What is NEXUS SKY?

NEXUS SKY is a mobile-first, modular AI agent environment designed to bring multiple AI models, specialized agents, tools and workflows together in one controlled operating environment.

The project is planned around the HORUS Android/Linux runtime foundation. NEXUS SKY adds an orchestration and control layer for model management, agent coordination, shared memory, workflows and an AI Office dashboard.

> **Autonomous, but controlled.** The user remains the highest authority. Important actions stay behind explicit permissions and approval gates.

## Web UI Preview

The repository includes an interactive, responsive dashboard concept for smartphones and desktop browsers.

- [Open the dashboard source](index.html)
- [View the web UI on GitHub Pages](https://roman181.github.io/NexusSky/)

> **Demo notice:** Dashboard values, agent activity, switches and tasks are sample data stored only in the browser. The UI is not yet connected to a live model provider or HORUS runtime. The SKY 4.0 backend branch now contains an initial authenticated control-plane MVP; it is not yet wired to this dashboard.

## Planned capabilities

| Module | Purpose |
|---|---|
| **AI Models** | Connect cloud providers and local model runtimes |
| **Agents** | Manage specialized agents, roles, skills and task routing |
| **Terminal** | Work with Android-hosted Linux environments and persistent sessions |
| **Memory** | Share project context and structured knowledge |
| **Plugins** | Extend the system with tools and external service bridges |
| **Security** | Apply permissions, approval gates and auditable actions |
| **Cloud & Local** | Combine online services with local-first execution |
| **XP & Levels** | Track agent experience and progression without bypassing permissions |

## SKY 4.0 Core MVP

The `feature/sky-4.0-core` branch adds an initial FastAPI control plane:

- Health endpoint and sample agent registry.
- SQLite-backed task queue (requests are recorded as `queued`; no task worker executes them).
- Approval request and owner-token decision records (decisions do not execute actions).
- Audit event records.
- API bearer token and separate owner bearer token.
- Docker Compose, Termux installation helper, and GitHub Actions test workflow.

See [installation guide](docs/INSTALLATION.md) and [backend overview](backend/README.md). This is an MVP scaffold, not a production-ready autonomous agent runtime.

## Runtime integration

The next integration milestone defines a narrow adapter between the NEXUS SKY control plane and the HORUS Android/Linux runtime. The browser must not access a shell, PTY or unrestricted filesystem directly.

- [Runtime adapter design](runtime-adapter/README.md)
- [OpenAPI contract](docs/API_CONTRACT.yaml)
- [HORUS integration plan](docs/INTEGRATION_PLAN.md)
- [HORUS source audit](docs/HORUS_AUDIT.md)
- [Controlled autonomy and approval model](docs/APPROVAL_MODEL.md)

The API contract is a draft specification, not a deployed backend. Runtime connectivity and live telemetry are not implemented yet.

## Core principles

1. **User authority:** the user remains in control of consequential actions.
2. **Bounded autonomy:** agents operate within explicit permissions.
3. **Local-first where practical:** cloud services are optional providers.
4. **Modular by design:** models, agents and tools can be replaced independently.
5. **Auditable execution:** important actions should be traceable and reversible where possible.

## Project status

<sub>Early-stage integration scaffold. The HORUS source has been audited, but is not yet imported and this repository is not yet a true GitHub fork.</sub>

- Runtime foundation: [scarif-labs/horus](https://github.com/scarif-labs/horus)
- NEXUS SKY repository: [roman181/NexusSky](https://github.com/roman181/NexusSky)
- Current focus: establish the fork/import baseline, then implement and test the native adapter and control plane.
- Security baseline: privileged actions remain disabled until approval enforcement and audit logging are implemented.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Security model](docs/SECURITY.md)
- [Roadmap](docs/ROADMAP.md)
- [Upstream notes](docs/UPSTREAM.md)

## Vision

<div align="center">

**BUILD · CONTROL · EVOLVE**

*One system. Multiple minds. One mission.*

</div>


## Hybrid AI Engine (Phase 2)

The development branch includes local Ollama and optional OpenAI-compatible cloud inference adapters. See [Hybrid AI setup](docs/HYBRID_AI.md), [installation guide](docs/INSTALLATION.md), and [Phase 2 status](docs/PHASE_2_STATUS.md). Cloud use requires per-request opt-in; private-classified prompts are blocked from cloud routing. This is inference-only and does not provide agents with operating-system or repository write tools.
