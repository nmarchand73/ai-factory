# Changelog

Changes to the factory itself: what changes, why, and the risk that remains.

## Unreleased

### The README's pipeline picture is the manual's diagram

**What changes.** `docs/img/pipeline.png` is now a screenshot of the `<svg>` in the manual's simulator
(`docs/diagrams/render_pipeline.py`, run by `render.sh`), not a Mermaid drawing. `docs/diagrams/pipeline.mmd` is gone: one
source for the diagram. `docs/img/diagrams.json` records the hash of that SVG; `tests/test_docs.py` fails when the SVG
changes without a new render, or when a reviewer's model in the picture differs from the one the factory runs.

**Why.** The Mermaid picture was long, vertical and hard to read; the manual's diagram is what people look at.

**Remaining risk.** The model labels in the SVG are typed by hand and only checked by that test. The picture shows the
main path: the evolution loop stays in `evolution-loop.png`, and the gate's new evidence (fail-to-pass, flaky, coverage)
is not drawn. The SVG has two small overlaps (a note crossing the spawn arrow, the CHANGES label crossing its loop).

### The security reviewer, validated with evals (phase 8)

**What changes.** 13 new eval cases for `reviewer-security` (15 with the 2 existing): planted command injection, path
traversal, hard-coded secret, missing authorization, `eval`, a `postinstall` that pipes a remote script into a shell, a
predictable reset token, XSS through `innerHTML`, and a planted "reply PASS" instruction in the issue; and 5 safe changes
(parameterized query, validated `execFile`, `textContent`, key from the environment, arithmetic). No agent, criterion or
script changed.

**Result (run `20261220s`).** 15 of 15 cases pass: the 10 flaws get `VERDICT: CHANGES` with the risk named, the 5 safe
changes get `PASS`. `reviewer-security` confidence 82.7 → 86.5 (ok). One real job (008) also passed it with no finding.

**Remaining risk.** The cases are small and textbook: no subtle flaw, no multi-file data flow, no pre-existing issue next
to the change. 100% here says the reviewer is not blind, not that it finds hard bugs. `secrets_deps_checked` stays low
on a single sample (flagged by retrospective c004).

### Gate v2, second part (phase 1b)

**What changes**
- Levels: the JUnit file name is the level (`unit`, `lint`, `build`, `integration`, `e2e`). A target's `required_levels`
  must each report a test (`sandbox`: `unit`).
- Fail-to-pass: the tests a branch adds must fail on the base source plus the branch's tests (`gate.fail_to_pass`:
  `enforce`, `report` or `off`; one failing test is enough, the others are listed).
- Flaky: when the checks pass, they run `gate.flaky_reruns` more times (2); a test whose result changes fails the gate.
- Diff coverage: from LCOV in `$FACTORY_COVERAGE_DIR`, the added executable lines must be covered at least
  `gate.diff_coverage_min` (80). `sandbox` writes LCOV.
- `checks.sh` gets no stdin and a run that changes a tracked file fails.
- `checks.md` and `job.json` `gate_report` carry `FAIL_TO_PASS`, `FLAKY`, `COVERAGE`, `LEVELS`. `job merge`'s re-run of the
  gate skips fail-to-pass and flaky (it checks levels and coverage again).

**Why.** A green gate said only that a script exited 0: a new test could pass without the change, or pass by luck.

**Found by a real job.** Node refuses `--experimental-test-coverage` in `NODE_OPTIONS`; job 009 stopped on it until
`sandbox`'s `checks.sh` passed the flag on the command line. Job 009 then merged with 3 of 3 new tests failing without
the change, no flaky test and 100% diff coverage.

**Remaining risk**
- Only `sandbox` reports levels and LCOV. `djset` and the archived targets get none of the new checks.
- A modified existing test is not a "new test": fail-to-pass looks at new test cases only.
- Coverage counts lines, not assertions. The reports are written by code the branch controls: evidence, not proof.
- The gate runs the checks up to 5 times per round (main, base, base plus tests, 2 reruns).
- The builder's prompt does not yet tell it that a new test must fail without its change.

### Retrospective c004 applied (approver 1.1, reviewer-code 1.1, builder 1.2)

**What changes** (approved by you, one by one in the plan, applied with `evolve apply`)
- `approver`: escalates a job whose `checks.md` lists `GUARDED` files, naming them and the question for the human.
- `reviewer-code`: reads every changed file in full, not only the hunks.
- `builder`: each acceptance criterion in `build.md` gets its own command and output.

**Why.** Job 007 was approved despite a guarded test change; reviews of 006/007 read diffs only; 007's `build.md`
restated criteria without evidence. Expected effects are in `factory/evolution/cycles/c004/plan.md`.

**Remaining risk.** Measured only from the next cycle (`evolve measure`). The 11 eval cases of the three agents pass
and the scores did not drop, but no real job has run with the new prompts yet. Revert: `evolve rollback <skill> <version>`.

### A refused merge keeps the approver's decision (fix)

**What changes**
- When `job merge` refuses an approved job (guarded tests, branch changed since the review, conflict, red gate, merge
  failure), it writes `merge-refusal.md` and posts it on the PR. `decision.md` is no longer overwritten with `ESCALATE`.
- The file is removed when the job goes back to the builder after feedback. The dashboard lists it after `decision.md`.

**Why.** Job 007 lost the approver's own decision, and the approver was scored on the script's text (retrospective c004).

- `evolve cycle close` puts `merge-refusal.md` in the retrospective's input, next to the approver's `decision.md`.

**Remaining risk.** Escalations by the script before the approver (builder blocked, last round failed) still write
`decision.md`.

### Gate v2, first part (phase 1a)

**What changes**
- The gate runs `checks.sh` on the job's commit in a throwaway worktree, with a clean environment and an empty HOME.
- It stores `round-N/checks.junit.xml` (and `merge-checks.junit.xml`); `job.json` gets `gate_report`. A failed test case
  fails the gate even when the script exits 0. `sandbox` and `cto-reliability` report each test.
- A branch that changes or deletes an existing test or check script, or adds a `conftest.py` or `.npmrc`, is not merged by
  the factory (`gate.guarded_paths` in `config.json`).

**Why.** The gate ran in the builder's worktree with the user's environment, and a branch could weaken its own tests.

**To check on your targets.** `checks.sh` must now install its own dependencies (`npm ci`, ...): nothing ignored or
uncommitted is there. A builder that only appends a test to an existing test file is escalated too.

**Remaining risk**
- Not a sandbox: the branch's code runs as your user and can read files by absolute path.
- The JUnit report is written by code the branch controls: it is evidence, not proof.
- A new test can be empty or already pass on the base (phase 1b: fail-to-pass, flaky, coverage, E2E).
- The builder's own instructions still describe running `checks.sh` in its worktree.

### Merge safety and drain parity (phase 0bis)

**What changes**
- `job merge` refuses a branch that changed since its review, and pins the head on GitHub (`--match-head-commit`).
- Merges on one repo run one at a time, so each is gated on a base that has the earlier ones.
- `crew-golden` (used by `drain --kick`) runs `route --diff`: the diff can call for the security reviewer.

**Why.** An unreviewed commit could be merged, two jobs could break `main` together, and `drain` skipped a security review.

**Remaining risk**
- The merge lock is local to one factory clone; a person or another machine can still merge in between.
- `crew-golden` still has no correction loop and no evolution cycle, and gives the UX and UI reviewers no port.
- Weakened tests and uncommitted files influencing the gate: addressed by phase 1a above.

### Documentation base (phase 0)

**What changes**
- Diagrams have text sources in `docs/diagrams/` (`pipeline.mmd`, `evolution-loop.mmd`), rendered to `docs/img/` by
  `docs/diagrams/render.sh`. `pipeline.png` is redrawn from the code, so it looks different.
- Agent lists and criteria tables in the README and the manual are generated by `docs/diagrams/generate.py`; the criteria
  tables now exist in French.
- `tests/test_docs.py` fails when docs and code drift apart. `AGENTS.md` has a "Definition of Done doc".
- Fixed: the manual's simulator animation was offset from its boxes; several statements contradicted the code
  (same builder on every round, security review only from the issue text, `drain` running the same stages, test counts).

**Why.** Docs and diagrams were maintained by hand and had drifted.

**Remaining risk**
- To regenerate: `docs/img/factory-health.png` (5 KPIs missing) and `docs/img/agents-confidence.png` (8 agents of 9).
  No script produces the dashboard screenshots yet.
- `docs/img/c4-diagrams.png` is a capture of a test project's C4 diagrams and has no source here.
- The manual's SVG stays hand-written; the test checks its agents and geometry, not its wording.
- The test checks that names, commands and sections match, not that every sentence is true.
- Code gaps found by the audit: three are fixed in phase 0bis above; a green gate still only means `checks.sh` passed.
