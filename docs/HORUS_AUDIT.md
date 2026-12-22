# HORUS Runtime Audit for NEXUS SKY

**Audit date:** 2026-12-22  
**Upstream reviewed:** https://github.com/scarif-labs/horus (branch: `main`)  
**Target repository:** https://github.com/roman181/NexusSky

## Executive summary

HORUS 2.0 is a substantial Android/Linux runtime, not merely a terminal screen. The reviewed source exposes a React Native application, a Kotlin/native terminal runtime, PTY session management, PRoot-backed Linux distributions, project and GitHub workflows, a file explorer, and optional USB SSH access.

The safest integration is to keep HORUS as the device/runtime layer and place NEXUS SKY above it as a control plane. Do not replace the HORUS app entry point or expose its native terminal module directly to a browser dashboard.

This document is a source-level audit, not a claim that the upstream code has been built, tested, forked, or installed in the target repository.

## Verified upstream components

| Area | Source evidence | Integration relevance |
|---|---|---|
| Application | `App.tsx`, React Native 0.87.0, React 19.2.3 | Preserve the existing Android app lifecycle and navigation. |
| Runtime bridge | `src/native/NativeTerminalRuntime.ts` | Native TurboModule contract for runtime status, rootfs operations, settings, and PTY sessions. |
| Terminal sessions | `src/terminal/session/sessionContract.ts`, `sessionClient.ts` | Validated session IDs, bounded input/output, session lifecycle and signals. |
| Linux distributions | `src/terminal/distroContract.ts`, `runtimeStatus.ts` | Pinned distribution catalog and validated install/activation operations. |
| Native Android | `android/app/src/main`, Kotlin/JNI/C++ sources | Runtime execution and process boundary live on-device. |
| Projects | `src/projects/*` | Existing GitHub account and repository workflows can be reused behind user-approved actions. |
| Files | `src/files/*` | Existing guest-directory browsing and file actions; do not grant the web UI arbitrary filesystem access. |
| Remote access | `src/remote/remoteAccess.ts` | Optional SSH pairing controls. Upstream describes remote access as off by default and USB-forwarded. |
| Dependencies | `package.json`, `.gitmodules`, `THIRD_PARTY_NOTICES.md` | Reproducible install requires pinned Node/toolchain versions and recursive submodules. |

## Native terminal contract observations

The reviewed native bridge declares schema version 4 and a PTY session API. Its JS contract applies bounded validation, including:

- Terminal rows: 2–250; columns: 2–500.
- Session input payload: up to 16 KiB.
- Session output event payload: up to 8 KiB.
- Maximum active sessions in the JS contract: 4.
- Explicit session lifecycle operations include start, write, resize, signal, stop, list, detach, and output acknowledgement.
- Signals include HUP, INT, QUIT, TERM, and KILL.

NEXUS SKY should call a narrow adapter that validates every request and response. The web dashboard must never receive the native module object or direct PTY access.

## Security findings and required policy

1. **Keep the user as root authority.** Agent task creation may be autonomous, but permission changes, destructive filesystem operations, runtime resets, remote access enablement, account linking, and external publication require explicit approval.
2. **No arbitrary shell endpoint.** Do not add a generic `POST /shell` or browser-to-PTY tunnel. Terminal commands must remain a visible, user-initiated runtime feature with bounded request validation.
3. **Codex sandbox caveat.** Upstream README explicitly says Codex is launched with `--sandbox danger-full-access` because its Linux sandbox is unavailable under PRoot. This is a material risk. NEXUS SKY must label this mode clearly, require per-task user approval before enabling agent execution, and avoid treating PRoot as a strong security boundary.
4. **Android sandbox is the device boundary.** PRoot guest users are not equivalent to Android OS users. Do not claim container-grade isolation.
5. **Remote access stays off.** SSH access must remain opt-in, USB-forwarded, paired-key authenticated, and revocable. Never expose a public listener as a convenience default.
6. **Secrets stay out of dashboard storage.** Do not store provider tokens, SSH private keys, or credentials in browser localStorage, URLs, logs, or task output.
7. **Reset operations are destructive.** The upstream native API includes reset scopes such as rootfs, home, workspace, and all user data. NEXUS SKY must require a clear confirmation and scope summary before invoking any reset.
8. **Least privilege and auditability.** Each action needs an actor, requested capability, approval state, timestamp, bounded parameters, and result. Denials must fail closed.

## Integration architecture

```text
NEXUS SKY Dashboard / Android UI
              |
              v
       NEXUS SKY Control Plane
       - identity and roles
       - task orchestration
       - approval queue
       - audit log
       - model and agent registry
              |
              v
       HORUS Runtime Adapter
       - typed allowlisted operations
       - schema/version checks
       - request validation
       - approval enforcement
       - timeout and result normalization
              |
              v
       HORUS Native Runtime
       React Native -> TurboModule -> Kotlin/JNI -> PTY/PRoot/Linux
```

The existing `docs/API_CONTRACT.yaml` remains a draft external control-plane API. It is not the HORUS native contract and is not implemented by a running server. Before wiring the dashboard, reconcile endpoint payloads with the actual native session contract and define an explicit adapter mapping.

## Build and verification requirements

The upstream `package.json` specifies Node.js >=22.11.0 and scripts for typecheck, lint, Jest, Kotlin unit tests, connected Android tests, native boundary scanning, and Android debug/release builds. The README documents additional build dependencies including JDK 17, Zig, Android SDK/NDK, CMake, and recursive Git submodules.

No successful build or device test is asserted by this audit. Before an APK can be called production-ready, run at minimum:

```sh
git submodule update --init --recursive
npm ci
npm run typecheck
npm run lint
npm run scan:terminal-boundary
npm run test:unit
npm run test:kotlin
npm run build:android:debug
```

A connected ARM64 Android device is still required for meaningful runtime, lifecycle, PTY, and end-to-end verification.

## Licensing and provenance

The upstream root `LICENSE` is MIT. However, the repository includes separately licensed components and submodules, including PRoot (GPL-2.0-or-later), talloc (LGPL-3.0-or-later), libandroid-shmem (BSD-3-Clause), and other dependencies documented in `THIRD_PARTY_NOTICES.md`. Preserve upstream copyright and third-party notices when importing or redistributing code. Do not assume the root MIT license overrides component licenses.

## Current NEXUS SKY integration status

- [x] Reviewed upstream package metadata, app entry point, runtime bridge, session contract, remote-access module, Android manifest, submodules, and license notices.
- [x] Documented the integration boundary and major security caveats.
- [ ] Create or confirm a true GitHub fork of `scarif-labs/horus`.
- [ ] Import upstream source and recursive submodules into the NEXUS SKY codebase.
- [ ] Implement a typed native adapter inside the app.
- [ ] Implement the NEXUS SKY control-plane service and approval persistence.
- [ ] Connect dashboard views to real runtime data.
- [ ] Run upstream and NEXUS SKY tests on CI and ARM64 Android hardware.
- [ ] Produce and verify a signed release APK.

## Decision

Proceed with a fork-based integration that preserves HORUS runtime behavior. Build NEXUS SKY capabilities incrementally behind typed interfaces and explicit approvals. Do not claim a live backend, autonomous unrestricted agent execution, or a working APK until those deliverables are implemented and tested.
