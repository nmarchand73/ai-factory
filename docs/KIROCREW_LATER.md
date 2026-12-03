# Later backlog (not Phase 1)

Captured from the Phase 1 plan. Do not start these until Phase 1 e2e is green and `FACTORY_EXECUTOR=crew` is intentional.

## A — Prod hardening

- Version pins for KiroCrew + `@agentclientprotocol/claude-agent-acp`
- Secrets / `.env` handling for factory `KIROCREW_HOME`
- Backup / restore of Crew home vs factory `jobs/` / `evolution/`
- Kill switch and canary (flip executor per target or fraction)
- Cost caps and alerting when cost is no longer degraded
- Runbook + CI glue for adapter / agent parity
- Owners for gateway vs factory control plane

## A2 — Admin alerts

- Gateway down / unreachable
- Stuck job (stage older than N without session progress)
- Disk pressure on `KIROCREW_HOME` and `factory/jobs`
- Optional Slack `needs-human` notifications

## B — Phase 2 (Crew policy)

- Per-agent `allowedTools` / sandbox in `.kiro/agents`
- Deny / allow smoke tests committed next to agents
- Policy config in git (no dashboard-only edits)

## C — Phase 3 (when babysitting hurts)

- Cron drain of the factory queue
- Optional Conductor — **`job.json` remains sole authority** (no dual-write ledger)
- No k8s; stay on one VM + systemd (or Docker if harness fits)
