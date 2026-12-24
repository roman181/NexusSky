# NEXUS SKY backend

FastAPI control-plane MVP. See [installation guide](../docs/INSTALLATION.md).

Current endpoints:
- `GET /api/v1/health` — public health status.
- `GET /api/v1/agents` — authenticated sample agent registry.
- `GET/POST /api/v1/tasks` — authenticated task records; POST only queues.
- `GET/POST /api/v1/approvals` — approval request records.
- `POST /api/v1/approvals/{id}/decision` — owner-token protected decision record; does not execute.
- `GET /api/v1/audit` — authenticated audit events.

No model provider, agent runtime, shell, filesystem bridge or HORUS adapter is connected yet.
