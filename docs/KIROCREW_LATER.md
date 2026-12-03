# Later backlog

Phase 1 e2e is green (`FACTORY_EXECUTOR=crew` default). Items below are post-Phase-1 hardening.

## A — Prod hardening

- [x] Version pins — `factory/pins.json` (kirocrew 0.16.0, claude-agent-acp 0.114.0); `crew-session doctor` checks
- [x] Secrets / `.env` — `factory/crew.env.example` (gitignored `factory/crew.env`)
- [ ] Backup / restore of Crew home vs factory `jobs/` / `evolution/`
- [x] Kill switch and canary — `factory/bin/executor` + `FACTORY_EXECUTOR_KILL` / `FACTORY_EXECUTOR_CANARY` / `targets.*.executor`
- [x] Cost caps — `FACTORY_CREW_COST_CAP_USD` / `crew.cost_cap_usd` (start refuses at/over cap)
- [x] Runbook + CI glue — mock doctor + executor smoke + agent parity in CI
- [x] Owners — `crew.owners` in `config.json` (fill real names when known)
- [ ] Alerting when cost_cap / gateway issues fire (see A2)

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
