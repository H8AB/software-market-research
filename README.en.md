# Software Market Research

**Help developers decide whether a software product is worth building—and how to start.**

A portable Agent Skill for new product ideas and existing software. It researches demand, alternatives, market potential and distribution, then produces a concise HTML decision brief with inline charts, a practical roadmap and an expandable evidence appendix.

Reports are image-led: an illustrated cover, icon-based customer journey, sourced competitor screenshots, price reference chart and opportunity diagram. Short annotations support the visuals; complete reasoning stays in the appendix. Images are embedded for offline use. The bundled AI illustration is explicitly labelled and never presented as product UI or evidence.

Public information is the default research basis. Deliver the analysis and recommendation directly; private metrics, interviews and experiments are optional follow-ups, not prerequisites for a report.

[中文说明](README.md) · [Installation](docs/INSTALL.md) · [Design and roadmap](docs/PLAN.md)

## Install

```sh
git clone https://github.com/H8AB/software-market-research.git
cd software-market-research
python3 tools/install.py codex --project /path/to/your-project
# For Claude Code: python3 tools/install.py claude --project /path/to/your-project
```

Start a new session. Ask the agent to use `software-market-research` for a defined customer, region and product decision. Codex also supports `$software-market-research`; Claude Code supports `/software-market-research`.

For Claude’s skill upload flow, build the standard ZIP. For WorkBuddy, use its dedicated ZIP with the required marketplace metadata:

```sh
python3 tools/package_skill.py
```

The core follows the Agent Skills format. Host integration follows vendor documentation; actual WorkBuddy and Claude client imports have not yet been acceptance-tested. Installation details and source links are in [INSTALL.md](docs/INSTALL.md).

## Ask for a decision

> Use software-market-research to assess client delivery software for 10–50-person design studios in the UK. We are a two-person team. Decide whether it is worth pursuing. If so, define the first customer, minimum product, pricing hypothesis, acquisition route and validation gates. Produce a concise illustrated HTML report in English.

Recommendations: proceed, validate, pivot, stop, or inconclusive. A proceed recommendation requires an actionable build plan. A validate recommendation may include a conditional roadmap, gated on evidence from experiments.

## Tools and outputs

Python 3.9+, standard library only. The host agent supplies browsing and reasoning; the scripts do not collect data or call a model. No project-specific API key is required.

```sh
python3 skills/software-market-research/scripts/research.py init runs/my-market \
  --topic "Software category" --stage idea --market "UK" --language en
python3 skills/software-market-research/scripts/research.py validate runs/my-market/research.json
python3 skills/software-market-research/scripts/research.py render runs/my-market/research.json --out runs/my-market/report
python3 -m unittest discover -s tests -v
```

Outputs: self-contained `report.html`, detailed `report.md`, and `evidence.csv`, with the original JSON as the evidence index. Existing reports and installed skills are not overwritten.

Facts, estimates and opinions remain distinct. Conclusions are supported, hypothetical or unknown. Sources and assumptions are visible. Traffic and GitHub stars do not stand in for customers or revenue. SOM is ARR at a stated horizon, not cumulative revenue or net profit.

The [public-source demonstration](examples/uptime-scan.json) covers four monitoring alternatives and recommends against a two-person team building an undifferentiated general monitoring product under the stated assumptions. It is explicitly a demo, not a comprehensive market study. Automated checks cover structure, references and arithmetic; source authenticity, semantic support and sample bias still require human review. Behavioral acceptance cases are provided separately and have not been run as automated model evaluations.

MIT License. Third-party sources retain their own rights and terms.
