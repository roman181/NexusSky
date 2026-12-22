# NEXUS SKY Approval and Autonomy Model

**Status:** Policy baseline for implementation  
**Principle:** Autonomous but controlled. The owner remains the highest authority.

## 1. Autonomy levels

| Level | Name | Allowed behavior |
|---|---|---|
| A0 | Observe | Read status, collect metrics, inspect approved workspace metadata. |
| A1 | Prepare | Draft plans, code changes, commands, patches, and reports without executing risky actions. |
| A2 | Execute approved scope | Run allowlisted tasks inside an explicitly approved workspace and capability set. |
| A3 | Privileged | Change permissions, access secrets, expose remote services, reset runtime data, publish externally, or modify account/security settings. Always requires fresh explicit approval. |

No agent may promote itself or another agent to a higher level. A model's confidence, XP, level, or previous approvals never substitute for owner approval.

## 2. Default action policy

| Action | Default |
|---|---|
| Read status and resource metrics | Allow |
| Read files in an approved workspace | Allow, subject to workspace scope |
| Draft a patch or plan | Allow |
| Write files in a task-scoped working branch | Allow only when that scope was granted |
| Run tests and lint in the task workspace | Allow only when execution capability was granted |
| Execute arbitrary shell commands | Deny unless command/task scope was explicitly approved |
| Install packages or download executable toolchains | Approval required |
| Access credentials, tokens, SSH keys, or provider accounts | Deny by default; use dedicated secret broker if implemented |
| Delete files, reset rootfs/home/workspace, or wipe user data | Fresh explicit approval with exact scope |
| Enable SSH/remote access or add/revoke paired devices | Fresh explicit approval |
| Publish a release, merge a PR, or send external messages | Fresh explicit approval |
| Change policy, permissions, model/agent trust, or approval rules | Owner-only approval |

## 3. Approval request schema

Every privileged or scoped execution request must include:

- `approvalId`: unique immutable identifier.
- `actorId`: requesting user, model, or agent.
- `action`: stable action name.
- `target`: repository, workspace, runtime, device, or external destination.
- `reason`: concise explanation.
- `impact`: files, data, services, or external parties affected.
- `capabilities`: exact requested permissions.
- `parameters`: bounded, validated action parameters.
- `createdAt` and `expiresAt`.
- `status`: pending, approved, denied, expired, cancelled, or executed.
- `decisionBy`, `decisionAt`, and optional decision note.
- `result`: execution outcome, linked to an audit event.

Approvals are single-purpose, time-limited, and non-transferable. A changed target or parameter set requires a new approval.

## 4. State machine

```text
REQUESTED
   | validate identity, policy, scope
   +---- invalid / forbidden ----> DENIED
   |
   +---- safe pre-approved action -> AUTHORIZED -> EXECUTING -> SUCCEEDED/FAILED
   |
   +---- approval required -------> PENDING
                                      |
                       owner approves | owner denies
                                      v
                              APPROVED / DENIED
                                      |
                       revalidate expiry, scope,
                       target and policy version
                                      v
                                  EXECUTING
                                      |
                                SUCCEEDED/FAILED
```

A pending request must not execute. Approval does not bypass validation, expiry, policy checks, or runtime safety checks.

## 5. Enforcement requirements

1. Enforce policy in the control plane and again at the runtime adapter boundary.
2. Default to deny when identity, policy, adapter version, or request validation is unavailable.
3. Never trust a browser-supplied `approved=true` field.
4. Bind approval to a canonical hash of action, target, parameters, capabilities, and policy version.
5. Keep append-only audit events for request, decision, execution start, and result.
6. Redact secrets and sensitive terminal output from logs.
7. Make cancellation available for queued and running work where the underlying operation supports it.
8. Require explicit confirmation for destructive actions, including a human-readable summary of exactly what will be removed.
9. Keep remote access disabled unless the owner explicitly enables it.
10. No background agent may silently change the approval policy or disable audit logging.

## 6. Human-readable approval prompt

Before a privileged action, show:

- What will happen.
- Which device, repository, directory, account, or external service is affected.
- Exact files/data/services affected, where known.
- Whether the action is reversible.
- Which model/agent requested it and why.
- How long the approval remains valid.

Buttons must be explicit: **Approve once**, **Deny**, and where supported **Cancel task**. Do not use vague controls such as "Continue".

## 7. Implementation boundary

This document defines policy requirements. It does not claim the approval gateway, durable audit store, or runtime enforcement has already been implemented. Until those components exist and pass tests, privileged agent execution must remain disabled.
