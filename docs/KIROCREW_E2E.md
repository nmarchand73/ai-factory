# E2E gates (Phase 1)

| Gate | How | Pass |
|---|---|---|
| Unit | `python3 -m unittest tests/test_*.py` + `kiro-agents generate --check` | green on this branch |
| Eval shadow | Prepare + execute under mock/crew; per-agent overall ≥ baseline − 5 or recorded exception | mock + **live** `intake/clear-small` via `eval execute` (wrote `intake.md`) |
| Live adapter | Gateway up + `factory/bin/crew-smoke` / `crew-session run` | **proven** (`kirocrew-lite` + intake/spec/builder + `factory-reviewer-code` → `VERDICT: PASS`, USD cost stamped) |
| Multistage dry-run | `factory/bin/crew-dry-run` (intake→spec→builder, no gate/PR) | **proven** `crew-dry-run-20261203` (3 sessions stamped, cost ≈ $0.31, intake/spec/build + HELLO.md) |
| Golden job | Full factory job (gate + PR) with `FACTORY_EXECUTOR=crew` + approval profile | **PASS** `005-add-a-clamp-min` → [PR #10](https://github.com/nmarchand73/factory-sandbox/pull/10) merged; gate PASS; code PASS; APPROVE; 5 crew sessions; cost ≈ $0.61 |
| Evolve | Protected agents blocked; apply refreshes `.kiro/agents` | unit-tested |

Golden green → default executor promoted to `crew` (override with `FACTORY_EXECUTOR=claude`). Rollback: set `FACTORY_EXECUTOR=claude` and restore agent JSON if needed.

## Golden record (`005-add-a-clamp-min`)

| Step | Result |
|---|---|
| Issue | [sandbox#9](https://github.com/nmarchand73/factory-sandbox/issues/9) |
| Driver | `factory/bin/crew-golden 005-add-a-clamp-min` |
| Agents | intake → spec-writer → builder → reviewer-code → approver |
| Gate | PASS |
| Reviews | code: PASS |
| Decision | APPROVE → `job merge` → **merged** |
| PR | https://github.com/nmarchand73/factory-sandbox/pull/10 |

## Live smoke (human)

```bash
export PATH="/tmp/kirocrew-venv/bin:$PATH"   # or your kirocrew install
export KIROCREW_HOME="$HOME/.kiro/crew-ai-factory"
export KIROCREW_PORT=5477
kirocrew gateway --port 5477 --approval reads --no-crons   # leave running
# other terminal, factory repo:
factory/bin/crew-smoke
factory/bin/crew-session run --agent factory-intake --job demo --cwd "$PWD" --prompt '…'
factory/bin/crew-dry-run
```

## Headless wait note

`kirocrew chat --headless` can leave its PID alive after writing `status: done`.
`crew-session wait` harvests on that stdout JSON (and SIGTERM the orphan), not only on process death.
