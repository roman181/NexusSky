# Roadmap

## Stage 0 — Fork and baseline audit
- [ ] Create `roman181/NexusSky` as a fork of `scarif-labs/horus`
- [ ] Preserve upstream MIT license and third-party notices
- [ ] Record upstream commit and default branch
- [ ] Inventory app IDs, package names, build variants and native modules
- [ ] Run baseline install/build/test before changing behavior

## Stage 1 — Rebrand safely
- [ ] Set product name to NEXUS SKY
- [ ] Add NexusSky brand assets and app metadata
- [ ] Keep package/application ID migration as a separate reviewed change
- [ ] Update documentation without removing upstream attribution

## Stage 2 — Runtime adapter
- [ ] Document Android service lifecycle
- [ ] Define terminal/session adapter interfaces
- [ ] Define workspace and filesystem boundaries
- [ ] Add runtime health and resource reporting

## Stage 3 — Control plane MVP
- [ ] Agent registry and manifests
- [ ] Model/provider registry
- [ ] Task queue and task state machine
- [ ] Approval gateway
- [ ] Append-only audit events

## Stage 4 — Memory and skills
- [ ] Workspace knowledge index
- [ ] Explicit memory retention and deletion controls
- [ ] Versioned skill manifests and permission declarations
- [ ] Tool execution policy

## Stage 5 — Office UI and evolution
- [ ] Mobile-first office dashboard
- [ ] Agent status and session monitor
- [ ] XP/level progression as transparent metadata
- [ ] Capability proposals require owner approval

## Stage 6 — Release hardening
- [ ] Unit, integration and Android device tests
- [ ] Dependency and license review
- [ ] Threat model review
- [ ] Reproducible release build and signed APK
- [ ] Upgrade and rollback documentation
