# Uptime monitoring for small teams and agencies

**Local evidence review · 2026-12-20 · Asia/Shanghai**
[Current English report](uptime-report/report.en.html) · [当前中文报告](uptime-report/report.zh-CN.html) · [English data](uptime-scan.json) · [中文数据](uptime-scan.zh-CN.json)

**Decision.** Stop a generic monitoring build for two founders without a distribution channel. Existing hosted and self-hosted options put the cash entry price at zero. Selling a branded report alone also faces incumbent tools. Keep one question open. Does an agency have to retain two providers **for the same client** and manually reconcile a report often enough to justify another subscription? The evidence does not establish this.

**中文摘要**　在两人团队没有自有渠道的假设下，暂缓通用监控开发。厂商已有分站点授权和客户报告。多地探针、两组网站各用一个平台、同一客户合并两个平台的月报是三种不同的任务。第三种的发生频率、手工成本、买方预算均未知。公开资料足以质疑当前方案，无法证明没有市场。

## What changed in the decision

| Question | Strongest evidence for it | Counterevidence or missing link | Judgment |
| --- | --- | --- | --- |
| Is there a detection problem? | S12 describes late detection. S19 records outages in an observed population. | One selected founder story and one vendor cohort lack a small-team sampling frame, switching rate and payment data. | C9, C21 describe the reports. Remove the blanket demand claim. |
| Can a low price win? | A simpler setup could reduce adoption friction. | S1, S3 and S4 offer free or self-hosted entry. S18 describes assisted setup. Migration would still need a benefit. | C2, C5, C16 support a conditional stop. Ease of use and switching remain untested. |
| Is agency branding a gap? | S7 retains attribution and S24 describes reporting work. | S6–S8, S21 and S23 already advertise parts of this job. A status page differs from a monthly report. | C8, C19 establish advertised supply. Actual fit is unknown. |
| Would one more integration sell? | S22 raises two providers. S24 mentions client email. S25 bundles monitoring with maintenance. | Different sites, different authors and different deliverables. S17 also suggests a buyer may consolidate. No verified one-client reconciliation or purchase. | C14 is a hypothesis. C20 is unknown. Do not combine these into a buyer story. |
| Can the team reach and serve enough buyers? | S12 illustrates a discovery path. A higher assumed price lowers the static threshold. | No reachable organization count, qualified conversion, acquisition cost, renewal data or measured support time. | C4, C7, C11, C13. Leave TAM, SAM and SOM unset. |

**Reversal conditions.** Reconsider only if separate, attributable records show recurring reconciliation for one client, a reason to retain both providers, native exports that leave costly work and a budget for the incremental result. Check period alignment, missing intervals, client isolation, review and delivery effort. A satisfactory existing export or cheaper consolidation defeats this idea. A proven distribution channel or different team cost base would change the decision. No interviews, outreach, sign-ins, deployments, checkout or sales experiments were performed.

## Search history and exclusions

The appendix lists eight searches and checks from the 2026-12-20 review first, including three searches with no usable result. The next thirteen rows reproduce the 2026-11-29 snapshot. Their note prefixes mark the snapshot date. Original query strings, channels, outcomes and notes are retained for audit. A snapshot date does not establish the date of each visit. Historical rows add no new sources or current observations.

The earlier Oh Dear marketing retrospective returned HTTP 410 and was excluded. The UptimeRobot customer service article could not be extracted again reliably. Only the readable agency FAQ supported the limited partnership observation. The old review had no keyword volume, CPC or market-share series. No assumption about purchase intent follows from a failed search.

**检索边界**　附录先列本轮 8 条检索记录，再列标明历史快照的 13 条。旧记录不作为本轮访问，也不重复统计。旧版无法读取的营销复盘、无法可靠复提的客户服务文章及缺失的搜索量数据均不支持购买意愿判断。

## Two reproducible source checks

### S19 · Oh Dear statistics

Baseline `4bc8497165e0f2bc27040d9162e257eb7bd7df39` records S19 access on **2026-11-29**. Its E27 and duration chart cite **2,826,015** events for Jan–Nov 2026. That number also appears in both languages of v0.5.0, v0.6.0 and v0.6.1. These local copies repeat one observation. No original dated page capture or public revision ID was available to reproduce the earlier count. An earlier snapshot is plausible, with the cause unresolved. Do not compute a growth rate or splice series.

On **2026-12-20**, open [Oh Dear's statistics](https://ohdear.app/uptime-statistics). Match the **2026** selector and the January–November 2026 caption at the top, in the duration table and in the site frequency panel. Read Method and the calculation FAQ. The user's independent reading matched the five headline values below. Both readings use the same vendor dataset. The page also exposes a March–December 2025 panel. Exclude it, including responses presenting only that period.

| Observation from this 2026 view | Unit and denominator | Use in the current example |
| --- | --- | --- |
| 2,877,729 outages | Recorded events on Oh Dear monitored sites over eleven months. One site may contribute multiple events. | E27, duration chart base |
| 98.8% recovered within an hour, 0.8% in 1–6 hours, 0.4% after six hours | Shares of those events. The displayed shares sum to 100.0% after rounding. | E27, one chart. No exact bucket counts inferred. |
| 1.9 minutes median recovery | Median elapsed time per recorded event, from first failed to first good check. | E27, no inference of staff effort or business impact |
| 67.3% experienced at least one outage | Affected monitored sites divided by monitored sites. Each affected site counts once. | E34, separate site-level row |
| 98.74% average uptime | Time online divided by observed time at site level. Vendor-reported average across monitored sites. | E34, separate time-based row |

Oh Dear describes minute-by-minute HTTP checks with confirmation from a second location. Outages below a minute are excluded. Exact site count, exposure by site, average weights, raw logs, censoring at period boundaries and the buyer mix were not verified. Neither the average nor the median can be recomputed from the duration buckets. Do not extend these rates to all sites or agencies, infer avoided losses, or convert events into paid accounts.

### S5 · Uptime Kuma permissions

Open [issue #128](https://github.com/louislam/uptime-kuma/issues/128) at the canonical numeric URL. Compare the opening request, timeline, pinned update and the reactions **on the opening post**.

| Date | Check | Boundary |
| --- | --- | --- |
| 2021-07-30 | A person hosting with friends asks to let them add monitors while protecting others' monitors and notification settings. | E5 records one role request. No agency or white-label reporting requirement. |
| 2026-01-11 and 2026-01-13 | The timeline marks #128 blocked by BetterAuth #6200. The pinned update references #6200 and #6276 and mentions review effort. | E17 records project context. A dependency establishes neither a release date nor current behavior of every version. |
| 2026-12-20 | Open, 348 thumbs-up and 37 rocket reactions. This read agrees with the user's check. | Dynamic, potentially overlapping reactions. Never add them as distinct people, buyers or votes to pay. |

E5 and E17 belong to one thread. S11 belongs to the same project. Stars, clones, forks, downloads, reactions and comment counts measure platform activity. No private clone analytics were accessed. None of these signals verifies demand, revenue, conversion or willingness to pay.

## Public source ledger

All links below were read on **2026-12-20**. The access date applies to every row. Dates within observations describe events, posts or data periods. Public indexed responses can be cached. Recheck the relevant plan, billing toggle and period when values change. The four homepage images retain their 2026-11-28 capture dates and have no role in current pricing verification.

**Trace an observation** by matching S (URL) → E (evidence and limits) → C (judgment) in either JSON file. [English CSV](uptime-report/evidence.en.csv) and [中文 CSV](uptime-report/evidence.zh-CN.csv) carry the URL for each E row. Access dates are in the source objects and reports. Sources S1–S20 were rechecked, S21–S25 added. Counts refer to URLs, including related publishers and a review mirrored on its plugin page.

| Source and URL | Evidence | What was found and what it constrains |
| --- | --- | --- |
| [S1 · UptimeRobot pricing](https://uptimerobot.com/pricing/) | E1, E6–7 | Free lists commercial use, 50 monitors and 5-minute intervals. Solo starts at USD 108/year for 10 monitors with 60-second checks. Free list mentions SSL expiry while comparison text restricts SSL monitoring. Icons and feature scope leave free eligibility unresolved. |
| [S2 · Better Stack pricing](https://betterstack.com/pricing) | E2, E19 | Personal projects get 10 monitors/heartbeats and one page. Responder license costs USD 34/month monthly or USD 29/month annually. Add-ons change totals. |
| [S3 · OpenStatus pricing](https://www.openstatus.dev/pricing) | E3, E8, E20 | Hobby lists one monitor, one page and a 10-minute minimum interval. Starter lists USD 30/month or USD 300/year. Paid collaboration and optional branding affect comparisons. |
| [S4 · Uptime Kuma README](https://github.com/louislam/uptime-kuma) | E4, E21 | Self-hosting with Docker and multiple status pages with domain mapping are documented. Operating cost and reliability unmeasured. |
| [S5 · Kuma #128](https://github.com/louislam/uptime-kuma/issues/128) | E5, E17 | See the dated check above. One permission request and its follow-up. |
| [S6 · Oh Dear for agencies](https://ohdear.app/for/web-agencies) | E9 | Guest scoping, tags and site routing are advertised. For report branding, prefer the specific FAQ in S7. |
| [S7 · Oh Dear reporting](https://ohdear.app/features/client-reporting) | E10 | Per-monitor opt-in, prior-month email on the first, up to five recipients, logo and accent color. Vendor attribution remains, qualifying the broader S6 wording. |
| [S8 · UptimeRobot agencies](https://uptimerobot.com/agency/) | E11, E18 | FAQ lists up to 100 white-label pages on Team and unlimited on Scale. Client monitoring and resale differ. No proof of a consolidated monthly report. |
| [S9 · Instatus pricing](https://instatus.com/pricing) | E12 | Starter has 15 monitors, five members and two on-call people. Pro headline USD 20/month per team, annual equivalent USD 15/month. Keep seat types distinct. |
| [S10 · Statuspage pricing](https://www.atlassian.com/software/statuspage/pricing) | E13 | Public Free lists 100 subscribers and 25 components. Public Hobby is USD 29/month. This prices communication. |
| [S11 · Kuma #84](https://github.com/louislam/uptime-kuma/issues/84) | E14 | 2021-07-19 request for remote executors serving a single central instance. Multiple locations do not demonstrate multiple providers. |
| [S12 · Better Stack / ClearMyInbox](https://betterstack.com/customers/clearmyinbox/) | E15 | An invoice reportedly exposed a two-week API outage. Founder describes peer pages and setup. No verified payment. Removed 2026-08-10 publication date because the body did not confirm it. |
| [S13 · Better Stack incident](https://status.betterstack.com/incident/1097882) | E16 | 2026-10-21 network incident and incorrect single-region alerts. Multi-region recommendation. One failure mode, no error-rate denominator. |
| [S14 · Oh Dear pricing](https://ohdear.app/pricing) | E22 | Freelance, Studio and Agency list 10, 25 and 50 sites/servers with unlimited users. Billing options preclude a single configured quote here. |
| [S15 · Checkly pricing](https://www.checklyhq.com/pricing/) | E23 | Starter lists 25,000 API and 3,000 browser runs per month. Runs and monitors are different units. |
| [S16 · Checkly / TrueLayer](https://www.checklyhq.com/case-study/truelayer/) | E24 | Terraform and tag-based routing accompany a reported 60% reduction in monitoring time. Supplier-selected enterprise story. |
| [S17 · Checkly / Consensys](https://www.checklyhq.com/case-study/consensys/) | E25 | Consolidation alongside self-hosted observability and a reported 40% monitoring bill reduction. Different outcome from S16. No invoices or causal audit. |
| [S18 · UptimeRobot setup](https://uptimerobot.com/blog/your-ai-agent-can-now-set-up-uptime-monitoring-no-signup-required/) | E26 | Updated 2026-07-29, original publication unconfirmed. Agent setup uses email activation. Commercial free usage subject to fair use. Same publisher as S1 and S8. |
| [S19 · Oh Dear statistics](https://ohdear.app/uptime-statistics) | E27, E34 | See the 2026 tab reconciliation above. One monitored cohort, no buyer sampling frame. |
| [S20 · Oh Dear / There There](https://ohdear.app/case-studies/there-there) | E28 | External access failed despite internal health. The cited Spatie founder also co-founded Oh Dear. Related-party illustration. |
| [S21 · MainWP monitoring](https://mainwp.com/mainwp-uptime-monitoring/) | E29 | Free add-on lists four external providers. Pro Reports includes uptime ratios, incident counts and response times. Concurrent joins unverified. |
| [S22 · MainWP community](https://community.mainwp.com/t/using-multiple-uptime-monitoring-services/4470) | E30 | 2022-01-29 question splits sites 5+5. Next-day reply describes one selected API list with continuing alerts from both. No basis to assert a current restriction. |
| [S23 · WP Client Reports](https://wordpress.org/plugins/wp-client-reports/) | E31 | Pro feature list includes scheduled weekly/monthly branded delivery and Uptime Robot and Pingdom integrations. No simultaneous import verified. |
| [S24 · WordPress review](https://wordpress.org/support/topic/amazing-reports-lots-of-integrations/) | E32 | 2020-02-17 per S23 review list. One reviewer describes emailing clients about updates and uptime. Same review in both places. Role, affiliation, payment and savings unverified. |
| [S25 · Inspry maintenance](https://www.inspry.com/wordpress-services/wordpress-maintenance-and-support/) | E33 | USD 199/month service offer bundles updates, security, backups, monitoring and a work report. No sale, standalone software budget or explicit uptime field in the report established. |

### Search and negative evidence

The JSON search log lists the original source reads and targeted searches. The specific historical-total search was `site:ohdear.app/uptime-statistics outages 2026 hours sample monitoring 2,826,015`. Other discovery queries included the following.

- `site:mainwp.com uptime robot extension client reports Better Uptime monitors multiple services`
- `"uptime monitoring" "client reports" tools we use agency maintenance blog MainWP agency what we use website maintenance clients`
- `"uptime" "client reports" "uptimerobot" site:community.mainwp.com data reports clients reporting issue`
- `site:mainwp.com advanced uptime monitor one at a time service providers reports pro reports tokens`
- `site:mainwp.com "uptime" "tokens" Pro Reports advanced "Uptime Robot" reports API multiple service provider`
- `site:wordpress.org/support/topic uptime robot reports uptime client reporting MainWP managewp pdf`
- `"uptime monitoring" "monthly reports" website maintenance RFP services uptime reports client site:.gov website hosting maintenance`
- `site:gov.uk "uptime monitoring" website maintenance "monthly report" site:contractsfinder.service.gov.uk support requirement website availability downtime websites monthly supplier`

No retained public record established a currently unsolved, recurring, paid multi-provider task. English queries and WordPress examples bias coverage. Search misses, omitted features and missing prices cannot establish absence. Snippets were used for discovery only. No authenticated product screens or immutable source archives are included.

## Independent arithmetic

The following are sensitivity calculations using declared assumptions. Published plans use different quotas and units. Compare costs only after fixing the workload, currency and billing cadence. The USD 29 and USD 79 scenarios are hypothetical entrant prices.

- **Buyer value.** Assume 20 clients at USD 30/hour. A USD 79 monthly tool requires `79 × 60 / (20 × 30) = 7.9` minutes saved per client before setup and review. Saving 5 or 15 minutes per client gives USD 50 or USD 150 in time value, leaving −29 or +71 after price. Redeployed time may produce no cash savings.
- **Static supply.** At 10 support minutes per account-month, modeled contribution is `0.97 × price − 4 − 30 × 10/60`. USD 29 yields 19.13 and requires 314 paying organizations to cover USD 6,000 fixed cost. USD 79 yields 67.63 and requires 89. Support alone allows `40 × 60/10 = 240` accounts. With ten new accounts at two onboarding hours each, 20 hours remain. That covers **120 total closing accounts** including ten new and 110 retained. The prior “120 existing” wording counted ten too many.
- **Dynamic check.** Starting at zero, with ten new accounts each month and 3% churn, closing accounts equal `10 × (1 − 0.97^month) / 0.03`. Monthly result equals closing accounts times contribution less 6,000, acquisition of `10 × 150` and onboarding of `10 × hours × 30`. Subtract USD 8,000 at month zero. Both two-hour paths exceed the 40-hour limit at M15. At USD 79 the first nonnegative month coincides with that breach. At half an hour and USD 79, M14 is nonnegative and M24 remains **USD 28,555.56 below recovery**. Equal acquisition across prices, retention, cost, labor and willingness to pay are unverified.

## Reproduce locally

Use Python 3.9+ from the repository root. All checks below work offline. Read the unversioned [English](uptime-report/report.en.html) or [Chinese](uptime-report/report.zh-CN.html) page directly if you only need the report.

~~~sh
python3 -m unittest discover -s tests -v
python3 skills/software-market-research/scripts/research.py validate examples/uptime-scan.json --strict
python3 skills/software-market-research/scripts/research.py validate examples/uptime-scan.zh-CN.json --strict
python3 tools/build_examples.py --check current
python3 tools/build_examples.py --check snapshots
python3 tools/build_examples.py --check
python3 tools/package_reports.py --out runs/uptime-review
python3 tools/package_skill.py --out runs/uptime-review
python3 tools/package_workbuddy_zh.py --share --out runs/uptime-review
python3 tools/package_workbuddy_zh.py --share --out runs/uptime-review --check
~~~

### Current and historical files

The research date is 2026-12-20. The v0.6.1 stamp identifies the renderer. The two dates previously got mixed because the packager selected HTML by renderer version while reading the current JSON. The builder now refreshes just nine unversioned outputs. Current checks compare their bytes to fresh temporary renders. The report bundle checks freshness before writing and records both version and research date. It must regenerate the HTML, Markdown and CSV from the same research inputs.

[Historical checksums](uptime-snapshots.json) come from the ten tracked HTML files at the baseline commit above. Historical verification checks the complete filename inventory and every digest. No ordinary build regenerates these pins. The v0.3.0 through v0.6.1 snapshots remain unchanged in both languages.

The date regression now fixes the CLI clock on a leap day, then checks a prior day, the same day, the following month, an invalid date and publication after access. This avoids depending on the example date or the computer clock. Temporary corruption tests exercise stale current files, missing and changed historical files, and inconsistent language dates.

### Local checks after the repair

| Area | Observed result |
| --- | --- |
| Unit tests | The initial repair passed 64 tests. The privacy review added three tests for portable builds, registered upgrades and package contents. Both strict validations returned zero errors and warnings. |
| Files and bundles | Nine fresh outputs matched. All ten historical checksums passed. Two builds of each of four review archives produced identical bytes. All six skill-package and language combinations reproduced the current HTML. |
| Data and navigation | Both languages matched on 25 source URLs and dates, 34 evidence records and 21 claim references and statuses. All CSV rows agreed with JSON. Internal anchors and source mappings resolved. These are offline checks of targets and correspondence. Live availability was not retested during this repair. |
| Arithmetic | An independent closed-form calculation confirmed active accounts, hours, operating and cumulative results and breach flags for all three scenarios across 24 months in both languages. |
| Display | Offline Chromium, 17 widths from 320 to 1920 CSS pixels per language. No page-wide overflow, clipped chart text or missing embedded images detected. The unit caption wraps as HTML. Large diagrams scroll within their panels. Print styles retained the appendix and units. |

### First-use walkthrough

This is a local engineering walkthrough. No external users participated. It cannot establish onboarding time, comprehension rates, customer demand or host acceptance.

| Obstacle | Change and check |
| --- | --- |
| Preview mistaken for a full report, Chinese guide leading to English data | The two READMEs offer the current report in the corresponding language first and distinguish working examples from release downloads. Checked both local entry paths. |
| Installation and data preparation appeared mandatory | A one-sentence idea or public URL is the starting point for an agent. The host owns research and export. A topic alone initializes a draft. Strict export rejects that empty draft. A question alone cannot produce researched facts through the offline script. |
| Separate validation and directory management | One strict render returns a primary HTML path. Repeat runs create a fresh folder. Verified twice in a path with spaces, plus explicit overwrite refusal. |
| Long contents and source lists preceding a useful action | The first screen prioritizes the recommendation and the next check. The scope, assumptions, planning shortfall and limits follow in open document flow. The source ledger remains visible and printable. Tested jumps to contents, alternatives, costs, action plan and sources, then back to the decision at 390, 768 and 1366 pixels. |

Open questions include whether real readers interpret the shortfall as hypothetical and whether they can find an individual source quickly. Codex, Claude and WorkBuddy discovery, import, live research and marketplace behavior were not exercised. The local browser checks do not cover other engines, all PDF readers or physical printers.

### Scoped privacy review

Only candidate changes, project examples, their referenced assets, the packaged skill sources, related WorkBuddy metadata and this review's outputs were inspected. No account stores, unrelated personal files or logged-in services were examined. The checks used local pattern matching, archive inspection, image metadata checks, text recognition and visual review. The list below records locations and categories without private values.

| Location | Category and disposition |
| --- | --- |
| Current HTML, Markdown, CSV, JSON and report ZIP | Checked for local paths, contact fields, private hosts, account parameters, credential patterns and hidden archive entries. No private values identified. The four embedded screenshot digests match their reviewed originals. |
| `examples/visual-assets/`, `examples/report-preview.*`, WorkBuddy icon and local report captures | Vendor login buttons and ordinary public demonstrations remain. No signed-in user interface was identified. Replaced the account-bearing preview footer with the research date. Checked for EXIF, GPS and text metadata. |
| `skills/software-market-research/assets/report-cover.png` | Content provenance metadata remains intact. No personal path or contact marker was detected. |
| `platforms/workbuddy-zh/SKILL.md`, `tools/package_workbuddy_zh.py` and archive manifests | The portable ZIP has a neutral directory, identifier and prompt. The `-share.zip` and `-upgrade.zip` files have separate manifests. Only an explicit private build restores a registered name. Keep legacy ZIPs out of the distribution directory. |
| Setup docs and platform records | Public repository URLs remain for navigation. The registration record stays outside the source tree and public archives. A private upgrade reads the original name explicitly. No personal credentials were used. |
| Validation tests | Synthetic invalid URL and date fixtures remain. They are outside the packages. |

The privacy result is specific to the reviewed files. Pattern checks and OCR can miss content. Review newly supplied evidence, assets and any archive built with different settings before sharing. The original release directory and historical snapshots were not replaced.
