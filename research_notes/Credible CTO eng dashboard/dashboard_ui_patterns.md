# Credible CTO / Eng Leadership Dashboard UI & IA Patterns

Research scope: commercial eng-intelligence products, incident analytics, open-source portal plugins, and published design guidance for executive-readable dashboards. Focus is patterns transferable to a single-page static HTML demo (seeded data), distinguishing CTO decision views from ops/SRE dashboards. Landscape checked via product docs/changelogs/case studies through early 2026.

---

## How do products like Linear Insights, Jellyfish, Faros, DX, Swarmia, Sleuth, FireHydrant/PagerDuty analytics, Datadog Notebooks/SLO, GitHub org insights structure leadership views?

### Takeaway
Credible eng-leader homes share a recurring IA: a role-scoped “home” (org vs group vs personal), a small set of outcome KPIs or scorecards above the fold, an action/attention queue for work that needs a human, then investment/allocation and deeper reports behind tabs or drill-downs—not a wall of equal tiles.

### Cited Findings
- DX ships distinct **Organization**, **Group**, and **Personal** dashboards. Org dashboard for executives rolls up **Core 4** across teams, offers a customizable **Metrics overview**, and lets leaders pin Data Studio reports as full-screen tabs or multi-tile tabs. Group dashboards add Overview (Core 4), Pull requests, Issues, Reports, weekly **Insights**, SLAs, and **Scorecard tasks**. Personal dashboards prioritize “where attention is needed” (PRs waiting for review, open PRs, open issues) plus personal metric breakdowns. — [DX Dashboard docs](https://docs.getdx.com/dashboard/overview/); [Introducing the DX Dashboard](https://getdx.com/blog/introducing-dx-dashboard/)
- DX marketing and docs emphasize alerts for stalled PRs / pending reviews and weekly AI recaps for managers—action-oriented loops, not only charts. — [DX team dashboards](https://getdx.com/team-dashboards/); [DX engineering productivity](https://getdx.com/engineering-productivity/)
- Jellyfish’s homescreen surfaces leadership allocation under a **“Focus on What Matters”** section; deeper **Investment / Allocations** views break work by team/group and category (roadmap vs unplanned). Separate operational metrics tables and DevOps (e.g., deployment rate) support day-to-day management. — [Jellyfish: Engineering Management Data Insights](https://jellyfish.co/blog/engineering-management-data-insights/); [What is Allocation?](https://jellyfish.co/blog/what-is-allocation/)
- Jellyfish customers describe audience-specific dashboards: team ceremony views (at-risk deliverables, sprint progress, RYG goal indicators) vs executive **“Engineering Delivery Overview”** (aggregated performance, quarterly deliverables, business impact, allocation between KTLO and roadmap). — [How Jellyfish Dashboards Transformed How I Approach My Job as an Engineering Manager](https://jellyfish.co/blog/how-jellyfish-dashboards-transformed-how-i-approach-my-job-as-an-engineering-manager/)
- Jellyfish library content describes productivity dashboards around cycle time (issue + PR), WIP/sprint status, flow distribution (features/bugs/debt), and a software delivery management template with project progress, effort distribution, and forecasting. — [How to Build a Developer Productivity Dashboard](https://jellyfish.co/library/developer-productivity/dashboard/)
- Contrary Research’s Jellyfish breakdown describes strategic alignment (time on initiatives, unused FTEs), Engineering & Product Operations (progress/roadblocks), and Optimization/benchmarking views—allocation and ops as primary executive narratives. — [Contrary Research: Jellyfish](https://research.contrary.com/company/jellyfish)
- Faros’s Asimov release marketed org-wide **heatmaps and health panels**, EngOps modules for AI ROI, **Initiative Tracking** (progress + budget utilization), and Developer Experience (survey ∩ telemetry). Scorecard Heat Maps give a birds-eye view of team health with drill-down into teams; scorecard measures can include productivity, quality, security, cost. — [Faros Asimov BusinessWire](https://www.businesswire.com/news/home/20231030832149/en/Faros-AI-Expands-Its-Engineering-Intelligence-Platform-to-Maximize-Productivity-of-Human-and-AI-Powered-Engineering); [Faros Scorecard Heat Maps changelog](https://www.faros.ai/changelog/introducing-scorecards)
- Linear **Insights** attach to issue views (sidebar) with Measure / Slice / Segment analytics (counts, effort, cycle/lead/triage time, age, burn-ups). Enterprise **Dashboards** compose charts, metric blocks, and tables; click-through opens filtered underlying issues; dashboard-level + per-insight filters. — [Linear Insights docs](https://linear.app/docs/insights); [Linear Dashboards docs](https://linear.app/docs/dashboards)
- Commure’s published Linear dashboards (2025) split cadence: daily hygiene/SLA/triage vs longer-horizon investment/burnup. Explicit dashboard types include High-Priority Issues Over Time, Feature SLA Tracking, Project Estimate Burndown + Investment View, Cycle Time by Assignee, Engineering Hygiene Review (unassigned, missing estimates, metadata gaps). — [Commure uses Linear Dashboards](https://linear.app/now/commure-dashboards)
- Swarmia org-level code insights aggregate cycle time, review rate, review time, throughput across teams; product combines GitHub with initiatives, investment, surveys, benchmarks, AI impact; working agreements + digests drive habits. — [Swarmia org code insights changelog](https://www.swarmia.com/changelog/2022-09-28-organization-code-insights/); [Swarmia GitHub reporting](https://www.swarmia.com/github-reporting/)
- Sleuth positions org-level dashboards for a “50-foot view” of engineering efficiency, while most time is spent in project/deployment/team dashboards—DORA-centric vs Swarmia’s broader initiative/investment framing (per Swarmia’s comparison page). — [Sleuth Organization docs](https://help.sleuth.io/sleuth-dora/modeling-your-deployments/organization); [Sleuth vs Swarmia](https://www.swarmia.com/alternative/sleuth/)
- PagerDuty Analytics Dashboard is account-wide historical ops: Over Time (incidents, MTTA, MTTR, interruptions, ack rate), then Services / Escalation Policies / Teams / Responders; filters by team, policy, service, urgency, priority, date; data refreshes daily. — [PagerDuty Analytics Dashboard docs](https://docs.pagerduty.com/incident-management/analytics/dashboard); [PagerDuty Analytics product](https://www.pagerduty.com/platform/incident-management/analytics/)
- FireHydrant Incident Analytics / MTTx views group by service, environment, team, severity, type, user, custom fields; user grouping surfaces on-call burden / burnout risk; marketing emphasizes exec-ready reports (Docs/Confluence/PDF) and spotting repeat fragility. — [FireHydrant Incident Analytics](https://firehydrant.com/incident-analytics/); [FireHydrant MTTx Analytics docs](https://docs.firehydrant.com/docs/analytics-mttx-analytics); [FireHydrant Improve](https://firehydrant.com/improve/)
- Datadog’s Jan 2026 executive-dashboard guidance distinguishes **high-altitude** (outcomes: revenue, adoption, overall health) vs **lower-altitude** (service↔business linkage); example ecommerce layout: Overview → Traffic → Financial Analysis → Geography → Reliability/SLO error budget in one narrative. SLO widgets show status, targets, remaining error budget across multiple windows. Notebooks are collaborative narrative documents with live graphs (investigations/postmortems/runbooks)—complementary to fixed dashboards. — [Design effective executive dashboards with Datadog](https://www.datadoghq.com/blog/datadog-executive-dashboards/); [Datadog SLO widget](https://docs.datadoghq.com/dashboards/widgets/slo.md); [Datadog Notebooks](https://docs.datadoghq.com/notebooks.md)
- GitHub’s organization insights dashboard (2019 beta, later GA messaging) offered weekly/monthly/yearly org activity visualizations—basic “how the org works on GitHub,” not a full CTO decision cockpit. — [GitHub org insights changelog](https://github.blog/changelog/2019-05-22-organization-insights-dashboard-beta/)
- Open-source Backstage plugins commonly use **scorecard / At-a-Glance + charts** for DORA (Elite/High/Medium/Low), sometimes org health tabs, error budgets, and “insights” follow-ups—portal-native leadership tiles rather than separate BI apps. — [Liatrio Backstage DORA plugin](https://github.com/liatrio/backstage-dora-plugin); [backstage-plugin-dora-scorecard](https://github.com/zc149/backstage-plugin-dora-scorecard/); [Agile Analytics Backstage plugin](https://agileanalytics.cloud/backstage)

### Inferences
- **CTO decision dashboards** (Jellyfish/Faros/DX org/Swarmia investment) prioritize: allocation vs strategy, initiative progress/cost, org health heatmaps, and a few delivery KPIs. **Ops/SRE dashboards** (PagerDuty, FireHydrant, Datadog SLO) prioritize: incident volume, MTTx, interruptions, service uptime/error budget, responder load. Credible CTO homes often **embed a thin reliability rail**, not a full observability suite.
- Role altitude is structural: Org home ≠ Group home ≠ Personal inbox. A static demo should fake this with clear section labels even without auth.
- Reusable IA blocks that appear across products map cleanly to: **hero attention / status strip**, **action queue**, **health tiles / Core-N / scorecard**, **risk/incident rail**, **people/hiring or DevEx**, **cost/allocation**.

### Gaps
- No publicly detailed Sleuth UI walkthrough of the org executive view beyond the high-level “50-foot view” description (docs page is thin).
- Faros public screenshots of the full CTO homepage layout are sparse outside press/changelog descriptions of heatmaps/scorecards.
- Linear Insights are product/engineering workflow analytics, not a dedicated “CTO home”; leadership use is via composed Dashboards (Commure examples), not a fixed Linear “CTO” product surface.
- Live interactive demos often require sales access; layout claims here rely on docs, changelogs, and published case studies rather than measured screenshot audits of every vendor.

---

## What is "above the fold" vs drill-down?

### Takeaway
Above-the-fold leadership patterns consistently use an inverted pyramid: 3–7 glanceable KPIs or status cards answering “are we on track?”, then trend/comparison mid-page, with tables, heatmaps-by-team, and issue/PR lists as progressive disclosure—not the first viewport.

### Cited Findings
- Shopify Engineering’s dashboard guidance: structure like a newspaper **inverted pyramid**—key metrics at top, analysis/visualizations in the middle, background/secondary analysis at the bottom; group related metrics; use whitespace; prefer fewer targeted metrics; always show context (deltas vs last period). Separate dashboards when goals diverge (monitor anomalies vs track success KPIs). — [Shopify: How to Make Dashboards Using a Product Thinking Approach](https://shopify.engineering/make-dashboards-using-product-thinking-approach)
- Datadog executive guidance: executives skim; group sections (Overview, Traffic, Financial, Reliability); avoid too many small competing widgets; use template variables for region/environment; notes + links for drill to ops dashboards/runbooks. High-altitude answers “Are we on track?” without forcing interpretation of low-level telemetry. — [Datadog executive dashboards (Jan 2026)](https://www.datadoghq.com/blog/datadog-executive-dashboards/)
- AppDeck’s 2026 executive dashboard rules echo the same three tiers: ~20% screen KPI headlines (3-second glance), ~50% trends/comparisons, ~30% detail tables; progressive disclosure for CEO skim vs CFO depth. — [Executive Dashboard Design Best Practices: 10 Rules (2026)](https://appdeck.com/blog/executive-dashboard-design-best-practices)
- DX Organization dashboard puts Core 4 roll-up first; deeper metrics/reports live in additional tabs. Group Overview → PR/Issues lists → Insights/SLAs/Scorecard tasks. Personal fold leads with attention lists. — [DX Dashboard docs](https://docs.getdx.com/dashboard/overview/)
- Linear Dashboards support click-into-chart → filtered issue view without leaving the composition model—overview and drill in one page metaphor. Commure separates daily operational dashboards from longer-interval planning dashboards. — [Linear Dashboards docs](https://linear.app/docs/dashboards); [Commure Linear case](https://linear.app/now/commure-dashboards)
- Faros scorecards: birds-eye organization heatmap first, then individual team detail in the same interactive construct. — [Faros Scorecard Heat Maps](https://www.faros.ai/changelog/introducing-scorecards)
- Liatrio Backstage DORA: **At A Glance** (30-day metrics + trend) then separate Charts modes (component vs service)—portal pattern of summary card → deeper charts. — [Liatrio Backstage DORA plugin](https://github.com/liatrio/backstage-dora-plugin)

### Inferences
- For a **static HTML CTO demo**, above-the-fold should be: (1) attention/status strip, (2) 4–6 health tiles with delta + RAG, (3) compact action queue peek (top 3–5 items). Mid-fold: allocation/cost + people. Below: incident rail detail, hiring pipeline, seeded “drill” panels that look like drawers/tabs without a backend.
- Drill-down in products is usually **filter → entity list → single item**, or **heatmap cell → team dashboard**, or **dashboard link → lower-altitude ops page**. Static demos can simulate with hash tabs, expandable rows, or pre-seeded modal detail.

### Gaps
- Few vendors publish exact pixel/viewport specs for “fold”; fold guidance is editorial (Shopify, Datadog, AppDeck) rather than measured product telemetry.
- Stripe/Shopify/Spotify public posts rarely show the first-viewport composition of an *engineering leadership* home specifically (see last question).

---

## How do they handle "Needs attention" / approvals / blocked PRs / incidents?

### Takeaway
Best-in-class products treat attention as a first-class interaction model: prioritized queues (inbox metaphors), exception lists against explicit norms/SLAs, and push digests—while incidents live as a severity-ranked rail or separate analytics surface linked from the exec overview.

### Cited Findings
- Swarmia **PR inbox** sorts open PRs by next required action; status tabs include Waiting for review, Changes requested, Ready to merge; dedicated **Old** (exceeds max age working agreement) and **Stale** (no activity 24h) views; unlinked PRs called out. Earlier changelog: groups Ready to merge / Waiting for review / In progress; Stale label; aim for “inbox zero.” — [Swarmia PR inbox docs](https://help.swarmia.com/features/managing-pull-requests-in-progress-with-the-pull-request-view); [Working agreement exceptions changelog](https://www.swarmia.com/changelog/2020-11-23-working-agreement-exceptions/)
- Swarmia **working agreements** produce exception lists (past two weeks + active now); **daily digest** to Slack/Teams includes PRs needing action, issues, and agreement exceptions; weekly **Signals** digest for metric shifts. — [Working agreements docs](https://help.swarmia.com/features/working-agreements); [Team notifications docs](https://help.swarmia.com/settings/team/team-notifications); [Drive continuous improvement](https://help.swarmia.com/guides/drive-continuous-improvement)
- DX Personal dashboard: **PRs waiting for review**, open PRs, open issues. Group/org: Insights flag notable PR-pattern changes weekly; managers configure alerts for stalled PRs/pending reviews; Scorecard tasks tab lists outstanding initiative tasks. — [DX Dashboard docs](https://docs.getdx.com/dashboard/overview/); [DX team dashboards](https://getdx.com/team-dashboards/)
- Linear Commure **Engineering Hygiene Review**: high-priority issues for next cycle, outstanding bugs, missing estimates, unassigned tickets, metadata gaps—explicit prep queue for planning ceremonies. SLA Tracking dashboard for P0/P1/P2 hit/miss. — [Commure Linear Dashboards](https://linear.app/now/commure-dashboards)
- Jellyfish EM case study: dashboards spotlight **at-risk deliverables**, priorities, and green/yellow/red goal indicators so red items drive action without manager prompting. — [Jellyfish dashboards EM story](https://jellyfish.co/blog/how-jellyfish-dashboards-transformed-how-i-approach-my-job-as-an-engineering-manager/)
- PagerDuty: account analytics emphasize interruptions and ack rate alongside MTTA/MTTR—attention framed as operational load, with drill to Incident Activity report. — [PagerDuty Analytics Dashboard](https://docs.pagerduty.com/incident-management/analytics/dashboard)
- FireHydrant: analytics for high-impact/repeat issues; MTTx by severity/service/team; user grouping for responder burden; AI summaries for exec communication. — [FireHydrant Improve](https://firehydrant.com/improve/); [MTTx Analytics](https://docs.firehydrant.com/docs/analytics-mttx-analytics)
- Agile Analytics Backstage plugin (open example): **Insights** as ordered follow-ups (“must-do first”) with status and linked Jira; morning **signals** (SLO over budget, bus-factor risk); error budgets sorted lowest-first. — [Agile Analytics Backstage](https://agileanalytics.cloud/backstage)

### Inferences
- Pattern library for static demos:
  - **Hero attention strip**: count badges — open Sev-1s, SLA breaches, PRs waiting on you/org, hiring offers pending.
  - **Action queue**: ranked list with type chip (Incident / Review / Blocked / Approval / Hiring), age, owner, one-line reason, faux primary button.
  - **Norms/SLA exceptions**: “Working agreement” or “Policy” label explaining *why* an item is elevated (stale >24h, review >SLA).
  - **Incident rail**: severity, service, age, commander; link affordance to “ops detail” panel (even if seeded).
- Approvals (budget, headcount, exception to freeze) are underrepresented in eng-intelligence product UIs; those usually live in HRIS/ITSM/finance tools. CTO demos often **seed** a small Approvals subsection to feel executive-complete even when vendors don’t show it.

### Gaps
- Limited public detail on how Jellyfish/Faros specifically render a unified cross-domain “Needs attention” inbox spanning incidents + PRs + hiring (most products silo domains).
- GitHub org insights historically emphasized activity charts more than action queues; modern GitHub “insights” product surfaces evolve frequently and were not fully re-audited screenshot-by-screenshot for 2026 in this pass.

---

## What visual languages avoid the purple BI-dashboard cliché while staying executive-readable?

### Takeaway
Credible exec visual language is restraint: neutral grounds, one primary data hue (blue/teal/ink), semantic RAG only for status, large typographic KPIs with deltas, sparse charts—not rainbow tiles, gauge fetish, or decorative purple-indigo gradients.

### Cited Findings
- AppDeck 2026 guidance: semantic color sparingly (green on-track, red off-track, amber warning, gray neutral); charts in brand-neutral blues/grays/teals; reserve green/red for status; avoid rainbow bars, bright card backgrounds, >4 colors per chart; strong hierarchy (headline KPIs 2–3× supporting). — [Executive Dashboard Design Best Practices](https://appdeck.com/blog/executive-dashboard-design-best-practices)
- ACM eye-tracking study: color overuse/misuse did not reduce decision *accuracy* but increased fixation time (~28s vs ~22s)—cognitive delay from distraction; recommend highlighting only task-relevant areas. — [CACM: How Colors in Business Dashboards Affect Decision Making](https://cacm.acm.org/research/how-colors-in-business-dashboards-affect-users-decision-making/)
- Finance-oriented palette guidance (illustrative): cut rainbow dashboards to neutral background + one primary + one accent + locked RAG status set; related series via opacity, not new hues. (Note: one example palette uses warm cream `#F5F1EA`—a common AI-default; treat as “neutral discipline” lesson, not a mandatory look.) — [PSG: Dashboard Color Palette](https://phoenixstrategy.group/blog/best-color-palettes-for-financial-dashboards)
- Edward Tufte discussion: skepticism of dial/gauge metaphors for multivariate business; red-yellow-green status is culturally and contextually flawed if used without narrative context; prefer showing the data itself. — [Tufte: Executive dashboards notebook](https://www.edwardtufte.com/notebook/executive-dashboards/)
- Shopify: whitespace, consistent heading hierarchy, deltas for context; remove non-goal metrics. — [Shopify product-thinking dashboards](https://shopify.engineering/make-dashboards-using-product-thinking-approach)
- Datadog: simplicity-first; plain-language titles (“Checkout conversion rate” not “CX metrics”); gauges OK for SLO/uptime when stakeholder-friendly; pair reliability with business impact; Groups for sectioning. Integration dashboard guidelines: semantic formatting for thresholds; query values with timeseries sparkline backgrounds. — [Datadog executive dashboards](https://www.datadoghq.com/blog/datadog-executive-dashboards/); [Datadog integration dashboard guidelines](https://datadoghq.dev/integrations-core/guidelines/dashboards/)
- Stripe merchant dashboard redesign case (not eng-ops, but executive-grade product UI): unify IA, responsive complex tables/filters, themable design tokens, careful dark mode, accessibility-driven contrast—signals “credible” via system restraint more than chart chrome. — [Matt Ström-Awn: Stripe Merchant Dashboard](https://mattstromawn.com/projects/stripe-dashboard/)
- UX critique pattern: when every KPI is highlighted, none are; subtraction + grouping restored glanceability. — [Prismic Reflections: Dashboard UX psychology](https://www.prismicreflections.com/blog/psychology-behind-great-dashboard-design)

### Inferences
- For a static CTO demo that avoids purple-BI / cream-serif / dark-glow clichés: use **cool neutrals or soft paper gray**, **ink/charcoal type**, **one steel-blue or desaturated teal** for primary series, **amber/red only on attention strip and off-track tiles**, dense but calm tables, thin rules instead of heavy card chrome, optional subtle grid/noise—not gradients as the hero.
- Heatmaps (Faros scorecards, Backstage health) stay executive-readable when cells use a **sequential or diverging status scale** with legend, not categorical candy colors.
- Typography > ornament: large number, small label, micro sparkline, Δ vs prior period.

### Gaps
- Few eng-intelligence vendors publish design-system tokens or intentional “anti-BI” brand guidelines; visual claims often inferred from marketing screenshots of uneven fidelity.
- Academic color guidance is general BI, not eng-specific; transferability is by analogy.

---

## Any published screenshots or docs of Stripe/Shopify/Spotify/Google eng leadership ops views?

### Takeaway
Public material from these companies covers **dashboard craft and internal analytics platforms**, not transparent “CTO home screen” screenshots of engineering leadership ops; transferable lessons are inverted-pyramid IA, quality frameworks, and altitude separation—not copyable layouts of private eng-leader consoles.

### Cited Findings
- **Shopify**: Engineering blog teaches product-thinking dashboard process and inverted-pyramid layout for stakeholder dashboards; audience examples include senior leadership monitoring business conditions—not a published eng-org operating system UI. — [Shopify Engineering dashboard article](https://shopify.engineering/make-dashboards-using-product-thinking-approach)
- **Spotify**: 2024 Engineering post on scaling high-quality dashboards (Tableau + Looker Studio), Dashboard Quality Framework (Vital Signs + Spicy Design Checklist → Low/High/Golden), and Dashboard Portal catalog for discovery—process/governance, not a CTO eng scorecard screenshot. — [Spotify: Unlocking Insights with High-Quality Dashboards at Scale](https://engineering.atspotify.com/2024/8/unlocking-insights-with-high-quality-dashboards-at-scale); related portal design case [Hui Yuan: Spotify Dashboard Portal](https://hui-yuan.org/project/4)
- **Stripe**: Public redesign writing focuses on the **merchant** dashboard (IA unification, responsiveness, theming, a11y)—not an internal engineering leadership ops view. — [Stripe Merchant Dashboard case](https://mattstromawn.com/projects/stripe-dashboard/)
- **Google**: No first-party public “Google eng leadership ops home” screenshot found in this research pass; Spotify’s stack mentions Google Looker Studio as a producer tool, which is not a Google eng-ops UI disclosure. — [Spotify dashboards article](https://engineering.atspotify.com/2024/8/unlocking-insights-with-high-quality-dashboards-at-scale)

### Inferences
- Treat Stripe/Shopify/Spotify as **design-process references**, and treat Jellyfish/DX/Faros/Swarmia/Linear/Datadog/PagerDuty as **product-IA references**.
- Absence of big-tech internal CTO screenshots is itself a constraint: credibility for a demo comes from matching commercial eng-intelligence IA patterns, not from cloning unpublished FAANG internals.

### Gaps
- No reliable public screenshot set of Stripe, Shopify, Spotify, or Google **internal** engineering-leadership / CTO operating dashboards was found.
- Google eng productivity / engops internal tools (if any public talks exist beyond this pass) were not located with citable UI detail here.

---

## Reusable IA catalog for a single-page static HTML CTO demo (live vs seeded)

### Takeaway
A credible static page can seed almost all CTO-decision modules; only true real-time incident/PR streams and computed baselines require live backends—fake freshness timestamps and stable seeded narratives are enough for demo credibility.

### Cited Findings
- Audience-split dashboards are a documented need (Jellyfish EM executive vs team views; Datadog high vs low altitude; DX org/group/personal). — [Jellyfish EM dashboards](https://jellyfish.co/blog/how-jellyfish-dashboards-transformed-how-i-approach-my-job-as-an-engineering-manager/); [Datadog executive dashboards](https://www.datadoghq.com/blog/datadog-executive-dashboards/); [DX Dashboard docs](https://docs.getdx.com/dashboard/overview/)
- Allocation/investment, initiative progress, Core-N/scorecards, PR attention inboxes, SLA hygiene, and incident MTTx analytics are all documented product modules across the landscape (citations in prior sections).
- Open Backstage plugins demonstrate scorecard + insights + error-budget patterns with **demo/sample data modes** suitable for portal demos. — [Agile Analytics Backstage](https://agileanalytics.cloud/backstage); [DORA scorecard plugin](https://github.com/zc149/backstage-plugin-dora-scorecard/)

### Inferences
| IA block | What it shows | Live data needed? | Seedable for static HTML? |
|---|---|---|---|
| **Hero attention strip** | Counts: Sev-1s, SLA breaches, stuck PRs, pending approvals | Live for credibility in production | **Yes**—fixed counts + “Updated 6m ago” |
| **Action queue** | Ranked needs-attention items with type/owner/age/CTA | Live queues | **Yes**—5–8 seeded rows; expand for faux detail |
| **Health tiles** | DORA/Core-4/DevEx index + Δ + RAG | Periodic sync | **Yes**—numbers + sparklines as SVG |
| **Scorecard / heatmap** | Teams × practices | Aggregations | **Yes**—CSS grid heatmap |
| **Risk / incident rail** | Active incidents + error budget burn | Live ops | **Partial**—seed 1–2 active + trend chart; note ops vs CTO |
| **Delivery / initiatives** | Milestone % , risk flags | PPM tools | **Yes** |
| **Allocation / cost** | Roadmap vs KTLO vs unplanned; $ or FTE | Finance + work taxonomy | **Yes**—stacked bars; strongest CTO differentiator |
| **People / hiring / DevEx** | Open reqs, offers, attrition risk, survey pulse | HRIS + surveys | **Yes**—often missing from pure DORA tools; adds exec credibility |
| **Approvals** | Headcount, spend, prod exception | Workflow tools | **Yes**—seed even if rare in eng-intel products |
| **Insights / signals** | Narrative “what changed” | Anomaly detection | **Yes**—2–3 static insight cards with pretend charts |
| **Drill-down** | Team/service/issue lists | Queries | **Simulate** with tabs/modals |

**Ops/SRE vs CTO decision (keep distinct in the demo):**
- Ops: MTTA/MTTR detail, pager interruptions, per-service SLO burn, runbook links, responder burden.
- CTO: allocation vs strategy, hiring/capacity, initiative ROI/cost, org health heatmap, thin incident summary, attention queue spanning delivery + people—not full telemetry.

### Gaps
- No single vendor publicly documents one page that includes *all* of hero strip + action queue + health tiles + incident rail + people + cost; the catalog above is a **synthesis** for demo design, not a clone of one product.
- Cost/$ views are marketed (Faros EngOps, Swarmia capitalization, Jellyfish investment) but detailed UI patterns for “cost” tiles are less documented than allocation percentages.
