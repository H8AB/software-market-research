# Complete, decision-ready reports

A complete report must survive download, offline reading and print without losing analysis. Use ordinary document sections for substantive content, a linked contents list, visible version/date and an end marker. Embed images, use system fonts, and avoid runtime chart dependencies. Print rules must not hide the evidence or clip charts. Label historical assets clearly and expose stable latest-release downloads separately from skill installation packages.

## Research chapters (`dossier`)

Optional array at the research root; compatible with older files. Use it to explain questions that the compact decision model cannot adequately represent. Choose relevant chapters, not a required page or word count:

- Category boundaries and alternative ways to complete the customer job.
- Demand mechanisms, purchasing roles, source independence and contradictory cases.
- Observed quantitative signals with population, period, denominator and limitations.
- Comparable configured workloads and buyer value, separately from supplier economics.
- Entry alternatives, closest incumbents, response and defensibility.
- Reachable-market filters; show unavailable denominators instead of invented TAM.
- Operating risks, product scope and implementation gates.

Each chapter has `group` (`context`, `demand`, `options`, `delivery`), `title`, `takeaway`, `columns` (2–5 strings), `rows` (`cells` matching columns, `evidence_ids`), `reasoning`, `counterpoint`, `implication`, and `chart` (null or below). Text is escaped. Evidence references are validated. Label assumptions and judgments in the visible copy; do not use a reference to make an inference appear observed.

An optional chart has `title`, `unit`, positive `maximum`, `basis` (population, denominator, period, source limitations), and `items`: `label`, nonnegative `value` no higher than maximum, and nonempty `evidence_ids`. The exporter uses a common zero baseline. It cannot verify whether the source semantically supports a number; review each observation manually. An assumption-only row can have no evidence references but must explicitly say it is an assumption. Do not make inferred chart values look like measured evidence.

## Reasoning quality

Every major chapter should add an observation, a mechanism, a credible alternative explanation and a decision consequence. Avoid repeating the same verdict in more boxes. A supply catalog is not demand research. Named customer stories published by one vendor do not become independent studies. Disclose related parties and selection effects. Quantified vendor outcomes must remain attributed, not transferred to the target customer or interpreted as causal estimates.

Compare a configured job: frequency, locations, retention, duration, seats, channels, overages and implementation burden. Do not rank non-equivalent entry prices. Put buyer-side value beside seller-side cost: a profitable price on paper can still exceed the buyer's incremental benefit. Include onboarding and acquisition labor when interpreting steady-state capacity.

## Delivery acceptance

Render both requested languages, check headings/citations/embedded media and inspect the actual report in a viewer. For a release, download the uploaded files and compare SHA-256 with the built artifacts. Verify navigation reaches the full ledger and the report end. For a report bundle, ship explicit entry files and a checksum manifest; do not ask users to find the report in a skill installation ZIP. A source URL is an audit reference, not an online dependency of the report.
