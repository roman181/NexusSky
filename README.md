# NEXUS SKY

**Autonomous AI Office & Agent Operating System**

NEXUS SKY is a mobile-first, modular AI agent environment built on the HORUS Android/Linux runtime foundation.

> One System. Multiple Minds. One Mission.

## Project status

- Origin: https://github.com/scarif-labs/horus
- Intended fork: https://github.com/roman181/NexusSky
- Upstream branch: main
- License baseline: MIT (retain upstream license and third-party notices)
- Current stage: project definition and integration scaffold

This repository currently contains the NEXUS SKY project scaffold. The HORUS source tree has not yet been imported. The chosen fork workflow must preserve the complete upstream history and attribution.

## Product principles

1. The user remains the highest authority.
2. Autonomy is bounded by explicit permissions and approval gates.
3. Local-first operation where practical; cloud models are optional providers.
4. Models and agents are replaceable modules, not hard-coded dependencies.
5. Every consequential action is auditable and reversible where possible.

## Planned capabilities

- Android-hosted Linux runtime and persistent terminal sessions (HORUS foundation)
- Model/provider registry for cloud and local inference
- Agent registry, roles, skills and task routing
- Shared memory and project knowledge
- Workflow/task engine with approvals
- Office dashboard and agent activity view
- XP/level progression as metadata and capability tracking, never as a bypass for permissions
- GitHub, SSH and external service bridges

## Start here

1. Read `docs/ARCHITECTURE.md`.
2. Read `docs/SECURITY.md`.
3. Follow `docs/ROADMAP.md`.
4. Keep upstream attribution, `LICENSE`, and `THIRD_PARTY_NOTICES.md`.
5. Do not rename Android package IDs or application identifiers until the build and upgrade implications are mapped.
