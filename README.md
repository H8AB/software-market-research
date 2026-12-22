# Software Market Research

**Decide whether software is worth building—and how to enter the market.**

A portable Agent Skill for Codex, Claude Code / Claude, and WorkBuddy. It researches public information and turns demand, competition, market potential, distribution, and team constraints into a build decision.

[中文](README.zh-CN.md) · [Set up your agent](docs/INSTALL.md) · [Releases](https://github.com/H8AB/software-market-research/releases/latest)

## Start with one question

> Use software-market-research. Should two developers build an uptime monitor for small agencies?

An idea or a public product link is enough to start. Add a target customer, market or constraint if it matters. In a workspace with this repository, ask the agent to read [SKILL.md](skills/software-market-research/SKILL.md) if the skill isn't enabled. The agent handles research and export. You get a recommendation, a next step and one HTML file. Public research requires a host with browsing access.

**Try the current example locally** · [English HTML](examples/uptime-report/report.en.html) · [中文 HTML](examples/uptime-report/report.zh-CN.html) · [Read on GitHub](examples/uptime-report/report.en.md)

Open the local HTML directly in a browser. Start with the decision, scope, limits and next step. Jump to **Costs & assumptions** to check the numbers or **Sources** for the full record. No Python or account is needed to read it.

[![Selected example figures](examples/report-preview.png)](examples/uptime-report/report.en.md)

The preview shows selected charts. For a packaged release, download [English HTML](https://github.com/H8AB/software-market-research/releases/latest/download/report.en.html), [中文 HTML](https://github.com/H8AB/software-market-research/releases/latest/download/report.zh-CN.html) or the [offline bundle](https://github.com/H8AB/software-market-research/releases/latest/download/market-research-reports.zip). Releases can predate the working example. Check the research date in the header.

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

## Use with an agent

> Research client-delivery software for 10–50-person design studios in the UK. We are a two-person team. Is it worth building? If so, identify a wedge, minimum product, pricing hypothesis, and first-customer route. Deliver a visual HTML decision report with charts, a flowchart, a mind map, and concise annotations.

In Codex use `$software-market-research`, in Claude Code use `/software-market-research`, or ask your host for the skill by name. Choose just your host in [setup instructions](docs/INSTALL.md). Reports follow the requested language.

## Packages for maintainers

~~~sh
python3 tools/package_skill.py
~~~

Upload the standard ZIP through Claude's custom-skill flow, or install the canonical skill folder in a compatible host. Use the WorkBuddy ZIP for its required localized metadata. See [installation and compatibility](docs/INSTALL.md).

The packages share one skill source. Client installation behavior for WorkBuddy and Claude has not yet been acceptance-tested; package checks do not establish host behavior.

The [Chinese WorkBuddy edition](platforms/workbuddy-zh/SKILL.md) uses the same Python runtime. Run `python3 tools/package_workbuddy_zh.py` and use the printed `-share.zip` from `dist/share/`. No account or registration record is needed. If you have older builds, follow the [isolated build instructions](docs/INSTALL.md#workbuddy).

Maintaining an existing listing? Use the [private upgrade procedure](docs/INSTALL.md#updating-an-existing-workbuddy-listing) to preserve its registered identifier. Keep that archive separate from public downloads.

## Optional local export

The [current example](examples/uptime-scan.json) covers 10 alternatives for small teams and agencies. [Review the evidence](examples/uptime-validation.md) behind the conditional stop decision. For a fresh export of completed data, one command validates and renders with Python 3.9+ and the standard library.

~~~sh
python3 skills/software-market-research/scripts/research.py render examples/uptime-scan.json --strict
~~~

Open the path in `report`. The default output is a new folder beside the JSON. Repeating the command preserves earlier reports. Supply `--out` for a specific destination. For a new topic, ask your agent the question directly. The scripts alone can create a draft and render completed research, but do no web research.

### Optional command-line example

[Project design](docs/PLAN.md) · [Evidence and images](skills/software-market-research/references/evidence-contract.md) · [Host setup](docs/INSTALL.md)

Skip the first two commands if you already have the project. Pick a new folder for each research draft.

~~~sh
git clone https://github.com/H8AB/software-market-research.git
cd software-market-research
python3 skills/software-market-research/scripts/research.py init runs/my-market \
  --topic "Software category" --stage idea --market "UK" --language en
~~~

Have the agent complete `research.json` before rendering. To check it separately, run `python3 skills/software-market-research/scripts/research.py validate runs/my-market/research.json --strict`. Expect warnings on an empty draft.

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

Run `python3 tools/build_examples.py` to refresh only the nine unversioned files. Use `--check current` to compare fresh renders and `--check snapshots` to verify historical HTML against [reviewed SHA-256 pins](examples/uptime-snapshots.json). Plain `--check` runs both. Refresh the pins only when deliberately archiving a release. The current bundle uses verified unversioned files and records the research date separately from the renderer version. Use `python3 tools/package_reports.py --out runs/current` for a local build. Refresh the preview SVG with `python3 tools/build_preview.py` if the selected charts change. See [scenario dynamics](skills/software-market-research/references/scenario-dynamics.md) for equations and chart semantics.

CI exercises Linux and Windows with Python 3.9 and 3.12. [Behavioral acceptance cases](tests/behavioral-cases.json) are manual cases, not completed automated model evaluations.

[Contributing](CONTRIBUTING.md) · [MIT License](LICENSE). Third-party screenshots and trademarks retain their original rights. The optional AI illustration is labelled; its [prompt and provenance](skills/software-market-research/assets/visual-provenance.json) are included.
