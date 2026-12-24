# Roadmap

## Stage 0 — Fork and baseline audit
- [ ] Create roman181/NexusSky as a true fork of scarif-labs/horus
- [x] Preserve upstream MIT license and third-party notices in the integration requirements
- [x] Record upstream repository identity and reviewed source areas
- [x] Inventory app entry point, package metadata and native runtime surfaces
- [ ] Import upstream source and recursive submodules
- [ ] Run baseline install/build/test before changing behavior

## Stage 1 — Rebrand safely
- [ ] Set product name to NEXUS SKY in the Android app
- [x] Add NexusSky web dashboard concept and brand assets
- [ ] Add NexusSky brand assets to native app metadata
- [ ] Keep package/application ID migration as a separate reviewed change
- [ ] Update documentation without removing upstream attribution

## Stage 2 — Runtime adapter
- [x] Draft adapter boundary and integration plan
- [x] Define initial OpenAPI contract for health, metrics, agents, tasks and approvals
- [x] Audit upstream native runtime, PTY session contract, remote access and build requirements
- [x] Document Android/runtime integration risks and source provenance
- [ ] Define verified terminal/session adapter interfaces
- [ ] Define workspace and filesystem boundaries
- [ ] Implement mock adapter and contract tests
- [ ] Add runtime health and resource reporting

## Stage 3 — Control plane MVP
- [x] Define controlled-autonomy and approval policy baseline
- [x] Initial static agent registry endpoint (sample entries; no agent runtime)
- [x] Local Ollama and OpenAI-compatible cloud provider adapters (inference only)
- [x] SQLite queued task records (no execution worker)
- [x] Owner-token protected approval decision records (no execution coupling)
- [x] SQLite audit event records (application-level append-only convention)

## Stage 4 — Memory and skills
- [ ] Workspace knowledge index
- [ ] Explicit memory retention and deletion controls
- [ ] Versioned skill manifests and permission declarations
- [ ] Tool execution policy

## Stage 5 — Office UI and evolution
- [x] Mobile-first web dashboard concept
- [ ] Connect dashboard to authenticated control-plane API
- [ ] Agent status and session monitor
- [ ] XP/level progression as transparent metadata
- [ ] Capability proposals require owner approval

## Stage 6 — Release hardening
- [x] Initial API unit tests and GitHub Actions CI workflow (results pending first CI run)\n- [ ] Integration and Android device tests
- [ ] Dependency and license review
- [ ] Threat model review
- [ ] Reproducible release build and signed APK
- [ ] Upgrade and rollback documentation
