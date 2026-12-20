# NG AI Factory

**The AI software factory that gets better with every run, and only changes when you say so.**

Label a GitHub issue; stage agents spec, build, check and review it, then merge the PR or hand it to you with a clear
reason. A Claude Code session is the **orchestrator**; by default agents run on a [KiroCrew](https://github.com/kirodotdev/KiroCrew)
gateway (`FACTORY_EXECUTOR=crew`), or via the Claude Code Agent tool if you set `FACTORY_EXECUTOR=claude`. What sets it
apart is what happens next: after each run the factory **grades its own agents, finds where they fell short, and proposes
precise fixes to their prompts**. You approve or reject each one, it measures whether the fix worked, and you can roll any
of them back.

## It improves itself, under your control

![The improvement loop: run, measure, retrospective, you decide each change, new version](docs/img/evolution-loop.png)

It has already done this on its own prompts. After the first two real runs, the retrospective proposed these changes, you
approved them, and the next run measured the effect:

| Agent | Change | Measured on the next run |
|---|---|---|
| reviewer-ux | Check the page in a real browser instead of passing from the code | reliability 50 → 90 |
| reviewer-ux | Answer every checklist topic, or say N/A and why | checklist coverage 60 → 100 |
| spec-writer | One condition per requirement | atomic requirements 12.5 → 42.9 (+30 expected) |
| builder | No baseline C4 docs for a styling change the spec excludes (it cost a review round) | pending |
| spec-writer | No "and/or", "etc." or "should" in criteria | pending |
| reviewer-ui | Search the diff for raw colours and sizes | pending |

Each measurement rests on **one job**: read these as trends, not proof (the retrospective said so itself). The loop also
exposed graders that misjudged good work; we fixed those by hand, because the retrospective may never touch the grader, the
scripts or the config.

Why it is safe to let a factory edit itself: every change is one reviewed diff of an agent's prompt, nothing applies without
your approval, the previous version is kept, and the audit trail records who approved what and why.
See [EVOLUTION](docs/EVOLUTION.md).

![The evolution board: versions, scores before and after, audit trail](docs/img/evolution-board.png)

## How a job runs

![The pipeline: orchestrator and KiroCrew executor, then intake → spec → build → gate → parallel reviewers → approver](docs/img/pipeline.png)

| Step | Who | What it does |
|---|---|---|
| intake | agent (Opus) | decides if the issue is worth building and at what scope, rates risk and surfaces, or asks the author |
| spec | agent (Opus) | turns it into testable acceptance criteria |
| build | agent (Opus) | implements on a `factory/<job>` branch, opens the draft PR, documents the change (C4, ADR) |
| gate | script | runs the project's `checks.sh` on the commit in a clean worktree and environment, stores a JUnit report per level, checks fail-to-pass, flaky tests and diff coverage when the target reports them; a failure goes back to the builder, no reviewer runs |
| review | agents, in parallel | code always; UX and UI for visible changes; security for sensitive ones, or when the diff touches sensitive code |
| approve | agent (Opus) | merges the PR, or escalates it to you with the reason |

### The agents

Generated from `.claude/agents/` by `docs/diagrams/generate.py`.

<!-- gen:agents -->
| Agent | Step | Model | When | What it does |
|---|---|---|---|---|
| `intake` | intake | opus | Always, first | Decides if the issue is worth building and at what scope, rates risk and surfaces, or asks the author |
| `spec-writer` | spec | opus | Every accepted issue | Turns the scope into testable acceptance criteria |
| `builder` | build | opus | Every round | Implements on a factory/&lt;job&gt; branch, opens the draft PR, documents the change (C4, ADR) |
| `reviewer-code` | review | low haiku · medium sonnet · high sonnet | Always | Correctness, simplicity, repo conventions, weakened tests |
| `reviewer-ux` | review | sonnet | UI surface | Uses the page: flows, states, copy, accessibility |
| `reviewer-ui` | review | haiku | UI surface | Visual consistency with the app's design |
| `reviewer-security` | review | opus | Security surface, or a diff that triggers it | Traces untrusted input to sinks, secrets, dependencies |
| `approver` | approve | opus | Every review passed | Merges the PR, or escalates it to you with the reason |
| `retrospective` | after the run | opus | When a cycle closes | Proposes changes to the agents; you approve each one |
| `eval-judge` | evals | sonnet | /factory eval | Scores the eval cases that rules cannot check |
<!-- /gen:agents -->

A job gets at most `max_rounds` build rounds. Two real jobs on a static site cost $1.84 (9 min) and $3.09 (16 min, two
review rounds), in API-equivalent terms.

## Quick start

```bash
# Crew gateway (default executor) — once per machine / day
export KIROCREW_HOME="$HOME/.kiro/crew-ai-factory" KIROCREW_PORT=5477
kirocrew gateway --port 5477 --approval reads --no-crons   # leave running
factory/bin/crew-session doctor                            # must report ok

factory/bin/target add my-project owner/repo      # clone, labels, checks.sh and notes.md to complete
$EDITOR targets/my-project/checks.sh targets/my-project/notes.md
factory/bin/target check my-project               # must end with "target is ready"
gh issue edit 12 --repo owner/repo --add-label factory
claude                                            # fresh session at the root of THIS repo
> /factory run my-project#12                      # or /factory run for every queue
```

Set `FACTORY_EXECUTOR=claude` to skip Crew and spawn agents with the Claude Code Agent tool. Dual dashboards: factory
jobs/PRs at `factory/dashboard.html`; live agent turns at `http://localhost:5477` (`kirocrew token`).

The factory lives in its own repo and works on projects from the outside (a local clone and one git worktree per job), so
one factory serves any number of repos and they only receive PRs.

## What's inside

**Every agent is measured.** Each agent has a confidence score (0-100) from a *process* metric (how it works) and an *output*
metric (how good its work is), with criteria written for its own job: an intake is judged on reading the code before
deciding, a security reviewer on tracing input to sinks, an approver on re-reading the evidence. Evidence comes from live
jobs and from 27 replayable eval cases (a situation, a repo and a branch, run in a scratch folder and checked by rules, then
by an `eval-judge` agent for what rules cannot check). Few samples pull a score toward neutral, so a new agent shows as
*provisional*. `factory/bin/eval report` prints the scores. See [EVALS](docs/EVALS.md).

![Agent confidence on the dashboard](docs/img/agents-confidence.png)

**A health board with numbers, not impressions.** `factory/bin/metrics` turns the job files, scores and evolution history
into KPIs, each with a target and a status (good, watch, bad): merged per week, lead time, first-pass yield, rounds,
autonomy, escalations, cost per merged job, stuck jobs, the weakest agent, and whether the improvement loop delivers. It
costs no tokens. `factory/bin/metrics show` prints it; `/factory health` explains it. See [HEALTH](docs/HEALTH.md).

![The factory health board](docs/img/factory-health.png)

**The project ends up documented.** The builder keeps C4 diagrams (levels 1 to 3, as Mermaid in `docs/architecture/`) and an
ADR in `docs/adr/` for each significant decision (a new dependency, a module boundary). A change inside an existing
component leaves the diagrams alone. The spec asks for them, the code reviewer blocks a branch that lacks them, and the
evals score them.

![C4 diagrams written by the builder](docs/img/c4-diagrams.png)

**Security looks at the code, not only at the issue.** The security reviewer traces untrusted input to sinks and is scored on
findings that give the vector, a fix and ideally a CWE id. Intake routes it from the issue text (auth, input reaching
queries or HTML, secrets, payments); after the gate, `route --diff` also adds it when the diff touches a sensitive path or
adds a risky line (`innerHTML`, `eval(`, a CDN script, a secret), whatever intake rated.

**Honest costs.** Under Claude transcripts, tokens are priced per model (`prices_usd_per_mtok`). Under Crew, `job sync`
sums `crew_sessions[].cost_usd` from session `turn_stats` (never invent costs if missing). Orchestrator-session tokens are
shared between jobs running at the time and not billed while a job waits on a person. `factory/bin/job summary` splits
costs per project, step and agent. Run `/factory run` in a fresh session.

**A dashboard to run it from.** One swimlane per project, most recently active first, GitHub links on every card (open the PR
to merge, open the issue to answer), a count of what needs you, optional notifications, and archived projects tucked away.

![The dashboard](docs/img/dashboard-swimlanes.png)

**Safer plumbing.** `factory/bin/job` is the only writer of job state and refuses illegal moves, every `gh` call names its
repo, a cycle can't be closed twice or while a job is still running, and a shared headless-browser helper
(`factory/bin/browse`) replaces one script per agent.

## What it adds over the original

NG AI Factory is a fork of ZazenCodes' [software factory v2](https://github.com/zazencodes/zazencodes-season-3/tree/main/src/software-factory-claude-code-v2)
(GPLv3, see [origin](docs/ORIGIN.md)), which provides the pipeline and the agents. Added here: the factory runs on several
projects from outside them instead of being copied into each; per-agent confidence scores, eval cases and an eval judge;
the health board; the retrospective and the approved, versioned, measured self-improvement loop; application
documentation by the builder; diff-based security routing; per-agent and per-project costs; project archiving; a
dashboard with GitHub links; an interactive bilingual manual; [KiroCrew](docs/KIROCREW.md) as the default executor
(policy, drain, backup/health) with dual dashboards. The full list is in [ORIGIN](docs/ORIGIN.md).

## What to expect, honestly

This is early software with a short track record: a handful of real jobs on small projects, more than 170 tests and 40 eval
cases, but not months of production use.

- **Scores are provisional.** With few jobs behind them, confidence scores lean on eval cases and shift as evidence arrives.
  Some graders were wrong (we fixed several after the first retrospective): treat a score as a signal to look, not a verdict.
- **A green gate means `checks.sh` passed** on the committed code, and, where the target writes JUnit and LCOV reports,
  that a new test fails without the change, no test is flaky over 3 runs and the added lines are covered (`gate.*` in
  `config.json`). A branch that changes existing tests or check
  scripts (`gate.guarded_paths`) is not merged by the factory: a person merges it (the reason is in `merge-refusal.md`; the
  approver's `decision.md` is kept). A new test can still be weak, and there
  is no lint, integration or browser step unless your `checks.sh` has one and the target lists it in `required_levels`. The gate is not a sandbox.
- **Jobs on the same repo meet only at merge.** Merges are done one at a time per repo, each gated on a base that has the
  earlier ones, but reviewers read a branch without them. The lock covers this machine only.
- **`drain --kick` is a shorter pipeline** (`crew-golden`): no correction loop and no evolution cycle.
- **The security reviewer has run on one real job** (a user-typed expression parser, no finding) **and 15 eval cases**: 10 planted
  flaws, 5 safe changes. It caught every flaw and passed every safe change, but the cases are small and obvious: a clever
  vulnerability is not proven caught.
- **It is not a replacement for review.** The approver merges only when everything passes and nothing sensitive is touched;
  protected paths and anything it doubts go to you.
- **Costs are estimates** (Claude price table and/or Crew `cost_usd`), not an invoice.
- **It needs a GitHub repo, the `gh` CLI, Claude Code, a `checks.sh` per project, and (by default) a KiroCrew gateway** with
  Claude ACP. The factory is only as safe as those checks.
- **It builds and opens PRs; it never deploys.**

## Commands

Everything is run from the repo root. Scripts print their usage with no argument or `--help`.
`<job>` is a job id (`004-dark-mode`), `<project>#<issue>` or a bare issue number when there is one project.

### In a Claude Code session: `/factory`

| | |
|---|---|
| `/factory run` | build every queued issue of every project, `concurrency` at a time; resumes stopped jobs |
| `/factory run <project>` | the same, for one project |
| `/factory run <project>#<n>` | build one issue now |
| `/factory <anything>` | talk to the factory: ask about a job, give feedback on an escalated one, file a feature |
| `/factory health` | KPIs: speed, quality, cost, vitality, stuck jobs |
| `/factory scores` | the confidence score of every agent |
| `/factory eval [<agent> [<case>]]` | replay eval cases and score them (costs tokens) |
| `/factory retro [<cycle>]` | run the retrospective of a cycle and review its plan, change by change |
| `/factory evolve [rollback <skill> <version>]` | evolution status; restore an earlier version of a skill |

### Jobs and the pipeline (`factory/bin/`)

| | |
|---|---|
| `job queue [<project>]` | what `/factory run` would do with each labeled issue |
| `job create <project> <issue>` | open a job for a `factory` issue; prints its id |
| `job advance <job> <stage>` | move a job to a stage, or refuse and say why |
| `job merge <job>` | after APPROVE: sync with the base, gate again, merge the PR (never merges unreviewed commits or changed tests) |
| `job feedback <job>` | send an escalated job back to the builder, your words on stdin |
| `job reject <job>` | close a `needs-info` or `needs-human` job, your reason on stdin |
| `job agents <job> <json>` · `job sync <job>` | record the routed agents (used by `route`) · refresh reviews, gate and cost from the job's files |
| `job summary [<job>...]` | jobs with PR, cost and time; cost per project, step and agent |
| `route <job> [--diff]` | pick reviewers from risk and surfaces; `--diff` adds the security reviewer from the code |
| `gate <job>` · `gate <job> --merge` | run the project's `checks.sh` on the commit: JUnit by level, fail-to-pass, flaky, diff coverage, guarded tests; writes `round-N/checks.md` (or `merge-checks.md`) |
| `gate --hook` | the builder's stop hook: run the checks once on its last commit |
| `executor [--target <p>\|--job <job>] [--json]` | which executor (`crew` or `claude`) a job uses, after kill switch, pin and canary |
| `browse <url> [--mode text\|summary\|html\|shot] [--viewport WxH] [--out FILE] [--wait S] [--eval JS]` | read-only headless Chrome for the agents, when `agent-browser` is missing |

### Projects

| | |
|---|---|
| `target list` | projects, their repo and state |
| `target add <name> <owner/repo> [--base B] [--merge merge\|squash\|rebase] [--protect GLOB ...]` | clone it, create the labels, scaffold `checks.sh` and `notes.md` |
| `target check <name>` | prove it is ready: `gh` access, push right, base branch, merge method, a clean worktree passing `checks.sh` |
| `target archive <name>` · `target unarchive <name>` | stop or resume building a project; its history stays |

### Evals, health, evolution

| | |
|---|---|
| `eval report [--json]` · `eval report --cycle <id> --json` | score every agent (writes `factory/evals/scores.json`) · the same over one cycle, writing nothing |
| `eval score <agent>` | one agent, metric by metric |
| `eval cases [<agent>]` | list the eval cases |
| `eval prepare <agent> <case> [--run ID]` · `eval execute <run-dir>` · `eval check <run-dir>` | build a scratch case, run it under Crew, score the result |
| `eval judge-prep --run-dir <dir>` · `--job <job> --agent <agent>` | the prompt for the eval-judge, on an eval run or on a real job |
| `eval docs` | the criteria as Markdown (`docs/EVALS.md`, never edited by hand) |
| `metrics write` · `metrics show` | compute `factory/metrics.json` · print the KPIs as text |
| `evolve init` | register every skill at its current version and detect manual edits |
| `evolve cycle start` · `cycle close [<id>]` · `cycle show [<id>]` | open, score and snapshot, or show a cycle |
| `evolve plan check <id>` · `plan show <id>` | validate and render the retrospective's plan, print it |
| `evolve decide <id> <change> approve\|reject [--reason T]` | decide one change; a rejection needs a reason |
| `evolve apply <id> <change>` | deploy an approved change as a new version of its skill |
| `evolve rollback <skill> <version> [--reason T]` | restore an earlier version as a new one |
| `evolve measure <id>` · `trace <skill>` · `status` · `board` | compare changes with their expected effect · every version of a skill · open cycle and proposals · regenerate the dashboard's board |
| `kiro-agents generate [--check]` · `kiro-agents map` | write (or check) `.kiro/agents/factory-*.json` from `.claude/agents/*.md` · print the field map |

### KiroCrew executor and queue drain

| | |
|---|---|
| `crew-session doctor` | check the Crew gateway |
| `crew-session run --agent <id> --job <job> ...` | start a stage agent, wait for it and stamp the job |
| `crew-session start` · `wait <id>` · `status <id>` · `stamp` | the same, one step at a time |
| `crew-golden <job>` | the short pipeline under Crew: intake to merge, no correction loop or evolution cycle |
| `crew-dry-run [<id>]` · `crew-smoke` | intake, spec-writer and builder only (no gate or PR) · a PONG round-trip |
| `crew-health` · `crew-health --notify` | gateway, stuck jobs, disk and cost-cap report (exit 0 ok, 1 warn, 2 fail); optional Slack |
| `crew-backup backup [--out DIR] [--full]` · `crew-backup restore <archive> [--dry-run]` | back up or restore `jobs`, `evolution`, config and the Crew home |
| `crew-policy-smoke [--json]` | deny/allow checks of `factory/crew-policy.json` |
| `crew-policy-live-probe` | live check that intake cannot run `execute_bash` (run in a Terminal) |
| `drain --plan [--target <p>]` | JSON plan of what a drain would do |
| `drain --once [--create] [--kick] [--max N] [--target <p>]` | create jobs and start stage runners; `--max 0` means `concurrency` |
| `drain-claude-kick.example` | template for `FACTORY_DRAIN_CLAUDE_CMD`, the hook `drain --kick` uses with the claude executor |
| `unlock-live-e2e.command` | Terminal one-shot: `gh`, doctor, policy probe, drain |
| `scale-lifecycle prep\|create\|wire\|issues\|status\|links\|serve\|serve-stop\|demo\|pull\|decom\|up` | the multi-project scale test ([KIROCREW_SCALE.md](docs/KIROCREW_SCALE.md)) |

### Dashboards

| | Start | Open | Shows |
|---|---|---|---|
| Factory | `cd factory && python3 -m http.server 8000 --bind 127.0.0.1` | <http://localhost:8000/dashboard.html> | jobs and PRs per project, agent confidence, evolution board, factory health. Reads files under `factory/` only; works with either executor, no gateway needed. |
| Crew | `kirocrew gateway --port 5477 --approval reads --no-crons` | <http://localhost:5477> (sign-in with `kirocrew token`) | live agent turns. Only with `FACTORY_EXECUTOR=crew`; see [KIROCREW.md](docs/KIROCREW.md). |

`--bind 127.0.0.1` keeps the factory dashboard reachable from this machine only. Stop it with Ctrl-C.

## Documentation

- **[Manual](docs/manuel-factory.html)** (English and French, interactive), or
  [view it in the browser](https://htmlpreview.github.io/?https://github.com/nmarchand73/ai-factory/blob/main/docs/manuel-factory.html)
- [Agent evals and confidence](docs/EVALS.md) · [Self-improvement](docs/EVOLUTION.md) · [Health KPIs](docs/HEALTH.md)
- [KiroCrew](docs/KIROCREW.md) · [runbook](docs/KIROCREW_RUNBOOK.md) · [e2e gates](docs/KIROCREW_E2E.md) ·
  [scale lifecycle test](docs/KIROCREW_SCALE.md) (`factory/bin/scale-lifecycle`)
  (default `FACTORY_EXECUTOR=crew`; policy + drain shipped)
- [AGENTS.md](AGENTS.md): rules for working on the factory itself · [CHANGELOG](CHANGELOG.md)

## Configuration and tests

`factory/config.json`: `concurrency`, `max_rounds`, reviewer models per risk and per surface, projects under `targets`,
prices for the cost report. Agent models are the `model:` line of `.claude/agents/*.md`; restart the session after editing one.

Executor: `FACTORY_EXECUTOR=crew|claude` (default **crew**). Crew costs come from session `turn_stats.cost_usd` when
present — see [KIROCREW.md](docs/KIROCREW.md). Do not invent costs. Copy `factory/crew.env.example` → `factory/crew.env`
for local pins/env.

```bash
python3 -m unittest tests/test_factory.py tests/test_eval.py tests/test_evolve.py tests/test_metrics.py tests/test_target.py tests/test_crew_session.py tests/test_kiro_agents.py tests/test_executor.py tests/test_crew_ops.py tests/test_drain.py tests/test_docs.py
factory/bin/kiro-agents generate --check
factory/bin/crew-policy-smoke
# live (Terminal, gateway up): factory/bin/unlock-live-e2e.command
```

## Layout

```
.claude/skills/factory, .claude/agents    the orchestrator and the stage agents
.kiro/agents/factory-*.json               Crew agent specs (generated; evolve refreshes)
factory/                                  config, pins, crew-policy, bin/, dashboard, systemd/
evals/                                    eval cases, fixtures, judge rubrics, baselines/
targets/<name>/checks.sh, notes.md        per-project checks and guidance
docs/                                     manual, EVALS, EVOLUTION, HEALTH, KIROCREW*, screenshots
```