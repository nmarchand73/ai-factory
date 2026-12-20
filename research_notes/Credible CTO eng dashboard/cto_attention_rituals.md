# CTO attention architecture, rituals, and decision cadence (startup → mid-market, ~2020–2026)

## What do CTOs check first thing / before standup / weekly?

### Takeaway
Credible morning attention is a short **system-health + open-loop triage** (user-impacting incidents / SLO burn, overnight pages, blockers), not a vanity KPI wall; weekly attention is a **sense-making + decision** loop (staff meeting, written status, risks/projections, one deferred hard decision)—with startup CTOs still closer to production and scale CTOs closer to org instrumentation.

### Cited Findings
- Charity Majors (Honeycomb CTO) argues on-call should sweep a non-paging “Lane 2” queue **first thing in the morning, midday, and last thing in the evening**—items that need attention soon but are not yet user-impacting—while paging only for SLO / end-to-end user pain. — [Love (and Alerting) in the Time of Cholera (and Observability)](https://charity.wtf/p/love-and-alerting-in-the-time-of-cholera-and-observability); [The Paradox of Alerts (Speaker Deck)](https://speakerdeck.com/charity/the-paradox-of-alerts)
- Majors: page only on high-level end-to-end checks / golden signals that correlate to user pain; do not page on individual instance/replication symptoms that aren’t user-visible; out-of-hours pages should be “as serious as a heart attack.” — [charity.wtf alerting post](https://charity.wtf/p/love-and-alerting-in-the-time-of-cholera-and-observability)
- In a 2023 podcast, Majors describes a personal morning habit of **bookmarking dashboards** others built (she does not compose graphs herself) and reviewing them—practical evidence that CTOs often consume curated views, not DIY BI. — [Giant Robots #483: Honeycomb.io with Charity Majors](https://podcast.thoughtbot.com/483)
- Gareth Price’s *Startup CTO Book* (updated Nov 2026) codifies a **morning launch before email/Slack**: ~15 minutes—review calendar, circle the one meeting that matters, write the one deferred hard decision, write three outcomes for the day, then start a deep-work block. — [Chapter 14: The Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- Same source: daily CEO check-in (10–15 min at early stages; weekly once a VPE owns execution, typically ~Series B); weekly “5-15” written status (fifteen minutes to write, five to read) to CEO/peers; Friday 15-minute week review scoring Monday intentions. — [Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- Will Larson recommends weekly engineering leadership team meeting as the **core operating hub**; running agenda in a shared doc; include Recruiting/People/Finance partners; only reduce from weekly at very small (<20 eng) or slow-moving businesses. — [Meetings for an effective eng organization](https://lethain.com/eng-org-meetings/)
- Larson: weekly Technical Spec Review and Incident Review (cancellable on quiet weeks), anchored on **written documents**, not slide theater; measure health by whether people submit content. — [lethain.com eng-org-meetings](https://lethain.com/eng-org-meetings/)
- Lena Reinhard: protect a **15-minute weekly self-review**—signals vs conversations vs judgment; check for dissonance; emergence (“what’s new?”); instinct check; pick the one thing to watch next week; plus monthly leadership pattern conversation and quarterly baseline reset. — [From Reactivity to Clarity (OO11y)](https://www.lenareinhard.com/articles/from-reactivity-to-clarity-organizational-observability-systems-for-engineering-leaders)
- Reinhard’s weekly upward-update template (what EMs should push to a CTO/VP, and what a CTO may push to a CEO): goal attainment **projection + risks + confidence**, team/culture risks, 2–3 personal priorities, bright spots, “spidey sense”—explicitly **not** reiterating dashboard data already visible elsewhere. — [Weekly updates template](https://www.lenareinhard.com/articles/a-template-for-weekly-updates-to-your-boss)
- Case study (Stefan Kamphausen, SVP Eng at Acrolinx, ~50+ eng org, Dec 2022): walk-by management broke past ~30 people; weekly written updates replaced status meetings for visibility into strategy risks, team health, hiring/leaving, and grapevine instincts—so he could pass curated signal to CTO/COO. — [Reinhard weekly updates + Acrolinx case study](https://www.lenareinhard.com/articles/a-template-for-weekly-updates-to-your-boss)
- LeadDev (2023) interviews: Chris Evans (Incident.io CPO) triages Todoist on the morning commute—do / reschedule / delete; Rajesh Jethwa (CTO Digiterre) uses Eisenhower matrix so “unimportant but urgent” email doesn’t displace important work; all note unplanned outages/client calls will still break the plan. — [How engineering leaders can better organize their day](https://leaddev.com/velocity/how-engineering-leaders-can-better-organize-their-day)
- Larson (measurement chapter, Jan 2023): **measure to operate** day-to-day = incidents (with writeups), user-facing downtime minutes, latency, eng cost normalized to a business metric, app-store/user ratings, onboarding-loop completion—questions framed as “should we stay on roadmap or swarm?” — [Measuring an engineering organization](https://lethain.com/measuring-engineering-organizations/)

### Inferences
- A “real” first-screen morning view for a CTO is closer to: **active Sev/SLO burn · overnight pages · customer-visible degradation · people/org exceptions**—with narrative push from directs—than a grid of DORA charts.
- Pre-standup for a scale CTO is often **async** (Lane 2 queue + overnight incident channel + EM weekly notes), not attending every team standup.
- Startup CTOs still personally open production/incident surfaces; mid-market CTOs increasingly consume **curated** Lane-2 and EM-pushed risk narratives.

### Gaps
- Few published, dated “my Monday 8:30 checklist” transcripts from sitting mid-market CTOs (2024–2026); most primary sources describe systems (meetings, alerting lanes, written updates) rather than literal minute-by-minute Monday rituals.
- Company eng blogs that show the actual internal “CTO home” dashboard UI are scarce publicly (IP/competitive sensitivity).


## What is escalation vs noise (incidents, customer severity, security, hiring, cost)?

### Takeaway
Escalation to CTO altitude is driven by **user/business impact, irreversibility, cross-org conflict, and trust risk**—not by raw alert volume, story points, or single-week metric wobble; noise is symptom pages, flappy alerts, and optimization metrics treated as executive alarms.

### Cited Findings
- Majors: failure in distributed systems is constant—“Failure stops being interesting”; paging should mean a genuinely new failure needing creative attention, not “oh THAT again” + runbook. Moving from symptom alerts to SLO/e2e often drops paging volume dramatically (Speaker Deck claims often >90%). — [charity.wtf](https://charity.wtf/p/love-and-alerting-in-the-time-of-cholera-and-observability); [Paradox of Alerts](https://speakerdeck.com/charity/the-paradox-of-alerts)
- Majors: management’s duty if everyone is on-call is to make on-call **not suck**—allocate engineering capacity to keep noise low; wake people only for user-visible problems. — [charity.wtf](https://charity.wtf/p/love-and-alerting-in-the-time-of-cholera-and-observability)
- Larson (Stripe example via First Round): tracking high-severity incident counts as a success target sparked debate and **hiding incidents**; team explored whether customer-impact metrics were better—illustrating that poorly framed escalation metrics create noise and perverse behavior. — [Unexpected Anti-Patterns for Engineering Leaders](https://review.firstround.com/unexpected-anti-patterns-for-engineering-leaders-lessons-from-stripe-uber-carta/)
- Larson measurement anti-patterns: don’t use optimization metrics to judge performance; don’t measure individuals for evaluation; don’t treat board misuse fear as reason to measure nothing—educate instead. — [Measuring an engineering organization](https://lethain.com/measuring-engineering-organizations/)
- Larson: biggest CEO/board mistake is asking them to manage engineering via **optimize** metrics (DORA-like efficiency); CEOs care whether eng is impactful and executing strategy—optimize metrics are for the CTO internally. — [lethain.com measuring](https://lethain.com/measuring-engineering-organizations/); echoed in [Startup CTO Book ch.9](https://www.startupctobook.com/9-measuring-engineering-metrics.html)
- Larson for Finance stakeholders: headcount vs budget, vendor spend vs budget, capitalization vs expense—cost escalates to CTO when variance / allocation fights across BUs appear. — [lethain.com measuring](https://lethain.com/measuring-engineering-organizations/)
- Larson: “tactical” peer orgs (e.g., Customer Success, Legal) will push ticket acceptance/resolution SLAs; negotiate a shared measure + review cadence rather than absorbing every ticket as CTO fire. — [lethain.com measuring](https://lethain.com/measuring-engineering-organizations/)
- Price / Startup CTO Book: recruiting pipeline review should be on calendar early; at Series A, CTO stays for **senior/staff** loops while VPE/recruiting owns pipeline day-to-day—hiring escalates when capacity-critical senior roles or bar/process breaks. — [Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- LeadDev tech-lead decision triage (useful as org norm CTOs set): “just do it” / “make progress + invite input” / “requires explicit approval” (build-vs-buy, large scope, large customer or DX impact)—startup founders often join the third bucket. — [Unexpected learnings of a first-time tech lead](https://leaddev.com/career-development/unexpected-learnings-first-time-tech-lead)
- Will Larson (Carta, First Round podcast): bottoms-up tech choices escalate late when teams invent new cloud/language; top-down CTO/chief architect is context-poor; “Navigators” (one accountable senior engineer per area + written strategy + exception accountability to CTO) is his preferred mid-path (2024 LeadDev talk). — [First Round podcast transcript](https://review.firstround.com/podcast/a-masterclass-in-engineering-leadership-from-carta-stripe-uber-and-calm-will-larson-cto-at-carta/); [Navigators (LeadDev 2024)](https://leaddev.com/velocity/navigators-connecting-execs-with-staffplus-engineers-to-shape-strategy)
- Reinhard OO11y (2025 framing in article body): AI throughput flood + player-coach pull + board AI-ROI noise make **separating signal from noise** a deliberate leadership practice at every altitude. — [OO11y article](https://www.lenareinhard.com/articles/from-reactivity-to-clarity-organizational-observability-systems-for-engineering-leaders)

### Inferences
- **Escalate to CTO**: Sev1/customer-severity outages; SLO budget exhaustion; security incidents with customer/regulatory exposure; irreversible platform bets; cross-team deadlocks; senior hiring/attrition patterns; material cost variance; strategy exceptions Navigators can’t absorb.
- **Stay with EM/PM/on-call**: Lane-2 hygiene, single-team sprint status, routine deploys, individual PR cycle time, most CS tickets, early pipeline stages for IC hiring, cost line items within budget.
- Security often belongs on the morning screen as **open critical vulns / open incident**, not as a compliance checklist wall—unless audit/board cycle makes it weekly.

### Gaps
- Limited primary sources specifying exact Sev taxonomies or dollar thresholds that auto-page a CTO (company-specific; rarely published).
- Hiring “when to escalate” is described qualitatively (senior roles, capacity impact) more than with numeric pipeline SLAs from practitioners.


## How do CTOs separate "needs me" decisions from status theater?

### Takeaway
Practitioners consistently separate **working decisions / written reviews / risk narratives** from status theater: meetings exist to resolve conflict and surface concerns; dashboards and weekly notes exist to push context without re-reading Jira; metrics educate stakeholders rather than perform for them.

### Cited Findings
- Larson: large meetings are rarely the best first communication channel; they are a **backup** when peer/manager channels and written strategy fail; weekly leadership meeting is a **working session** to solve disagreements (strategy, ladder, etc.), share peer context, and forge a “first team.” — [eng-org-meetings](https://lethain.com/eng-org-meetings/)
- Larson: tech/incident reviews fail when authors present slides; succeed when audience gives feedback on a pre-read document. — [eng-org-meetings](https://lethain.com/eng-org-meetings/)
- Larson: execution reviews should be **cross-functional**; eng-only execution reviews tend to blame absentees. — [eng-org-meetings](https://lethain.com/eng-org-meetings/)
- Reinhard: keep status **out of 1:1s**—use written updates/Slack/dashboards for day-to-day progress; reserve 1:1s for strategy and development. — [Managing up](https://www.lenareinhard.com/articles/managing-up)
- Reinhard weekly template: don’t reiterate what’s already in the goal tracker; push **projection, risk, confidence, spidey sense**. — [Weekly updates](https://www.lenareinhard.com/articles/a-template-for-weekly-updates-to-your-boss)
- Fournier (interview): leadership job is relentless clarity on what is important—questions asked, planning/reviews, all-hands—while accepting KTLO must continue; detect when teams veer from strategic focus. — [Finding Your Balance with Camille Fournier](https://marcusblankenship.com/finding-your-balance-with-camille-fournier/)
- Larson anti-pattern: measurement loops where CEO keeps asking for new metrics often mask **lack of trust**, not lack of charts—push to the underlying concern. — [Measuring eng orgs](https://lethain.com/measuring-engineering-organizations/); [First Round anti-patterns](https://review.firstround.com/unexpected-anti-patterns-for-engineering-leaders-lessons-from-stripe-uber-carta/)
- Larson: imperfect metrics as education—report something measurable (even flawed) to improve CEO mental models; say limitations out loud; don’t let DORA become evaluation. Lenny’s Podcast summary of Larson: present meaningful delivered outcomes last six months; if you can’t populate the list, concern is warranted. — [First Round](https://review.firstround.com/unexpected-anti-patterns-for-engineering-leaders-lessons-from-stripe-uber-carta/); [Imperfect Metrics as Education](https://lennyspodcast.podplaybooks.com/frameworks/imperfect-metrics-as-education-larson)
- Price: DORA is a diagnostic thermometer; using it to compare teams or justify headcount turns it into a gamed target; CEO needs commitment delivery + risk, not PR cycle time. — [Measuring What Matters](https://www.startupctobook.com/9-measuring-engineering-metrics.html)
- SVPG (Cagan et al.): managers’ weekly 1:1s are coaching + obstacle removal for objectives progress—not command-and-control status; urgent issues escalate immediately, not wait for 1:1. — [Product Strategy Management](https://www.svpg.com/product-strategy-management/); [Empowered Product Teams](https://www.svpg.com/empowered-product-teams/)
- Carta Navigators: written shared strategy + named accountable interpreters reduce re-litigation and CTO consensus theater; Navigators escalate where strategy is missing/wrong. — [LeadDev Navigators](https://leaddev.com/velocity/navigators-connecting-execs-with-staffplus-engineers-to-shape-strategy)

### Inferences
- “Needs me” = one-way doors, trust repair with CEO/board, cross-org unblock, exception to written strategy, people decisions above VPE authority.
- Status theater smells: slide-read reviews, eng-only execution blame, DORA-as-scorecard for board, 1:1s consumed by ticket lists, dashboards without narrative/confidence.
- Credible dashboards **surface exceptions and decisions pending**, not green/yellow/red theater for every team.

### Gaps
- Few quantified studies of how many hours/week CTOs spend in status vs decision forums; guidance is normative (Larson, Reinhard, SVPG) rather than empirical time audits.


## What time budgets and cadences are common (ops review, roadmap, risk, people)?

### Takeaway
Across Larson / Price / Reinhard / SVPG, the common backbone is **daily ops triage → weekly people+staff+tech/incident forums → monthly development/health/debt → quarterly strategy/board**—with skip-levels and “spare hours” deliberately capped so executives don’t drown in inspection.

### Cited Findings
- Larson’s six core meetings: (1) weekly team/leadership meeting, (2) weekly tech spec review, (3) weekly incident review, (4) monthly Eng Managers development, (5) monthly Staff+ development, (6) monthly Eng Q&A. — [eng-org-meetings](https://lethain.com/eng-org-meetings/)
- Larson 1:1s: weekly with directs and closest peers (Calm example: some exec peers weekly, others monthly; directs ~1 hour, sometimes 30). Skip-levels: fix a budget (e.g., **1–2 hours/week**) and change format/frequency to fit—don’t let skip-levels crowd out core work. — [eng-org-meetings](https://lethain.com/eng-org-meetings/)
- Price citing Larson: protect **~five spare hours/week** not consumed by recurring meetings—allocate across deep context (code/architecture), broad context (peer functions), systems/process, relationships; skew deep early, broad/relationships later. — [Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- Price daily: morning launch (~15m), ≥90m deep work, CEO check-in, triage/capture, shutdown ritual (~15m). Weekly: 1:1s every direct, tech/architecture review, incident review, eng leadership meeting, recruiting pipeline review, 5-15 status, Friday review. — [Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- Price monthly: tech debt review (Schmidt rule of thumb cited: 15–25% sprint capacity to debt), team health check, skip-levels, advisory/mentor conversation, eng all-hands (monthly at 15+ eng). — [Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- Price quarterly: OKR/goal reset, architecture vs roadmap, technology strategy refresh, board prep starting **~2 weeks** before meeting (VPE ops metrics, Finance numbers, CTO narrative), personal energy audit. — [Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- Price stage shift: VPE hire typically ~15–20 engineers takes most eng 1:1s; CTO retains VPE, senior technical leaders, board/CEO-touching reports; CEO check-in moves daily→weekly. — [Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- Reinhard: weekly 15m personal OO11y review; monthly leadership pattern conversation; quarterly reset of baselines/priorities. — [OO11y](https://www.lenareinhard.com/articles/from-reactivity-to-clarity-organizational-observability-systems-for-engineering-leaders)
- SVPG: weekly 1:1 minimum 30 minutes, sacred (don’t cancel); more frequent during PM onboarding (2–3 months). Weekly coaching watches progress against quarterly objectives so teams don’t discover mid-quarter they’ve made little progress. — [Coaching Tools – The One on One](https://www.svpg.com/coaching-tools-the-one-on-one/); [Product Strategy Management](https://www.svpg.com/product-strategy-management/)
- SVPG delivery health checks (team level, weekly flavor): releasing at least every two weeks; “done done” through release process—useful as EM-owned signals that only escalate when cadence breaks. — [Developing Strong Product Teams](https://www.svpg.com/developing-strong-product-teams/)
- Larson: review measurement data on a **weekly cadence**, with month/quarter/year trends and explicit goals; maintain hypotheses when data moves. — [Measuring eng orgs](https://lethain.com/measuring-engineering-organizations/)
- LeadDev: shadow calendar / time-boxing; periodic “defrag” when calendar fragments; Eisenhower triage; keep flexibility for outages. — [LeadDev organize day](https://leaddev.com/velocity/how-engineering-leaders-can-better-organize-their-day)

### Inferences
- **Ops**: daily Lane-2 + incident channel; weekly incident review; weekly metrics glance for operate bucket.
- **Roadmap / strategy**: weekly leadership working session; monthly/quarterly strategy & debt; board pack quarterly (prep biweekly before).
- **Risk**: continuous via EM written updates + Navigator exceptions; concentrated in incident review and board risk slides.
- **People**: weekly 1:1s; monthly manager/staff development; hiring pipeline weekly at growth stages; team health monthly.

### Gaps
- Exact clock-hour budgets (e.g., “CTO spends 3h/week on hiring”) are rarely published; Price’s stage triggers and Larson’s meeting menu are the strongest practitioner scaffolds.
- 2024–2026 AI-specific cadence changes (how often CTOs review AI cost/quality) are discussed as emerging pressure (Reinhard, Price/DORA) but not yet standardized rituals across companies.


## What do practitioner blogs / CTO interviews say vs vendor marketing?

### Takeaway
Practitioner sources emphasize **exceptions, narratives, trust, and few user-impact signals**; vendor/SEO “CTO dashboard 2026” content tends to sell dense metric walls, Monday DORA scorecards, and activity surveillance—often without sitting-CTO primary evidence.

### Cited Findings (practitioner)
- Larson: start measuring for yourself across plan / operate / optimize / inspire; reuse plan+operate for CEO/board; **never** lead with optimize metrics to CEO; Finance wants HC, vendors, capitalization. — [Measuring eng orgs](https://lethain.com/measuring-engineering-organizations/)
- Larson: secret of good measurement is measuring **something**; #1 risk is measuring nothing while waiting for perfect instrumentation; take on one new measure at a time. — [same](https://lethain.com/measuring-engineering-organizations/)
- First Round / Larson: imperfect metrics as education; story points may be “terrible” yet useful to teach a CEO why; reliability/incident targets create hiding if mis-designed. — [Unexpected Anti-Patterns](https://review.firstround.com/unexpected-anti-patterns-for-engineering-leaders-lessons-from-stripe-uber-carta/)
- Majors: delete paging alert sprawl; Lane 2 for daytime hygiene; observability replaces dashboard archaeology as the debugging model. — [charity.wtf](https://charity.wtf/p/love-and-alerting-in-the-time-of-cholera-and-observability)
- Charity Majors (Swarmia podcast): EMs should stay technically connected (occasional tickets) to defend glue work that metrics miss; separating “people manager” from all technical judgment weakens the chain of trust up to VP/CTO. — [Engineering Unblocked – Charity Majors](https://www.swarmia.com/podcast/charity-majors-honeycomb/)
- Reinhard: org observability = Signals + Conversations + Judgment; dissonance between them is the insight; 15-minute weekly sense-making beats heroic Slack hunting. — [OO11y](https://www.lenareinhard.com/articles/from-reactivity-to-clarity-organizational-observability-systems-for-engineering-leaders)
- Price (2026): DORA 2024–2025 evolution (failed-deployment recovery time; deployment rework; later archetypes)—treat as diagnostics; AI may raise individual throughput while hurting stability—so dashboards that only show PR counts lie. — [Measuring What Matters](https://www.startupctobook.com/9-measuring-engineering-metrics.html)
- Price citing industry reactions: individual LOC/tokens/PR productivity leaderboards are widely condemned (DORA: company aggregates meaningless, individual scores harmful)—relevant anti-pattern for any “CTO dashboard” demo. — [Measuring What Matters](https://www.startupctobook.com/9-measuring-engineering-metrics.html)

### Cited Findings (vendor / SEO-style — treat cautiously)
- PanDev Metrics “CTO Dashboard 2026” proposes three layers (exec monthly 2 min / leadership weekly 10 min / ops daily), lists deploy frequency, failed deploys, incidents, PR queue, and a “3-week rule” before acting—useful structural idea but **vendor content**, not a named customer workflow study. — [PanDev CTO Dashboard 2026](https://pandev-metrics.com/docs/blog/cto-dashboard)
- “What top CTOs measure weekly…” (Pawan Joshi) claims a coaching cohort of “15 highest-performing eng orgs” read four Monday numbers in <10 minutes (deploys/eng, PR cycle p50/p90, change failure rate, on-call pages/eng)—**claims are not independently verified**; tone is coaching/marketing. — [pawanjoshi.com.np](https://pawanjoshi.com.np/insights/what-top-ctos-measure-weekly-vs-quarterly)
- Metabase “CTO Dashboard” template cards (deploys, lead time, uptime, incidents, investment mix)—product template, not practitioner ethnography. — [Metabase CTO Dashboard](https://www.metabase.com/dashboards/cto-dashboard)
- UitKit `cto-weekly.md` GitHub workflow (morning DORA pulse, Monday strategy hour, Friday board pack)—interesting **synthetic playbook**, not attributed to a sitting CTO interview. — [UitKit cto-weekly.md](https://github.com/UitbreidenOS/UitKit/blob/main/workflows/cto-weekly.md)

### Inferences
- For a demo that “feels real,” borrow **structure** from vendor posts (daily/weekly/monthly layers) but fill cells with practitioner objects: open incidents with customer impact, SLO burn, commitment risk narrative, hiring for critical roles, cost variance, pending one-way-door decisions—not PR leaderboards.
- Practitioner writing is skeptical of BI vanity walls; vendor writing sells completeness.

### Gaps
- Hard to quantify “what % of CTOs open a dashboard Monday morning” from surveys with public methodology in 2024–2026; available claims are either qualitative (Larson/Majors/Reinhard) or unverified coaching blogs.


## Startup CTO (hands-on) vs scale CTO (org leverage) — attention shift

### Takeaway
Attention shifts from **personally holding production + interviews + specs** to **instrumenting the org (meetings, Navigators, written updates, VPE) while staying selectively technical**; dashboards that ignore this stage shift feel fake to experienced leaders.

### Cited Findings
- Price: rhythm accumulates by stage—Coder runs a subset; Strategist runs full set with most operational cadences delegated to VPE; warning if CTO hasn’t looked at code/architecture in three weeks; Majors cited on credential-only CTO risk. — [Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- Pat Kua (cited by Price): trying Maker + Multiplier modes simultaneously is “two full-time roles” and leads to burnout. — [Operating Rhythm](https://www.startupctobook.com/14-operating-rhythm.html)
- Larson: at <20 engineers you may not need the full meeting set; scale by splitting reviews for participant fit and pushing developmental meetings down when >~10 managers. — [eng-org-meetings](https://lethain.com/eng-org-meetings/)
- Larson: include senior ICs in weekly leadership meeting (Stripe practice)—keeps managers from managing “around” reality. — [Should you include engineers in leadership meetings?](https://lethain.com/should-include-eng-in-eng-leadership/)
- Reinhard size guidance (via Price synthesis): 1–10 eng → visibility is personal, avoid over-instrumentation; ~25–50 → delivery process robustness and flow metrics matter more. — [Measuring What Matters](https://www.startupctobook.com/9-measuring-engineering-metrics.html) citing Reinhard
- Acrolinx SVP case: past ~30 people, informal antenna management failed; weekly structured updates became the system. — [Reinhard weekly updates](https://www.lenareinhard.com/articles/a-template-for-weekly-updates-to-your-boss)
- Charity Majors InfoQ (Engineer/Manager Pendulum): managers need fresh-enough technical judgment to evaluate work and resolve conflicts; “stop writing code forever” is bad advice—but new managers must not retreat to coding as avoidance. — [InfoQ: Engineer/Manager Pendulum](https://www.infoq.com/presentations/hands-on-coding-managers/)

### Inferences
- **Startup first screen**: live incidents, deploy health, “what I’m personally shipping/reviewing,” open roles the CTO is interviewing, CEO alignment items.
- **Scale first screen**: org exceptions (Sev, SLO, security), portfolio commitment risk, critical hiring, cost/vendor variance, pending architecture decisions / Navigator exceptions—EM/PM own sprint burndown.

### Gaps
- Exact headcount thresholds vary by business (Price’s 15–20 for VPE is a rule of thumb, not universal).


## Credible “CTO dashboard” first screen — design implications from research

### Takeaway
A first screen that feels real to an eng leader prioritizes **exceptions requiring judgment**, **customer/business impact**, and **decision queues**—with secondary trend strips—not a vanity mosaic of green KPIs or individual productivity.

### Cited Findings
- Operate-bucket starters (Larson): open incidents (+ writeup link), user-facing downtime, latency, eng cost vs business metric, user ratings, onboarding conversion. — [Measuring eng orgs](https://lethain.com/measuring-engineering-organizations/)
- Alerting lanes (Majors): paging/user-pain vs Lane-2 “look today” queue. — [charity.wtf](https://charity.wtf/p/love-and-alerting-in-the-time-of-cholera-and-observability)
- Weekly narrative objects (Reinhard): goal projection, risks, confidence, team risks, priorities, spidey sense—**context not duplicated charts**. — [Weekly updates](https://www.lenareinhard.com/articles/a-template-for-weekly-updates-to-your-boss)
- Sense-making (Reinhard): highlight dissonance (signals say green, conversations say anxiety). — [OO11y](https://www.lenareinhard.com/articles/from-reactivity-to-clarity-organizational-observability-systems-for-engineering-leaders)
- Board/CEO layer (Larson + Price): shipped impact list, commitment status, reliability with customer meaning, headcount/vendor, transformational “inspire” bets—not PR throughput as headline. — [Measuring eng orgs](https://lethain.com/measuring-engineering-organizations/); [Measuring What Matters](https://www.startupctobook.com/9-measuring-engineering-metrics.html)
- Anti-patterns to avoid on first screen: story points/velocity as exec truth ([Price/Jeffries/Fowler via Price](https://www.startupctobook.com/9-measuring-engineering-metrics.html)); individual LOC/token/PR ranks ([Price summarizing DORA/Orosz](https://www.startupctobook.com/9-measuring-engineering-metrics.html)); flappy symptom alerts ([Majors](https://speakerdeck.com/charity/the-paradox-of-alerts)); optimization metrics as board score ([Larson](https://lethain.com/measuring-engineering-organizations/)).

### Inferences — recommended first-screen modules (demo-ready)
1. **Now / exceptions**: active incidents by severity + customer impact; SLO burn; security incidents/critical vulns due; overnight pages count.
2. **Decision queue**: pending one-way-door ADRs / build-vs-buy / Navigator exceptions older than N days; “the decision I’ve been avoiding” (Price morning launch).
3. **Commitments & risk**: top OKR/roadmap bets with owner projection + confidence (Reinhard), not % story complete.
4. **People & capacity**: open critical roles; regrettable attrition flags; on-call load trend (burnout risk)—not hiring funnel vanity for every IC req.
5. **Cost pulse**: eng spend vs budget / cost-per-core-API (Larson)—small, not a full FinOps BI suite.
6. **Secondary strip (weekly, not hero)**: deploy frequency / change fail / MTTR as **diagnostics**, labeled as such.
7. **Narrative pane**: latest 5-15 / EM rollup “spidey sense” + bright spots—makes the page feel operated by a human org, not a vendor template.

### Gaps
- No single canonical public screenshot of a sitting CTO’s real home dashboard from a named mid-market company in 2024–2026 was found in this pass; design should composite from the above objects rather than clone a vendor template.
