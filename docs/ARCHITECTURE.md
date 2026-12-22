# NEXUS SKY Architecture

## Layer model

```text
User / Owner
    |
NexusSky Control Plane
    |-- Policy & Approval Gateway
    |-- Task Orchestrator
    |-- Agent Registry
    |-- Model / Provider Registry
    |-- Memory & Knowledge
    |-- Audit Log
    |
HORUS Runtime Adapter
    |-- Android service lifecycle
    |-- Linux userspace / PRoot
    |-- PTY and terminal sessions
    |-- Filesystem and workspace bridge
    |
Execution backends
    |-- HORUS-supported coding agents
    |-- Local model runtime (future integration)
    |-- Cloud model APIs (optional)
```

## Module boundaries

| Module | Responsibility | Initial status |
|---|---|---|
| `core` | Identity, configuration, policy contracts | Planned |
| `runtime-horus` | Adapter around existing HORUS runtime | Reuse after audit |
| `agents` | Agent manifests, roles, lifecycle | Planned |
| `models` | Provider and model registry | Planned |
| `memory` | Project memory, retrieval and retention | Planned |
| `tasks` | Queue, dependencies, retries and approvals | Planned |
| `skills` | Versioned tool/skill manifests | Planned |
| `security` | Permissions, secrets boundary and audit | Planned |
| `office-ui` | Mobile dashboard and agent workspace | Evolve existing UI |
| `bridge` | GitHub, SSH and external integrations | Planned |

## Agent contract (initial proposal)

An agent manifest should declare:
- stable `id` and human-readable `name`
- `role` and supported task types
- required model/provider capabilities
- allowed tools and filesystem scopes
- resource limits and timeout
- approval requirements
- version and compatibility range

Agents must not grant themselves new permissions. Level/XP metadata may unlock suggested workflows, but never override policy.

## Task lifecycle

`queued -> planned -> awaiting_approval -> running -> completed | failed | cancelled`

Every state transition records actor, timestamp, task ID, inputs/outputs references and approval decision. Secrets must never be copied into ordinary task logs.

## Runtime integration strategy

Do not rewrite HORUS internals at the start. First map the Android service, PTY/session, filesystem and native boundaries. Wrap those capabilities behind a narrow adapter. Keep upstream-specific code isolated so upstream updates remain reviewable.
