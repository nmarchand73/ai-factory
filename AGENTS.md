# AI Factory (hub)

This repo holds the factory, not the projects' code: projects are declared in `factory/config.json`
(`targets`) and cloned into `targets/<name>/repo`. The agents and the skill (`.claude/`) are shared by every target.

## Rules
- `factory/bin/job` is the only writer of `factory/jobs/<id>/job.json`; never edit it by hand.
  Exception for Crew stamps: `factory/bin/crew-session stamp` may append `crew_session_id` /
  `crew_agent_id` / `crew_sessions[]` only — no stage changes.
- `job merge` merges only the commit that passed the gate before review (`reviewed_commit` in `job.json`; `synced_commit` is
  that commit with the base merged in), one merge at a time per repo. Any orchestrator runs `route <job> --diff` before reviews.
- `factory/bin/crew-session` is the **sole Crew API** (start/wait/status/doctor/stamp). The skill never
  embeds raw Crew RPC. Agent prompts for Crew live in `.kiro/agents/factory-*.json`; regenerate with
  `factory/bin/kiro-agents generate`. Only `evolve apply` (and that generator) write those JSON files.
- Resolve executor with `factory/bin/executor --job <id>` (default `crew`). Kill: `FACTORY_EXECUTOR_KILL=1`. Canary / per-target: see `docs/KIROCREW.md`.
- Every `gh` call in the code names its repo (`--repo`); don't add any that depends on the working directory.
- Never edit `targets/*/repo` or `workspaces/` by hand: only the scripts touch them.
- A target's checks live in `targets/<name>/checks.sh` (non-interactive, never rewrites files). The gate runs it in a fresh
  worktree of the commit with a clean environment and an empty HOME (`gate.pass_env` adds variables), so it installs what it
  needs; it may write JUnit files into `$FACTORY_JUNIT_DIR` (the file name is the level: `unit`, `lint`, `e2e`, ...) and LCOV into
  `$FACTORY_COVERAGE_DIR`; it gets no stdin and must not change tracked files. `checks.md` also reports `FAIL_TO_PASS`, `FLAKY`,
  `COVERAGE` and `LEVELS` (settings: `gate.*`, overridable per target). A change to `gate.guarded_paths` (plus the target's
  `guarded_paths`) is listed as `GUARDED` and `job merge` hands the job to a person. Every refusal by `job merge` goes in
  `merge-refusal.md` (posted on the PR): `decision.md` is the approver's and the script never rewrites it.
- The dashboard only reads files under `factory/`: `config.json`, `jobs/<id>/job.json` and its round files, and
  `jobs/_orchestration.json`, `evals/scores.json`, `evolution/board.json` and `metrics.json`. A new field in `job.json` is written by `factory/bin/job` and read by `factory/dashboard.html`.
- Costs come from Claude Code's transcripts (`cost_breakdown` in `factory/bin/job`); a model without a price in
  `config.json` is left out of the cost with a warning, it must never stop a job. Under `FACTORY_EXECUTOR=crew`,
  cost may be **degraded** (no fake parity) — see `docs/KIROCREW.md`.

- What each agent is judged on lives in `evals/criteria.json` (criteria, weights, sources); `docs/EVALS.md` is generated from it (`factory/bin/eval docs > docs/EVALS.md`). A change to an agent's assignment or output format must update the criteria, `format_checks` and the rules in `factory/bin/eval`, and the eval cases in `evals/`.
- An eval case runs in `factory/evals/runs/` (gitignored), never in a real job.
- `factory/bin/metrics` is the only writer of `factory/metrics.json` (gitignored, recomputed from the jobs, the scores and the
  evolution board; `job`, `eval report` and `evolve board` refresh it). A new KPI goes in `compute()`, with a default target in
  `DEFAULTS`, a definition in the dashboard's `KPI` table and a test in `tests/test_metrics.py`. `job.json` keeps a `history` of
  stage changes (written by `factory/bin/job`): lead time and waits come from it.
- The builder documents the application it changes: C4 diagrams levels 1 to 3 in `docs/architecture/` and ADRs in `docs/adr/`
  of the target repo, reported in a `## Documentation` section of build.md. The spec-writer requires them, the code reviewer
  checks them, and the criteria `c4_*`, `adr_*`, `docs_*` in `evals/criteria.json` score them. A change to that convention
  updates the three agent prompts, those rules in `factory/bin/eval`, the `mini-lib` fixture and the cases.
- `factory/bin/evolve` is the only writer of `factory/evolution/` (committed: registry, versions, cycles, audit trail). A skill, an
  agent or a target's `notes.md` changes only through `evolve apply` after `evolve decide ... approve` for that change; never edit
  a skill's active file to "fix" a plan, never approve for the user. `eval-judge`, `retrospective`, `factory/bin/*`,
  `evals/criteria.json` and `factory/config.json` are protected: the retrospective may not change them. A new field in the plan
  format updates `shape_errors` in `evolve`, the retrospective's criteria and its eval cases.

## Validation
`python3 -m unittest tests/test_factory.py tests/test_eval.py tests/test_evolve.py tests/test_metrics.py tests/test_target.py tests/test_crew_session.py tests/test_kiro_agents.py tests/test_executor.py tests/test_crew_ops.py tests/test_drain.py tests/test_docs.py` (fake `gh`, local git repos, synthetic transcripts, Crew mock transport).
`factory/bin/kiro-agents generate --check` keeps `.kiro/agents` in parity with `.claude/agents`.

## Definition of Done doc
A change is done only when all that applies holds:
1. The pipeline diagram (the `<svg>` of the manual's simulator, which `docs/img/pipeline.png` is rendered from) and the other sources in `docs/diagrams/*.mmd` show any new agent, loop or return path, and `docs/diagrams/render.sh` has been run.
2. `docs/diagrams/generate.py` has been run (agent tables, criteria tables); never edit a `gen:` block by hand. A new agent gets an entry in `docs/diagrams/agents.json`, a new criterion string one in `criteria.fr.json`.
3. README (stages, limitations), this file (commands, ownership, rules) and `docs/manuel-factory.html` in English and French are updated; the manual says what a green gate guarantees.
4. `docs/EVALS.md` is regenerated with `factory/bin/eval docs`.
5. Dashboard or KPI changes update `docs/HEALTH.md` and the screenshots, or `CHANGELOG.md` marks them "to regenerate". Executor or Crew changes update `docs/KIROCREW*.md`; evolution changes update `docs/EVOLUTION.md`, "Limits" included.
6. `CHANGELOG.md` says what changes, why and the remaining risk.
7. `tests/test_docs.py` passes.

## Commands
`/factory run [<target>]`, `/factory run <target>#<n>`, `/factory eval [<agent>|all] [<case>]`, `/factory scores`, `/factory retro [<cycle>]`, `/factory evolve [rollback <skill> <version>]`, `/factory health`, `/factory <free text>`.
Add a project: `factory/bin/target add <name> <owner/repo>`, then `factory/bin/target check <name>`.
