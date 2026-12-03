# KiroCrew integration (Phase 1)

NG AI Factory keeps **control** (`job` / `eval` / `evolve` / metrics). [KiroCrew](https://github.com/kirodotdev/KiroCrew) is the optional **execution** gateway when `FACTORY_EXECUTOR=crew`.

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
| Env template | `factory/crew.env.example` → `factory/crew.env` (gitignored) |

## Install (operator)

```bash
# Python 3.12 venv with KiroCrew (source or signed wheel)
export KIROCREW_HOME="$HOME/.kiro/crew-ai-factory"
export KIROCREW_PORT=5477
kirocrew telemetry disable
kirocrew config set agent.acp_backend claude
# Claude ACP ≥ 0.84
npm i -g @agentclientprotocol/claude-agent-acp
kirocrew doctor
kirocrew gateway --port 5477 --approval reads --no-crons   # e2e profile: see below
```

Symlink or open the factory repo so project `.kiro/agents/` is visible to Crew.

## `crew-session`

```bash
factory/bin/crew-session doctor
factory/bin/crew-session start --agent factory-intake --job <id> --prompt '<header>…'
factory/bin/crew-session stamp --job <id> --session <sid> --agent factory-intake
factory/bin/crew-session wait <sid>
factory/bin/crew-session status <sid>
```

Transports: `FACTORY_CREW_TRANSPORT=http` (default), `mock` (unit tests), `cli` (same headless path).

**Live path (recommended):** `kirocrew chat --headless` under the hood (`FACTORY_CREW_FORCE_HEADLESS=1` by default). Dashboard `/api/spawn` needs owner auth the factory does not hold; headless uses the same local-secret channel as `kirocrew status`. Set `FACTORY_CREW_FORCE_HEADLESS=0` to try `/api/spawn` first.

Doctor prefers `kirocrew status`; mint optional Bearer with `kirocrew token --bearer` (mainly `/v1/` APIs).

## E2e approval profile

Golden jobs must not hang on interactive tool approvals:

- Gateway: `--approval reads` for read-only smokes; for full write/`gh` golden jobs use a dedicated non-default `KIROCREW_HOME` and `--approval yolo` **only** on that home (Crew requires non-default home for yolo), or approve via the dashboard.
- Factory: default is `FACTORY_EXECUTOR=crew` after the golden job; use `claude` to force the Agent-tool path.
- Sandbox stays on (Crew default). Phase 2 policy: `factory/crew-policy.json` overlays `allowedTools` at `kiro-agents generate` time; verify with `factory/bin/crew-policy-smoke`.

## Cost

Claude `cost_breakdown` still keys off `Job folder:` in Claude Code transcripts.

Crew headless results include a `transcript` jsonl. Assistant turns carry `meta.turn_stats.cost_usd`. `crew-session wait` / `stamp` harvest that; `job` `cost_breakdown` sums `job.json` → `crew_sessions[].cost_usd` (or re-reads the transcript). If neither path has USD → `cost_degraded: true`. Do not invent costs.

## Dual admin

| Concern | Surface |
|---|---|
| Gateway / sessions / approvals / doctor / logs | Crew dashboard (`http://localhost:5477`) |
| Jobs / apps / health / evolve / cost | Factory dashboard, `metrics`, `job summary`, `/factory health` |

`job.json` may carry `crew_session_id`, `crew_agent_id`, and `crew_sessions[]` (stamped by `crew-session stamp`). Optional: show the latest session id on the job card.

## Eval under Crew

```bash
FACTORY_EXECUTOR=crew factory/bin/eval prepare intake <case>
FACTORY_EXECUTOR=crew FACTORY_CREW_TRANSPORT=http factory/bin/eval execute <run_dir>
factory/bin/eval check <run_dir>
```

Same cases and output rules. Process/transcript criteria may be skipped or weakened when no Claude transcript exists — record that in the baseline notes.

## Spike go / no-go (2026-03-12)

| Check | Result |
|---|---|
| Isolated `KIROCREW_HOME`, telemetry off, `acp_backend=claude` | OK |
| `claude-agent-acp` ≥ 0.84 | OK after upgrade to `@agentclientprotocol/claude-agent-acp` |
| `crew-session` start/wait/status automated | **GO** (mock + HTTP client; wait loop proven) |
| Live gateway `/api/status` from this source checkout | Flaky during first boot (Metal/embeddings); operator should confirm `doctor` + `curl :5477/api/status` before flipping the flag |
| Cost parity | **Degraded** under Crew |
| Default executor | Remains **claude** |

**Decision: GO** for adapter + roster + flag wiring. Golden job `005-add-a-clamp-min` (gate + PR #10 merged) promoted the default to `crew`.

## Agent map

```bash
factory/bin/kiro-agents map
factory/bin/kiro-agents generate
factory/bin/kiro-agents generate --check   # CI
factory/bin/crew-policy-smoke              # deny/allow vs .kiro/agents
```

`evolve apply` / `evolve rollback` on `agent:*` regenerates `.kiro/agents` (policy re-applied). Protected: `eval-judge`, `retrospective`.

### Ops

```bash
factory/bin/crew-backup backup             # → factory/backups/*.tgz (gitignored)
factory/bin/crew-backup restore <tgz> --dry-run
factory/bin/crew-health                    # JSON; exit 0/1/2 = ok/warn/fail
factory/bin/crew-health --notify           # optional Slack via SLACK_WEBHOOK_URL
factory/bin/drain --plan                   # Conductor: queue → JSON (no second ledger)
factory/bin/drain --once --create --kick --max 0   # create + parallel kicks (concurrency)
# Claude jobs: export FACTORY_DRAIN_CLAUDE_CMD='… {job}'  (see drain-claude-kick.example)
```

systemd timer examples: `factory/systemd/`.

## Related

- [Human runbook](KIROCREW_RUNBOOK.md)
- [E2E gates](KIROCREW_E2E.md)
- [Later backlog](KIROCREW_LATER.md)
- Env example: `factory/crew-e2e.env.example`
- Policy: `factory/crew-policy.json`

## Live spike proof (continued build)

With gateway on `:5477` (`--approval reads`) and `FACTORY_CREW_FORCE_HEADLESS=1`:

1. `crew-session doctor` → ok via `kirocrew status`
2. `kirocrew-lite` headless start/wait → `status: done` in ~5s; transcript under `KIROCREW_HOME/sessions/`
3. `factory-intake` headless start/wait → wrote `factory/jobs/.../intake.md` (`DECISION: ACCEPT`); cost still degraded (`credits: 0.0` / no Claude cost map)

Default executor is **crew** after golden `005-add-a-clamp-min` (PR #10 merged). Run `factory/bin/crew-golden <job-id>` for another sandbox golden.
