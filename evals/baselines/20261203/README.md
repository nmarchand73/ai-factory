# Baseline freeze (KiroCrew Phase 1)

Captured on branch `feat/kirocrew-phase1` before promoting `FACTORY_EXECUTOR=crew`.

## Caveats under Crew

- **Cost:** may be degraded — Claude `cost_breakdown` needs Claude Code transcripts keyed by `Job folder:`. Crew sessions may not produce the same layout; do not invent costs.
- **Process metrics:** eval process/transcript criteria may weaken or skip when no Claude transcript exists. Output-file expectations and eval-judge remain required.
- **Executor default:** stays `claude` until a live golden job passes under Crew (`docs/KIROCREW.md`).

## Contents

- `unittest.txt` — full unit suite exit log (130 tests OK)
- `eval-report.json` — `factory/bin/eval report --json`
- `metrics.txt` — `factory/bin/metrics show`

## Live shadow (continued)

- `intake/clear-small` via Crew headless: `eval check` → PASS expectations; process noted no Claude transcript.
- Crew `turn_stats.cost_usd` wired into stamp + `job.cost_breakdown`.
- Live smokes: factory-intake, factory-spec-writer, factory-builder (BLOCKED without worktree).
