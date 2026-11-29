# Software Market Research

**Decide whether software is worth building—and how to enter the market.**

A portable Agent Skill for Codex, Claude Code / Claude, and WorkBuddy. It researches public information and turns demand, competition, market potential, distribution, and team constraints into a build decision.

[中文](README.zh-CN.md) · [Install](docs/INSTALL.md) · [Design](docs/PLAN.md) · [Releases](https://github.com/H8AB/software-market-research/releases/latest)

[![Selected v0.6.1 figures: delivery capacity, cumulative budget and contribution bridge](examples/report-preview.png)](https://github.com/H8AB/software-market-research/releases/latest)

This image is a **selected-figure preview**, not the complete report. Use the HTML downloads below for all analysis and sources.

## Read the complete example

**[Download English HTML](https://github.com/H8AB/software-market-research/releases/latest/download/report.en.html)** · **[下载中文 HTML](https://github.com/H8AB/software-market-research/releases/latest/download/report.zh-CN.html)** · **[Complete report bundle](https://github.com/H8AB/software-market-research/releases/latest/download/market-research-reports.zip)**

Download the HTML and open it in a browser. It includes all charts, images, analysis and source records offline. The bundle adds both languages, research JSON, original referenced images, Markdown, evidence CSV and SHA-256 checksums. Skill installation ZIPs are separate; they do not contain this research example. Historical versioned reports remain snapshots of earlier releases.

## Visual analysis, short annotations

The primary report exposes buyer switching paths, competitive structure, unit-economics thresholds, acquisition bottlenecks and thesis/counterevidence pairs alongside decision flowcharts and evidence matrices. Short annotations explain the mechanism; screenshots, assumptions and complete source ledgers are visible by default and retained for printing.

Every report displays its version in the page title and header. The exporter creates both a convenience report.html and an explicitly versioned filename, so an older downloaded copy is easy to distinguish.

- Make a recommendation from public evidence: proceed, validate, pivot, stop, or inconclusive.
- Explain which customer, job, alternatives, differentiation, and distribution constraints drive it.
- For a worthwhile direction, define the minimum product, pricing hypothesis, first-customer route, and delivery gates.
- Keep facts, estimates, hypotheses, unknowns, counterarguments, and source links visible.
- Use numerical charts only when inputs exist. Do not fabricate market size, scores, or success probabilities.

Interviews, private metrics, and paid databases are optional follow-ups, not prerequisites for delivering an analysis.

## Analysis that changes the decision

A standard report must explain why a buyer would switch, how incumbents already serve the proposed niche, what the team must earn and deliver, and what evidence would reverse the recommendation. It must distinguish category demand from this entrant’s prospects. See the [decision-depth guide](skills/software-market-research/references/decision-depth.md).

Unknown market counts stay unknown. A planning model can still show whether required customers exceed support capacity, how price and workload affect break-even, and the acquisition budget left after onboarding. Assumptions, units and omitted costs are visible. Legacy reports without this analysis remain readable and receive a quick-scan warning.

## Quick start

~~~sh
git clone https://github.com/H8AB/software-market-research.git
cd software-market-research
python3 tools/install.py codex --project /path/to/your-project
# Claude Code:
python3 tools/install.py claude --project /path/to/your-project
~~~

Start a new session in the target project. Invoke $software-market-research in Codex, /software-market-research in Claude Code, or ask for the skill by name.

> Research client-delivery software for 10–50-person design studios in the UK. We are a two-person team. Is it worth building? If so, identify a wedge, minimum product, pricing hypothesis, and first-customer route. Deliver a visual HTML decision report with charts, a flowchart, a mind map, and concise annotations.

Repository documentation and the default example are English-first. Reports follow the requested language; a separate Chinese example is included.

## Packages

~~~sh
python3 tools/package_skill.py
~~~

Upload the standard ZIP through Claude's custom-skill flow, or install the canonical skill folder in a compatible host. Use the WorkBuddy ZIP for its required localized metadata. See [installation and compatibility](docs/INSTALL.md).

The packages share one skill source. Client installation behavior for WorkBuddy and Claude has not yet been acceptance-tested; package checks do not establish host behavior.

The [Chinese WorkBuddy edition](platforms/workbuddy-zh/SKILL.md) defaults to Chinese and shares the canonical Python runtime. Build it with `python3 tools/package_workbuddy_zh.py`, or download [the Chinese package](https://github.com/H8AB/software-market-research/releases/download/v0.6.1/software-market-research-0.6.1-workbuddy-zh.zip). Its marketplace identifier is `h8ab-software-market-research-zh`; it is distinct from the English-first standard package. Version 0.6.1 was submitted to WorkBuddy on November 30, 2026 and is **in review, not publicly listed**. See the [submission record](platforms/workbuddy-zh/submission.json).

## Run the example

Python 3.9+, standard library only. The host agent performs research; the scripts do not search the web or call a model.

~~~sh
python3 skills/software-market-research/scripts/research.py validate examples/uptime-scan.json --strict
python3 skills/software-market-research/scripts/research.py render examples/uptime-scan.json --out runs/monitoring
~~~

Open runs/monitoring/report-v0.6.1.en.html. The [public-source example](examples/uptime-scan.json) compares eight monitoring alternatives across solo developers, small SaaS teams and agencies. It recommends against an undifferentiated general monitoring product under the stated two-person-team assumptions. The report defines five buyer jobs, compares entry alternatives, explains buyer value and workload units, and audits four vendor-published cases (one related-party). It also finds that the obvious agency wedge already has suppliers. This is a targeted demonstration, not a full market census.

The 19-section example now includes source-concentration and claim-status charts, a contribution bridge, 24-month delivery/budget trajectories, qualification gates, risk chains and entry-option lanes. In a controlled planning comparison, raising price reaches monthly break-even in the same month that delivery capacity is breached. Reducing onboarding load avoids that breach, but accumulated investment remains unrecovered within the modeled horizon. These are explicitly assumed scenarios, not observed demand or forecasts. Full monthly rows and cost boundaries remain visible in the appendix.

For Chinese, render examples/uptime-scan.zh-CN.json into a different directory. The generated filename ends in .zh-CN.html.

## Start new research

~~~sh
python3 skills/software-market-research/scripts/research.py init runs/my-market \
  --topic "Software category" --stage idea --market "UK" --language en
~~~

Have the host agent populate research.json using the [evidence contract](skills/software-market-research/references/evidence-contract.md), then validate and render it.

The output includes a versioned HTML report, report.html, detailed Markdown, and evidence CSV. PNG/JPEG/WebP assets are embedded for offline use. Existing output files and installed skills are not overwritten.

## Evidence and limitations

Supported means evidence is linked, not that causality or commercial success is proven. Traffic, stars, and discussions are not substitutes for paying customers. Unknown features must not be presented as absent.

TAM/SAM use an explicit annual-pricing basis. SOM is ARR at a stated horizon, not cumulative revenue or net profit. No credible baseline means no fabricated dollar estimate.

Checks cover structure, reference integrity, image safety, and arithmetic. Source authenticity, semantic support, independence, and sample bias still require review.

## Development

~~~sh
python3 -m unittest discover -s tests -v
python3 tools/build_examples.py --check
python3 tools/package_skill.py
python3 tools/package_workbuddy_zh.py
~~~

After changing the renderer or sample, run `python3 tools/build_examples.py` and `python3 tools/build_preview.py`. The latter creates the current preview SVG from the same chart functions; rasterize it to `examples/report-preview.png` for the repository image. See [scenario dynamics](skills/software-market-research/references/scenario-dynamics.md) for equations and chart semantics.

CI exercises Linux and Windows with Python 3.9 and 3.12. [Behavioral acceptance cases](tests/behavioral-cases.json) are manual cases, not completed automated model evaluations.

[Contributing](CONTRIBUTING.md) · [MIT License](LICENSE). Third-party screenshots and trademarks retain their original rights. The optional AI illustration is labelled; its [prompt and provenance](skills/software-market-research/assets/visual-provenance.json) are included.
