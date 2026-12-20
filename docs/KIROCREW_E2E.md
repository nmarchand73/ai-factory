# E2E gates (KiroCrew)

| Gate | How | Pass |
|---|---|---|
| Unit | `python3 -m unittest tests/test_*.py` + `kiro-agents generate --check` + `crew-policy-smoke` | CI on `main` |
| Eval shadow | Prepare + execute under mock/crew | mock + live `intake/clear-small` via `eval execute` |
| Live adapter | Gateway up + `crew-smoke` / `crew-session run` | proven (`kirocrew-lite` + stage agents; USD stamped when present) |
| Multistage dry-run | `factory/bin/crew-dry-run` | proven (intake→spec→builder) |
| Golden job | `crew-golden` through gate + PR | **PASS** `005-add-a-clamp-min` → [PR #10](https://github.com/nmarchand73/factory-sandbox/pull/10) |
| Tool policy | `crew-policy-smoke` + `crew-policy-live-probe` | static smoke + live `DENIED:` (no `execute_bash`) |
| Drain | `drain --plan` / `--once --kick --dry-run` | plan errors=0; dry-run kick path OK |
| Evolve | Protected agents blocked; apply refreshes `.kiro/agents` | unit-tested |

Default executor is `crew`. Rollback: `FACTORY_EXECUTOR=claude`.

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

## Live verify (Terminal)

Cursor’s agent shell may block `gh` and writes under `KIROCREW_HOME`. Prefer a normal Terminal:

```bash
factory/bin/unlock-live-e2e.command
# or step by step:
factory/bin/crew-smoke
factory/bin/crew-policy-live-probe
factory/bin/drain --plan
factory/bin/drain --once --kick --max 0 --dry-run
```

## Headless wait note

`kirocrew chat --headless` can leave its PID alive after writing `status: done`.
`crew-session wait` harvests on that stdout JSON (and SIGTERM the orphan), not only on process death.
