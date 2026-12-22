# NEXUS SKY ↔ HORUS Integration Plan

## Upstream baseline

The public HORUS repository currently has a React Native application entry point (App.tsx), Android project code, native code, src, CLI and build configuration. This confirms that integration should be made inside the existing app/runtime architecture rather than by replacing it with the standalone web demo.

Upstream: https://github.com/scarif-labs/horus

## Phase A — Establish a reproducible baseline

- [ ] Create or verify a true GitHub fork before importing upstream code.
- [ ] Record the exact upstream commit SHA and license/third-party notices.
- [ ] Clone and install dependencies using the upstream documented toolchain.
- [ ] Run lint, unit tests and an Android debug build without NEXUS changes.
- [ ] Save build output and known baseline issues.

## Phase B — Map runtime boundaries

Audit the actual upstream source and document:
- Android service lifecycle and foreground-service behavior.
- PTY creation, input/output streams and session termination.
- Filesystem roots, scoped storage and permission prompts.
- Native module interfaces and JNI/C/C++ boundaries.
- Process lifecycle, background restrictions and battery behavior.
- Existing SSH, port-forwarding and agent integrations.

Do not infer interfaces from filenames. Confirm each boundary in source and on a device.

## Phase C — Implement adapter behind interfaces

- [ ] Add health/capability reporting.
- [ ] Add read-only resource metrics.
- [ ] Add scoped session and workspace metadata.
- [ ] Add task request creation and task-state reporting.
- [ ] Add approval requests for execution, network and destructive operations.
- [ ] Add structured audit events.
- [ ] Add mock adapter tests and Android integration tests.

## Phase D — Connect the dashboard

- [ ] Replace hardcoded dashboard values with typed API client data.
- [ ] Show connection state: Demo / Connecting / Online / Degraded / Offline.
- [ ] Never label sample values as live.
- [ ] Keep all privileged actions disabled until an authenticated adapter is available.
- [ ] Add clear error, timeout and reconnect states.

## Security acceptance criteria

- The adapter binds to loopback by default during local development.
- Every write/execute/network capability is deny-by-default.
- Approval decisions are attributable to the owner and cannot be made by an agent.
- The browser cannot call arbitrary shell commands or arbitrary filesystem paths.
- Secrets are not stored in localStorage or committed.
- PRoot is treated as a userspace environment, not a kernel security boundary.

## Definition of done

The integration is not complete until a clean Android build, tests on a real device, a successful health handshake, and an end-to-end approval-gated test have been recorded.
