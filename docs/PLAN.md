# Product design and roadmap

## Decision and audience

Help software developers decide whether to invest in an idea or an existing product's market move, and how to start when the case is worthwhile. Public information is the default. Interviews, private analytics, and experiments are optional follow-ups.

The primary artifact is a chart-led HTML decision report with short annotations and an always-visible evidence appendix. The project is English-first; report language follows the user.

## Architecture

~~~mermaid
flowchart LR
    U[Product / segment / resources / decision] --> H[Codex / Claude / WorkBuddy]
    H --> S[Canonical Agent Skill]
    S --> R[Host research tools]
    R --> E[Sources to evidence to claims]
    E --> J[research.json]
    J --> V[Local validation and arithmetic]
    V --> O[Flowchart / mind map / matrix / charts]
    O --> A[Versioned HTML with evidence appendix]
~~~

No separate model service, built-in crawler, auto-outreach, paid-data requirement, or implicit account automation is included.

## Report information architecture

1. Compact recommendation, applicability conditions, and visible version.
2. Decision-reasoning flowchart with source-linked nodes.
3. Opportunity/constraints mind map; topology is qualitative, not a weighted score.
4. Competitor evidence matrix, including explicit unknowns.
5. Comparable-unit price references and market scenarios where inputs exist.
6. Delivery/gate roadmap when proceeding is justified.
7. Visible screenshots, complete reasoning, counterarguments, and ledgers retained offline and in print.

Charts and diagrams—not a decorative cover or paragraphs inside cards—carry the analysis. Unknown market baselines remain unknown.

## Delivered

v0.1 introduced the portable workflow, evidence contract, subscription scenarios, reports, installers, packages, tests, and CI.

v0.2 added offline imagery, provenance, screenshot assets, and the visuals data contract.

v0.3 makes analytical diagrams primary, adds a sourced comparison matrix and explicit versioned report files, and moves project documentation/default examples to English. Chinese reports remain supported.

## Acceptance

- One canonical skill builds standard and WorkBuddy packages.
- Public-source claims are traceable; unsupported quantitative precision is rejected.
- SVG labels, paths, units, provenance, version badges, and mobile presentation are inspected in a browser.
- Tests check citations, numerical constraints, media handling, and diagram/matrix integrity.
- Cross-host behavioral acceptance is recorded separately; unexecuted evaluations are never called passing.

## Next

Complete real idea/existing-product tasks in each host and evaluate reasoning, counterevidence, visual clarity, and practical recommendations. Extend billing/cohort models only where actual cases require them. Consider a separate agent/MCP layer only for demonstrated needs such as batch research, durable state, or shared connectors.


## Decision depth in v0.4.0

The optional analysis object preserves old schema readability while making missing standard-report depth visible as a strict-check warning. Separate modules validate depth records, calculate planning thresholds and render comparative decision views. The public-source example tests an agency wedge against actual suppliers rather than inferring opportunity from a feature request. Price/support sensitivity and capacity bounds replace unsupported market-size dollars. Semantic review remains a researcher responsibility.

## Complete research dossiers in v0.5.0

Optional evidence-linked chapters cover category boundaries, buyer mechanisms, comparable workloads, entry alternatives, reachable-market filters and operational risk. Each chapter separates observations, interpretation, countercases and decision consequences. The report has a linked contents list and a visible end marker. Source records and supporting images no longer depend on disclosure controls, and print styles retain the appendix. Stable release downloads distinguish complete offline reports from installation packages; the bilingual report bundle includes source data, original referenced images and checksums.

## Visual mechanisms and operating dynamics in v0.6.0

The report separates evidence concentration from confidence and uses explicit source/claim counts rather than scores. Contribution bridges and 24-month trajectories expose the interaction between acquisition, churn, onboarding, support capacity and cumulative budget. Post-capacity paths are dashed and never treated as viable break-even. Optional chapter layouts show qualification gates, causal reasoning chains and alternatives. The Chinese WorkBuddy package is a localized entrypoint over the same validated runtime; it does not fork the model. Generated-example checks and versioned previews keep repository entry points aligned with current reports.
