# Security and user control

## Non-negotiable rules

- The owner is the top authority.
- No agent can approve its own privileged action.
- No silent deployment, purchase, message sending, account change, destructive file operation or external publication.
- Destructive operations require a preview, explicit approval and a recovery plan where possible.
- Default-deny tool permissions; grant only the minimum required scope.
- Secrets are stored in platform-secure storage where available and are never committed.
- Terminal commands and network access are separately permissioned.
- Agent-to-agent messages are treated as untrusted input.
- Every tool invocation is attributable and auditable.

## Permission classes

| Class | Examples | Default |
|---|---|---|
| Read | Inspect workspace, list files | Allow within workspace |
| Write | Create or edit project files | Approval or scoped grant |
| Execute | Run shell commands, build scripts | Approval or constrained policy |
| Network | Connect to APIs, download dependencies | Explicit allowlist |
| External action | Send, publish, purchase, modify account | Per-action approval |
| Destructive | Delete, overwrite, reset, revoke | Explicit confirmation |

## Isolation caveat

PRoot is a userspace compatibility environment, not a kernel security boundary. Do not describe it as a sandbox equivalent to a VM or container with kernel isolation. Android app sandboxing and scoped permissions remain important; high-risk workloads may need a separate host.
