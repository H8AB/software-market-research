# Website monitoring: build decision

2026-11-28 · Global English-speaking developer market (not country-segmented) · idea · complete · live 

DEMO: workflow demonstration, not a complete market study. 

## Decision

stop: Do not build an undifferentiated general monitoring product under the two-person-team assumptions. Free SaaS, self-hosting, and tiered paid supply already exist, while no specific wedge or distribution advantage has been established. A shared-operations workflow merits separate assessment, not a build recommendation from this scan. 

Claim references: C1, C2, C3, C4, C5 

## Scope and assumptions

- Buyer: Independent developers and leads of 2–10-person software teams (segment assumption).
- Job: Notice service failures and explain service status to customers.
- Question: Should a two-person team build another general monitoring product?
- Targeted public-source scan: no account registration, hands-on product tests, or private business data.
- Four deliberately selected alternatives; one historical community discussion, not a market census.
- Assume a two-person team without an established exclusive channel or technical advantage.
- The initial segment, team size, and possible workflow wedge are research assumptions.

## Demand

\[C1\] supported · low — Public material establishes at least one shared-service permission problem. Its prevalence and willingness to pay in the target segment remain unknown. [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

One historical first-person request supports problem existence but not market-wide prevalence. / Study the narrower shared-operations job before proposing a permissions product. 

Evidence: E5 

## Competition

\[C2\] supported · medium — The sample includes free SaaS and self-hosted alternatives, creating substitution pressure for a generic monitoring entrant. [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>)

Multiple official sources establish available approaches; experience, reliability, and market share were not tested. / Establish a specific switching reason and distribution advantage. 

Evidence: E1, E2, E4 

## Market potential

\[C3\] supported · medium — Published plans show charging by monitoring frequency, quota, and team capabilities. An entrant’s revenue potential depends on a reachable segment and differentiation. [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S3](<https://www.openstatus.dev/pricing>)

Public prices support the supply structure; entrant potential is an analytical inference, not a revenue fact. / Do not multiply a listed price by an arbitrary industry population. 

Evidence: E1, E2, E3 

\[C7\] unknown · low — Qualified paying-account, conversion, and retention baselines are unavailable, so credible segment TAM/SAM/SOM cannot be calculated. 

The targeted collection did not establish the required scale inputs. / Keep market-size dollars unknown while still giving a conditional directional recommendation. 

Evidence:  

## Distribution

\[C4\] hypothesis · low — Developer communities and template integrations are possible initial channels. 

Reach, acquisition cost, and conversion were not measured. / Keep the route hypothetical until qualified customer access is established. 

Evidence:  

## Risks

\[C5\] hypothesis · low — A lower price alone may not induce switching; self-hosting users may prefer control and self-maintenance. [S1](<https://uptimerobot.com/pricing/>) [S2](<https://betterstack.com/pricing>) [S4](<https://github.com/louislam/uptime-kuma>)

This risk is inferred from free and self-hosted alternatives, not demonstrated buyer interviews. / Assess switching effort, data-control preferences, and buyer budget. 

Evidence: E1, E2, E4 

\[C6\] supported · medium — Conflicting SSL descriptions prevent a definite statement about free-plan eligibility. [S1](<https://uptimerobot.com/pricing/>)

The conflict was visible on the same page; it was retained rather than resolved by assumption. / Recheck decision-relevant plan details before procurement or equivalence claims. 

Evidence: E6 

## Competitors and substitutes

### UptimeRobot · direct

General external availability monitoring and status pages. 

Observed 2026-11-28: free USD 0; Solo annual comparison starts at USD 108/year. Dynamic configuration and taxes were not verified. [S1](<https://uptimerobot.com/pricing/>)

- Conflicting free SSL wording; no logged-in or reliability test.

### Better Stack · adjacent

Broader platform combining monitoring with incident management. 

Observed 2026-11-28: personal-project free tier USD 0/month; paid licenses and add-ons are not equivalent to a monitoring-only plan. [S2](<https://betterstack.com/pricing>)

- Complete cost for a configured team was not calculated.

### OpenStatus · direct

Monitoring and status pages. 

Observed 2026-11-28: Starter USD 30/month or USD 300/year. Taxes and add-on costs were not verified. [S3](<https://www.openstatus.dev/pricing>)

- Alert quality, support response, and target-customer retention are unknown.

### Uptime Kuma · substitute

Self-hosted open-source monitoring alternative. 

Observed 2026-11-28: open-source software; infrastructure and maintenance cost is unknown, not zero total cost. [S4](<https://github.com/louislam/uptime-kuma>)

- No deployment test; a historical feature request does not prove current feature absence.

No quantitative market model; see gaps. 

## Validation experiments

### 1. Optional follow-up: a shared-incident workflow could justify a narrower product.

- If exploring further, recruit eight teams with a recent incident and review the actual workflow. No interviews or outreach have been performed.
- Repeated concrete losses and teams accepting a clearly priced pilot.
- Pass threshold: Exploratory only: at least 4/8 describe the same repeated loss and at least two accept a priced pilot; not a statistical market estimate.
- If failed: Stop or change the segment if existing solutions suffice or no buyer accepts the pilot price.
- 3 person-days (estimate)
- Claims: C1, C3, C4, C5

## Counterarguments and revisit triggers

- An existing concentrated customer channel or specialized deployment need could change the segment-level case.
- Published paid plans demonstrate commercial supply, not a new entrant’s achievable revenue.
- Reassess if an underserved recurring job and an accessible buyer segment can be established.

## Gaps and sampling limitations

- Four selected alternatives are not a representative market sample.
- No interviews, paid experiments, campaigns, or hands-on product tests were performed.
- No qualified-account, conversion, retention, CAC, or delivery-cost baseline; no market-size dollars were fabricated.
- One historical discussion is insufficient for current buyer-demand prevalence or independent counterevidence.
- Prices are public-page observations, not guaranteed checkout totals; no original-page archive is included.

## Evidence ledger

\[E1\] fact / competition / Page observed 2026-11-28 — The free plan lists 50 monitors and a five-minute interval; paid Solo offers a shorter interval. [S1](<https://uptimerobot.com/pricing/>)

Plan-page claims only; alert accuracy was not tested. 

\[E2\] fact / competition / Page observed 2026-11-28 — The personal-project free tier lists 10 monitors/heartbeats and one status page. [S2](<https://betterstack.com/pricing>)

Vendor-defined free-tier eligibility is not evidence of customer or revenue scale. 

\[E3\] fact / competition / Page observed 2026-11-28 — Starter lists USD 30/month or USD 300/year, equivalent to USD 25/month on annual billing. [S3](<https://www.openstatus.dev/pricing>)

Billing cadences are separate; taxes, add-ons, and checkout totals were not verified. 

\[E4\] fact / competition / Page observed 2026-11-28 — The open-source project documents a self-hosted monitoring tool and Docker deployment. [S4](<https://github.com/louislam/uptime-kuma>)

Self-hosting still entails infrastructure, upgrades, backups, and maintenance; total cost is unmeasured. 

\[E5\] fact / demand / Original request: 2021-07-30; pinned maintainer note: 2026-01-13; accessed: 2026-11-28 — A user co-hosting services with friends asked to restrict edits to other users’ monitors and notification settings. [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

A self-selected historical request does not establish current segment prevalence or willingness to pay. 

\[E6\] fact / risks / Page observed 2026-11-28 — The same pricing page contains conflicting descriptions of free SSL eligibility. [S1](<https://uptimerobot.com/pricing/>)

Current logged-in functionality and plan configuration were not tested. 

\[E7\] fact / competition / Page observed 2026-11-28 — The observed annual comparison lists Solo from USD 108/year; the entry Solo tier lists 10 monitors. [S1](<https://uptimerobot.com/pricing/>)

USD 108/12 = USD 9/month on annual billing. Other products have different quotas; checkout totals were not verified. 

\[E8\] fact / competition / Page observed 2026-11-28 — The pricing FAQ lists a free Hobby plan with one monitor, one status page, and a minimum ten-minute interval. [S3](<https://www.openstatus.dev/pricing>)

Public plan description, not hands-on testing; quotas differ from paid Starter. 

## Sources

\[S1\] UptimeRobot pricing · UptimeRobot · official · accessed 2026-11-28 · published unknown [S1](<https://uptimerobot.com/pricing/>)

Dynamic plan configuration and billing toggles may change display. Conflicting SSL descriptions remain unresolved; checkout was not verified. 

\[S2\] Better Stack pricing · Better Stack · official · accessed 2026-11-28 · published unknown [S2](<https://betterstack.com/pricing>)

Official product description, not an independent usability or reliability test. 

\[S3\] OpenStatus pricing · OpenStatus · official · accessed 2026-11-28 · published unknown [S3](<https://www.openstatus.dev/pricing>)

Official product description, not an independent usability or reliability test. 

\[S4\] Uptime Kuma repository · Uptime Kuma project · official · accessed 2026-11-28 · published unknown [S4](<https://github.com/louislam/uptime-kuma>)

Project documentation and installation approaches were inspected; no deployment was tested and stars are not treated as customers. 

\[S5\] User-management request \#128 · Uptime Kuma community participants · customer · accessed 2026-11-28 · published 2021-07-30 [S5](<https://github.com/louislam/uptime-kuma/issues/128>)

Historical feature request and maintainer context. It supports expressed demand, not current feature absence or willingness to pay. 

## Search log

| Query | Channel | Outcome | Note |
| --- | --- | --- | --- |
| site:uptimerobot.com pricing | public web search + page read | read | Read plan details and inspect free/paid terms. |
| site:betterstack.com uptime pricing | public web search + page read | read | Read official pricing. |
| site:openstatus.dev pricing | public web search + page read | read | Read monthly and annual pricing separately. |
| site:github.com louislam uptime-kuma issues multi user support | public web search + page read | read | Read repository and issue \#128; do not infer current feature absence. |

Checks cover structure and arithmetic, not source authenticity or semantic correctness. 
