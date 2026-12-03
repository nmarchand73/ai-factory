# Later backlog

Phase 1 e2e is green (`FACTORY_EXECUTOR=crew` default). Items below are post-Phase-1 hardening.

## A — Prod hardening

- [x] Version pins — `factory/pins.json` (kirocrew 0.16.0, claude-agent-acp 0.114.0); `crew-session doctor` checks
- [x] Secrets / `.env` — `factory/crew.env.example` (gitignored `factory/crew.env`)
- [x] Backup / restore of Crew home vs factory `jobs/` / `evolution/` — `factory/bin/crew-backup`
- [x] Kill switch and canary — `factory/bin/executor` + `FACTORY_EXECUTOR_KILL` / `FACTORY_EXECUTOR_CANARY` / `targets.*.executor`
- [x] Cost caps — `FACTORY_CREW_COST_CAP_USD` / `crew.cost_cap_usd` (start refuses at/over cap)
- [x] Runbook + CI glue — mock doctor + executor smoke + agent parity in CI
- [x] Owners — `crew.owners` in `config.json` (fill real names when known)
- [x] Alerting when cost_cap / gateway issues fire — `factory/bin/crew-health` (+ optional `--notify` → `SLACK_WEBHOOK_URL`)

## A2 — Admin alerts

- [x] Gateway down / unreachable (`crew-health` → `crew-session doctor`)
- [x] Stuck job (stage older than N without session progress)
- [x] Disk pressure on `KIROCREW_HOME` and `factory/jobs`
- [x] Optional Slack notify via `--notify` + `SLACK_WEBHOOK_URL` (needs-human / warn / fail)

## B — Phase 2 (Crew policy)

- [x] Per-agent `allowedTools` overlays via `factory/crew-policy.json` + `kiro-agents generate`
- [x] Deny / allow smoke — `factory/bin/crew-policy-smoke`
- [x] Policy config in git (no dashboard-only edits)

## C — Phase 3 (when babysitting hurts)

- [x] Cron drain of the factory queue — `factory/bin/drain` (`--plan` / `--once --create --kick`)
- [x] Thin Conductor — **`job.json` remains sole authority** (no dual-write ledger); drain only calls `job` / `crew-golden` / Claude hook
- [x] No k8s — `factory/systemd/factory-drain.{service,timer}` examples
- [x] Parallel kick — up to `min(--max, concurrency)`; `--max 0` uses config concurrency; `--sequential` to force one-at-a-time
- [x] Claude-executor kick — `FACTORY_DRAIN_CLAUDE_CMD` with `{job}` (see `factory/bin/drain-claude-kick.example`)
