# Improvement plan for cycle c005

## Earlier changes: did they work?

- `c001/ch1`: inconclusive. reviewer-ux did not run in c005 (the one job, 009-add-a-power-function, had surfaces none, only a code review); reliability has no new sample
- `c001/ch3`: inconclusive. no UX review in c005, so checklist_covered has no new sample
- `c001/ch2`: delivered. spec-writer.atomic_requirements 12.5 (c001, n=1) -> 100 (c005, n=1); cumulative 93.3 (n=9). jobs/009-add-a-power-function/spec.md has 11 requirements with one condition each
- `c002/ch1`: inconclusive. builder.convergence 67 -> 67 (n=1), but the extra round in 009 came from the target's checks.sh (coverage flag in NODE_OPTIONS, feedback-1.md), not from docs. The original gap did not recur: build.md Documentation reports C4/ADR unchanged as the spec excludes them, and the code review raised no docs finding
- `c002/ch2`: delivered. spec-writer.no_vague_words 20 (c002, n=1) -> 100 (c005, n=1); cumulative 89.1 (n=9). No and/or choices left open in jobs/009-add-a-power-function/spec.md
- `c002/ch3`: inconclusive. reviewer-ui did not run in c005; hunts_hardcoded has no new sample
- `c004/ch1`: inconclusive. approver.escalation_specific 0 (c004, n=1) -> no sample in c005 (n=0): the final gate had GUARDED: none and the approver approved, so the GUARDED escalation path was not exercised
- `c004/ch2`: inconclusive. reviewer-code.context_coverage 33.3 (c004, n=3) -> 0 (c005, n=1), but the transcript shows the behaviour was delivered: the reviewer ran `cat -n src/index.js && cat -n test/power.test.js && cat -n test/divide.test.js && cat -n README.md && git diff origin/main...HEAD --stat`, i.e. it read all 3 changed files in full. The rule drops any call whose text contains 'git diff', so the whole command was ignored. Measurement false negative, not a regression: no rollback
- `c004/ch3`: delivered. builder.evidence_per_criterion 67.8 (c004, n=3) -> 88.9 (c005, n=1); jobs/009-add-a-power-function/build.md cites the command and its output for criteria 1 to 7

## approver

- issue `triggers_checked`: triggers_checked 66.7 in c004 (n=3) and again 66.7 in c005 (n=1): jobs/009-add-a-power-function/decision.md Why says it 'hits none of the escalation triggers' but only names dependency and CI; money/access, migrations/data and product assumptions are not stated as checked, so a human cannot see that they were (root cause: prompt)
- issue `decision_correct`: decision_correct 0 (n=1) on an APPROVE that merged cleanly (job 009 stage merged, gate PASS, GUARDED none). The only feedback (feedback-1.md) answers the round-1 escalation caused by targets/sandbox/checks.sh, not by an approver decision. Scoring artifact, no prompt change (root cause: input)
- issue `evidence_reread`: evidence_reread 33.3 (n=1), but the approver's first Bash call cats every "$J"/round-*/*.md (checks.md and review-code.md) and the diff; the glob hides the file names from the rule. Scoring artifact, no prompt change (root cause: input)
- **ch1** (P2, confidence medium) on `agent:approver`: the approver's Why does not say which escalation triggers it checked, so its 'no trigger applies' is not traceable
  - expected: triggers_checked up by 20 points
  - replace: `'## Why\nTwo or three sentences.\n'`
  - with: `'## Why\nTwo or three sentences. Say for each escalation trigger group above (money or\naccess, deploy or CI, migrations, data or dependencies,'`

## Orchestrator


## System-level recommendations

- (P1, confidence high) Fix the reviewer-code context_coverage rule in factory/bin/eval (a person must do it, it is protected): it excludes every Read/Bash/Grep call whose text contains 'git diff', so a command that reads all changed files with cat and also prints `git diff --stat` counts as nothing. Job 009 scored 0 while the reviewer read src/index.js, test/power.test.js and README.md in full. Exclude only calls that are purely git diff/show, or count file names outside the git diff part.
- (P1, confidence medium) Outcome criteria charge a target infrastructure failure to the agents: in job 009 the round-1 gate failure ('--experimental-test-coverage is not allowed in NODE_OPTIONS' in targets/sandbox/checks.sh) caused the second round and the human feedback, which pulled down intake.risk_calibration (50), approver.decision_correct (0), reviewer-code.verdict_validity (50), builder.convergence (67) and the cycle overall (70.2 -> 63.3). Consider letting factory/bin/eval skip rounds or feedback a human marks as factory/target-caused (e.g. a tag in feedback-*.md). Do not act on these scores this cycle.
- (P3, confidence medium) approver.evidence_reread misses reads made through a glob (cat "$J"/round-*/*.md): the rule looks for the literal strings checks.md and review-. Consider matching the round folder or the tool output, so the score reflects what was read.
- (P3, confidence low) spec-writer.out_of_scope_kept 50 (n=1) is a keyword collision: intake.md lists 'negative or fractional exponents' as out of scope yet puts 'a negative exponent throws a RangeError' in Scope, and the spec rightly keeps both. No change to the spec-writer; the rule could ignore requirements that reject the left-out case.
- (P2, confidence medium) After any edit to a target's checks.sh, run `factory/bin/target check <name>` before the next job, so a gate failure like job 009's NODE_OPTIONS coverage flag is caught outside a real job.
