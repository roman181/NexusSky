# NEXUS SKY Runtime Adapter

Status: **design scaffold only**. No live runtime connection is implemented by this folder yet.

## Purpose

This adapter is the narrow boundary between the NEXUS SKY control plane and the existing HORUS Android/Linux runtime. It prevents the web dashboard from reaching directly into shell, filesystem, PTY or Android services.

## Planned responsibilities

- Report runtime health and supported capabilities.
- Expose read-only CPU, memory and storage metrics.
- Provide scoped agent and task metadata.
- Create task requests without silently executing them.
- Route privileged actions through the NEXUS SKY approval gateway.
- Translate control-plane requests into HORUS-specific calls only after the upstream interfaces have been audited.

## Non-goals

- No arbitrary shell endpoint.
- No direct browser-to-PTY connection.
- No unrestricted filesystem endpoint.
- No secrets in browser storage, URLs, logs or Git.
- No agent-controlled permission escalation.

## Connection model

1. The dashboard calls the control plane.
2. The control plane authenticates the user and checks policy.
3. The adapter validates the request and maps it to an audited HORUS capability.
4. High-risk actions stop at an approval request.
5. The adapter emits an audit event for every accepted, rejected or failed operation.

The browser should never hold a long-lived runtime root token. Prefer a short-lived, scoped session issued by the local control plane.

## Development defaults

- Bind local development service to 127.0.0.1, not 0.0.0.0.
- Use a mock adapter until the HORUS bridge is verified on-device.
- Reject unknown capabilities by default.
- Set request size, execution time and resource limits.
- Require explicit origin allowlisting and CSRF protection for cookie-based sessions.
- Remote access requires authenticated TLS; do not expose the development port directly to the public internet.

## Contract

See [OpenAPI contract](../docs/API_CONTRACT.yaml) and [integration plan](../docs/INTEGRATION_PLAN.md).

## Current state

The index.html dashboard is a frontend demo. Its sample metrics, agents, tasks and toggles are local presentation state, not live system telemetry or enforced security controls.
