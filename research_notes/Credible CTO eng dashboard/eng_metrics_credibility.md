# Credible CTO engineering dashboard metrics

Dense research notes comparing DORA, SPACE, DevEx, flow, reliability/SLO, security posture, FinOps, and people/hiring signals — with a recommended minimal CTO daily/weekly set, definitions, published ranges, and failure modes. Prefer primary research over SaaS marketing. As of public research available through early 2026.

## What do DORA 2023–2025 reports actually recommend for leadership views?

### Takeaway
DORA recommends measuring software delivery as **throughput + instability (stability)** using five outcome metrics per application/service — not as a single blended org KPI, not as individual performance scores, and not as static “elite” targets. Leadership value comes from trends, paired outcomes (speed with quality), and capability investments (platforms, leadership, AI controls), not vanity throughput alone.

### Cited Findings
- DORA’s core software delivery metrics (the “four keys,” later expanded) are: **change lead time**, **deployment frequency**, **change fail rate**, **failed deployment recovery time**; 2024+ adds **rework rate** as a stability companion to change fail rate. — [DORA Accelerate State of DevOps 2024 PDF](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf); [DORA metrics guide](https://dora.dev/guides/dora-metrics/)
- Definitions used by DORA:
  - **Change lead time**: time from code commit/change to successfully deployed in production.
  - **Deployment frequency**: how often application changes are deployed to production.
  - **Change fail rate**: percentage/ratio of deployments that cause production failures requiring hotfix or rollback.
  - **Failed deployment recovery time**: time to recover from a failed deployment.
  - **Rework rate**: ratio of deployments that are unplanned because of a user-facing production bug/incident. — [DORA 2024 report](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf); [DORA metrics guide](https://dora.dev/guides/dora-metrics/)
- From 2024 onward DORA explicitly splits performance into two factors: **throughput** (lead time, deployment frequency, failed-deployment recovery time) and **stability/instability** (change fail rate + rework rate). More than half of teams show differences between throughput and stability. — [DORA 2024 report](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf)
- **2024 emergent performance clusters** (cluster analysis; not pre-set targets; shares are survey estimates with uncertainty intervals):

  | Level | Change lead time | Deployment frequency | Change fail rate | Failed deployment recovery | % respondents |
  |---|---|---|---|---|---|
  | Elite | < 1 day | On demand (multiple/day) | 5% | < 1 hour | ~19% |
  | High | 1 day–1 week | Once/day–once/week | 20% | < 1 day | ~22% |
  | Medium | 1 week–1 month | Once/week–once/month | 10% | < 1 day | ~35% |
  | Low | 1–6 months | Once/month–once/6 months | 40% | 1 week–1 month | ~25% |

  — [DORA 2024 report](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf); secondary table confirmation [Solidafy docs citing 2024 p.13](https://www.solidafy.com/docs/engineering-delivery/performance-levels)
- DORA explicitly warns: **improving should matter more than reaching a labeled performance level**; “elite improvement” > chasing “elite” status; cluster labels are snapshots of that year’s respondents. — [DORA 2024 report](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf)
- Metrics are **best suited for measuring one application or service at a time**; blending across dissimilar services loses context. Context (org, users, app) varies. — [DORA metrics guide](https://dora.dev/guides/dora-metrics/)
- DORA repeatedly finds **speed and stability are not tradeoffs** for top performers — they tend to do well across all five metrics. — [DORA metrics guide](https://dora.dev/guides/dora-metrics/)
- **Transformational leadership** (vision, inspirational communication, intellectual stimulation, supportive leadership, personal recognition) is an enabler: 2024 estimated a **25% increase in transformational leadership → ~9% productivity increase**, plus gains in satisfaction/team/product/org performance and less burnout; leadership works **indirectly** by enabling technical and product practices, not as a direct “leadership KPI” substitute for delivery outcomes. — [DORA transformational leadership capability](https://dora.dev/capabilities/transformational-leadership/); [DORA 2024 report](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf)
- **2025 report** (State of AI-assisted Software Development): AI is an **amplifier** of existing strengths/weaknesses; returns come from organizational system quality (internal platform, workflow clarity, user-centricity), not tools alone. AI adoption improved throughput relative to 2024 findings but **still increases delivery instability** without strong control systems (testing, version control, fast feedback). — [DORA 2025 report page](https://dora.dev/research/2025/dora-report/); [Thoughtworks-hosted 2025 DORA report PDF](https://www.thoughtworks.com/content/dam/thoughtworks/documents/report/tw_report_state_of_ai_assisted_software_development_2025.pdf); [Google Cloud 2025 announcement](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report)
- Note on year-to-year AI finding shift: **2024** estimated AI adoption associated with **worse** delivery throughput (~−1.5% per +25% AI adoption) and stability (~−7.2%); **2025** reports AI now improves throughput but still increases instability. Leaders should treat AI impact as contingent on platform/controls maturity, not as a fixed coefficient. — [DORA 2024 report](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf); [2025 DORA report PDF](https://www.thoughtworks.com/content/dam/thoughtworks/documents/report/tw_report_state_of_ai_assisted_software_development_2025.pdf)
- DORA outcomes are **lagging indicators of practices** and can also act as leading indicators of organizational performance; they alone do not explain *why* (debt, bureaucracy, burnout). — [DORA metrics guide](https://dora.dev/guides/dora-metrics/); [2025 DORA report PDF](https://www.thoughtworks.com/content/dam/thoughtworks/documents/report/tw_report_state_of_ai_assisted_software_development_2025.pdf)

### Inferences
- For a **CTO daily/weekly home screen**, DORA supports showing: (1) org-level **distribution** of services by throughput/stability band or trend arrows, (2) **top-risk services** (high CFR / exhausted recovery / rising rework), not a single companywide “deployment frequency = X.”
- “Elite” table values are **demo-plausible seed ranges**, but the credible story is “improving vs last period / vs own baseline,” not “we are Elite.”
- **Do not put on CTO home screen as primary KPI**: raw AI adoption %, transformational-leadership survey score alone, or a single blended DORA score for the whole company.

### Gaps
- DORA does not publish a canonical “CTO dashboard layout” or recommended refresh cadence (daily vs weekly). Leadership-view design must be inferred from metric guidance + capability research.
- Exact 2025 cluster thresholds (elite/high/medium/low numeric bands) were not extracted as cleanly as 2024’s table from available public text; prefer 2024 clusters for seeded demo numbers unless a full 2025 PDF table is confirmed.
- No primary DORA statement found that MTTR-of-*all*-incidents (vs failed-deployment recovery) is a DORA four-key metric — those are related but distinct (SRE MTTR vs DORA failed-deployment recovery).

---

## How does SPACE / DevEx change what you show vs pure throughput?

### Takeaway
SPACE and DevEx force a **multi-dimensional** leadership view: pair delivery/flow outcomes with **satisfaction/well-being**, **cognitive load / friction**, and **flow-state** signals. Pure throughput (deploys, PR counts, velocity) without perceptual counterweights is incomplete and easily gamed.

### Cited Findings
- **SPACE** (Forsgren, Storey, Maddila, Zimmermann, Houck; ACM Queue 2021) dimensions: **S**atisfaction & well-being, **P**erformance (outcomes), **A**ctivity, **C**ommunication & collaboration, **E**fficiency & flow. Productivity cannot be measured by a single metric or activity alone. — [ACM Queue SPACE article](https://queue.acm.org/doi/10.1145/3454122.3454124)
- SPACE guidance: capture **at least three metrics across different dimensions**; include **at least one perceptual/survey** measure; having too many metrics lowers motivation. — [ACM Queue SPACE article](https://queue.acm.org/doi/10.1145/3454122.3454124)
- Activity metrics (commits, PRs, reviews, LOC-like counts) are **waypoints only** and **must never be used in isolation** to reward/penalize individuals or even to judge team productivity alone; they miss collaboration and are error-prone. — [ACM Queue SPACE article](https://queue.acm.org/doi/10.1145/3454122.3454124)
- SPACE on privacy: report **anonymized aggregates at team/group level**; individual productivity dashboards for managers are discouraged (illegal in some jurisdictions); individuals may opt into personal insights. — [ACM Queue SPACE article](https://queue.acm.org/doi/10.1145/3454122.3454124)
- Satisfaction can be a **leading indicator** of productivity/burnout risk. — [ACM Queue SPACE article](https://queue.acm.org/doi/10.1145/3454122.3454124)
- **DevEx framework** (Noda, Storey, Forsgren, Greiler; ACM Queue 2023) collapses friction into three dimensions: **feedback loops**, **cognitive load**, **flow state**, measured with both **perceptual** and **workflow** data plus North-Star KPIs (productivity, satisfaction, engagement, retention). — [ACM Queue DevEx article](https://queue.acm.org/doi/10.1145/3595878); [CACM version](https://cacm.acm.org/practice/devex-what-actually-drives-productivity/)
- Example DevEx measures (Table 1 style): perceived ease of shipping / interruptions; build/test wait times; code-review wait; time to get answers; blocks of focus time; interruptions per day; KPIs like satisfaction, engagement, retention. Fast objective code-review times can still feel bad if reviews interrupt deep work — hence need both perceptual + system data. — [ACM Queue DevEx PDF](https://queue.acm.org/doi/pdf/10.1145/3595878)
- DevEx authors warn: companywide aggregates hide persona/team problems (e.g., mobile engineers); break down by **team and persona**; follow up on surveys or participation collapses. Quarterly/semi-annual survey cadence typical. — [ACM Queue DevEx article](https://queue.acm.org/doi/10.1145/3595878)
- **DX Core 4** (Abi Noda et al., Dec 2024 — vendor-led distillation of DORA/SPACE/DevEx, useful but less “pure primary research” than ACM papers): Speed (diffs/PRs per engineer, **never individual / never tied to evals**), Effectiveness (**DXI** 14-item survey), Quality (change failure rate), Impact (% time on new capabilities). Explicitly designed for EM→CTO→CEO/CFO conversations. — [Introducing the DX Core 4](https://newsletter.getdx.com/p/introducing-the-dx-core-4); [DX research page](https://getdx.com/research/measuring-developer-productivity-with-the-dx-core-4/)
- Flow metrics (value-stream / Lean; complementary to DORA lead time which starts at commit): **flow/cycle time** (commitment→done, as distribution p50/p85), **throughput** (items completed/period, not story points), **WIP**, **flow efficiency** (active time / elapsed), **work item age** (leading). Little’s Law: flow time ≈ WIP ÷ throughput. Expected early flow efficiency often **~5–25%**, mature **~40–50%**. — [Value Stream Operating Models ch.10](https://tenagile.com/books/value-stream-operating-models/ch-10/); [VSM Consortium State of VSM 2021](https://f.hubspotusercontent00.net/hubfs/8944057/The%20State%20of%20Value%20Stream%20Management%20Report%202021.pdf)
- DORA change lead time ≠ full product lead time (idea→cash); DORA deliberately focuses on **commit→production** because design/validate start points are hard to measure consistently. — [VSM 2021 report definitions table](https://f.hubspotusercontent00.net/hubfs/8944057/The%20State%20of%20Value%20Stream%20Management%20Report%202021.pdf); [DORA metrics guide](https://dora.dev/guides/dora-metrics/)

### Inferences
- SPACE/DevEx change the CTO view from “are we shipping fast?” to “are we shipping fast **without burning people or creating friction debt**?”
- Credible weekly CTO strip: **one delivery throughput signal + one stability signal + one DevEx/satisfaction signal + one flow/WIP or aging signal**.
- **Do not put on CTO home screen**: LOC, commit counts, “coding time,” PR counts as productivity; individual diffs/engineer; story-point velocity as org KPI (see Goodhart section).

### Gaps
- SPACE/DevEx do not publish universal numeric “good” bands for satisfaction % or DXI; orgs must baseline themselves.
- DX Core 4 is influential but authored by DX (commercial); treat as practitioner synthesis, not peer-reviewed standard equivalent to ACM SPACE/DevEx papers.
- Flow-efficiency “40–50% mature” figures come from Lean/VSM practitioner literature, not DORA RCTs.

---

## Which reliability metrics (SLO burn, MTTR, error budget) CTOs expect?

### Takeaway
CTOs should see **customer-facing reliability as SLO attainment / error-budget burn**, with clear product ownership of tradeoffs — not “uptime 100%” or raw alert volume. MTTR remains the classic emergency-response effectiveness metric, but **error budget + burn** is the decision instrument for release freezes and reliability investment.

### Cited Findings
- An **SLO** is a target reliability level for customers; above it users are generally happy; below it they complain or churn. **100% is the wrong target**: impossible end-to-end, diminishing customer utility of extra nines, freezes change, creates purely reactive culture. — [SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/)
- **Error budget** = 100% − SLO. Example: 99.9% SLO over 4 weeks with 3M requests → 3,000 allowed errors; an outage causing 1,500 errors burns **50%** of budget. — [SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/)
- Someone empowered to trade **feature velocity vs reliability** must own the SLO (CTO in small orgs; product owner/PM in larger). — [SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/)
- **Error budget policy** example (Google workbook): if budget exceeded over preceding **4-week window**, halt changes except P0/security until back within SLO; single incident consuming **>20%** of 4-week budget → mandatory postmortem with P0 action; same class of outage **>20% of quarterly budget** → P0 on next quarter plan. Policy is **not punishment**; it grants permission to focus on reliability. — [SRE Workbook: Error Budget Policy](https://sre.google/workbook/error-budget-policy/)
- Reliability ≈ f(MTTF, MTTR); for emergency response, **MTTR** is the most relevant effectiveness metric; playbooks/rehearsal associated with roughly **~3× better MTTR** vs improvisation. — [SRE Book: Introduction](https://sre.google/sre-book/introduction/)
- DORA’s **failed deployment recovery time** is related to recovery but scoped to **failed deployments**, not all production incidents; both belong in a reliability story but should not be conflated on a dashboard without labels. — [DORA metrics guide](https://dora.dev/guides/dora-metrics/); [SRE Book: Introduction](https://sre.google/sre-book/introduction/)
- Getting an error-budget policy approved by PM + development + SRE is a fitness test for whether SLOs are realistic. — [SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/)

### Inferences
- **CTO weekly reliability strip (credible):**
  1. % of tier-0/tier-1 services **meeting SLO** (or count of SLO breaches).
  2. **Error budget remaining / burn rate** for top revenue services (traffic-light).
  3. **MTTR** (or failed-deployment recovery) trend for Sev-1/Sev-2.
  4. Optional: open Sev-1 count / major incident count this week.
- **Plausible demo seeds:** 99.9% availability SLO; budget 0.1%; “42% budget burned MoTD”; MTTR Sev-1 = 38 min (elite-ish vs DORA <1h recovery cluster); 2 services in “budget exhaustion / change freeze” state.
- **Do not put on CTO home screen:** raw page volume, “nines” without error budget, MTTF alone, 100% uptime goals, blending DORA recovery with customer SLO burn without distinction.

### Gaps
- Google SRE docs do not prescribe a universal “good” MTTR number for all industries; “<1 hour” elite DORA recovery is a survey cluster, not an SRE mandate.
- “SLO burn rate” multi-window alerting (e.g., fast/slow burn) is widely used in Prometheus/SRE practice but detailed burn-rate math is in secondary SRE literature beyond the core workbook chapters fetched here.

---

## Security: what belongs on a CTO board vs CISO deep dive (vuln aging, MFA, SBOM, phishing)?

### Takeaway
CTO/board views should show **risk posture and resilience outcomes** (MFA on critical assets, aged critical vulns, detect/recover times, material incident status) in business terms. CISO deep dives own SBOM coverage detail, phishing simulation scores, vuln inventories, alert ops, and control-test minutiae — escalate only exceptions and trends that change risk appetite.

### Cited Findings
- NACD **2026 Director’s Handbook on Cyber-Risk Oversight** toolkit examples for board-level metrics include:
  - **Exposure:** Percent of critical assets with MFA (**> 98%** suggested).
  - **Hygiene / patch discipline:** Critical vulnerabilities **> 30 days old (< 5%)**.
  - **Resilience:** **MTTD** and **MTTR** (operational continuity).
  — [NACD 2026 Directors Handbook PDF](https://prod.nacdonline.org/globalassets/public-pdfs/2026_directors-handbook-cyber-risk_accessible.pdf); [NACD board-level metrics toolkit page](https://www.nacdonline.org/all-governance/governance-resources/governance-research/director-handbooks/2026-cyber-risk-oversight/cyber-risk-handbook-toolkit-2026/board-level-cybersecurity-metrics)
- NACD framing: boards need **strategic** cyber indicators aligned to risk appetite; management must translate technical data into business-relevant terms; operational metrics alone are insufficient for board oversight. Quarterly structured reporting + ad-hoc material incidents. — [NACD 2026 Handbook](https://prod.nacdonline.org/globalassets/public-pdfs/2026_directors-handbook-cyber-risk_accessible.pdf)
- Practitioner CISO/board split (secondary but concrete): board/CISO quarterly progress → critical vulns past SLA, median days to fix criticals, control test pass rate, audit exceptions, MFA coverage, overdue vendor reviews; leave raw blocked-attack counts in appendix. — [Axari CISO board report template](https://www.axari.ai/blog/ciso-board-report-template/)
- Identity nuance: reporting a single “MFA coverage 98%” can be **vanity** if it includes SMS/push; honest executive metric separates **phishing-resistant MFA** (FIDO2/WebAuthn/passkeys) especially for privileged accounts. NIST SP 800-63-4 elevates phishing-resistant MFA for higher assurance. — [vCISO Lite security metrics guide](https://vcisolite.com/blog/security-metrics-kpis-guide) (practitioner; cites NIST direction)
- Example governance catalog: phishing-resistant MFA for privileged accounts on **CISO dashboard** (target 100% / amber 95–100%); **SBOM coverage for Tier-1 software** more often on **governance brief / quarterly** (example targets ≥90% green) rather than daily CTO home. — [CERG metrics standard](https://cerg.nexus/docs/governance-CERG-GOV-MTR-001_Metrics_Dashboard_and_Reporting.html)
- CISA and partners (Sep 2025) promoted shared SBOM vision for component risk — SBOM is increasingly compliance/supply-chain assurance, not a daily engineering pulse. — [NACD 2026 Handbook citing CISA SBOM vision](https://prod.nacdonline.org/globalassets/public-pdfs/2026_directors-handbook-cyber-risk_accessible.pdf)

### Inferences
- **CTO home (weekly) — include:**
  - Critical vulns past SLA / >30 days (count + trend)
  - MFA coverage on critical / privileged accounts (prefer phishing-resistant %)
  - Sev security incidents / open material risks
  - MTTD/MTTR for security incidents (or shared resilience MTTR)
- **CISO deep dive — keep off CTO home screen:**
  - Full vuln inventory by CVE/severity histogram
  - Phishing click rates / simulation campaign detail (unless breach-class failure)
  - SBOM % coverage by repo (show quarterly exception: “Tier-1 without SBOM”)
  - Alert volume, blocked attacks, scanner noise, control-test tick lists
- **Plausible demo seeds:** MFA critical assets 97% (amber vs >98%); critical vulns >30d = 3 (amber vs <5%); phishing-resistant privileged MFA 91%; Tier-1 SBOM coverage 78% (quarterly footnote only).

### Gaps
- NACD table values (>98% MFA, <5% aged critical vulns) are handbook **illustrative thresholds**, not universal regulatory mandates.
- Primary academic consensus on “phishing simulation % as executive KPI” is weak; many security leaders treat it as training hygiene, easy to Goodhart.
- Exact mapping “CTO vs board vs CISO” varies by company size; small-company CTO often *is* the CISO audience.

---

## Cost: cloud spend anomalies vs unit economics — what is CTO-actionable?

### Takeaway
**Anomalies** are tactical “unexpected spend spikes — investigate now” signals (FinOps ops). **Unit economics** are strategic “are we getting value per unit of delivery/customer?” signals (CTO/CFO decisions). Absolute cloud spend alone is weakly actionable without allocation + unit context.

### Cited Findings
- FinOps **Unit Economics** capability: relate technology spend to value (cost per transaction/customer/request/GB/token/seat, or cost as % of revenue). Distinguish **resource-efficiency unit metrics** (cost/vCPU-hour, cost/GB) from **business unit metrics** (cost/customer, cost/case). Most actionable: **trend over time within a defined FinOps scope**, not forced cross-product comparability. — [FinOps Framework: Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/); [Introduction to Cloud Unit Economics](https://www.finops.org/wg/introduction-cloud-unit-economics/)
- FinOps roles: **CTO/CIO/CFO should own the unit-economics initiative and scope**; VP Eng collaborates on data collection; metrics must be **actionable** for the persona or changed. — [Introduction to Cloud Unit Economics](https://www.finops.org/wg/introduction-cloud-unit-economics/)
- Rising total spend with **falling unit cost** can be healthy scale; rising unit cost signals architecture/purchasing/placement problems. — [FinOps Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/); [AWS re:Post unit cost KPI framework](https://repost.aws/articles/ARaPLyG5VMQkChE0SeQzcBvw/from-cloud-spend-to-business-outcomes-building-unit-cost-kpis-framework)
- Generative AI: start with **cost per token**, mature toward **cost per assist / agent action / case deflected**. — [FinOps Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/)
- FinOps **Anomaly Management**: anomalies = unpredicted **increases** vs expected/historical spend; goal is avoid bill shock; decreases are usually noise if alerted. Need allocation metadata (service/account/tags) so the right engineering owner investigates. Engineering responsibilities include receiving alerts, fixing root cause, and pre-notifying planned spikes. — [FinOps Anomaly Management capability](https://www.finops.org/framework/capabilities/anomaly-management/); [Managing Cloud Cost Anomalies playbook](https://www.finops.org/wg/managing-cloud-cost-anomalies/)
- Example FinOps KPI: forecast vs actual variance; cost avoided by catching anomalies (unpredicted correctable spend × days it would have continued). Acceptable variance is org-defined. — [FinOps Unit Economics page KPI examples](https://www.finops.org/framework/capabilities/unit-economics/)

### Inferences
- **CTO-actionable weekly:**
  1. **Open high-impact cost anomalies** (count + $ at risk) with named owners — exception management.
  2. **Unit cost trend** for 1–3 top products (e.g., $/active customer, $/1k API calls, AI $/successful assist) MoM.
  3. Optional: forecast vs actual variance % for eng-owned cloud scope.
- **Not CTO-actionable as home-screen heroes:** total AWS bill without units; RI/SP coverage %; idle resource lists; every microservice cost table (FinOps/eng manager depth).
- **Plausible demo seeds:** cloud MoM +12% but unit cost $/MAU −4%; 2 anomalies totaling $48k projected monthly if unfixed; AI cost per assist $0.037 (↑ vs $0.028 prior month).

### Gaps
- FinOps Foundation does not publish universal “good” unit-cost benchmarks (too domain-specific).
- Limited primary guidance on exact $ thresholds that should page a CTO vs stay in FinOps Slack.

---

## What metrics create Goodhart problems if put on a “dashboard”?

### Takeaway
Any metric used as a **target for rewards, ranking, or forced comparison** will be optimized; partial proxies (LOC, story points, raw PR throughput, phishing click %, deploy count) systematically diverge from the real goal. Credible CTO dashboards show **paired opposing metrics**, avoid individual scoring, and treat planning heuristics as non-KPIs.

### Cited Findings
- **Goodhart / Campbell / Ridgway lineage:** when a measure becomes a target it ceases to be a good measure; quantitative indicators used heavily for decisions become corrupted; workers optimize what is counted and what is uncounted degrades. — [The Trap of Vanity Metrics (synthesizing Ridgway 1956, Campbell 1979, Goodhart/Strathern)](https://tenagile.com/books/the-end-of-busywork/ch-01/)
- **Lines of code**: classic vanity; rewards verbosity, punishes deletion/refactor; “measuring programming progress by LOC is like measuring aircraft progress by weight” (widely attributed sentiment). — [Jellyfish vanity metrics](https://jellyfish.co/blog/vanity-metrics/); [Vanity metrics chapter](https://tenagile.com/books/the-end-of-busywork/ch-01/)
- **Story points / velocity**: invented as **team-internal relative planning**; no external unit; cannot be summed/compared across teams; trivially inflatable; meaningless to the business as a productivity currency. — [Vanity metrics chapter](https://tenagile.com/books/the-end-of-busywork/ch-01/); [Socratic Works: Agile metrics that underwhelm](https://www.socraticworks.com/methods/agile-metrics-that-underwhelm); [LeadDev delivery metrics primer](https://leaddev.com/software-quality/primer-engineering-delivery-metrics)
- **SPACE**: activity metrics never in isolation for reward/penalty; individual manager-facing productivity dashboards discouraged. — [ACM Queue SPACE](https://queue.acm.org/doi/10.1145/3454122.3454124)
- **DX Core 4**: diffs/PRs per engineer useful only if (1) counterbalanced by DXI/experience, (2) **no targets/rewards**, (3) careful communication; never individual performance. — [DX Core 4 research](https://getdx.com/research/measuring-developer-productivity-with-the-dx-core-4/)
- **DORA failure mode**: chasing “Elite” label over improvement; optimizing deployment frequency while ignoring instability; large AI-generated batches harming stability (2024 hypothesis on batch size). — [DORA 2024 report](https://dora.dev/research/2024/dora-report/2024-dora-accelerate-state-of-devops-report.pdf)
- **Reliability Goodhart**: 100% SLO / never-breach targets freeze change; treating error-budget policy as punishment. — [SRE Implementing SLOs](https://sre.google/workbook/implementing-slos/); [SRE Error Budget Policy](https://sre.google/workbook/error-budget-policy/)
- **Security Goodhart:** aggregate MFA % without phishing-resistance; phishing simulation click-rate as “security score”; vuln counts without aging/SLA context. — [vCISO Lite metrics guide](https://vcisolite.com/blog/security-metrics-kpis-guide)
- **Cost Goodhart:** absolute spend cuts that raise unit cost or tank reliability; anomaly alerts without allocation creating alert fatigue. — [FinOps Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/); [FinOps Anomaly playbook](https://www.finops.org/wg/managing-cloud-cost-anomalies/)

### Inferences — explicit “do not put on a CTO home screen”
| Metric | Why it’s misleading as a CTO home KPI |
|---|---|
| Lines of code / commit count | Volume ≠ value; anti-refactor incentive |
| Story-point velocity (esp. cross-team) | Incomparable units; inflation; planning tool not outcome |
| Individual PR/diff throughput | Fear, gaming, collaboration collapse |
| “% AI adoption” alone | Adoption ≠ improved outcomes; 2024–25 DORA shows instability risk |
| Blended companywide DORA score | Services differ; DORA says measure per app/service |
| Alert/page count | Activity ≠ reliability |
| Phishing click % | Easy to game; weak risk proxy |
| Raw cloud bill | No value denominator |
| Sprint burndown as org KPI | Local process hygiene, not leadership outcome |

### Gaps
- Few large-N experimental studies quantify how quickly each engineering metric Goodharts under executive dashboards; evidence is strong historically/anecdotally for LOC/velocity, more survey-based for DORA misuse.

---

## Recommended minimal credible metric set for a CTO daily/weekly view

### Takeaway
A credible CTO home screen is a **small paired set** (~10–14 tiles): delivery throughput + stability, reliability/error budget, one DevEx/people pulse, security exceptions, cost anomalies + one unit economic, hiring risk. Prefer trends and exceptions over vanity totals. Seeded numbers below are **demo-plausible**, anchored to published bands where they exist.

### Cited Findings
- Multi-metric requirement across dimensions: SPACE ≥3 dimensions incl. survey; DevEx perceptual+workflow+KPI; DORA throughput+stability; SRE SLO+budget policy; FinOps unit economics + anomaly management; NACD board cyber subset. — Sources cited in prior sections.
- People/hiring signals commonly used by eng leadership (mostly practitioner/HR analytics, not DORA): **time to fill**, **offer accept rate**, **attrition/turnover**, **90-day new-hire retention / quality-of-hire**. Example practitioner bands: offer accept ~70–85% (strong often cited ~85%+); time-to-fill varies heavily by seniority (mid ~6–10 weeks, senior longer). — [GitLab People Analytics data guide](https://handbook.gitlab.com/handbook/people-group/people-ops-tech-analytics/people-analytics/data-guide/); [Lever TA metrics](https://www.lever.co/blog/talent-acquisition-metrics); [Talhive VP Eng hiring metrics](https://www.talhive.com/blog/hiring-metrics-engineering-leaders) (practitioner benchmarks — treat cautiously)

### Inferences — recommended set

#### A. Daily glance (exceptions / burn)
| # | Metric | Definition | Good/plausible range | Failure mode if over-weighted |
|---|---|---|---|---|
| 1 | Sev-1 open / major incidents | Count of active customer-impacting Sev-1s | 0 open; demo: 1 | Hiding severity via downgrades |
| 2 | Error budget burn (tier-0) | % of error budget consumed in rolling window (e.g., 28d) | Healthy ≪100%; freeze near 100%; demo: 42% burned | Gaming SLI definitions |
| 3 | Cost anomalies open (high $) | Unpredicted spend increases vs expected, owned | 0 critical; demo: 2 / $48k | Alert fatigue; ignored planned launches |
| 4 | Failed deploy recovery (p50/p90) | Time to restore after failed deployment (DORA) | Elite cluster <1h; demo: 47m | Narrow “failed deploy” definition to look good |

#### B. Weekly operating review
| # | Metric | Definition | Good/plausible range | Failure mode |
|---|---|---|---|---|
| 5 | Change lead time (p50) | Commit → production | Elite <1d; High ≤1w; demo: 1.8d | Measuring only “merge→deploy” and ignoring wait |
| 6 | Deployment frequency | Deploys to prod per service/day or week | Elite multiple/day; demo: 1.2/day median service | Tiny noop deploys to inflate rate |
| 7 | Change fail rate | % deploys needing hotfix/rollback | Elite ~5%; High/Med clusters 10–20% in 2024 data; demo: 8% | Not counting silent failures |
| 8 | Rework / unplanned deploy rate | Unplanned deploys due to prod bugs | Lower better; track with CFR; demo: 6% | Reclassifying rework as “planned” |
| 9 | Flow time p50/p85 or WIP | Commitment→done distribution; or WIP count | Report distribution not mean; demo p50 9d / p85 28d; WIP trending down | Cutting quality to shrink cycle time |
| 10 | DevEx / satisfaction pulse | Favorable % or DXI-like index; burnout risk | Org baseline; demo: 72% favorable (−3 pts QoQ) | Survey without action → fatigue |
| 11 | Critical vulns >30d / past SLA | Count or % of criticals aged | NACD example <5% aged; demo: 3 vulns / 4% | Severity sandbagging |
| 12 | MFA on critical assets (prefer phishing-resistant privileged) | Coverage % | NACD example >98% MFA; demo: 97% MFA / 91% phishing-resistant priv | SMS MFA counted as “secure” |
| 13 | Unit cost (primary product) | Cloud+AI cost / business unit (MAU, txn, assist) | Improving or stable with growth; demo: $/MAU −4% MoM | Cost cutting that burns reliability/DevEx |
| 14 | Hiring risk | Time-to-fill critical roles + offer accept + eng attrition (T12M) | Offer accept ~70–85%+; demo: TTF senior 11 wks, accept 76%, attrition 12% | Hiring fast by lowering bar |

#### C. Monthly/quarterly only (not daily home)
- Platform quality / self-service adoption (DORA 2025 emphasis)
- SBOM coverage Tier-1
- % eng time on new capabilities vs KTLO (DX Core 4 Impact)
- Transformational leadership / engagement deep survey
- Security control maturity vs NIST CSF
- Forecast vs actual cloud variance narrative

#### D. Explicit exclusions (vanity / misleading on CTO home)
Story-point velocity, LOC, individual PR counts, blended org DORA score, AI adoption %, raw page volume, phishing click %, total cloud bill without units, sprint burndown.

### Gaps
- No single primary standard consolidates delivery + DevEx + SRE + FinOps + security + hiring into one official “CTO dashboard” spec; the minimal set above is a **synthesis** for demo usability.
- People metrics benchmarks are HR-industry estimates with wide variance by geography/level; weaker epistemic status than DORA clusters or SRE definitions.
- “Daily vs weekly” split is operational judgment, not mandated by DORA/SRE/FinOps docs.

---

## Source quality notes for the report writer
- **Strongest primaries:** DORA 2024/2025 reports & dora.dev guides; ACM Queue SPACE (2021); ACM Queue/CACM DevEx (2023); Google SRE Workbook (SLOs, error budgets) + SRE Book (MTTR); FinOps Foundation Unit Economics + Anomaly Management; NACD 2026 Cyber-Risk Handbook metric examples.
- **Use with caution (practitioner/vendor):** DX Core 4, Jellyfish/LeadDev/Talhive hiring posts, vCISO Lite, CERG, Axari — useful for operational detail but not peer-reviewed standards.
- **Avoid treating as DORA:** secondary blogs that invert 2024 elite thresholds or conflate MTTR with failed-deployment recovery.
