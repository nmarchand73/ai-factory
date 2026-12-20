# Human runbook — AI Factory × KiroCrew

## One-time / daily start

```bash
export PATH="/tmp/kirocrew-venv/bin:$PATH"   # or your kirocrew install
export KIROCREW_HOME="$HOME/.kiro/crew-ai-factory"
export KIROCREW_PORT=5477

# Gateway (leave running)
kirocrew gateway --port 5477 --approval reads --no-crons

# Dashboard login (token expires)
kirocrew token --port 5477
```

Copy `factory/crew.env.example` → `factory/crew.env` (gitignored) and source it when useful.

Onboarding import (Claude Code / Codex / Gemini): **Ignorer l’import** for this isolated factory home.

## What to watch

| Activity | Where |
|---|---|
| Job stage, PR, factory cost, evolve | `factory/dashboard.html` |
| Live agent turns, tools, approvals | Crew dashboard (`localhost:5477`) |
| CLI health | `kirocrew status` / `factory/bin/crew-session doctor` |
| Admin alerts | `factory/bin/crew-health` (optional `--notify` + `SLACK_WEBHOOK_URL`) |
| Backup | `factory/bin/crew-backup backup` → `factory/backups/` |
| Queue drain | `factory/bin/drain --plan` / `--once --create --kick` |

## Smoke tests

```bash
cd "/path/to/AI Factory"
factory/bin/crew-smoke
FACTORY_CREW_FORCE_HEADLESS=1 factory/bin/crew-session run \
  --agent factory-intake --job demo --cwd "$PWD" --prompt '…'
factory/bin/crew-dry-run
factory/bin/crew-policy-smoke
factory/bin/unlock-live-e2e.command   # full local verify (Terminal)
```

## Executor

Resolve per job: `factory/bin/executor --job <id> --json`

- Default: `crew` (skill uses `crew-session run`; gateway must be up)
- Override: `FACTORY_EXECUTOR=claude|crew`
- Kill switch: `FACTORY_EXECUTOR_KILL=1` → always Claude Agent tool
- Canary: `FACTORY_EXECUTOR_CANARY=0..100`
- Per-target: `targets.<name>.executor` in `config.json`
- Cost cap: `FACTORY_CREW_COST_CAP_USD` — start refuses at/over cap
- Pins: `factory/pins.json` (checked by `crew-session doctor`)
- Tool policy: `factory/crew-policy.json` → `kiro-agents generate`; `crew-policy-smoke` / `crew-policy-live-probe`
- Golden driver: `factory/bin/crew-golden <job-id>`
- Backup / restore: `crew-backup backup` / `restore <tgz> [--crew-only] [--force]`
- Health: `crew-health` exit `0` ok / `1` warn / `2` fail
- Drain: `drain --plan` or `drain --once --create --kick --max 0`
- Claude kick hook: `FACTORY_DRAIN_CLAUDE_CMD` (see `drain-claude-kick.example`)
- systemd: `factory/systemd/README.md`

## Cost

Crew transcripts expose `meta.turn_stats.cost_usd`. After `wait`, `crew-session stamp` records it on `job.json`. If missing → `cost_degraded: true` (never invent costs).

## Eval under Crew

```bash
FACTORY_EXECUTOR=crew FACTORY_CREW_FORCE_HEADLESS=1 \
  factory/bin/eval prepare intake clear-small --run myrun
FACTORY_EXECUTOR=crew FACTORY_CREW_FORCE_HEADLESS=1 \
  factory/bin/eval execute <run_dir>
factory/bin/eval check <run_dir>
```

Process/transcript criteria may say “no transcript” under Crew; output expectations still apply.
