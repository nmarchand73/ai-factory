# Improvement plan for cycle c004

## Earlier changes: did they work?

- `c001/ch1`: inconclusive. No job in c004 had a UX review (reviewer-ux absent from scores; all three jobs were sandbox library changes), so reviewer-ux.reliability has no new sample since 50 (n=1, c001).
- `c001/ch3`: inconclusive. No UX review in c004: reviewer-ux.checklist_covered has no sample after 60 (n=1, c001).
- `c001/ch2`: delivered. spec-writer.atomic_requirements 12.5 (n=1, c001) -> 90.4 (n=3, c004). Specs 006/007/008 number one condition per requirement (e.g. 007 Requirements 6-8, 008 Requirements 3-6). Caveat: c004 jobs are simpler library changes than the djset UI job of c001.
- `c002/ch1`: delivered. builder.convergence 67 (n=1, c002) -> 100 (n=2, c004); first_gate 100 (n=3). In all three jobs the spec's Out of scope excluded C4/ADR and the builder created none and said so in build.md (## Documentation); no review sent a job back for docs (avg_rounds 1.0). Side effect: builder.c4_complete 0 (n=1) scores the absent diagrams, see system.
- `c002/ch2`: delivered. spec-writer.no_vague_words 20 (n=1, c002) -> 100 (n=3, c004); no 'and/or' in specs 006/007/008 Requirements or Acceptance criteria.
- `c002/ch3`: inconclusive. No UI review in c004 (sandbox has no interface), so reviewer-ui.hunts_hardcoded has no sample after 50 (n=1, c002).

## approver

- issue `escalation_specific`: escalation_specific 0 (n=1), triggers_checked 66.7, criteria_mapped 66.7, reply 66.7 (n=3). Job 007: round-1/checks.md already said 'GUARDED: test/index.test.js' and spec.md Assumptions predicted it, yet the approver approved; job merge then refused and overwrote decision.md with a generic script message ('The branch changes the tests or check scripts that judge it'), so the human got no specific ask and the approver's own decision was lost. approver.md lists no GUARDED trigger. (root cause: prompt)
- **ch1** (P1, confidence medium) on `agent:approver`: the approver approves a job whose gate report lists GUARDED files, so job merge escalates it with a generic message instead of a specific ask
  - expected: escalation_specific up by 50 points
  - replace: `'- rests on a spec Assumption that is really a product or business decision, such\n  as pricing, public copy about the business, or what is fr'`
  - with: `'- rests on a spec Assumption that is really a product or business decision, such\n  as pricing, public copy about the business, or what is fr'`

## reviewer-code

- issue `context_coverage`: context_coverage 33.3 (n=3): the prompt makes full-file reads optional ('Read the changed files in full where the diff isn't enough'), and the reviewer (haiku) reviews from git diff; e.g. jobs/007 and 006 change README.md and test files that the review only discusses from the diff. (root cause: prompt)
- **ch2** (P2, confidence medium) on `agent:reviewer-code`: the code reviewer reads the diff only, not the changed files in full
  - expected: context_coverage up by 30 points
  - replace: `"   Read the changed files in full where the diff isn't enough."`
  - with: `'   Then read every changed file in full (`git diff --name-only <base>...HEAD`\n   lists them), not only its hunks: bugs often sit in the code'`

## builder

- issue `evidence_per_criterion`: evidence_per_criterion 67.8 (n=3): jobs/007-add-a-modulo-function/build.md Acceptance criteria 6, 7, 10, 12 and 15 restate the criterion with no command or output, and 008 uses 'same test.' for several; 006 gives a command and its output for each. (root cause: prompt)
- issue `c4_complete`: c4_complete 0 (n=1): the sandbox repo has no docs/architecture and the specs' Out of scope excluded C4/ADR, which the builder followed as c002/ch1 asks. Not a builder fault; see system. (root cause: input)
- **ch3** (P3, confidence medium) on `agent:builder`: some acceptance criteria in build.md are checked off with no evidence, just restated
  - expected: evidence_per_criterion up by 15 points
  - replace: `'command you ran and its result, or what the page showed.'`
  - with: `'command you ran and its result, or what the page showed. Each criterion gets its\nown evidence, file-content criteria included (the `grep` or'`

## Orchestrator


## System-level recommendations

- (P2, confidence medium) Job 007's escalation (escalation_rate 0.333) was expected: the issue required tests in the guarded test/index.test.js. The human feedback is the generic job merge text, not a complaint. Do not treat that escalation as an agent failure. Because job merge overwrites decision.md, the approver's scores for 007 (reply, criteria_mapped, triggers_checked) were computed on script text. A person should decide whether job merge should write its message to a separate file and keep the approver's decision.md. That change is in factory/bin, which the retrospective may not touch.
- (P2, confidence medium) spec-writer.docs_in_spec 0 (n=2) and builder.c4_complete 0 (n=1) score jobs where the spec deliberately excluded C4/ADR: one pure function inside an existing module in a repo with no docs, as the builder and reviewer prompts and c002/ch1 allow. The docs_in_spec rule seems to fire on structural words like 'module', 'component' or 'tokenizer and parser'. c4_complete scores a repo with no diagrams even when docs are out of scope. A person should check these rules in factory/bin/eval against specs 007 and 008 before any prompt is changed for them.
- (P3, confidence low) spec-writer.out_of_scope_kept 50.8 (n=3): the specs list intake's left-out items under Out of scope, and some Requirements restate them as rejections. Examples: 008 Req 6 and 16 reject exponent notation and '%', which the security surface needs. 007 Req 4 says 'does not check or convert types', which cannot be tested. Watch one more cycle. If untestable negative requirements recur, add a spec-writer line: put non-behaviour under Out of scope, not under Requirements.
- (P3, confidence low) reviewer-security.secrets_deps_checked 0 (n=1): the job 008 review says 'package.json is unchanged. No secrets were committed' with no recorded search. The prompt already lists Secrets and Dependencies. Re-check with more samples before changing it.
- (P3, confidence low) intake.risk_calibration 50 (n=3): 007 was rated low and then escalated because of a guarded path the issue required, and 008 was rated medium and finished in 1 round. This is too few samples, and the 007 case is about guarded paths, not risk. No change now.
