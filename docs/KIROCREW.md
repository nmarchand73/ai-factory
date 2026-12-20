# KiroCrew integration

NG AI Factory keeps **control** (`job` / `eval` / `evolve` / metrics). [KiroCrew](https://github.com/kirodotdev/KiroCrew) is the **default execution** gateway (`FACTORY_EXECUTOR=crew`). Set `FACTORY_EXECUTOR=claude` to use the Claude Code Agent tool instead.

Shipped on `main`: golden e2e, hardening, tool policy, drain Conductor, live unlock script.

## Defaults

| Setting | Value |
|---|---|
| Executor | `factory/bin/executor` → default `crew`; kill / canary / per-target supported |
| Pins | `factory/pins.json` — kirocrew `0.16.0`, `@agentclientprotocol/claude-agent-acp@0.114.0` |
| Crew home | `KIROCREW_HOME=$HOME/.kiro/crew-ai-factory` |
| Port | `KIROCREW_PORT=5477` |
| Harness | `kirocrew config set agent.acp_backend claude` |
| Telemetry | `kirocrew telemetry disable` |
| Sole Crew API | `factory/bin/crew-session` |
| Agent prompts | `.kiro/agents/factory-*.json` (from `.claude/agents/*.md`) |
| Policy | `factory/crew-policy.json` → overlays `allowedTools` |
| Env template | `factory/crew.env.example` → `factory/crew.env` (gitignored) |

## Install (operator)

```bash
export KIROCREW_HOME="$HOME/.kiro/crew-ai-factory"
export KIROCREW_PORT=5477
kirocrew telemetry disable
kirocrew config set agent.acp_backend claude
npm i -g @agentclientprotocol/claude-agent-acp@0.114.0
kirocrew doctor
kirocrew gateway --port 5477 --approval reads --no-crons
```

Open the factory repo so project `.kiro/agents/` is visible to Crew.

## `crew-session`

```bash
factory/bin/crew-session doctor
factory/bin/crew-session start --agent factory-intake --job <id> --prompt '<header>…'
factory/bin/crew-session stamp --job <id> --session <sid> --agent factory-intake
factory/bin/crew-session wait <sid>
factory/bin/crew-session status <sid>
```

Transports: `FACTORY_CREW_TRANSPORT=http` (default), `mock` (unit tests), `cli` (headless path).

**Live path:** `kirocrew chat --headless` (`FACTORY_CREW_FORCE_HEADLESS=1` by default). Doctor prefers `kirocrew status`.

## Approval profile

- Gateway: `--approval reads` for read-only smokes; full write/`gh` golden jobs need a dedicated non-default `KIROCREW_HOME` with `--approval yolo`, or dashboard approvals.
- Policy: `factory/crew-policy.json` overlays `allowedTools` at `kiro-agents generate` time; `factory/bin/crew-policy-smoke` in CI; live deny probe: `factory/bin/crew-policy-live-probe` (run in Terminal).

## Cost

Crew headless transcripts carry `meta.turn_stats.cost_usd`. `crew-session wait` / `stamp` harvest that; `job` `cost_breakdown` sums `crew_sessions[].cost_usd`. If missing → `cost_degraded: true`. Do not invent costs.

## Dual admin

| Concern | Surface |
|---|---|
| Gateway / sessions / approvals / logs | Crew dashboard (`http://localhost:5477`) |
| Jobs / health / evolve / cost | Factory dashboard, `metrics`, `job summary`, `/factory health` |

## Agent map and policy

```bash
factory/bin/kiro-agents map
factory/bin/kiro-agents generate
factory/bin/kiro-agents generate --check   # CI
factory/bin/crew-policy-smoke
```

`evolve apply` / `evolve rollback` on `agent:*` regenerates `.kiro/agents` (policy re-applied). Protected: `eval-judge`, `retrospective`.

## Ops

```bash
factory/bin/crew-backup backup
factory/bin/crew-backup restore <tgz> --dry-run
factory/bin/crew-health                    # exit 0/1/2 = ok/warn/fail
factory/bin/crew-health --notify           # optional Slack
factory/bin/drain --plan
factory/bin/drain --once --create --kick --max 0
# --kick runs factory/bin/crew-golden, a SHORTER pipeline than /factory run: no `route --diff` (so no
# diff-based security review), no correction loop after a FAIL or CHANGES, no evolution cycle.
# Claude kick hook: FACTORY_DRAIN_CLAUDE_CMD='… {job}'
factory/bin/unlock-live-e2e.command        # Terminal: gh + doctor + policy probe + drain
```

systemd timer examples: `factory/systemd/`.

## Proven gates

| Gate | Evidence |
|---|---|
| Golden job | `005-add-a-clamp-min` → sandbox [PR #10](https://github.com/nmarchand73/factory-sandbox/pull/10) merged |
| Tool policy live | intake ToolSearch for `execute_bash` → empty; reply `DENIED:` (`crew-policy-live-probe`) |
| Drain | `drain --plan` error count 0; dry-run kick path OK |

Details: [KIROCREW_E2E.md](KIROCREW_E2E.md). Scale day: [KIROCREW_SCALE.md](KIROCREW_SCALE.md). Checklist archive: [KIROCREW_LATER.md](KIROCREW_LATER.md).

## Related

- [Human runbook](KIROCREW_RUNBOOK.md)
- [E2E gates](KIROCREW_E2E.md)
- [Scale test guide](KIROCREW_SCALE.md)
- Env: `factory/crew.env.example` · Policy: `factory/crew-policy.json`
