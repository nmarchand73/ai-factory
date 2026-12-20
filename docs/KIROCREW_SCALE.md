# Scale lifecycle — follow along

Do this alone, top to bottom. Tick each box when that step’s **You should see** matches. Automation: `factory/bin/scale-lifecycle`. Deep Crew/ops docs: [KIROCREW.md](KIROCREW.md) · [KIROCREW_RUNBOOK.md](KIROCREW_RUNBOOK.md). Credible product brief (CTO home + issue plan): [Credible CTO eng dashboard](../reports/Credible%20CTO%20eng%20dashboard.md).

**Time:** ~1–3 hours wall clock (most time is waiting on agents).  
**Rule:** run every shell command in **Terminal.app**, not Cursor’s agent terminal.

Set this once (edit if your clone path differs):

```bash
export FACTORY_ROOT="$(git rev-parse --show-toplevel)"   # run this from inside your clone
cd "$FACTORY_ROOT"
export KIROCREW_HOME="$HOME/.kiro/crew-ai-factory"
export KIROCREW_PORT=5477
export FACTORY_CREW_TRANSPORT=http
export FACTORY_CREW_FORCE_HEADLESS=1
export FACTORY_CREW_APPROVAL_MODE=trust
export PATH="/tmp/kirocrew-venv/bin:/opt/homebrew/bin:$PATH"
```

### Progress

- [ ] 0 Prerequisites  
- [ ] 1 Gateway + prep (T0)  
- [ ] 2 Create repos (T1)  
- [ ] 3 Wire targets (T2)  
- [ ] 4 Open issues (T3)  
- [ ] 5 Open **apps** + Crew + Factory UIs  
- [ ] 6 Kick the factory (T4)  
- [ ] 7 Show Crew UI (T4b)  
- [ ] 8 Show Factory UI (T4c)  
- [ ] 9 Refresh apps after merge (product beats)  
- [ ] 10 Improve agents (T4d) — optional but recommended  
- [ ] 11 Scorecard (T5)  
- [ ] 12 Decom (T6) — stops apps too

### What you are proving

Three products, three **factory paths**, one shared spine:

`issue → intake → route → spec → build → local gate → reviewers → PR`

| Path | Repo | Intake `SURFACES` (only `ui` / `security` / `none`) | Reviewers you must see | After merge |
|---|---|---|---|---|
| **A** | `cto-reliability` | `none` | `(code)` only — from **risk**, not a surface | **Studio 3D** :8876 → modèle chargé | `(code)` only — from **risk**, not a surface | **Le Distributeur** :8876 → café |
| **B** | `cto-threatwatch` | `security` only (not `ui`) | `(code, security)` — surface and/or `route --diff` + `security_paths` | **Boutique** → avis XSS OK | `(code, security)` — surface and/or `route --diff` + `security_paths` | **Livre d’or** → Tranquille |
| **C** | `cto-kanban` | `ui` | `(code, ux, ui)` — surface `ui` adds **both** ux and ui | **Todos** : urgents visibles | `(code, ux, ui)` — surface `ui` adds **both** ux and ui | **Week-end** : À trancher |

There is **no** intake surface named `code` or `ux`. Claiming those in `intake.md` makes `factory/bin/route` fail.

Budget: **≤3** `factory` issues per product. Prefer shipping on issue **#1**.

---

## Step 0 — Prerequisites

You need: `gh` logged in, Node ≥ 20, `kirocrew` on PATH, `rsync`, this factory repo cloned, Claude available for `/factory run`.

```bash
gh api user -q .login          # your GitHub login
which kirocrew && which node && which rsync
df -h .                        # keep free disk ≫ 10%
```

**You should see:** your GitHub username printed; `kirocrew`, `node`, and `rsync` paths.  
**If stuck:** `gh auth login` / `gh auth refresh -h github.com`. Install Crew per [KIROCREW.md](KIROCREW.md).

- [ ] Step 0 done

---

## Step 1 — Start the gateway + prep (T0)

**Terminal A** (leave open for the whole run):

```bash
cd "$FACTORY_ROOT"
# env exports from the top of this guide
kirocrew gateway --port 5477 --approval reads --no-crons
```

`--approval reads` is the **gateway** profile (may prompt in the Crew UI for write tools).  
`FACTORY_CREW_APPROVAL_MODE=trust` (exported above) applies to **headless** `crew-session` starts — a different layer. During the live show, still click Approve in the UI if Crew asks.

**Terminal B** (your main follow-along terminal):

```bash
cd "$FACTORY_ROOT"
# same env exports
factory/bin/scale-lifecycle prep
```

**You should see:** lines like `PASS  gateway on 5477`, `PASS  crew-session doctor`, `PASS  prep (T0)`.  
**If stuck:** gateway not up → finish Terminal A first. Doctor fail → `factory/bin/unlock-live-e2e.command`.

- [ ] Step 1 done

---

## Step 2 — Create the three repos (T1)

Creates GitHub repos **and** local working clones **outside** the factory tree (same idea as real targets — the factory does not own product code in-tree):

`…/Dev/factory-scale-demos/<cto-reliability|cto-threatwatch|cto-kanban>/`

Default = sibling of the `AI Factory` folder (the three CTO demo products). Override: `SCALE_REPOS_DIR=/some/path`.

```bash
factory/bin/scale-lifecycle create
```

Idempotent: safe to re-run. To force-rewrite scaffolds: `SCALE_FORCE_SCAFFOLD=1 factory/bin/scale-lifecycle create`.

**You should see:** `scale repos folder: …/factory-scale-demos`, `PASS  scaffold pushed` (or skip), `PASS  npm test` ×3, then `PASS  create (T1)`.  
**Check:** clones under `factory-scale-demos/`; GitHub `main` has the scaffold.  
**If stuck:** `gh` Forbidden → Terminal + re-auth. Empty repo → create must push first commit before `wire`.

- [ ] Step 2 done

---

## Step 3 — Wire factory targets (T2)

```bash
factory/bin/scale-lifecycle wire
```

**You should see:** `PASS  target check` ×3 and `PASS  wire (T2)`.  
**If stuck:** `target add` “already exists” is OK on re-run. After a previous decom, you may need `target unarchive <name>` or remove the archived entry from `factory/config.json` then re-`wire`.

- [ ] Step 3 done

---

## Step 4 — Open one factory issue per product (T3)

```bash
factory/bin/scale-lifecycle issues
# or all of 1–4 at once next time: factory/bin/scale-lifecycle up
factory/bin/scale-lifecycle status
factory/bin/scale-lifecycle links          # print GitHub issue + PR URLs
# factory/bin/scale-lifecycle links --open # also open Issues + Pulls tabs in the browser
```

**You should see:** three factory issues listed with **https://github.com/…/issues/N** links; filtered Issues/PRs URLs per repo; `PASS  issues (T3)`.  
**Bookmark / keep open:**

| Repo | Issues (label `factory`) | Pull requests |
|---|---|---|
| reliability | https://github.com/nmarchand73/cto-reliability/issues?q=is%3Aissue+label%3Afactory | https://github.com/nmarchand73/cto-reliability/pulls |
| threatwatch | https://github.com/nmarchand73/cto-threatwatch/issues?q=is%3Aissue+label%3Afactory | https://github.com/nmarchand73/cto-threatwatch/pulls |
| kanban | https://github.com/nmarchand73/cto-kanban/issues?q=is%3Aissue+label%3Afactory | https://github.com/nmarchand73/cto-kanban/pulls |

(`SCALE_OWNER` changes the owner in those URLs — prefer `links` output for the live list.)

**If stuck:** `BUDGET EXHAUSTED` → that repo already has 3 factory issues; close extras or use another owner. Queue empty later → wait ~1 min for GitHub label index.

- [ ] Step 4 done

---

## Step 5 — Show the **apps** + Crew + Factory UIs (keep them up)

You should have **five** surfaces visible while the scale run happens:

| Surface | URL / command | What you show |
|---|---|---|
| **A Reliability** | `factory/bin/scale-lifecycle demo` | Flake Fighter http://127.0.0.1:8876 (+ CLI demo) |
| **B Threatwatch** | http://127.0.0.1:8875 | Don't Feed the DOM → BLOCKED |
| **C Kanban** | http://127.0.0.1:8877 | Ship Board — Blocked on you + vibe meters |
| **Crew** | http://localhost:5477 | Execution / sessions |
| **Factory** | http://localhost:8000/dashboard.html | Jobs / paths / cost |

### 5.1 Start the CTO demo apps

Serves from `../factory-scale-demos/` (created in Step 2):

```bash
cd "$FACTORY_ROOT"
factory/bin/scale-lifecycle serve     # starts the three HTTP servers + opens browsers
factory/bin/scale-lifecycle demo      # A: npm test + node demo.mjs in the terminal
```

1. [ ] Browser tab **Threatwatch** — click **Feed it the cursed paste** (scaffold already BLOCKED; after merge it should stay BLOCKED).  
2. [ ] Browser tab **Kanban** — see four columns; **Needs me** pulses.  
3. [ ] Flake Fighter / demo shows 503s (auto-retry after the reliability PR lands).  

Stop later with `factory/bin/scale-lifecycle serve-stop` (also runs on decom).

### 5.2 Crew + Factory control UIs

```bash
kirocrew token --port 5477
open "http://localhost:5477"
```

```bash
cd "$FACTORY_ROOT/factory" && python3 -m http.server 8000
open "http://localhost:8000/dashboard.html"
```

**You should see:** **two** browser tabs/windows — Threatwatch **and** Kanban — plus A demo in the terminal; then Crew + Factory.  
`serve` now waits until http://127.0.0.1:8875, :8876 and :8877 all respond, then opens Threatwatch first and Kanban a second later.

**If stuck:**
- Only Kanban visible → check the tab bar, or open http://127.0.0.1:8875/ manually; re-run `serve` (it prints both URLs).  
- `Threatwatch failed to respond` / port busy → `serve-stop`, then `lsof -nP -iTCP:8875 -sTCP:LISTEN` and `kill -9 <pid>`, then `serve` again.  
- Missing clone → finish Step 2. Token expired → re-run `kirocrew token`.

- [ ] Step 5 done

---

## Step 6 — Kick the parallel run (T4)

Optional side ticker:

```bash
cd "$FACTORY_ROOT"
watch -n 20 'factory/bin/job queue; echo ---; factory/bin/crew-health'
```

Start work (pick one):

```bash
# Recommended
cd "$FACTORY_ROOT" && claude
# then type:
/factory run
```

```bash
# Or drain Conductor (creates jobs + kicks factory/bin/crew-golden per job —
# a SHORTER pipeline than /factory: no diff-based security review, no correction loop, no evolution cycle)
factory/bin/drain --plan
factory/bin/drain --once --create --kick --max 0 --dry-run
factory/bin/drain --once --create --kick --max 0
# re-run --once until queue idle; a second overlapping drain exits 3 (lock)
```

Prefer **`/factory run`** if you also want Step 10 (`/factory retro`) in the same mental model. `crew-golden` still exercises paths A/B/C under Crew.

**Watch GitHub while it runs** (issues → PR draft → ready → merge):

```bash
# Re-run anytime — prints issue URLs, PR URLs, and factory job → pr_url
watch -n 30 'factory/bin/scale-lifecycle links'
# or open the three Issues + Pulls tabs once:
factory/bin/scale-lifecycle links --open
```

**You should see:** up to **3** jobs active (`job queue` may show `hold` for extras); Factory UI cards moving Intake → Spec → Build → Review; Crew sessions appearing; **PRs appear** under each repo’s Pulls (often draft first).  
**Wait here** until all three have PRs **merged** (or needs-human — resolve or note it).  
**If stuck:** `hold` with concurrency 3 = expected. Gate fail → job drawer → `checks.log`. No PR yet → still in build; re-check `links`.

- [ ] Step 6 done (wave #1 finished or intentionally paused)

---

## Step 7 — Follow along: **KiroCrew UI** (T4b)

**Goal:** prove *execution* lives in Crew (not the Factory dashboard). You will open the Crew UI, find sessions for the three scale jobs, and check tools + cost.

**When:** during Step 6 (jobs running) **or** right after they finish — don’t wait for Step 9.

### 7.1 Open Crew (2 minutes)

```bash
# Token expires often — run this every time the UI asks to log in
kirocrew token --port 5477
open "http://localhost:5477"
```

1. [ ] Browser shows the KiroCrew dashboard (not a connection error).  
2. [ ] If prompted, paste/use the token from the CLI.  
3. [ ] Confirm you are on the **factory** Crew home (`KIROCREW_HOME=…/crew-ai-factory`), not some other project.

**If the page won’t load:** gateway isn’t running → go back to Step 1 (Terminal A).  
**If login loops:** re-run `kirocrew token --port 5477` and refresh.

### 7.2 Find the scale sessions

In Crew, open the **Sessions** (or chat/history) list.

You are looking for recent sessions whose agent names look like factory roles, for example:

| Agent name contains… | Role |
|---|---|
| `factory-intake` or `intake` | Intake |
| `builder` | Builder |
| `factory-reviewer-code` / `reviewer-code` | Code review |
| `factory-reviewer-security` / `reviewer-security` | **Path B only** |
| `factory-reviewer-ux` / `reviewer-ux` | **Path C** |
| `factory-reviewer-ui` / `reviewer-ui` | **Path C** |

Helper in Terminal B (map jobs → targets while you click):

```bash
cd "$FACTORY_ROOT"
factory/bin/job queue
factory/bin/job summary
# Note the three job ids / targets: cto-reliability, cto-threatwatch, cto-kanban
```

1. [ ] You see **several** sessions from this run (often more than 3 — intake + builder + reviewers).  
2. [ ] You can identify at least one session tied to **cto-reliability** (Path A).  
3. [ ] Same for **cto-threatwatch** (Path B) and **cto-kanban** (Path C).  

**Tip:** match by time (just now) + agent name. If the UI shows a job id / cwd / prompt snippet, use that. If unsure, keep `job summary` open and compare timestamps.

### 7.3 Prove the three paths (the important part)

Do these **three** checks. Tick only when you actually saw it.

**Path A — reliability (code only)**

1. [ ] Open a **`factory-reviewer-code`** (or builder) session from the reliability job.  
2. [ ] Confirm you do **not** see `factory-reviewer-security` / `factory-reviewer-ux` / `factory-reviewer-ui` for that same job.  
3. [ ] Write down: “A = code only.”

**Path B — threatwatch (security)**

1. [ ] Wait until that job is in **review** (Factory UI or `job summary`).  
2. [ ] Find **`factory-reviewer-security`**. It appears when intake set `SURFACES: security` **or** when `route --diff` hits `security_paths` / XSS-ish patterns.  
3. [ ] Write down: “B = code + **security**.”

**Path C — kanban (ux / ui)**

1. [ ] Confirm intake used surface **`ui`** (Factory job drawer → `intake.md` → `SURFACES:`).  
2. [ ] Find **`factory-reviewer-ux`** and/or **`factory-reviewer-ui`** (both come from surface `ui`).  
3. [ ] Write down: “C = code + **ux/ui**.”

**Pass for 7.3:** you have all three notes (A / B / C).  
**If B has no security session yet:** still in build/gate — wait for review; or open Factory drawer and check reviewers.  
**If C has no ux/ui:** intake missed `SURFACES: ui` — fix via needs-info / human, or note as path fail (do not invent surface names).

### 7.4 One tool call (proof agents actually work here)

1. [ ] Inside **any** active or finished scale session, open the turn/transcript view.  
2. [ ] Find at least one **tool** line (file read/write, bash, `gh`, etc.).  
3. [ ] If the UI asks you to **Approve** a tool (approval mode `reads`), click Approve once so the run can continue.  

**You should see:** a concrete tool name + result, not only chat text.  
**Remember:** the **gate** (`npm test`) still runs in the **factory**, not as a Crew “gate agent.”

### 7.5 Usage and cost

In Crew UI:

1. [ ] Open a **finished** session.  
2. [ ] Look for turn stats / tokens / **cost** / `$` if the UI shows them.  

Then **always** confirm in the terminal (source of truth for the factory ledger):

```bash
cd "$FACTORY_ROOT"
factory/bin/job summary
factory/bin/crew-health
```

1. [ ] `job summary` shows per-job cost **or** `cost_degraded: true` (missing Crew cost is OK — call it out, don’t invent $).  
2. [ ] `crew-health` is not failing while the gateway is up.

### 7.6 Step 7 pass / fail

**PASS Step 7** when all are true:

- [ ] Crew UI opened and logged in  
- [ ] Path A = code-only (no security/ux session for that job)  
- [ ] Path B = security reviewer session seen  
- [ ] Path C = ux and/or ui reviewer session seen  
- [ ] At least one tool call inspected  
- [ ] Cost checked in UI **and/or** `job summary` (`$` or `cost_degraded`)

**FAIL / retry:** can’t find security on B → job not in review yet; wait and refresh Sessions. UI empty → wrong `KIROCREW_HOME` or gateway down.

- [ ] Step 7 done

---

## Step 8 — Follow along: **Factory UI** (T4c)

**Goal:** prove *control* (stages, reviewers, gate log, cost rollup) on the factory dashboard.

Refresh data first:

```bash
cd "$FACTORY_ROOT"
factory/bin/metrics write
open "http://localhost:8000/dashboard.html"   # hard-refresh the tab
```

In the Factory dashboard tab:

1. [ ] **Health** strip loads (throughput / lead time / cost / stuck, etc.)  
2. [ ] **Agent confidence** expanded — note scores before Step 10  
3. [ ] **Lanes** show the three jobs (Intake → Spec → Build → Review → …)  
4. [ ] Review badges diverge: A=`code` · B=`code`+`sec` · C=`code`+`ux`+`ui`  
5. [ ] Click Path **B** card → drawer → open `checks.log` and a security review file if present  
6. [ ] Click Path **A** → agents/reviewers list has **code** only (no security/ux/ui)  
7. [ ] Click Path **C** → `intake.md` shows `SURFACES:` including **`ui`**  
8. [ ] Cost on a job card / drawer / footer (or degraded — same honesty rule as Step 7)  
9. [ ] Drawer **PR / issue** links open the right GitHub pages (or run `scale-lifecycle links` and click `pr_url`)

**Pass when:** badges diverged on screen, you opened at least one drawer, and C’s intake surface is `ui` (or you recorded a path fail).

- [ ] Step 8 done

---

## Step 9 — Refresh & **show the apps** after PRs merge

Pull merged code into `factory-scale-demos`, restart servers, show the finished products (same tabs as Step 5):

```bash
cd "$FACTORY_ROOT"
factory/bin/scale-lifecycle pull          # git pull in each local demo clone
factory/bin/scale-lifecycle serve         # restart the three HTTP servers + reopen browsers
factory/bin/scale-lifecycle demo          # A: 503→200 with retryWithBackoff
factory/bin/scale-lifecycle links         # confirm issues closed / PRs MERGED on GitHub
```

Walk the three apps again:

1. [ ] **A** — :8876 or demo: failures then `200 OK` for `@acme/sdk`.  
2. [ ] **B** — http://127.0.0.1:8875 → cursed paste → **BLOCKED**.  
3. [ ] **C** — http://127.0.0.1:8877 → **Needs me** pulses + **Review now**.  
4. [ ] Factory UI cards in **Done** with PR links.  
5. [ ] `links` shows each scale PR as **MERGED** (and issue closed or closing).

**You should see:** all three product beats on the running apps (not only GitHub).  
**If stuck:** pull failed → check remotes; demo not wired → fixup issue #2 after Step 10 (narrow AC only).

- [ ] Step 9 done

---

## Step 10 — Improve agents between issues (T4d)

Skip only if you are time-boxing to a single wave.

**Important:** `evolve plan check` needs `plan.json`. That file is written by the **retrospective** agent, not by `cycle close` alone. Prefer the orchestrator:

```bash
cd "$FACTORY_ROOT"
claude
# In a *new* Claude session (not the long /factory run session), type:
/factory retro
```

`/factory retro` will: close the cycle if needed → spawn `retrospective` → `plan check` → ask you to approve/reject each change.

If you already have a cycle id and `plan.json`:

```bash
CYCLE=$(ls -1 factory/evolution/cycles | tail -1)   # e.g. c001 — confirm with: evolve status
factory/bin/evolve plan show "$CYCLE"
factory/bin/evolve status
# factory/bin/evolve decide "$CYCLE" <change-id> approve
# factory/bin/evolve apply "$CYCLE" <change-id>
factory/bin/kiro-agents generate --check   # needed after agent:* applies
factory/bin/eval report
factory/bin/evolve board
factory/bin/evolve cycle start             # stamp #2/#3 jobs on the new versions
```

Hard-refresh Factory UI → **Evolution board** + **Agent confidence**.

Optional second wave (counts toward budget of 3):

```bash
# Body example: factory/scale/issues/fixup-reliability.md
# New title, e.g. "Scale fixup #2: reliability demo/gate"
# gh issue create … then /factory run again; compare job.json skill_versions vs wave #1
```

**Pass when:** plan reviewed on screen; board refreshed; either applied versions on #2 **or** honest “no gaps / no changes”.  
**If stuck:** `plan check` fails with missing plan → you skipped retrospective; run `/factory retro`.

- [ ] Step 10 done (or explicitly skipped)

---

## Step 11 — Scorecard (T5)

```bash
cd "$FACTORY_ROOT"
factory/bin/metrics write
factory/bin/job summary
factory/bin/metrics show
factory/bin/evolve board
factory/bin/crew-backup backup
factory/bin/scale-lifecycle status
factory/bin/crew-health
```

Tick what you actually verified:

- [ ] T5-paths — reviewer sets diverged  
- [ ] T5-A — `demo` 200 OK · ≤3 issues  
- [ ] T5-B — app :8875 Fire Blocked · security reviewed · ≤3 issues  
- [ ] T5-C — app :8877 Needs me · ux/ui · ≤3 issues  
- [ ] T5-apps — Step 5 + 9: apps were running and shown live  
- [ ] T5-evolve — Step 10 done or skipped with note  
- [ ] T5-crew-ui — Step 7  
- [ ] T5-factory-ui — Step 8  
- [ ] T5-cost — `$` or `cost_degraded`  
- [ ] T5-ops — `crew-health` ok  

Optional drills (same day):

```bash
# 1) stop gateway → factory/bin/crew-health should fail → restart gateway
# 2) Kill switch resolves to claude:
FACTORY_EXECUTOR_KILL=1 factory/bin/executor --json
#    expect: "executor": "claude", "reason": "kill_switch"
# 3) Cost cap: FACTORY_CREW_COST_CAP_USD=0.01 on the next crew-session start → refuse at/over cap
# 4) Two overlapping drains → second exits 3 (lock busy):
#    terminal1: factory/bin/drain --once --create --kick --max 0
#    terminal2: same → exit code 3
```

- [ ] Step 11 done

---

## Step 12 — Decommission (T6)

Full green lifecycle **deletes** the three GitHub repos. Keep demos with `SCALE_KEEP_REPOS=1`.

```bash
cd "$FACTORY_ROOT"
factory/bin/scale-lifecycle decom
# or: SCALE_KEEP_REPOS=1 factory/bin/scale-lifecycle decom
factory/bin/scale-lifecycle status
```

Refresh Factory UI — A/B/C should not be active build targets.

**You should see:** `PASS  decom (T6)`; GitHub gone (unless keep); **local** `factory-scale-demos/<name>` removed (unless keep); targets `archived`.  
**Next run:** `scale-lifecycle up` recreates GitHub + fresh clones under `../factory-scale-demos/`. If target still “exists” archived, `unarchive` after recreate or remove the key from `config.json`.

- [ ] Step 12 done — **lifecycle complete**

---

## Cheat sheet

| Command | When |
|---|---|
| `scale-lifecycle up` | First-time or clean T0–T3 |
| `scale-lifecycle serve` | Start Threatwatch + Kanban + open browsers |
| `scale-lifecycle demo` | Run Flake Fighter CLI twin |
| `scale-lifecycle serve-stop` | Stop demo HTTP servers |
| `scale-lifecycle pull` | After merge — refresh local demos |
| `scale-lifecycle links` | Print GitHub issue + PR URLs (+ job `pr_url`) |
| `scale-lifecycle links --open` | Same + open Issues/Pulls tabs in browser |
| `scale-lifecycle status` | Anytime |
| `scale-lifecycle decom` | End (T6) — stops apps too |
| `SCALE_FORCE_SCAFFOLD=1 … create` | Reset scaffold files on GitHub |
| `SCALE_KEEP_REPOS=1 … decom` | Teardown without deleting GitHub / local clones |
| `SCALE_REPOS_DIR=/path` | Override demo clone folder (default `../factory-scale-demos`) |
| `SCALE_OWNER=myuser …` | Non-default GitHub owner |

| UI / app | URL |
|---|---|
| Don't Feed the DOM (B) | http://127.0.0.1:8875 |
| Kanban (C) | http://127.0.0.1:8877 |
| Reliability (A) | `scale-lifecycle demo` (CLI) |
| Crew | http://localhost:5477 |
| Factory | http://localhost:8000/dashboard.html |

Files you edit (not this guide’s paste blocks):

```
factory/bin/scale-lifecycle
../factory-scale-demos/<repo>/       # CTO demo clones OUTSIDE factory; removed on decom
factory/scale/scaffolds/<repo>/      # templates only (inside factory)
factory/scale/issues/*.md
factory/scale/targets/*
```

---

## Troubleshooting

| Symptom | What to do |
|---|---|
| `gh` Forbidden | Stay in Terminal.app; `gh auth refresh -h github.com` |
| Prep: gateway fail | Start `kirocrew gateway --port 5477 --approval reads --no-crons` |
| Queue empty after issues | Wait ~1 min; `factory/bin/job queue` |
| Cursor / KIROCREW_HOME errors | Don’t use agent shell; `unlock-live-e2e.command` |
| Want to abort mid-run | Finish or cancel jobs; still run **Step 12** so repos don’t linger |
| Re-enter after decom | `up` again; fix archived targets if `wire` complains |
