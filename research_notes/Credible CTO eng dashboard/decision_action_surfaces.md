# Decision & Action Surfaces for a CTO "Needs Me" Queue

## What decisions typically require CTO (or Head of Eng) signature vs EM/TL?

### Takeaway
At mid-size SaaS (~40–120 eng), CTO/Head of Eng signature is reserved for irreversible or org-wide risk, spend, people, and cross-area conflict—not day-to-day technical choices, which belong with TLs/Navigators/EMs under explicit decision rights.

### Cited Findings
- Will Larson’s Navigators model (Carta, ~400 eng context): each business area has one Navigator accountable for technical decisions and strategy interpretation locally; a pair of Navigators resolves cross-area issues; CTO is the escalation only when Navigators (or Navigator + people manager) cannot resolve. — [Navigators | Irrational Exuberance](https://lethain.com/navigators/)
- Larson notes the common failure mode before Navigators: when two teams disagreed, it was “unclear how to resolve the issue short of escalating it to the CTO.” — [Navigators | Irrational Exuberance](https://lethain.com/navigators/)
- In Larson’s First Round interview, bottoms-up “teams pick tools until something escalates” vs CTO/chief architect top-down vs architecture committee are the three common models; he argues CTOs are “pretty inefficient” at holding enough context for every tech call, and committees optimize for acceptable not best decisions. — [First Round Review / Will Larson podcast](https://review.firstround.com/podcast/a-masterclass-in-engineering-leadership-from-carta-stripe-uber-and-calm-will-larson-cto-at-carta/)
- Charity Majors: “the real meaty decisions about technical delivery and excellence are more properly made by the engineers closest to them” because they support the consequences; managers should use hard power sparingly and push power back. — [On Engineers and Influence](https://charity.wtf/p/on-engineers-and-influence)
- Majors: managers set criteria, quality bar, alignment, and oversight; “Decision making should follow expertise — thus, engineers should be making the absolute majority of the decisions.” — [LinkedIn post / Charity Majors](https://www.linkedin.com/posts/charity-majors_if-youre-a-cto-what-do-you-do-to-make-sure-activity-7400784360741904384-2vSF)
- Majors: “Technical contributors should own and be accountable for technical strategy and decision-making, not managers.” — [If Management Isn’t A Promotion…](https://charity.wtf/p/if-management-isnt-a-promotion-then-engineering-isnt-a-demotion)
- Decision Velocity Framework (Art of CTO) two-axis grid for a ~50-eng org: Fast local → Tech lead (24–72h); Fast cross-team → Platform lead (5 business days); Slow local → Eng manager (2–3 weeks); Slow org → CTO and execs (4–8 weeks). Examples of Slow org: change cloud provider, data residency posture. — [Decision Velocity Framework](https://theartofcto.com/guides/decision-velocity-framework-cto-guide)
- Same source: escalation triggers examples include “customer data,” “annual cost over $50,000,” or “org wide migration.” — [Decision Velocity Framework](https://theartofcto.com/guides/decision-velocity-framework-cto-guide)
- DigitalDefynd illustrative decision-rights matrix (proposed, not industry-standard): Technical Direction/Standards → CTO within charter; Implementation Within Standards → delegated team owner; Staffing/Management → VP within approved resources; Priorities Within Approved Portfolio → named product executive; Incident Containment → designated IC; Exception to Internal Risk Policy → risk owner named in governance policy. — [CTO vs VP Engineering | DigitalDefynd](https://digitaldefynd.com/IQ/cto-vs-vp-engineering/)
- Fractional/scaleup decision-rights writeup: CTO unilateral for service boundaries, framework choice within standards, observability tooling under spend threshold; shared with founder/product/finance for major rewrite, new region, security control with cost impact, build vs buy, headcount; reserved to founder/exec for funding, pricing, SLA changes, hiring permanent eng leaders, material recurring spend. — [Artigence: fractional CTO decision rights](https://artigence.com.au/blog/define-decision-rights-fractional-cto)
- Bain RAPID: one Decider per decision; Agree roles sparingly (e.g. legal/regulatory); Recommend gathers inputs; Perform owns execution. — [Bain RAPID](https://www.bain.com/insights/rapid-decision-making/)
- Sourcegraph public handbook offer chain includes Department Head as a required approver (alongside People, Hiring Manager, FP&A, CEO)—so Head of Eng/CTO-equivalent is on the path for eng offers at a mid-size tech company. — [Sourcegraph: Extending an offer](https://raw.githubusercontent.com/sourcegraph/handbook/main/content/departments/people-talent/talent/process/extending_an_offer.md)
- GitLab handbook: after Total Rewards and FP&A, “department head, or VP, is the approval representative for the department”; R&D offers require a written Justification covering impact, flags, setup for success, and in-plan status. — [GitLab offer process](https://gitlab.com/gitlab-com/content-sites/handbook/-/blob/3779a063142d09a5fe5fc7731981585b5f89d066/content/handbook/hiring/talent-acquisition-framework/offer-process.md)
- Security exception practice: route to a leader with authority over the affected risk; escalate material exceptions to executive or legal review; high residual risk often needs CISO; critical residual needs CISO + executive sponsor. — [GreenHat: Exception and Risk Acceptance for SOC 2](https://greenhatsec.com/resources/soc-2-controls/exception-and-risk-acceptance); [SecPortal exception register template](https://secportal.io/tools/security-exception-register-template)
- CERG procedure distinguishes Security Exception (temporary control deviation) vs Risk Acceptance (live with residual risk); Critical residual requires CISO + Executive Sponsor. — [CERG Risk Register and Exception Process](https://cerg.nexus/docs/procedures-CERG-PRC-RM-001_Risk_Register_and_Exception_Process.html)

### Inferences
- For a startup-credible 40–120 eng org, CTO “signature” items cluster into six archetypes: (1) org-wide / hard-to-reverse tech posture, (2) spend above published threshold, (3) people offers/leveling exceptions and eng-leader hires, (4) material security/vendor risk acceptance, (5) unresolved cross-area Navigator/EM conflicts, (6) customer/board commitments that change SLA, roadmap, or risk posture.
- EM/TL should clear: team RFCs, reversible tooling, sprint tradeoffs inside capacity, IC hiring within band and plan, SEV2/SEV3 response as IC or SME, routine vendor picks under threshold, architecture ADRs that stay inside published standards.
- “Signature” in a demo seed should mean: a named decision with Approve / Reject / Defer+conditions actions—not “please review this PR.”

### Gaps
- No single public source publishes a universal dollar/headcount threshold matrix for 40–120 eng SaaS; published examples ($50k annual, A$5–15k tooling) are illustrative, not normative.
- Charity Majors’ writing strongly argues against managers owning technical decisions but does not publish a concrete CTO approval ladder for offers, budget, or risk acceptances.
- Exact split between CTO vs VP Eng when both roles exist varies by company; DigitalDefynd’s matrix is explicitly “proposed,” not observed industry data.


## How do companies model an “executive inbox” for eng (policy approvals, budget, risk accept, customer escalations)?

### Takeaway
Credible eng exec inboxes are decision queues with one named Decider, written brief, SLA, and expiry—not status feeds. Companies implement them as approval chains (Greenhouse/offer), exception registers (SOC2), incident stakeholder updates (PagerDuty), and weekly eng leadership working sessions (Larson)—not as a second Jira board of stories.

### Cited Findings
- Larson: the weekly engineering leadership meeting is “your core hub for operating the engineering organization… a working session for your leadership team to accomplish things together” (strategy disagreement, career ladder conflict, etc.), plus context-sharing across directs; attendees typically directs plus Recruiting/People/Finance partners. — [Meetings for an effective eng organization](https://lethain.com/eng-org-meetings/)
- Larson experimented with including senior engineers in that leadership meeting so they share the same discussions (except calibrated people topics). — [Should you include engineers in your leadership meetings?](https://lethain.com/should-include-eng-in-eng-leadership/)
- Part-time CTO / founder pattern: a 30-minute weekly decision meeting driven by a pre-collected list of open decisions; agenda slots for product tradeoffs, delivery risks, one hiring question; write down owner, date, and what you chose not to do. — [Oleg Sotnikov: Part-time CTO weekly decisions](https://oleg.is/blog/part-time-cto-weekly-decisions)
- Decision Velocity guidance: treat decision rights as a published product—decision log (decision, date, decider, link), default SLA (e.g. 5 business days for reversible cross-team; if SLA expires, proposer proceeds), and a one-page delegation map. Series A orgs that run on “ask the CTO” break around ~40 eng. — [Decision Velocity Framework](https://theartofcto.com/guides/decision-velocity-framework-cto-guide)
- GitLab TeamOps (cited via Art of CTO): documented workflows and a single source of truth drive decision speed; announcements link to an MR with the diff. — [Decision Velocity Framework](https://theartofcto.com/guides/decision-velocity-framework-cto-guide) citing GitLab
- Offer “inbox” pattern (Sourcegraph): multi-step Greenhouse approval chain—VP People → Hiring Manager → Department Head → VP Ops/FP&A → CEO—with no verbal commitment until fully approved. — [Sourcegraph handbook](https://raw.githubusercontent.com/sourcegraph/handbook/main/content/departments/people-talent/talent/process/extending_an_offer.md)
- Offer “inbox” pattern (GitLab): Total Rewards → FP&A → Department; Eng requires Justification answers before offer stage; backup approvers to avoid single-point OOOs. — [GitLab offer process](https://gitlab.com/gitlab-com/content-sites/handbook/-/blob/3779a063142d09a5fe5fc7731981585b5f89d066/content/handbook/hiring/talent-acquisition-framework/offer-process.md)
- Risk/exception inbox pattern: one exception register with commitment/scope, risk, compensating controls, owner, approver, expiration; risk-based approval levels; automated expiration reminders; escalate overdue remediation. — [GreenHat SOC 2 Exception and Risk Acceptance](https://greenhatsec.com/resources/soc-2-controls/exception-and-risk-acceptance)
- SecPortal residual-risk approval ladder: Medium → Head of security; High → CISO; Critical → CISO and executive sponsor; hard expiry (Critical max ~6 months cited as default ladder example); permanent exceptions are not exceptions. — [SecPortal exception register template](https://secportal.io/tools/security-exception-register-template)
- Third-party / vendor exception: business Accountable Risk Owner approves at authority matching risk rating; exceptions often capped (e.g. ≤1 year in one university TPRM procedure). — [Penn TPRM unsatisfactory third parties procedure (PDF)](https://www.med.upenn.edu/pmacs/tprm-procedure-for-addressing-unsatisfactory-third-parties.pdf); [ONES: How to Document and Approve a Third-Party Risk Exception](https://ones.com/blog/how-to-document-and-approve-a-third-party-risk-exception/)
- PagerDuty incident model: Executive Team gets clear update processes to prevent “executive swoops”; IC has final authority during response; execs occasionally take highest-level actions (e.g. personally contacting an impacted customer/partner). — [PagerDuty: Who’s On-Call?](https://docs.pagerduty.com/ops-guides/incident-response-guide/whos-oncall)
- PagerDuty anti-pattern: executives wanting updates every 5 minutes; recommended cadence ~20–30 minutes during major incidents. — [PagerDuty Anti-Patterns](https://docs.pagerduty.com/ops-guides/incident-response-guide/anti-patterns)
- PagerDuty IC guide: if an executive overrides the IC, ask “Do you wish to take command?”—if no, stop interrupting or be removed. — [PagerDuty: Incident Commander](https://docs.pagerduty.com/ops-guides/incident-response-guide/incident-commander)
- Google SRE IMAG: IC / Ops Lead / Comms Lead hierarchy; IC leads; executives are not a standard IMAG role—structure scales with nested commands for large events. — [Google SRE Workbook: Incident Response](https://sre.google/workbook/incident-response/); [EMII briefing: Large Scale Incident Management at Google](https://doras.dcu.ie/30741/1/EMII%20Nov%202023%20Large%20Scale%20Incident%20Management.pdf)
- Tradeoff writeups for staff/architecture forums use a one-page format: Goal, Constraints, Options, Consequences, Who pays, Recommendation, Ask (who decides, by when). — [David Hayes: Make tradeoffs visible](https://engineering.david-hayes.com/blog/architecture-team-sport/04-visible-tradeoffs/)

### Inferences
- A CTO home-screen “Needs me” queue should look like a merged executive inbox from: (a) ATS offer approvals, (b) exception/risk register items awaiting executive sponsor, (c) active P0/P1 incident command asks that require exec action (not IC technical work), (d) decision memos from eng leadership / Navigators that hit Slow-org class, (e) board/CEO asks with a deadline.
- Each inbox item needs the same skeleton fields for a demo seed: `type`, `title`, `urgency`, `due_at` / `expires_at`, `requester`, `owner_of_prep`, `decider`, `one_line_ask`, `context_link`, `recommended_action`, `what_if_no`.
- Status-only content (sprint burndown, DORA charts, hiring funnel counts, OKR progress) belongs on a separate “Operating pulse” surface—not in Needs me—unless it has crossed a threshold that forces a decision (e.g. “hiring plan will miss Q commit without exception”).

### Gaps
- No widely published product called “engineering executive inbox”; the pattern is assembled from ATS, GRC, IR, and staff-meeting practices.
- Little public detail on how mid-size SaaS CTOs triage Slack DMs vs formal queues; seed data should prefer formal-looking items over chat noise to pass a sniff test.


## What urgency taxonomy works (P0 incident, security exception expiring, offer letter, board ask)?

### Takeaway
Use a small urgency ladder keyed to blast radius × reversibility × clock (customer/board/candidate/expiry)—not generic Jira priorities. Four levels (Now / Today / This week / Scheduled) map cleanly onto incident command, expiring risk, hiring closes, and roadmap tradeoffs.

### Cited Findings
- Bezos Type 1 vs Type 2 (hard-to-reverse vs reversible) is the foundational urgency/process split used by Decision Velocity frameworks. — [Decision Velocity Framework](https://theartofcto.com/guides/decision-velocity-framework-cto-guide) citing Type 1/Type 2 summaries
- Decision Velocity target SLAs by class: 24–72h (fast local), 5 business days (fast cross-team), 2–3 weeks (slow local), 4–8 weeks (slow org). — [Decision Velocity Framework](https://theartofcto.com/guides/decision-velocity-framework-cto-guide)
- PagerDuty: major-incident stakeholder updates every 20–30 minutes; IC owns wartime decisions; exec involvement is exceptional and action-oriented (customer outreach), not micromanagement. — [PagerDuty Who’s On-Call](https://docs.pagerduty.com/ops-guides/incident-response-guide/whos-oncall); [Anti-Patterns](https://docs.pagerduty.com/ops-guides/incident-response-guide/anti-patterns)
- Security exceptions require hard expiry and review; Critical residual often capped shorter (example ladder: Critical ≤6 months; Medium 12–24 months); trigger conditions can invalidate early (KEV listing, control change, exploit change). — [SecPortal exception register template](https://secportal.io/tools/security-exception-register-template)
- GreenHat: review open items before expiration; escalate overdue remediation; renewals are new decisions, not silent extensions. — [GreenHat SOC 2 Exception and Risk Acceptance](https://greenhatsec.com/resources/soc-2-controls/exception-and-risk-acceptance)
- Sourcegraph: finance aims to respond to PEO/EOR hiring cost reviews within 24 hours; offer summary follow-ups within 24 hours if candidate needs time. — [Sourcegraph handbook](https://raw.githubusercontent.com/sourcegraph/handbook/main/content/departments/people-talent/talent/process/extending_an_offer.md)
- Sotnikov weekly decision meeting treats undrafted/vague questions as “waits until next week”—forcing a clock on decision readiness. — [Part-time CTO weekly decisions](https://oleg.is/blog/part-time-cto-weekly-decisions)

### Inferences
- **Proposed demo urgency taxonomy (startup-credible):**

| Urgency | Clock | Typical triggers | Expected CTO action SLA |
|---|---|---|---|
| **P0 / Now** | Minutes–hours | Active SEV0/SEV1 needing exec decision (customer comms, rollback authority override, legal hold); board/CEO live ask | Acknowledge ≤15 min; decide or take command ≤1h |
| **P1 / Today** | Same business day | Offer awaiting Department Head approval (candidate waiting); security exception expires <48h; customer escalation needing exec call; spend above threshold blocking vendor go-live | Decide same day; default Approve/Reject with conditions |
| **P2 / This week** | ≤5 business days | Roadmap tradeoff memo for eng staff; medium residual risk accept; Staff+ offer leveling debate; cross-area Navigator deadlock; policy PR (eng handbook) needing HoE | Decide within published decision SLA (often 2–5 days) |
| **P3 / Scheduled** | Next staff meeting / next board packet | Quarterly capacity reallocation; architecture Slow-org memo; hiring plan vs budget; audit prep risk renewals >30 days out | Batch into weekly eng leadership or monthly risk review |

- Urgency should be **derived**, not free-text: e.g. `incident.severity`, `exception.expires_at`, `offer.candidate_deadline`, `board.due_at`, `decision_class`.
- Sniff-test rule: if nothing bad happens when the CTO ignores it for a week, it is not Urgency ≥ P2—move it to status/ops.

### Gaps
- Public IR docs standardize incident severity for systems, not a unified urgency scale across hiring + security + board + roadmap. The four-level table above is a synthesis for demo design, not a cited industry standard.
- Exact “hours to approve an offer” norms vary widely; Sourcegraph’s 24h finance response is one datapoint, not industry median.


## How should a kanban of work relate to a decision queue (same UI or different)?

### Takeaway
They are different objects and should be different UI surfaces: kanban tracks delivery work owned by teams; the decision queue tracks irreversible or high-authority choices owned by a named Decider. Linking them (decision → resulting work) is valuable; merging them floods the CTO with status and trains the org to escalate Type 2 work.

### Cited Findings
- Larson’s meeting system separates operational delivery (weekly team meeting: what’s important, what got done) from developmental forums and from tech-spec / incident review—implying work tracking and decision forums are distinct mechanisms. — [Meetings for an effective eng organization](https://lethain.com/eng-org-meetings/)
- Decision Velocity: “A CTO who reviews library choices will miss the real work. The queue hides in Slack threads and calendar invites.” Measuring queue time, escalation rate, and re-litigation rate diagnoses over- vs under-approval. — [Decision Velocity Framework](https://theartofcto.com/guides/decision-velocity-framework-cto-guide)
- Critical Path / Larson framing (via Critical Path newsletter): cheap-to-reverse mistakes are acceptable; irreversible decisions earn RFC, review window, and decision meeting. — [Critical Path: track the decisions](https://buttondown.com/critical-path/archive/stop-asking-when-it-ships-track-the-decisions/)
- Sotnikov: weekly decision meeting starts from open *decisions*, not from a task board; vague items wait. — [Part-time CTO weekly decisions](https://oleg.is/blog/part-time-cto-weekly-decisions)
- PagerDuty wartime: IC decisions are not backlog cards; execs are stakeholders with a separate update cadence, not kanban assignees. — [PagerDuty IC](https://docs.pagerduty.com/ops-guides/incident-response-guide/incident-commander); [Who’s On-Call](https://docs.pagerduty.com/ops-guides/incident-response-guide/whos-oncall)
- Charity Majors software-ownership principle: writers of code deploy and are on-call—i.e. operational work stays with the team, not escalated as executive tickets. — [Observability and Complex Systems (Speaker Deck)](https://speakerdeck.com/charity/observability-and-complex-systems-devopsdays-ams)

### Inferences
- **UI recommendation for a CTO home:**
  - **Needs me (decision queue):** Approve / Reject / Ask clarifying Q / Defer with conditions. Sorted by urgency. Sparse (typically <10 open items in a healthy week for 40–120 eng).
  - **In flight (optional thin strip):** links to initiatives the CTO is *personally* accountable for (e.g. board deck, org redesign)—not team kanban.
  - **Operating pulse (status):** incidents open, hiring funnel, reliability SLO, spend vs budget—read-only unless threshold breach promotes an item into Needs me.
- Kanban columns (Todo / Doing / Done) are the wrong metaphor for decisions; decisions are binary/ternary outcomes with an audit trail, closer to an approval inbox or exception register.
- Relationship model for seed data: `decision_id` may spawn `work_item_ids` after approval (e.g. “Accept vendor exception” → “Implement compensating control tickets owned by Platform”).

### Gaps
- No primary source describes a production “CTO home” product with both surfaces; UI separation is inferred from process separation in Larson, IR, GRC, and decision-velocity writing.
- Some companies do put “decision tickets” in Jira; evidence above suggests that pattern tends to recreate approval bottlenecks unless tickets are strictly Slow-org class.


## Example realistic items for a mid-size SaaS eng org (~40–120 eng) week — and what should NOT be in the queue

### Takeaway
A sniff-test week’s Needs-me list is short, specific, and expensive if ignored: one live incident ask, one or two offers, one expiring exception, one roadmap capacity tradeoff, maybe a board/customer commitment. Everything else is status, team work, or Type 2 noise that should never appear.

### Cited Findings
- Larson Navigators: CTO queue should receive unresolved cross-area or technical-social conflicts—not every tech decision. — [Navigators](https://lethain.com/navigators/)
- Art of CTO Slow-org examples: cloud provider change, data residency posture; Fast-local examples (unit test library) must not reach CTO. — [Decision Velocity Framework](https://theartofcto.com/guides/decision-velocity-framework-cto-guide)
- Offer chains at Sourcegraph/GitLab put Department Head/VP on the path for eng offers, especially with mixed feedback or out-of-plan hires. — [Sourcegraph](https://raw.githubusercontent.com/sourcegraph/handbook/main/content/departments/people-talent/talent/process/extending_an_offer.md); [GitLab](https://gitlab.com/gitlab-com/content-sites/handbook/-/blob/3779a063142d09a5fe5fc7731981585b5f89d066/content/handbook/hiring/talent-acquisition-framework/offer-process.md)
- Exception registers surface expiring items and require executive sponsor for critical residual risk. — [GreenHat](https://greenhatsec.com/resources/soc-2-controls/exception-and-risk-acceptance); [SecPortal](https://secportal.io/tools/security-exception-register-template)
- PagerDuty: execs may need to personally reassure a key customer during major incidents—an action item, not a status FYI. — [Who’s On-Call](https://docs.pagerduty.com/ops-guides/incident-response-guide/whos-oncall)
- Sotnikov / Hayes: roadmap tradeoffs belong as explicit “A or B by Thursday” asks with consequences, not open discussion threads. — [Weekly decisions](https://oleg.is/blog/part-time-cto-weekly-decisions); [Visible tradeoffs](https://engineering.david-hayes.com/blog/architecture-team-sport/04-visible-tradeoffs/)

### Inferences

#### Item type catalog (for seed dataset)

| `type` | Decider usually | Urgency heuristic | SLA expectation | Example title / ask copy |
|---|---|---|---|---|
| `incident_exec_action` | CTO / CEO | P0 if SEV0/1 + customer/legal | Minutes–hours | “SEV1: Billing API 18% error rate — call Acme CISO and approve public status page wording?” |
| `incident_take_command` | CTO only if overriding IC | P0 | Immediate | “Do you wish to take command? IC recommends hard rollback of `payments-v3`; CRO wants to wait for hotfix.” |
| `offer_approval` | Head of Eng / CTO as Dept Head | P1 if candidate deadline today | Same day | “Approve Staff Backend offer (L6, $X TC, +15% vs band) — competing offer expires Thu 5pm PT.” |
| `offer_leveling_exception` | CTO + People | P1–P2 | 1–2 days | “Hiring committee split L5 vs L6 for Platform EM candidate — need Department Head call.” |
| `security_exception_renewal` | CTO as exec sponsor (if High/Critical) | P1 if expires <48h | Before expiry | “Renew exception EX-214: prod SSH break-glass without hardware key — expires Fri. Compensating: 24h access review + recorded sessions.” |
| `vendor_risk_accept` | Business risk owner + CTO/CISO | P1–P2 | Before procurement date | “Accept residual risk for `Segment` subprocessors gap (no SOC2 Type II yet) for Marketing CDP — sales-critical for Q launch.” |
| `spend_threshold` | CTO (+ Finance Agree) | P1 if blocking go-live | Same day–2 days | “Approve $72k/yr Datadog commit (above $50k self-serve threshold) — replaces self-hosted Prometheus toil.” |
| `roadmap_tradeoff` | CTO with Product Input | P2 | By named staff meeting | “Cut Shared Auth migration 3 weeks to protect Enterprise SSO for Contoso (ARR $1.2M) — Platform says auth debt slips to Q3.” |
| `cross_area_escalation` | CTO | P2 | ≤5 days | “Navigator Billing vs Navigator Data Platform deadlock on event schema ownership — both ADRs linked.” |
| `policy_exception` | CTO | P2 | ≤5 days | “Allow `services/search` to adopt Rust outside approved languages list — RFC-118, blast radius: one service.” |
| `customer_escalation` | CTO (+ CRO) | P0–P1 | Hours–1 day | “Contoso escalate: 3rd SEV2 this quarter — exec commit on reliability plan before renewal in 11 days.” |
| `board_ask` | CTO | P1–P2 by board date | Packet deadline | “Board packet: eng capacity vs AI roadmap — pick ‘hold headcount’ vs ‘+4 Platform’ recommendation by Monday EOD.” |
| `headcount_plan` | CTO + CEO/Finance | P2–P3 | Planning cycle | “Approve Q3 eng hiring plan: 6 IC + 1 EM (backfills) within approved OpEx.” |
| `risk_acceptance` | CTO as exec sponsor | Per residual rating | Before accept | “Accept Medium residual: postpone encrypting legacy `audit_events` at rest until Q3 migration — Legal concurred.” |

#### Example seed week (≈80 eng SaaS, Tuesday morning)

1. **P0 · incident_exec_action** · Owner prep: IC Maya Chen · Link: `#inc-4821`  
   Title: “SEV1 checkout failures — approve customer email + join Acme bridge?”  
   Ask: “Marketing drafted email; Legal cleared. Need your OK to send and 10 min on Acme’s bridge at 10:40.”

2. **P1 · offer_approval** · Requester: Recruiter Jordan Lee · Link: Greenhouse #88421  
   Title: “Approve offer: Staff SRE (in-band, Strong Yes loop)”  
   Ask: “Dept Head approval blocking verbal. Candidate gave us until tonight.”

3. **P1 · security_exception_renewal** · Requester: CISO Priya Nair · Link: Exception EX-214  
   Title: “EX-214 expires in 36h — renew 90 days or force YubiKey cutover?”  
   Ask: “Security recommends renew once with hard cutover date; Eng Platform needs your call.”

4. **P2 · roadmap_tradeoff** · Requester: Dir Eng Products Sam Okonkwo · Link: Decision memo DM-77  
   Title: “SSO for Contoso vs Shared Auth migration — pick one for next 3 sprints”  
   Ask: “Recommend protect Contoso SSO; accept auth migration slip. Need Decide by Thu eng staff.”

5. **P2 · vendor_risk_accept** · Requester: Head of Data · Link: TPRM-091  
   Title: “Vendor exception: analytics warehouse reader role without SCIM”  
   Ask: “Compensating: quarterly access attestation. Approve residual Medium through Aug 31?”

6. **P2 · cross_area_escalation** · Requesters: Navigators Asha / Ben · Link: ADR-55 vs ADR-56  
   Title: “Who owns `billing.usage_events` schema?”  
   Ask: “Both Navigators stuck after 2 syncs. Need CTO decision so Q2 metering ships.”

7. **P3 · board_ask** · Requester: CEO EA · Link: Board folder  
   Title: “Draft eng section: AI bets vs reliability investment”  
   Ask: “Two-page recommendation due Monday for board packet freeze.”

#### What should NOT be in the Needs-me queue
- Team kanban cards, sprint goals, story points, PR review queues, CI failures.
- Reversible library/framework picks, lint rules, single-service refactors (Fast local / Fast cross-team).
- Routine SEV2/SEV3 where IC + on-call own resolution (CTO may watch Operating pulse only).
- FYI status: “migration 60% done,” “interview loop scheduled,” “SLO is green.”
- Calendar invites without a Decide ask.
- Architecture RFCs still in async comment window before a Decider is named.
- People-calibration details for peer Staff engineers (wrong privacy boundary for a shared dashboard demo).
- Every policy PR—only those that change eng-wide standards, risk posture, or spending authority.
- Metrics dashboards, OKR traffic lights, and hiring funnel charts (status surface), unless a threshold breach creates an explicit decision item.

#### Seed dataset field schema (suggested)
```text
id, type, title, ask, urgency, due_at, expires_at,
requester, prep_owner, decider, recommended_action,
context_link, related_links[], tags[],
decision_class (fast_local|fast_cross|slow_local|slow_org),
status (needs_me|waiting_on_input|decided),
what_if_no, created_at
```

### Gaps
- Example week items are synthesized archetypes grounded in cited practices, not an anonymized dump from a real CTO’s inbox (those are rarely public).
- Comp packages and exact band-exception percentages in offer examples should be fictionalized in the demo seed; real handbooks rarely publish numbers.
- Board-ask cadence and content vary by company stage; treat board items as optional in seeds for Series A vs denser for Series B/C.
