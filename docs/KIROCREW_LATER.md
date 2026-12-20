# Later backlog

KiroCrew Phase 1–3 shipped on `main` (merged PR #3 / `496b9f4`). This file is the checklist archive.

## A — Prod hardening

- [x] Version pins — `factory/pins.json` (kirocrew 0.16.0, claude-agent-acp 0.114.0); `crew-session doctor` checks
- [x] Secrets / `.env` — `factory/crew.env.example` (gitignored `factory/crew.env`)
- [x] Backup / restore — `factory/bin/crew-backup`
- [x] Kill switch and canary — `factory/bin/executor`
- [x] Cost caps — `FACTORY_CREW_COST_CAP_USD` / `crew.cost_cap_usd`
- [x] Runbook + CI glue
- [x] Owners — `crew.owners` in `config.json` (replace placeholders with real names when known)
- [x] Alerting — `factory/bin/crew-health` (+ optional `--notify` → `SLACK_WEBHOOK_URL`)

## B — Tool policy

- [x] `factory/crew-policy.json` → `kiro-agents generate` → `allowedTools`
- [x] `factory/bin/crew-policy-smoke` (+ live deny: `crew-policy-live-probe`)

## C — Drain / Conductor

- [x] `factory/bin/drain` (`--plan` / `--once --create --kick`)
- [x] `job.json` sole ledger; systemd examples under `factory/systemd/`
- [x] Parallel kick + `FACTORY_DRAIN_CLAUDE_CMD` hook

## Operator follow-ups (not blockers)

- Fill real `crew.owners` names
- Wire `SLACK_WEBHOOK_URL` and/or enable `factory-drain.timer`
- Keep disk free enough that `crew-health` stays off `disk_fail`
- Run live ops from a normal Terminal when Cursor Seatbelt blocks `gh` / `KIROCREW_HOME` writes — `factory/bin/unlock-live-e2e.command`
