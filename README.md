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

This is early software with a short track record: a handful of real jobs on small projects, more than 150 tests and 27 eval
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
- **The security reviewer has not yet run on a real job.** It is routed and tested, but the jobs so far were cosmetic.
- **It is not a replacement for review.** The approver merges only when everything passes and nothing sensitive is touched;
  protected paths and anything it doubts go to you.
- **Costs are estimates** (Claude price table and/or Crew `cost_usd`), not an invoice.
- **It needs a GitHub repo, the `gh` CLI, Claude Code, a `checks.sh` per project, and (by default) a KiroCrew gateway** with
  Claude ACP. The factory is only as safe as those checks.
- **It builds and opens PRs; it never deploys.**

## Commands

| | |
|---|---|
| `/factory run [<project>[#<n>]]` | build the queued issues, `concurrency` at a time |
| `/factory health` · `scores` | KPIs and agent confidence |
| `/factory eval [<agent>]` | replay an agent's eval cases and score them |
| `/factory retro` · `evolve` | improvement plan, approved change by change; roll back a skill version |
| `factory/bin/target archive <name>` | stop building a project and hide it on the dashboard |
| `factory/bin/job summary` | jobs and their cost per project, step and agent |
| `factory/bin/crew-session doctor` · `run` | Crew gateway check and one-shot stage agent (start+wait+stamp) |
| `factory/bin/crew-golden <job-id>` | sandbox golden path under Crew through gate → merge |
| `factory/bin/crew-health` · `--notify` | gateway / stuck jobs / disk / cost-cap alerts (optional Slack) |
| `factory/bin/crew-backup` | backup / restore `jobs`, `evolution`, Crew home (caches excluded) |
| `factory/bin/crew-policy-smoke` | deny/allow checks for `factory/crew-policy.json` |
| `factory/bin/crew-policy-live-probe` | live intake deny of `execute_bash` (run in Terminal) |
| `factory/bin/drain --plan` · `--once` | queue drain / thin Conductor (`job.json` sole ledger) |
| `factory/bin/unlock-live-e2e.command` | Terminal one-shot: gh + doctor + policy probe + drain |

Factory dashboard: `cd factory && python3 -m http.server`, then <http://localhost:8000/dashboard.html>.  
Crew dashboard: <http://localhost:5477> (sign-in via `kirocrew token`).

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