# Website monitoring: complete market-entry report

2026-12-20 · Global English-speaking developer market (not country-segmented) · idea · complete · live

DEMO: workflow demonstration, not a complete market study.

## Decision

stop: Stop the generic monitor for two founders with no owned channel. Free checks and existing client reporting leave no demonstrated reason to switch. A single-client, two-provider report remains a research question. No standalone payment or reachable buyer base was verified.

Claim references: C2, C7, C8, C11, C14, C16, C19, C20

## Scope and assumptions

- Buyer: Solo developers, small SaaS teams and web agencies; buying roles differ by segment (analytical grouping).
- Job: Notice service failures and explain service status to customers.
- Question: Can a two-person entrant win in generic monitoring, agency monitoring, or a narrow integration workflow?
- Targeted public-source research; no logged-in product tests or private financial records.
- Ten selected products, four vendor stories including one related party, three discussion threads, one review, one service offer and one vendor cohort. No representative survey.
- Assume two founders without an owned distribution channel. Economics use stated planning inputs, not observed operating results.
- The initial segment, team size, and possible workflow wedge are research assumptions.

## Demand

\[C1\] supported · low — One Uptime Kuma thread requests restricted editing for friends sharing services. [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

The request and reactions come from the same thread. The author describes no agency buying decision. / Do not infer reporting needs or payment from roles or reactions.

Evidence: E5, E17

\[C9\] supported · low — One vendor story connects a missed API outage to monitoring adoption. [S12](<https://betterstack.com/customers/clearmyinbox/>)

A selected story cannot identify typical behavior or causal effects. / Use late detection as a possible trigger. Budget remains unknown.

Evidence: E15

\[C10\] supported · low — Two Uptime Kuma requests address roles and multi-location probes feeding one system. [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

Both requests originated in 2021 in one project. / Keep probe location, vendor count and client reporting separate.

Evidence: E5, E14

\[C18\] supported · medium — Automation and consolidation are documented reasons for adopting a synthetic-monitoring provider; this does not prove demand for a new reporting add-on. [S15](<https://www.checklyhq.com/pricing/>) [S16](<https://www.checklyhq.com/case-study/truelayer/>) [S17](<https://www.checklyhq.com/case-study/consensys/>)

Supplier-published cases; outcomes not independently verified. / Compare the actual workflow and consolidation alternative.

Evidence: E23, E24, E25

\[C20\] unknown · low — Frequency, avoidable work and standalone willingness to pay for a two-provider client report remain unknown. [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

A question, a review and a service bundle concern different jobs. No verified standalone transaction. / No paid demand or obtainable market can be inferred.

Evidence: E30, E32, E33

\[C21\] supported · medium — Oh Dear reports a 1.9-minute median outage duration in its monitored cohort for Jan–Nov 2026. [S19](<https://ohdear.app/uptime-statistics>)

One vendor dataset. Incident duration, affected sites and time online have different bases. / No site-wide extrapolation, avoided loss or revenue estimate.

Evidence: E27, E34

## Competition

\[C2\] supported · medium — Free hosted tiers and a self-hosted option cover basic checks in this sample. [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

Multiple official sources establish available approaches; experience, reliability, and market share were not tested. / Establish a specific switching reason and distribution advantage.

Evidence: E1, E2, E4, E8, E26

\[C8\] supported · medium — Oh Dear advertises scoped access and monthly reports with attribution. UptimeRobot lists white-label status pages. [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

Two official descriptions concern different deliverables. / Check the required output and branding separately.

Evidence: E9, E10, E11, E22

\[C16\] hypothesis · low — For a two-person team without a distribution advantage, the public evidence favors stopping a generic clone and investigating only a bounded integration opportunity. [S1](<https://uptimerobot.com/pricing/>) [S4](<https://github.com/louislam/uptime-kuma>) [S6](<https://ohdear.app/for/web-agencies>) [S8](<https://uptimerobot.com/agency/>) [S13](<https://status.betterstack.com/incident/1097882>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Established supply raises the switching hurdle. Team capacity and channel access are assumed. / Reopen only with a buyer, incremental value and a feasible channel.

Evidence: E1, E4, E9, E11, E16, E29, E31

\[C17\] supported · medium — Instatus Starter lists five team members and two on-call staff. [S9](<https://instatus.com/pricing>)

One plan comparison defines both quotas. / Price the actual on-call roster.

Evidence: E12

\[C19\] supported · medium — MainWP and WP Client Reports list external monitoring integrations and branded client reporting. [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Two product descriptions establish advertised coverage. / Check simultaneous aggregation before describing a gap.

Evidence: E29, E31

## Market potential

\[C3\] supported · medium — Published offers vary by monitoring interval, quotas and team entitlements. [S1](<https://uptimerobot.com/pricing/>) [S3](<https://www.openstatus.dev/pricing>) [S9](<https://instatus.com/pricing>)

Public prices support the supply structure; entrant potential is an analytical inference, not a revenue fact. / Do not multiply a listed price by an arbitrary industry population.

Evidence: E1, E3, E7, E12, E20

\[C7\] unknown · low — Qualified paying-account, conversion, and retention baselines are unavailable, so credible segment TAM/SAM/SOM cannot be calculated.

The targeted collection did not establish the required scale inputs. / Keep market-size dollars unknown while still giving a conditional directional recommendation.

Evidence:

\[C12\] supported · medium — Pricing units vary across sites, responder licenses and audience quotas; generic per-monitor comparison misses the buyer’s actual bill. [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

Published units are identifiable. Equivalent configured totals are missing. / Compare one fixed workload before ranking costs.

Evidence: E13, E19, E22

\[C14\] hypothesis · low — An agency retaining two providers for one client might value a reconciled monthly report. [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

A historical question concerns separate site groups. Existing tools advertise integrations. Consolidation may remove the job. / Test a shared reporting period, missing data and client isolation against native exports.

Evidence: E10, E25, E29, E30, E31, E32

## Distribution

\[C4\] hypothesis · low — Developer communities and template integrations are possible initial channels.

Reach, acquisition cost, and conversion were not measured. / Keep the route hypothetical until qualified customer access is established.

Evidence:

\[C13\] supported · low — A founder cites peers’ status pages. Two vendors publish agency-specific offers. [S12](<https://betterstack.com/customers/clearmyinbox/>) [S8](<https://uptimerobot.com/agency/>) [S6](<https://ohdear.app/for/web-agencies>)

One discovery account supplies no conversion denominator. / Keep acquisition cost and qualified reach unknown.

Evidence: E15, E11, E9

## Risks

\[C5\] hypothesis · low — A lower price alone may not induce switching; self-hosting users may prefer control and self-maintenance. [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>)

This risk is inferred from free and self-hosted alternatives, not demonstrated buyer interviews. / Assess switching effort, data-control preferences, and buyer budget.

Evidence: E1, E2, E4

\[C6\] supported · medium — The public pricing text does not resolve which SSL checks are free. [S1](<https://uptimerobot.com/pricing/>)

The conflict was visible on the same page; it was retained rather than resolved by assumption. / Recheck decision-relevant plan details before procurement or equivalence claims.

Evidence: E6

\[C11\] hypothesis · low — Alert quality and access-control changes could consume recurring engineering time. [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

One incident and one project dependency give no effort distribution. / Cost the alerting and reporting paths separately.

Evidence: E16, E17

\[C15\] hypothesis · low — An upstream feature or bundled provider can erase a thin add-on advantage; permissions alone should not anchor a new company. [S7](<https://ohdear.app/features/client-reporting>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S3](<https://www.openstatus.dev/pricing>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Adjacent suppliers already bundle parts. Future roadmap and timing remain unknown. / Check whether one native export removes the proposed advantage.

Evidence: E10, E17, E20, E29, E31

## Competitors and substitutes

### UptimeRobot · direct

General external availability monitoring and status pages.

Observed 2026-12-20: free USD 0; Solo annual comparison starts at USD 108/year. Dynamic configuration and taxes were not verified. [S1](<https://uptimerobot.com/pricing/>) [S8](<https://uptimerobot.com/agency/>)

- Conflicting free SSL wording; no logged-in or reliability test.

### Better Stack · adjacent

Broader platform combining monitoring with incident management.

Better Stack Responder displays USD 34 per license per month on monthly billing and USD 29 per month on annual billing. Monitoring quotas and add-ons require separate costing. [S2](<https://betterstack.com/pricing>)

- Complete cost for a configured team was not calculated.

### OpenStatus · direct

Monitoring and status pages.

Observed 2026-12-20: Starter USD 30/month or USD 300/year. Taxes and add-on costs were not verified. [S3](<https://www.openstatus.dev/pricing>)

- Alert quality, support response, and target-customer retention are unknown.

### Uptime Kuma · substitute

Self-hosted open-source monitoring alternative.

Observed 2026-12-20: open-source software; infrastructure and maintenance cost is unknown, not zero total cost. [S4](<https://github.com/louislam/uptime-kuma>)

- No deployment test; a historical feature request does not prove current feature absence.

### Oh Dear · direct

Agency operations: site health, client access and reporting.

Per monitored-site tiers; numeric configured quote not established in this scan. [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S14](<https://ohdear.app/pricing>)

- Native mixed-provider aggregation and implementation quality not verified.

### Instatus · direct

Bundled monitoring, status pages and on-call.

Instatus Starter lists 15 monitors, 5 team members and 2 people on call. Pro displays USD 20/month per team or USD 15/month billed yearly. [S9](<https://instatus.com/pricing>)

- Headline and annual comparison. Extras and checkout unverified.

### Atlassian Statuspage · adjacent

Incident communication and controlled audiences.

Public Hobby USD 29/month, observed 2026-12-20; not an equivalent monitor bundle. [S10](<https://www.atlassian.com/software/statuspage/pricing>)

- Subscriber migration and full configured cost not tested.

### Checkly · adjacent

Code-based API and browser workflows.

Run quotas and plan limits; full configured cost not verified. [S15](<https://www.checklyhq.com/pricing/>)

- Comparable total cost and product usability not tested.

### MainWP · adjacent

Managed WordPress sites and reporting

Free monitoring add-on. Pro Reports belongs to MainWP Pro. Configured total unknown. [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>)

- Page does not establish concurrent imports in one client's report.

### WP Client Reports · adjacent

Scheduled WordPress reports with monitoring integrations

Lite and Pro. Scheduling and integrations listed for Pro. Total cost unverified. [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

- Product listing. Concurrent data reconciliation unverified.

No quantitative market model; see gaps.

## Decision-depth analysis

The strongest counterexample to a new reporting tool is an existing WordPress workflow. Its integrations are documented. A repeated, costly gap after using them remains unverified.

### Segments and switching triggers

- name: Solo / hobby
- buyer: User = operator; budget unverified
- trigger: An incident is discovered too late
- workaround: Free SaaS or self-hosted checks
- paid switch: Would need a costly unmet task beyond uptime alerts
- verdict: Do not enter with lower price: the cash-price floor is already zero.

Claims: C2, C9 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S12](<https://betterstack.com/customers/clearmyinbox/>)

- name: Small SaaS team
- buyer: Engineering lead; budget owner may differ
- trigger: Customer-facing outage; coordination overhead
- workaround: Monitor + incident platform + status page
- paid switch: Fewer missed incidents or less work, enough to justify migration
- verdict: Feature parity is weak: trust, history and notification routing must also move.

Claims: C9, C11, C12 [S12](<https://betterstack.com/customers/clearmyinbox/>) [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

- name: Agency / managed clients
- buyer: Possible buyer is an agency owner. Budget unverified
- trigger: Portfolio grows; access and reporting repeat
- workaround: Native reports, WordPress plugins or manual exports
- paid switch: One client needs two providers and measurable savings after review
- verdict: Agency-only positioning is insufficient. A narrow integration remains a hypothesis.

Claims: C8, C14, C19, C20 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

### Competitive structure

- name: UptimeRobot
- wins on: Free entry plus agency upsell
- switching cost: Monitors, alert routes and page URLs
- entrant response: Price cuts alone lack a switching benefit

Claims: C2, C8 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

- name: Better Stack
- wins on: Monitoring connected to incident response
- switching cost: On-call rules and incident workflow
- entrant response: Avoid replacing the full operational stack

Claims: C11, C12 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

- name: OpenStatus
- wins on: Team collaboration and regional options
- switching cost: Notification configuration and retained history
- entrant response: “Team” or “private checks” alone is not novel

Claims: C3, C15 [S1](<https://uptimerobot.com/pricing/>) [S3](<https://www.openstatus.dev/pricing>) [S9](<https://instatus.com/pricing>) [S7](<https://ohdear.app/features/client-reporting>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

- name: Uptime Kuma
- wins on: Self-hosted control; open-source entry
- switching cost: Local data and maintenance preferences
- entrant response: A probe request cannot establish SaaS buying intent

Claims: C2, C10, C15 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S11](<https://github.com/louislam/uptime-kuma/issues/84>) [S7](<https://ohdear.app/features/client-reporting>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

- name: Oh Dear
- wins on: Agency reports and client scoping bundled
- switching cost: Client setup, historical reports and trust
- entrant response: Directly challenges the obvious agency wedge

Claims: C8 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

- name: Instatus
- wins on: Monitor / communication / on-call bundle
- switching cost: Public page, subscribers and notification paths
- entrant response: A lighter UI needs a specific workflow gain

Claims: C17 [S9](<https://instatus.com/pricing>)

- name: Atlassian Statuspage
- wins on: Audience controls and tiered governance
- switching cost: Subscriber lists, custom domains and processes
- entrant response: A status page is not just a page to clone

Claims: C12 [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

- name: Checkly
- wins on: Developer workflow and automated setup
- switching cost: Code, alert routing and operational ownership
- entrant response: A generic automation or AI wrapper is insufficient

Claims: C18 [S15](<https://www.checklyhq.com/pricing/>) [S16](<https://www.checklyhq.com/case-study/truelayer/>) [S17](<https://www.checklyhq.com/case-study/consensys/>)

- name: MainWP
- wins on: Managed WordPress sites and reporting
- switching cost: Existing site lists and report templates
- entrant response: Check whether the same report can join two providers

Claims: C19, C14 [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

- name: WP Client Reports
- wins on: Scheduled WordPress reports with monitoring integrations
- switching cost: Client history and delivery preferences
- entrant response: Compare the actual maintenance report before adding another tool

Claims: C19, C20 [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

### Acquisition mechanisms

- name: High-intent search
- entry: Agency monitoring and client-reporting queries
- incumbent advantage: Incumbents have dedicated segment pages
- constraint: Search volume, rankings and CPC not collected
- next move: Investigate job-specific terms only; do not budget generic ads from absent CPC data

Claims: C8, C13 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>) [S12](<https://betterstack.com/customers/clearmyinbox/>)

- name: Public pages / integrations
- entry: Vendor attribution and a task-specific adapter
- incumbent advantage: Existing installed tools already appear to peers
- constraint: Visibility does not quantify conversion; integrations need stable interfaces
- next move: Check the chosen connector and export format before assuming access to its users

Claims: C13, C14 [S12](<https://betterstack.com/customers/clearmyinbox/>) [S8](<https://uptimerobot.com/agency/>) [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

- name: Existing agency relationships
- entry: A partner that already operates client sites
- incumbent advantage: Service providers already have account trust
- constraint: This team has no stated partner or qualified account list
- next move: Keep this route conditional; required contacts are a threshold, not a pipeline forecast

Claims: C8, C13, C16 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>) [S12](<https://betterstack.com/customers/clearmyinbox/>) [S1](<https://uptimerobot.com/pricing/>) [S4](<https://github.com/louislam/uptime-kuma>) [S13](<https://status.betterstack.com/incident/1097882>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

### Thesis tests and reversal conditions

- thesis: “The category is too crowded to enter”
- support: Free and bundled substitutes reduce generic pricing power
- counterevidence: A vendor story describes adoption after late detection. Cost is unverified.
- resolution: Reject this team’s generic clone, not all future entrants
- reversal: A documented owned channel or unmet high-value job changes the case

Claims: C2, C9, C16 [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S12](<https://betterstack.com/customers/clearmyinbox/>) [S6](<https://ohdear.app/for/web-agencies>) [S8](<https://uptimerobot.com/agency/>) [S13](<https://status.betterstack.com/incident/1097882>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

- thesis: Do agencies need a separate reporting tool?
- support: One reviewer reports sending uptime to clients. A separate question covers two site groups.
- counterevidence: MainWP and WP Client Reports already list integrations. Changing providers could remove the join.
- resolution: Same-client reconciliation remains unverified.
- reversal: Require evidence of repeated manual work, insufficient exports and a separate budget.

Claims: C14, C19, C20 [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

- thesis: “Small scope means low operating cost”
- support: Reusing existing monitors avoids building a probe network
- counterevidence: Auth, stale data, false alerts and support still create ongoing work
- resolution: Start read-only with bounded connectors; no reliability promise without delivery evidence
- reversal: Recompute using scoped costs; halt if viable pricing exceeds buyer value or capacity

Claims: C11, C14, C15 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S3](<https://www.openstatus.dev/pricing>)

### Conditional execution path

- stage: Resolve the exact job
- deliverable: Can MainWP or WP Client Reports combine two providers for one client in the same month? Check how each export handles missing data and manual review.
- effort: 2–3 person-days, estimate
- dependency: Current public docs and versioned examples; access not assumed
- gate: Stop if either export suffices. Otherwise, verify recurring time costs and a separate budget before building.

Claims: C8, C14, C19, C20 [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

- stage: Bound a read-only slice
- deliverable: Two authorized connectors → tenant mapping → stale-data flag → reviewable report export
- effort: 8–12 person-days, estimate
- dependency: Stable documented interfaces; isolated credentials; no custom probes, SMS or SSO in this slice
- gate: No tenant leakage; source/time traceable; if credentials or APIs are unreliable, stop or narrow

Claims: C11, C14, C15 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S3](<https://www.openstatus.dev/pricing>)

- stage: Apply the commercial gate
- deliverable: Replace support-cost assumptions; identify a concrete first-account route and acceptable price
- effort: 2–3 person-days for costing, estimate
- dependency: No validated payment or retention yet; sales cycle excluded from effort estimate
- gate: No broader build until contribution, service capacity and buyer value fit; evidence may come from public material or optional pilots

Claims: C7, C11, C12, C14 [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>) [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

### Economic thresholds: assumed inputs, not forecasts

\{"currency": "USD", "paying\_unit": "One paying organization", "monthly\_prices": \[9, 29, 79\], "base\_price": 29, "monthly\_fixed\_cost": 6000, "variable\_cost\_per\_account": 4, "payment\_fee\_rate": 0.03, "hourly\_support\_cost": 30, "support\_minutes": \[10, 30, 60\], "base\_support\_minutes": 10, "monthly\_support\_hours": 40, "onboarding\_hours": 2, "payback\_months": 6, "acquisition\_rates": \[0.01, 0.03, 0.05\]\}

- All numbers here are analyst-selected planning inputs; the price ladder is not evidence of willingness to pay.
- USD 6,000 monthly fixed budget covers non-support engineering and fixed operations; per-account support labor is excluded to avoid double-counting.
- USD 4 variable service cost per account-month and 3% payment fee are placeholders, not vendor quotes. USD 30/hour values support and onboarding labor.
- Support capacity is 40 hours/month; onboarding is 2 hours/new account. Six-month acquisition budget assumes full retention and collection for all six months.
- This is a contribution-based operating threshold, not net profit, a revenue forecast or a market-size estimate. No taxes, refunds, bad debt, churn, expansion or stepwise infrastructure growth are modeled.
- Support capacity excludes onboarding time. Concurrent acquisition would reduce actual capacity; fixed engineering estimates need a scoped architecture.
- Contact-to-paid rates of 1%, 3% and 5% are sensitivity assumptions, not measured conversion. Actual reachable accounts and CAC are unknown.

| Monthly price | Support min/account/month | Contribution | Break-even accounts | Support capacity | Within capacity |
| --- | --- | --- | --- | --- | --- |
| 9 | 10 | -0.27 | not attainable | 240 | False |
| 9 | 30 | -10.27 | not attainable | 80 | False |
| 9 | 60 | -25.27 | not attainable | 40 | False |
| 29 | 10 | 19.13 | 314 | 240 | False |
| 29 | 30 | 9.13 | 658 | 80 | False |
| 29 | 60 | -5.87 | not attainable | 40 | False |
| 79 | 10 | 67.63 | 89 | 240 | True |
| 79 | 30 | 57.63 | 105 | 80 | False |
| 79 | 60 | 42.63 | 141 | 40 | False |

\{'contribution': 19.13, 'breakeven\_accounts': 314, 'capacity\_accounts': 240, 'feasible': False, 'acquisition\_budget': 54.78, 'minimum\_price\_at\_capacity': 35.05154639175258, 'required\_contacts': \[(0.01, 31400), (0.03, 10467), (0.05, 6280)\]\}

The sample favors English-language vendors and WordPress. One of four vendor stories involves a related party. Buyer counts, acquisition costs and support time are unknown.

## Market boundaries: five jobs, different buying decisions

Define the buyer job before counting vendors. A monitor, an incident platform and a client report do not have the same value proposition.

Job / layer: Availability detection · Economic reason to buy: Discover an external failure before users report it. · Observed supply / entrant implication: UptimeRobot, Uptime Kuma: free and self-hosted baselines constrain a generic clone. [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S20](<https://ohdear.app/case-studies/there-there>) [S4](<https://github.com/louislam/uptime-kuma>)

Job / layer: Functional / transaction monitoring · Economic reason to buy: A successful HTTP response can still hide a broken business flow. · Observed supply / entrant implication: Checkly: code and browser workflows already exist. A vertical promise needs specific coverage. [S15](<https://www.checklyhq.com/pricing/>)

Job / layer: Response coordination · Economic reason to buy: Route the right incident to the right owner and preserve history. · Observed supply / entrant implication: Better Stack: replacing alert rules and ownership introduces migration work. [S2](<https://betterstack.com/pricing>) [S12](<https://betterstack.com/customers/clearmyinbox/>)

Job / layer: Customer communication · Economic reason to buy: Explain service status to subscribers and stakeholders. · Observed supply / entrant implication: Statuspage and Instatus: communications budgets are not monitor counts. [S9](<https://instatus.com/pricing>) [S10](<https://www.atlassian.com/software/statuspage/pricing>)

Job / layer: Portfolio accountability · Economic reason to buy: Reduce repeated reporting and make managed service work visible. · Observed supply / entrant implication: Oh Dear: native client reporting means an agency label alone adds little. [S7](<https://ohdear.app/features/client-reporting>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

A founder can compete on a narrow job without rebuilding every layer. The relevant competitor is the buyer’s complete current workflow, including manual handoffs.

A larger bundle is not automatically a better product. Buyers may still value simplicity, but the time saved must exceed migration and another subscription.

Reject the undifferentiated full-stack build. Evaluate each narrower job against its closest incumbent and substitute.

## What public accounts can establish

A service offer, a review and a technical request describe different tasks. None identifies the paying market for this add-on.

Observed case: ClearMyInbox / Better Stack · Mechanism / interpretation: A missed outage creates urgency; external detection becomes part of operations. · Boundary: Vendor-selected; actual payment and a comparable control group are absent. [S12](<https://betterstack.com/customers/clearmyinbox/>)

Observed case: TrueLayer / Checkly · Mechanism / interpretation: Automating setup and alert ownership matters beyond checking availability. · Boundary: Enterprise workflow; the reported 60% effort saving cannot be transferred to a two-person customer. [S16](<https://www.checklyhq.com/case-study/truelayer/>)

Observed case: Consensys / Checkly · Mechanism / interpretation: Tool consolidation can win against a multi-vendor workflow. · Boundary: Reported 40% bill reduction; also counterevidence to selling yet another aggregation layer. [S17](<https://www.checklyhq.com/case-study/consensys/>)

Observed case: There There / Oh Dear · Mechanism / interpretation: Internal health and external reachability differ. · Boundary: Related-party founder relationship: useful technical example, weak independent purchasing evidence. [S20](<https://ohdear.app/case-studies/there-there>)

Observed case: Uptime Kuma \#128 / \#84 · Mechanism / interpretation: Role restrictions and geographically distributed checks were requested. · Boundary: Two 2021 requests in one project. Reactions and clones cannot validate agency demand. [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

Observed case: MainWP community · Mechanism / interpretation: A 2022 question splits ten sites between two services. · Boundary: Different site groups. No evidence of one combined client report or current limitations. [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>)

Observed case: WP Client Reports · Mechanism / interpretation: One reviewer describes sending uptime alongside maintenance work. · Boundary: One 2020 review gives no frequency, payment or labor baseline. [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

Observed case: Inspry maintenance · Mechanism / interpretation: $199/month bundles site maintenance, monitoring and a work report. · Boundary: Service offer only. Do not use it as a software budget. [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

Demand separates into detection, automation and coordination. A paid switch needs a cost or risk improvement at one of these points, not another feature checklist.

Four supplier stories include two Checkly cases and one related-party case. The independent status of the reviewer is unverified.

The sources document offers and individual accounts. Prevalence, unmet work and payment remain unknown.

## Oh Dear outages by event, site and time

Jan–Nov 2026 • Read 2026-12-20 • Only sites monitored by Oh Dear. No population or revenue estimate.

Signal: Events · 1.9 min median · Interpretation: One-minute HTTP checks, confirmed from a second location. From first failure to first success. · Product consequence: Failures below one minute excluded. Recovery time cannot identify time spent by staff. [S19](<https://ohdear.app/uptime-statistics>)

Signal: Sites · 67.3% · Interpretation: Share of monitored sites with at least one outage. Each affected site counts once. · Product consequence: Multiple outages can belong to one site. A site is not a paying organization. [S19](<https://ohdear.app/uptime-statistics>)

Signal: Time · 98.74% average uptime · Interpretation: Online time divided by observed time per site. The vendor reports a sample average. · Product consequence: Do not combine with event shares or infer the exact number of sites. [S19](<https://ohdear.app/uptime-statistics>)

Share of recorded outages by recovery time — Oh Dear · 2026 tab · Jan–Nov 2026 · 2,877,729 recorded events. Read 2026-12-20. Values are rounded event shares.

Within 1 hour: 98.8 % [S19](<https://ohdear.app/uptime-statistics>)

1–6 hours: 0.8 % [S19](<https://ohdear.app/uptime-statistics>)

Over 6 hours: 0.4 % [S19](<https://ohdear.app/uptime-statistics>)

Monitoring detects a symptom; avoided loss additionally requires a relevant check, delivered alert and timely human or automated response. These are separate dependencies.

Exact site count, site exposure times and weighting are unknown. A brief failure can still be expensive. Duration cannot price the impact.

Sell a specific reliable outcome and define responsibility. Avoid unsupported claims about money saved or prevented downtime.

## Buyer value and comparable workloads

Compare the cost of completing the job, not isolated sticker prices. Scenarios below are calculations, not vendor quotes or measured savings.

Scenario / assumptions: Assume 20 clients, USD 30/hour and USD 79/month for the tool · Calculation: 15 min saved per client yields USD 150/month, leaving USD 71. Five minutes yields USD 50, a USD 29 shortfall. · Decision meaning: Need 7.9 min/client/month just to cover price before onboarding and review. Actual savings and willingness to pay unknown.

Scenario / assumptions: Functional checks: 10 flows, every 5 min, 30-day month · Calculation: 10 × 12 × 24 × 30 = 86,400 executions; 3 parallel locations = 259,200 · Decision meaning: A run quota, monitor quota and per-site plan are not interchangeable. Duration billing and retries may add usage. [S15](<https://www.checklyhq.com/pricing/>)

Scenario / assumptions: Availability: one endpoint, every 5 min vs every 1 min · Calculation: 8,640 vs 43,200 scheduled executions per 30 days, before retries · Decision meaning: Five times the executions does not imply five times the buyer value. Incident length and response delay matter. [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

A viable price must fit between incremental buyer value and the supplier’s cost to serve. The prior USD 29/79 ladder only tests supplier economics; this chapter exposes the buyer-side constraint.

Time saved may be redeployed rather than reduce payroll. Do not count the same avoided work both as cash savings and recovered revenue.

Before choosing a plan, specify endpoints/flows, locations, interval, duration, seats, retention, subscribers and overages. Leave configured totals unknown until the full basket is verified.

## Entry options: compare the business, not just the feature

Qualitative judgments under the two-founder / no-owned-channel assumption. No numerical opportunity score is invented.

Option: Generic low-cost monitor · Reason it might win: Simple onboarding; broad audience · Closest countercase: Free commercial SaaS and open-source alternatives · Decision: Do not fund a parity build [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>) [S4](<https://github.com/louislam/uptime-kuma>)

Option: Agency-branded suite · Reason it might win: Repeat client reporting and access management · Closest countercase: Oh Dear and UptimeRobot already address the segment · Decision: Reject positioning alone as differentiation [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

Option: AI setup assistant · Reason it might win: Reduce configuration effort · Closest countercase: Incumbent agent setup is already documented · Decision: Treat as a feature, not a proven moat [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

Option: Two-provider report · Reason it might win: Retain both tools for one client · Closest countercase: MainWP or WP Client Reports may suffice. Consolidation removes the join. · Decision: Unverified. No build until exports, time lost and budget are established. [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Option: Setup / migration service first · Reason it might win: Potentially monetize a finite task before recurring software · Closest countercase: Service labor limits scale; no customers or payment established · Decision: Only relevant with existing domain access; outside current evidence [S16](<https://www.checklyhq.com/case-study/truelayer/>)

The cheapest build is not necessarily the cheapest business. An add-on avoids a probe network but inherits integrations and support. Services change the business model rather than prove SaaS potential.

A founder with existing agency customers, a proprietary workflow or proven distribution could rationally choose differently. This report has no evidence of those advantages.

Current choice: stop generic development. Preserve the mixed-stack idea only as a narrow, reversible research option.

## Market potential: from websites to paying organizations

The denominator is an organization with an unmet job and reachable buying process. Websites, stars and outage events are different units. Equal-width gates show qualification logic, not known population sizes.

Filter: Category universe · What must be established: Organizations that operate relevant services, in a specified geography · Current knowledge / consequence: Unknown; do not multiply all websites by a subscription price

Filter: Serviceable job · What must be established: One client requires both tools and a consolidated report · Current knowledge / consequence: Unknown. Exclude cases solved by native reporting, existing plugins or a single provider. [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Filter: Reachable buyer · What must be established: Named route, buyer authority and repeatable acquisition effort · Current knowledge / consequence: No qualified account list; required contacts are not available leads

Filter: Economic minimum · What must be established: Enough retained accounts within support and acquisition capacity · Current knowledge / consequence: Assumed USD 29 plan needs 314 accounts but supports 240; USD 79 needs 89 with 10 min support/account

An attractive global market can still be inaccessible. Conversely, a small reachable niche may sustain two founders. Until the qualified denominator exists, thresholds are more defensible than a TAM headline.

No market growth rate or revenue share is estimated. Case studies demonstrate mechanisms, not prevalence or willingness to pay for this product.

The alternative remains inconclusive on scale. A favorable cost scenario alone cannot upgrade it to “worth building.”

## Operating risks that change product scope

These are engineering and business judgments tied to observed category behavior, not measured incident probabilities.

Failure mode: Stale or missing upstream data · Consequence: A green report can falsely imply everything is healthy · Scope / acceptance boundary: Show source time and unknown state; never convert missing data to uptime

Failure mode: False alert / correlated failure · Consequence: Support load and lost trust; one probe is not proof of customer impact · Scope / acceptance boundary: Read-only initial slice; preserve upstream event context and ownership [S13](<https://status.betterstack.com/incident/1097882>) [S19](<https://ohdear.app/uptime-statistics>)

Failure mode: Tenant and credential confusion · Consequence: Wrong client report or cross-tenant exposure · Scope / acceptance boundary: Per-tenant credentials, mapping review, isolated exports, revocation test

Failure mode: Connector/API changes · Consequence: Maintenance grows with connector versions, not only customer count · Scope / acceptance boundary: Cap supported connectors; version fixtures and test rate limits

Failure mode: Onboarding consumes support capacity · Consequence: Growth can exhaust labor before steady-state break-even · Scope / acceptance boundary: 40 h less 10 × 2 h leaves 20 h. At 10 min each, capacity is 120 closing accounts including 10 new and 110 retained.

The existing 240-account capacity is a steady-state ceiling. It excludes onboarding and cannot describe a growth month without adjustment. Integration support also makes a constant cost per account optimistic.

Better automation or narrower connectors could reduce work; higher touch onboarding could increase it. Neither is measured here.

If a narrow prototype is later justified, start with historical, read-only reports. Exclude paging, SLA promises and automatic client delivery until reliability and tenant isolation are established.

## Growth, budget and delivery: scenario stress test

At the same assumed 10 new accounts/month and 3% monthly churn, both the current and higher-price-only paths first exceed delivery capacity in M15. The higher-price path becomes monthly nonnegative in M15, the same month it becomes infeasible. Reducing onboarding to 0.5 h permits a nonnegative month in M14 without a capacity breach within the horizon, but cumulative investment is still unrecovered at M24.

- All scenario inputs are analyst-selected stress-test assumptions, not observed acquisition, retention or willingness to pay. The same 10 new accounts/month at USD 29 and USD 79 is a deliberate ceteris-paribus comparison, not a demand claim.
- Start with zero customers. At each month boundary, churn applies to opening accounts, then new accounts are added. Closing accounts receive one full modeled month of revenue and support; no daily proration, expansion or refunds.
- Fixed budget, payment fee, variable cost, support minutes and hourly labor value come from the shared economics model. Onboarding and ongoing support consume the same 40 h/month; acquisition labor must be included in the assumed USD 150 cost per new account.
- An assumed USD 8,000 upfront build budget is deducted at M0. Balances include valued labor, so they represent a modeled resource budget rather than an audited cash-flow statement. No tax, credit terms, financing, stepwise hiring or infrastructure expansion is modeled.
- Capacity is not silently increased or demand clipped. A dashed line after the first breach shows an infeasible unconstrained continuation; its profit is not an achievable result under the stated resource limit.
- Monthly operating break-even differs from recovering all accumulated losses. Scenario comparisons are sensitivity illustrations, not probabilities or statistical confidence intervals.

### Current price / process

| Assumed input | Value |
| --- | --- |
| New accounts / month | 10 |
| Monthly churn | 3.0% |
| Price / account / month | USD 29.00 |
| Onboarding hours / new account | 2 |
| Acquisition spend / new account | USD 150.00 |

| Modeled output | Result |
| --- | --- |
| Monthly contribution / account | USD 19.13 |
| First delivery capacity breach | M15 |
| First nonnegative month before breach | Not reached within horizon |
| First cumulative recovery before breach | Not reached within horizon |
| Hours short at first breach | 0.37 h |
| First cumulative recovery, unconstrained | Not reached within horizon |
| Peak cumulative deficit, unconstrained | USD 156,280.82 |
| End cumulative balance, unconstrained | USD -156,280.82 |

Rows after a capacity breach are unconstrained extrapolations. Balances include valued labor, not a cash-flow forecast.

| Month | Active accounts | Onboarding + support h | Operating balance / USD | Cumulative balance / USD | Over capacity |
| --- | --- | --- | --- | --- | --- |
| 1 | 10.00 | 21.67 | -7,908.70 | -15,908.70 | No |
| 2 | 19.70 | 23.28 | -7,723.14 | -23,631.84 | No |
| 3 | 29.11 | 24.85 | -7,543.14 | -31,174.98 | No |
| 4 | 38.24 | 26.37 | -7,368.55 | -38,543.53 | No |
| 5 | 47.09 | 27.85 | -7,199.19 | -45,742.73 | No |
| 6 | 55.68 | 29.28 | -7,034.92 | -52,777.65 | No |
| 7 | 64.01 | 30.67 | -6,875.57 | -59,653.22 | No |
| 8 | 72.09 | 32.01 | -6,721.00 | -66,374.22 | No |
| 9 | 79.92 | 33.32 | -6,571.07 | -72,945.29 | No |
| 10 | 87.53 | 34.59 | -6,425.64 | -79,370.94 | No |
| 11 | 94.90 | 35.82 | -6,284.57 | -85,655.51 | No |
| 12 | 102.05 | 37.01 | -6,147.73 | -91,803.24 | No |
| 13 | 108.99 | 38.17 | -6,015.00 | -97,818.24 | No |
| 14 | 115.72 | 39.29 | -5,886.25 | -103,704.50 | No |
| 15 | 122.25 | 40.37 | -5,761.37 | -109,465.86 | Yes |
| 16 | 128.58 | 41.43 | -5,640.22 | -115,106.09 | Yes |
| 17 | 134.72 | 42.45 | -5,522.72 | -120,628.80 | Yes |
| 18 | 140.68 | 43.45 | -5,408.74 | -126,037.54 | Yes |
| 19 | 146.46 | 44.41 | -5,298.17 | -131,335.71 | Yes |
| 20 | 152.07 | 45.34 | -5,190.93 | -136,526.64 | Yes |
| 21 | 157.51 | 46.25 | -5,086.90 | -141,613.54 | Yes |
| 22 | 162.78 | 47.13 | -4,985.99 | -146,599.54 | Yes |
| 23 | 167.90 | 47.98 | -4,888.11 | -151,487.65 | Yes |
| 24 | 172.86 | 48.81 | -4,793.17 | -156,280.82 | Yes |

### Higher price only

| Assumed input | Value |
| --- | --- |
| New accounts / month | 10 |
| Monthly churn | 3.0% |
| Price / account / month | USD 79.00 |
| Onboarding hours / new account | 2 |
| Acquisition spend / new account | USD 150.00 |

| Modeled output | Result |
| --- | --- |
| Monthly contribution / account | USD 67.63 |
| First delivery capacity breach | M15 |
| First nonnegative month before breach | Not reached within horizon |
| First cumulative recovery before breach | Not reached within horizon |
| Hours short at first breach | 0.37 h |
| First cumulative recovery, unconstrained | Not reached within horizon |
| Peak cumulative deficit, unconstrained | USD 58,841.36 |
| End cumulative balance, unconstrained | USD -39,355.56 |

Rows after a capacity breach are unconstrained extrapolations. Balances include valued labor, not a cash-flow forecast.

| Month | Active accounts | Onboarding + support h | Operating balance / USD | Cumulative balance / USD | Over capacity |
| --- | --- | --- | --- | --- | --- |
| 1 | 10.00 | 21.67 | -7,423.70 | -15,423.70 | No |
| 2 | 19.70 | 23.28 | -6,767.69 | -22,191.39 | No |
| 3 | 29.11 | 24.85 | -6,131.36 | -28,322.75 | No |
| 4 | 38.24 | 26.37 | -5,514.12 | -33,836.86 | No |
| 5 | 47.09 | 27.85 | -4,915.39 | -38,752.26 | No |
| 6 | 55.68 | 29.28 | -4,334.63 | -43,086.89 | No |
| 7 | 64.01 | 30.67 | -3,771.29 | -46,858.18 | No |
| 8 | 72.09 | 32.01 | -3,224.85 | -50,083.04 | No |
| 9 | 79.92 | 33.32 | -2,694.81 | -52,777.85 | No |
| 10 | 87.53 | 34.59 | -2,180.66 | -54,958.51 | No |
| 11 | 94.90 | 35.82 | -1,681.94 | -56,640.46 | No |
| 12 | 102.05 | 37.01 | -1,198.19 | -57,838.64 | No |
| 13 | 108.99 | 38.17 | -728.94 | -58,567.58 | No |
| 14 | 115.72 | 39.29 | -273.77 | -58,841.36 | No |
| 15 | 122.25 | 40.37 | 167.74 | -58,673.62 | Yes |
| 16 | 128.58 | 41.43 | 596.01 | -58,077.61 | Yes |
| 17 | 134.72 | 42.45 | 1,011.43 | -57,066.18 | Yes |
| 18 | 140.68 | 43.45 | 1,414.39 | -55,651.79 | Yes |
| 19 | 146.46 | 44.41 | 1,805.25 | -53,846.54 | Yes |
| 20 | 152.07 | 45.34 | 2,184.40 | -51,662.14 | Yes |
| 21 | 157.51 | 46.25 | 2,552.16 | -49,109.98 | Yes |
| 22 | 162.78 | 47.13 | 2,908.90 | -46,201.08 | Yes |
| 23 | 167.90 | 47.98 | 3,254.93 | -42,946.15 | Yes |
| 24 | 172.86 | 48.81 | 3,590.58 | -39,355.56 | Yes |

### Higher price / lean onboarding

| Assumed input | Value |
| --- | --- |
| New accounts / month | 10 |
| Monthly churn | 3.0% |
| Price / account / month | USD 79.00 |
| Onboarding hours / new account | 0.5 |
| Acquisition spend / new account | USD 150.00 |

| Modeled output | Result |
| --- | --- |
| Monthly contribution / account | USD 67.63 |
| First delivery capacity breach | Not reached within horizon |
| First nonnegative month before breach | M14 |
| First cumulative recovery before breach | Not reached within horizon |
| Hours short at first breach | — |
| First cumulative recovery, unconstrained | Not reached within horizon |
| Peak cumulative deficit, unconstrained | USD 52,717.58 |
| End cumulative balance, unconstrained | USD -28,555.56 |

Rows after a capacity breach are unconstrained extrapolations. Balances include valued labor, not a cash-flow forecast.

| Month | Active accounts | Onboarding + support h | Operating balance / USD | Cumulative balance / USD | Over capacity |
| --- | --- | --- | --- | --- | --- |
| 1 | 10.00 | 6.67 | -6,973.70 | -14,973.70 | No |
| 2 | 19.70 | 8.28 | -6,317.69 | -21,291.39 | No |
| 3 | 29.11 | 9.85 | -5,681.36 | -26,972.75 | No |
| 4 | 38.24 | 11.37 | -5,064.12 | -32,036.86 | No |
| 5 | 47.09 | 12.85 | -4,465.39 | -36,502.26 | No |
| 6 | 55.68 | 14.28 | -3,884.63 | -40,386.89 | No |
| 7 | 64.01 | 15.67 | -3,321.29 | -43,708.18 | No |
| 8 | 72.09 | 17.01 | -2,774.85 | -46,483.04 | No |
| 9 | 79.92 | 18.32 | -2,244.81 | -48,727.85 | No |
| 10 | 87.53 | 19.59 | -1,730.66 | -50,458.51 | No |
| 11 | 94.90 | 20.82 | -1,231.94 | -51,690.46 | No |
| 12 | 102.05 | 22.01 | -748.19 | -52,438.64 | No |
| 13 | 108.99 | 23.17 | -278.94 | -52,717.58 | No |
| 14 | 115.72 | 24.29 | 176.23 | -52,541.36 | No |
| 15 | 122.25 | 25.37 | 617.74 | -51,923.62 | No |
| 16 | 128.58 | 26.43 | 1,046.01 | -50,877.61 | No |
| 17 | 134.72 | 27.45 | 1,461.43 | -49,416.18 | No |
| 18 | 140.68 | 28.45 | 1,864.39 | -47,551.79 | No |
| 19 | 146.46 | 29.41 | 2,255.25 | -45,296.54 | No |
| 20 | 152.07 | 30.34 | 2,634.40 | -42,662.14 | No |
| 21 | 157.51 | 31.25 | 3,002.16 | -39,659.98 | No |
| 22 | 162.78 | 32.13 | 3,358.90 | -36,301.08 | No |
| 23 | 167.90 | 32.98 | 3,704.93 | -32,596.15 | No |
| 24 | 172.86 | 33.81 | 4,040.58 | -28,555.56 | No |

To reopen investment, replace assumed acquisition and retention with credible evidence, show that the higher price preserves sufficient buyer value, and demonstrate the reduced onboarding workload. A smaller initial scope must also reduce the fixed build/operating budget; price alone does not solve delivery.

## Validation experiments

### 1. Optional desk check of a same-client reporting gap

- Compare dated public sample exports from both WordPress tools against one client, two providers and one month. Record unknown fields separately.
- Provider attribution, common period, missing intervals and review effort.
- Pass threshold: Further research only if observable manual reconciliation remains after available exports. Payment requires separate evidence.
- If failed: Stop if native output suffices. Keep undocumented behavior unknown.
- 1 person-days (estimate)
- Claims: C14, C19, C20

## Counterarguments and revisit triggers

- A missed outage may prompt adoption. A historical reviewer also describes communicating uptime to clients. Either job could matter without requiring a new product.
- A team with an owned agency customer base or a valuable existing integration could have a different acquisition cost and recommendation.
- A public feature page can overstate practical fit. A narrow workflow may remain underserved even when a feature is listed.
- Reconsider only if independent records show repeated same-client reconciliation, inadequate substitutes, measurable net savings and standalone budget. Stop if native exports suffice.
- Replace assumed economics with a scoped support/hosting estimate and a concrete qualified-account access route; recompute capacity and acquisition budget.

## Gaps and sampling limitations

- The sample favors English-language vendors and WordPress tools. Four vendor stories include a related party. Two of three discussion threads share one project.
- Clones, stars, reactions and feature requests cannot identify buying organizations. The lone review is self-selected. No outreach, trials, checkout or transaction verification.
- Oh Dear’s 2026 tab covers Jan–Nov. Site count, weighting and raw logs unavailable for independent reproduction. No generalization to the web or to small teams.
- No verified budget for this add-on, need frequency, conversion, retention, CAC or support workload. Market size remains unknown.
- Public terms may change. No archived originals, checkout or live integration tests. Screenshots retain their November capture dates.

## Claim ledger

\[C1\] supported / low — One Uptime Kuma thread requests restricted editing for friends sharing services. [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

The request and reactions come from the same thread. The author describes no agency buying decision. Do not infer reporting needs or payment from roles or reactions.

\[C2\] supported / medium — Free hosted tiers and a self-hosted option cover basic checks in this sample. [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>) [S3](<https://www.openstatus.dev/pricing>) [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

Multiple official sources establish available approaches; experience, reliability, and market share were not tested. Establish a specific switching reason and distribution advantage.

\[C3\] supported / medium — Published offers vary by monitoring interval, quotas and team entitlements. [S1](<https://uptimerobot.com/pricing/>) [S3](<https://www.openstatus.dev/pricing>) [S9](<https://instatus.com/pricing>)

Public prices support the supply structure; entrant potential is an analytical inference, not a revenue fact. Do not multiply a listed price by an arbitrary industry population.

\[C4\] hypothesis / low — Developer communities and template integrations are possible initial channels.

Reach, acquisition cost, and conversion were not measured. Keep the route hypothetical until qualified customer access is established.

\[C5\] hypothesis / low — A lower price alone may not induce switching; self-hosting users may prefer control and self-maintenance. [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>)

This risk is inferred from free and self-hosted alternatives, not demonstrated buyer interviews. Assess switching effort, data-control preferences, and buyer budget.

\[C6\] supported / medium — The public pricing text does not resolve which SSL checks are free. [S1](<https://uptimerobot.com/pricing/>)

The conflict was visible on the same page; it was retained rather than resolved by assumption. Recheck decision-relevant plan details before procurement or equivalence claims.

\[C7\] unknown / low — Qualified paying-account, conversion, and retention baselines are unavailable, so credible segment TAM/SAM/SOM cannot be calculated.

The targeted collection did not establish the required scale inputs. Keep market-size dollars unknown while still giving a conditional directional recommendation.

\[C8\] supported / medium — Oh Dear advertises scoped access and monthly reports with attribution. UptimeRobot lists white-label status pages. [S6](<https://ohdear.app/for/web-agencies>) [S7](<https://ohdear.app/features/client-reporting>) [S8](<https://uptimerobot.com/agency/>) [S14](<https://ohdear.app/pricing>)

Two official descriptions concern different deliverables. Check the required output and branding separately.

\[C9\] supported / low — One vendor story connects a missed API outage to monitoring adoption. [S12](<https://betterstack.com/customers/clearmyinbox/>)

A selected story cannot identify typical behavior or causal effects. Use late detection as a possible trigger. Budget remains unknown.

\[C10\] supported / low — Two Uptime Kuma requests address roles and multi-location probes feeding one system. [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

Both requests originated in 2021 in one project. Keep probe location, vendor count and client reporting separate.

\[C11\] hypothesis / low — Alert quality and access-control changes could consume recurring engineering time. [S13](<https://status.betterstack.com/incident/1097882>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

One incident and one project dependency give no effort distribution. Cost the alerting and reporting paths separately.

\[C12\] supported / medium — Pricing units vary across sites, responder licenses and audience quotas; generic per-monitor comparison misses the buyer’s actual bill. [S10](<https://www.atlassian.com/software/statuspage/pricing>) [S2](<https://betterstack.com/pricing>) [S14](<https://ohdear.app/pricing>)

Published units are identifiable. Equivalent configured totals are missing. Compare one fixed workload before ranking costs.

\[C13\] supported / low — A founder cites peers’ status pages. Two vendors publish agency-specific offers. [S12](<https://betterstack.com/customers/clearmyinbox/>) [S8](<https://uptimerobot.com/agency/>) [S6](<https://ohdear.app/for/web-agencies>)

One discovery account supplies no conversion denominator. Keep acquisition cost and qualified reach unknown.

\[C14\] hypothesis / low — An agency retaining two providers for one client might value a reconciled monthly report. [S7](<https://ohdear.app/features/client-reporting>) [S17](<https://www.checklyhq.com/case-study/consensys/>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S23](<https://wordpress.org/plugins/wp-client-reports/>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

A historical question concerns separate site groups. Existing tools advertise integrations. Consolidation may remove the job. Test a shared reporting period, missing data and client isolation against native exports.

\[C15\] hypothesis / low — An upstream feature or bundled provider can erase a thin add-on advantage; permissions alone should not anchor a new company. [S7](<https://ohdear.app/features/client-reporting>) [S5](<https://github.com/louislam/uptime-kuma/issues/128>) [S3](<https://www.openstatus.dev/pricing>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Adjacent suppliers already bundle parts. Future roadmap and timing remain unknown. Check whether one native export removes the proposed advantage.

\[C16\] hypothesis / low — For a two-person team without a distribution advantage, the public evidence favors stopping a generic clone and investigating only a bounded integration opportunity. [S1](<https://uptimerobot.com/pricing/>) [S4](<https://github.com/louislam/uptime-kuma>) [S6](<https://ohdear.app/for/web-agencies>) [S8](<https://uptimerobot.com/agency/>) [S13](<https://status.betterstack.com/incident/1097882>) [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Established supply raises the switching hurdle. Team capacity and channel access are assumed. Reopen only with a buyer, incremental value and a feasible channel.

\[C17\] supported / medium — Instatus Starter lists five team members and two on-call staff. [S9](<https://instatus.com/pricing>)

One plan comparison defines both quotas. Price the actual on-call roster.

\[C18\] supported / medium — Automation and consolidation are documented reasons for adopting a synthetic-monitoring provider; this does not prove demand for a new reporting add-on. [S15](<https://www.checklyhq.com/pricing/>) [S16](<https://www.checklyhq.com/case-study/truelayer/>) [S17](<https://www.checklyhq.com/case-study/consensys/>)

Supplier-published cases; outcomes not independently verified. Compare the actual workflow and consolidation alternative.

\[C19\] supported / medium — MainWP and WP Client Reports list external monitoring integrations and branded client reporting. [S21](<https://mainwp.com/mainwp-uptime-monitoring/>) [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Two product descriptions establish advertised coverage. Check simultaneous aggregation before describing a gap.

\[C20\] unknown / low — Frequency, avoidable work and standalone willingness to pay for a two-provider client report remain unknown. [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>) [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>) [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

A question, a review and a service bundle concern different jobs. No verified standalone transaction. No paid demand or obtainable market can be inferred.

\[C21\] supported / medium — Oh Dear reports a 1.9-minute median outage duration in its monitored cohort for Jan–Nov 2026. [S19](<https://ohdear.app/uptime-statistics>)

One vendor dataset. Incident duration, affected sites and time online have different bases. No site-wide extrapolation, avoided loss or revenue estimate.

## Evidence ledger

\[E1\] fact / competition / 2026-12-20 — Free lists 50 monitors with five-minute checks for personal and commercial use. Solo lists 60-second checks. [S1](<https://uptimerobot.com/pricing/>)

Advertised limits. No performance or eligibility test.

\[E2\] fact / competition / 2026-12-20 — The personal-project free tier lists 10 monitors/heartbeats and one status page. [S2](<https://betterstack.com/pricing>)

Vendor-defined free-tier eligibility is not evidence of customer or revenue scale.

\[E3\] fact / competition / 2026-12-20 — Starter lists USD 30/month or USD 300/year, equivalent to USD 25/month on annual billing. [S3](<https://www.openstatus.dev/pricing>)

Billing cadences are separate; taxes, add-ons, and checkout totals were not verified.

\[E4\] fact / competition / 2026-12-20 — The open-source project documents a self-hosted monitoring tool and Docker deployment. [S4](<https://github.com/louislam/uptime-kuma>)

Self-hosting still entails infrastructure, upgrades, backups, and maintenance; total cost is unmeasured.

\[E5\] fact / demand / 2021-07-30 — On 2021-07-30 one person co-hosting with friends requested roles so friends could add monitors without editing others’ monitors or notifications. [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

One feature request. No evidence of agency reporting, purchase intent or prevalence.

\[E6\] fact / risks / 2026-12-20 — The Free feature list mentions SSL and domain expiry. The comparison text suggests paid access for SSL monitoring. [S1](<https://uptimerobot.com/pricing/>)

Icons and distinct SSL checks may explain the ambiguity. Free entitlement remains unverified.

\[E7\] fact / competition / 2026-12-20 — The observed annual comparison lists Solo from USD 108/year; the entry Solo tier lists 10 monitors. [S1](<https://uptimerobot.com/pricing/>)

USD 108/12 = USD 9/month on annual billing. Other products have different quotas; checkout totals were not verified.

\[E8\] fact / competition / 2026-12-20 — The pricing FAQ lists a free Hobby plan with one monitor, one status page, and a minimum ten-minute interval. [S3](<https://www.openstatus.dev/pricing>)

Public plan description, not hands-on testing; quotas differ from paid Starter.

\[E9\] fact / competition / 2026-12-20 — Oh Dear describes site-specific guest access, grouping by tags and routing by site. [S6](<https://ohdear.app/for/web-agencies>)

No tenant isolation or adoption test.

\[E10\] fact / competition / 2026-12-20 — Monthly reports are enabled per monitor for up to five recipients. They cover the previous month and support a logo and color. Vendor attribution remains. [S7](<https://ohdear.app/features/client-reporting>)

Partial branding. Delivery and multi-provider coverage untested.

\[E11\] fact / competition / 2026-12-20 — UptimeRobot lists up to 100 white-label status pages on Team and unlimited pages on Scale. [S8](<https://uptimerobot.com/agency/>)

A public status page does not establish a monthly client report workflow.

\[E12\] fact / competition / 2026-12-20 — Instatus Starter lists 15 monitors, 5 team members and 2 people on call. Pro displays USD 20/month per team or USD 15/month billed yearly. [S9](<https://instatus.com/pricing>)

Headline and annual comparison. Extras and checkout unverified.

\[E13\] fact / competition / 2026-12-20 — Public Hobby is USD 29/month; free includes 100 subscribers and 25 components. Higher tiers add audience and governance features. [S10](<https://www.atlassian.com/software/statuspage/pricing>)

Public description; usage quality, adoption and realized economic value were not tested.

\[E14\] fact / demand / 2021-07-19 — Issue \#84 requests remote checks from multiple locations feeding a single central Uptime Kuma instance. [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

Same project as \#128. Multiple locations do not imply multiple providers or agency buying.

\[E15\] fact / demand / Case date unknown — In Better Stack’s story a solo founder reports discovering a roughly two-week API outage via a bill, seeing peers’ status pages and adding three monitors and a page. [S12](<https://betterstack.com/customers/clearmyinbox/>)

Vendor selection. No verified loss, payment or adoption rate.

\[E16\] fact / risks / 2026-10-21 — The provider reported erroneous single-region downtime notifications and recommended multi-region monitoring after a network incident. [S13](<https://status.betterstack.com/incident/1097882>)

One incident establishes an operational failure mode, not a vendor-wide error rate.

\[E17\] fact / risks / 2026-01-11 to 2026-01-13 updates / 2026-12-20 status and reactions — Issue \#128 was Open with 348 thumbs-up and 37 rocket reactions on the opening post. The timeline marks it blocked by BetterAuth \#6200 on Jan 11. The Jan 13 update links \#6200 and \#6276 and discusses review effort. [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

Same thread as E5. Reactions may overlap and change. No customer count, shipping commitment or product test.

\[E18\] fact / risks / 2026-12-20 — The agency FAQ distinguishes monitoring clients from reselling a monitoring platform under a partnership model. [S8](<https://uptimerobot.com/agency/>)

Product positioning, not a legal interpretation or a confirmed integration agreement.

\[E19\] fact / competition / 2026-12-20 — Better Stack Responder displays USD 34 per license per month on monthly billing and USD 29 per month on annual billing. [S2](<https://betterstack.com/pricing>)

Monitoring quotas and add-ons require separate costing.

\[E20\] fact / competition / 2026-12-20 — Paid plans list unlimited team members, private locations at higher tiers and separately priced white-label options. [S3](<https://www.openstatus.dev/pricing>)

Public description; usage quality, adoption and realized economic value were not tested.

\[E21\] fact / competition / 2026-12-20 — The current repository documents multiple status pages and domain mapping. [S4](<https://github.com/louislam/uptime-kuma>)

Public description; usage quality, adoption and realized economic value were not tested.

\[E22\] fact / competition / 2026-12-20 — Oh Dear lists 10, 25 and 50 site/server allowances on Freelance, Studio and Agency with unlimited users. [S14](<https://ohdear.app/pricing>)

Use capacities only. No configured billing quote.

\[E23\] fact / competition / 2026-12-20 — Checkly Starter lists 25,000 API runs and 3,000 browser runs per month. The page describes Playwright and checks as code. [S15](<https://www.checklyhq.com/pricing/>)

Different run types and billing rules. No equal-cost estimate.

\[E24\] fact / demand / Case period unverified — TrueLayer reports selecting Checkly for Terraform automation and tag-based PagerDuty routing; its reported monitoring effort fell 60%. [S16](<https://www.checklyhq.com/case-study/truelayer/>)

Vendor-selected customer story; reported outcomes, no independent invoice or causal audit.

\[E25\] fact / demand / Case period unverified — Consensys reports consolidating synthetic monitoring around Checkly alongside self-hosted observability, with a reported 40% bill reduction. [S17](<https://www.checklyhq.com/case-study/consensys/>)

Vendor-selected enterprise case; not representative of small teams.

\[E26\] fact / competition / Page updated 2026-07-29 — UptimeRobot describes agent setup with email confirmation and commercial free use subject to fair use, with 50 monitors every five minutes. [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

Same supplier as E1. No setup or account creation performed.

\[E27\] fact / demand / 2026-01 – 2026-11 — Oh Dear recorded 2,877,729 outages on monitored sites. Of those events, 98.8% recovered within an hour, 0.8% in 1–6 hours and 0.4% after six hours. Median recovery was 1.9 minutes. [S19](<https://ohdear.app/uptime-statistics>)

2026 tab read 2026-12-20. One-minute HTTP checks, second-location confirmation, first failure to first success. Events under one minute excluded. Rounded shares, no raw logs.

\[E28\] fact / demand / Case period unverified — The There There case describes an externally unreachable server while internal health remained normal; the page discloses a shared founder relationship. [S20](<https://ohdear.app/case-studies/there-there>)

Related-party example: the quoted Spatie founder is also an Oh Dear co-founder. Not independent buyer validation.

\[E29\] fact / competition / 2026-12-20 — MainWP lists a free add-on for Uptime Robot, Better Uptime, NodePing or Site24x7. Pro Reports lists branded uptime ratios, incident counts and response times. [S21](<https://mainwp.com/mainwp-uptime-monitoring/>)

Page does not establish concurrent imports in one client's report.

\[E30\] fact / demand / 2022-01-29 – 2022-01-30 — A MainWP poster asked about five sites on each of two services. A reply described one selected API list at a time while both services could keep alerting. [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>)

One historical question about separate site groups. No same-client report, current restriction or budget established.

\[E31\] fact / competition / 2026-12-20 — WP Client Reports lists branding, weekly or monthly scheduled delivery and Uptime Robot and Pingdom integrations for Pro. [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Product listing. Concurrent data reconciliation unverified.

\[E32\] fact / demand / 2020-02-17 — A reviewer describes emailing clients a month of maintenance activity including updates and uptime. [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

One self-selected review. No independent confirmation of use, payment, time saved or two-provider reporting.

\[E33\] fact / potential / 2026-12-20 — Inspry advertises WordPress maintenance at $199/month including updates, security, backups, uptime monitoring and a monthly work report. [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

Bundled service asking price. Sales, software spend and inclusion of uptime in the report are unknown.

\[E34\] fact / demand / 2026-01 – 2026-11 — In the same Oh Dear sample, 67.3% of monitored sites had at least one outage. Average uptime across monitored sites was 98.74%. [S19](<https://ohdear.app/uptime-statistics>)

Sites are the denominator for incidence. Uptime uses online time divided by observed time. Exact site count and averaging weights unverified. No generalization to all sites or agencies.

## Sources

\[S1\] UptimeRobot pricing · UptimeRobot · official · accessed 2026-12-20 · published unknown [S1](<https://uptimerobot.com/pricing/>)

Dynamic plan configuration and billing toggles may change display. Conflicting SSL descriptions remain unresolved; checkout was not verified.

\[S2\] Better Stack pricing · Better Stack · official · accessed 2026-12-20 · published unknown [S2](<https://betterstack.com/pricing>)

Official product description, not an independent usability or reliability test.

\[S3\] OpenStatus pricing · OpenStatus · official · accessed 2026-12-20 · published unknown [S3](<https://www.openstatus.dev/pricing>)

Official product description, not an independent usability or reliability test.

\[S4\] Uptime Kuma repository · Uptime Kuma project · official · accessed 2026-12-20 · published unknown [S4](<https://github.com/louislam/uptime-kuma>)

Project documentation and installation approaches were inspected; no deployment was tested and stars are not treated as customers.

\[S5\] User-management request \#128 · Uptime Kuma community participants · customer · accessed 2026-12-20 · published 2021-07-30 [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

Issue body, timeline on 2026-01-11 and pinned update on 2026-01-13. Reactions refer to the opening post and may change.

\[S6\] Oh Dear for web agencies · Oh Dear · official · accessed 2026-12-20 · published unknown [S6](<https://ohdear.app/for/web-agencies>)

Public page read; vendor statements do not establish realized buyer outcomes.

\[S7\] Oh Dear client reporting · Oh Dear · official · accessed 2026-12-20 · published unknown [S7](<https://ohdear.app/features/client-reporting>)

Public page read; vendor statements do not establish realized buyer outcomes.

\[S8\] UptimeRobot agency offering · UptimeRobot · official · accessed 2026-12-20 · published unknown [S8](<https://uptimerobot.com/agency/>)

Public page read; vendor statements do not establish realized buyer outcomes.

\[S9\] Instatus pricing · Instatus · official · accessed 2026-12-20 · published unknown [S9](<https://instatus.com/pricing>)

Separate headline monthly price from the annual plan's monthly equivalent. Team members and on-call staff are different quotas.

\[S10\] Atlassian Statuspage pricing · Atlassian · official · accessed 2026-12-20 · published unknown [S10](<https://www.atlassian.com/software/statuspage/pricing>)

Public page read; vendor statements do not establish realized buyer outcomes.

\[S11\] Uptime Kuma remote executors \#84 · Uptime Kuma community participants · customer · accessed 2026-12-20 · published 2021-07-19 [S11](<https://github.com/louislam/uptime-kuma/issues/84>)

Self-selected historical request, same ecosystem as S5; reactions are not customer counts.

\[S12\] ClearMyInbox customer case · Better Stack · official · accessed 2026-12-20 · published unknown [S12](<https://betterstack.com/customers/clearmyinbox/>)

No publication date confirmed in the case body. Better Stack selected the story. No invoice reviewed.

\[S13\] Better Stack incident: single-region false notifications · Better Stack · official · accessed 2026-12-20 · published 2026-10-21 [S13](<https://status.betterstack.com/incident/1097882>)

One vendor-reported incident; not a comparative reliability statistic.

\[S14\] Oh Dear plan structure · Oh Dear · official · accessed 2026-12-20 · published unknown [S14](<https://ohdear.app/pricing>)

Per-site plan structure verified; configured numeric quote not retained.

\[S15\] Checkly pricing and billing units · Checkly · official · accessed 2026-12-20 · published unknown [S15](<https://www.checklyhq.com/pricing/>)

Current product and quota structure; billing-toggle totals are not an equivalent-cost quote.

\[S16\] TrueLayer external monitoring case · Checkly · official · accessed 2026-12-20 · published unknown [S16](<https://www.checklyhq.com/case-study/truelayer/>)

Vendor-selected customer story; reported outcomes, no independent invoice or causal audit.

\[S17\] Consensys consolidation case · Checkly · official · accessed 2026-12-20 · published unknown [S17](<https://www.checklyhq.com/case-study/consensys/>)

Vendor-selected enterprise case; not representative of small teams.

\[S18\] Agent-assisted monitoring setup · UptimeRobot · official · accessed 2026-12-20 · published unknown [S18](<https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/>)

Page labeled updated 2026-07-29. Same publisher as S1 and S8. Setup was not executed.

\[S19\] Oh Dear website uptime statistics (2026 tab) · Oh Dear · official · accessed 2026-12-20 · published unknown [S19](<https://ohdear.app/uptime-statistics>)

Read 2026 overview, duration table, site frequency, Method and FAQ together. Selected monitored sites, unknown exact site count and weighting. No immutable snapshot or raw records.

\[S20\] There There external outage case · Oh Dear · official · accessed 2026-12-20 · published unknown [S20](<https://ohdear.app/case-studies/there-there>)

Related-party example: the quoted Spatie founder is also an Oh Dear co-founder. Not independent buyer validation.

\[S21\] MainWP uptime monitoring · MainWP · official · accessed 2026-12-20 · published unknown [S21](<https://mainwp.com/mainwp-uptime-monitoring/>)

Read comparison and client reports sections. A supported provider list leaves the join behavior open.

\[S22\] Using multiple uptime monitoring services · MainWP community participants · customer · accessed 2026-12-20 · published 2022-01-29 [S22](<https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470>)

One question and its next-day reply describe a historical setup. One thread counts once.

\[S23\] WP Client Reports plugin listing · WP Client Reports · official · accessed 2026-12-20 · published unknown [S23](<https://wordpress.org/plugins/wp-client-reports/>)

Pro Version Features section. Developer listing hosted on WordPress.org.

\[S24\] Amazing Reports! Lots of Integrations! · WordPress.org reviewer · customer · accessed 2026-12-20 · published 2020-02-17 [S24](<https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/>)

Date shown in the S23 reviews list. The permalink and that excerpt are the same review. Author affiliation unverified.

\[S25\] WordPress maintenance plans · Inspry · official · accessed 2026-12-20 · published unknown [S25](<https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/>)

WordPress Maintenance tier. Service provider's advertised offer, no transactions observed.

## Search log

| Query | Channel | Outcome | Note |
| --- | --- | --- | --- |
| S1–S20 | direct public page reads | read | Reopened the original URLs and checked pricing, requests, cases and incident periods. |
| https://ohdear.app/uptime-statistics | direct public page reads | read | S19 2026 tab checked against duration and site panels. Earlier total unresolved. |
| agency uptime reporting existing UptimeRobot integration client reports monthly MainWP Better Uptime multiple providers | public web search | read | S21–S22 distinguish current listing from historical constraints. |
| site:mainwp.com/kb "Advanced Uptime Monitor" "one" API selected providers monitors at a time | public web search | no\_results | No conclusive current single-client aggregation specification found. |
| WP Client Reports / Pro Version Features / Reviews | direct public page reads | read | Read S23 listing and followed the S24 review permalink. |
| web agency wordpress maintenance plans "uptime monitoring" "monthly report" per month agency care price client site services | public web search | read | S25 offered service bundle. No transaction shown. |
| RFP website maintenance "uptime monitoring" "monthly" reporting maintenance reports website support filetype:pdf uptime monthly reports site:org | public web search | no\_results | No verified standalone add-on purchase retained. Search scope is limited. |
| site:news.ycombinator.com "UptimeRobot" "pay" uptime paid switched monitoring free "we use" | public web search | no\_results | No usable verification of two-provider reporting spend. |
| site:uptimerobot.com pricing | public web search + page read | read | 2026-11-29 archive · Read plan details and inspect free/paid terms. |
| site:betterstack.com uptime pricing | public web search + page read | read | 2026-11-29 archive · Read official pricing. |
| site:openstatus.dev pricing | public web search + page read | read | 2026-11-29 archive · Read monthly and annual pricing separately. |
| site:github.com louislam uptime-kuma issues multi user support | public web search + page read | read | 2026-11-29 archive · Read repository and issue \#128; do not infer current feature absence. |
| site.ohdear.app agencies monitoring client sites reporting | public web search + opened source body | read | 2026-11-29 archive · Found existing agency features; refutes an unoccupied agency wedge. |
| site.uptimerobot.com agency client monitoring multi user | public web search + opened source body | read | 2026-11-29 archive · Read agency FAQ; differentiate brand pages from platform resale. |
| site.instatus.com pricing status page teammates | public web search + opened source body | read | 2026-11-29 archive · Read feature limits; dynamic base price remains unknown. |
| Atlassian Statuspage pricing / Uptime Kuma remote executors \#84 | public web search + opened source body | read | 2026-11-29 archive · Read official price page and original community request. |
| site.betterstack.com customers incident monitoring case study | public web search + opened source body | read | 2026-11-29 archive · Read vendor-selected ClearMyInbox case; treat as reported adoption. |
| site.github.com uptime monitoring false positives status issue | public web search + opened source body | read | 2026-11-29 archive · Followed discovery to official Better Stack incident; no comparative failure rate. |
| Oh Dear marketing retrospective URL | public web search + opened source body | blocked | 2026-11-29 archive · HTTP 410; excluded from factual synthesis. |
| Oh Dear pricing / OpenStatus pricing / Better Stack pricing / Uptime Kuma repository | public web search + opened source body | read | 2026-11-29 archive · Read current plan units and maintained project docs. |
| Checkly pricing, TrueLayer and Consensys cases; UptimeRobot agent setup; Oh Dear uptime cohort and There There case | public web search + opened primary source bodies | read | 2026-11-29 archive · Added buyer mechanisms, adjacent workflow competition, sample limitations and related-party disclosure. No logged-in tests. |

Checks cover structure and arithmetic, not source authenticity or semantic correctness.
