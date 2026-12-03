# Human runbook — AI Factory × KiroCrew (Phase 1)

## One-time / daily start

```bash
export PATH="/tmp/kirocrew-venv/bin:$PATH"   # or your kirocrew install
export KIROCREW_HOME="$HOME/.kiro/crew-ai-factory"
export KIROCREW_PORT=5477

# Gateway (leave running)
kirocrew gateway --port 5477 --approval reads --no-crons

# Dashboard login (token expires; Cursor Simple Browser often needs a fresh one)
kirocrew token --port 5477
# Open the printed URL in Chrome/Safari, or paste it into the red “Session expired” banner
```

Onboarding import (Claude Code / Codex / Gemini): **Ignorer l’import** for this isolated factory home.

## What to watch

| Activity | Where |
|---|---|
| Job stage, PR, factory cost, evolve | `factory/dashboard.html` |
| Live agent turns, tools, approvals | Crew dashboard (`localhost:5477`) |
| CLI health | `kirocrew status` / `factory/bin/crew-session doctor` |
| Admin alerts | `factory/bin/crew-health` (optional `--notify` + `SLACK_WEBHOOK_URL`) |
| Backup | `factory/bin/crew-backup backup` → `factory/backups/` |

No custom HTML page in Phase 1.

## Smoke tests

```bash
cd "/path/to/AI Factory"
factory/bin/crew-smoke                          # kirocrew-lite PONG
# preferred one-shot (start+wait+stamp):
FACTORY_CREW_FORCE_HEADLESS=1 factory/bin/crew-session run \
  --agent factory-intake --job demo --cwd "$PWD" --prompt '…'
# multistage (intake→spec→builder, no gate/PR):
factory/bin/crew-dry-run
```

## Executor flag

Resolve per job: `factory/bin/executor --job <id> --json`

- Default: `crew` (skill uses `crew-session run`; gateway must be up)
- Override: `FACTORY_EXECUTOR=claude|crew`
- Kill switch: `FACTORY_EXECUTOR_KILL=1` → always Claude Agent tool
- Canary: `FACTORY_EXECUTOR_CANARY=0..100` → that % of jobs use crew (stable hash of job id)
- Per-target: `targets.<name>.executor` in `config.json`
- Cost cap: `FACTORY_CREW_COST_CAP_USD` — `crew-session` refuses new starts at/over cap
- Pins: `factory/pins.json` (checked by `crew-session doctor`)
- Tool policy: `factory/crew-policy.json` → `kiro-agents generate`; check with `crew-policy-smoke`
- Local env template: copy `factory/crew.env.example` → `factory/crew.env` (gitignored)
- Golden driver: `factory/bin/crew-golden <job-id>` (intake→…→merge)
- Backup / restore: `crew-backup backup` / `crew-backup restore <tgz> [--crew-only] [--force]`
- Health: `crew-health` exit `0` ok / `1` warn / `2` fail
- Drain (Phase 3): `drain --plan` or `drain --once --create --kick --max 0` (parallel; flock; `job.json` only)
- Claude kick hook: `FACTORY_DRAIN_CLAUDE_CMD` (template `{job}`); example `factory/bin/drain-claude-kick.example`
- systemd: see `factory/systemd/README.md`

## Cost

Crew transcripts expose `meta.turn_stats.cost_usd`. After `wait`, `crew-session stamp` records it on `job.json`; `job sync` / `cost_breakdown` sum `crew_sessions[]`. If missing → `cost_degraded: true` (never invent costs).

## Eval under Crew

```bash
FACTORY_EXECUTOR=crew FACTORY_CREW_FORCE_HEADLESS=1 \
  factory/bin/eval prepare intake clear-small --run myrun
FACTORY_EXECUTOR=crew FACTORY_CREW_FORCE_HEADLESS=1 \
  factory/bin/eval execute <run_dir>    # must use factory --cwd internally
factory/bin/eval check <run_dir>
```

Process/transcript criteria may say “no transcript” under Crew; output expectations still apply.
