# Time, workload and decision sensitivity

Use an optional `dynamics` object when a recurring software business needs a time-based delivery and budget stress test. A static profitable account does not imply that the team can acquire, onboard and retain enough accounts. This model is inappropriate when the billing or operating model differs materially; adapt the analysis rather than forcing a subscription scenario.

## Fields

- `months`: integer, 1–120; `upfront_cost`: nonnegative initial resource budget in `analysis.economics.currency`.
- `scenarios`: 1–5 objects with unique `name`, nonnegative `monthly_new_accounts`, `price`, `onboarding_hours`, `acquisition_cost`; `monthly_churn` in [0,1]; valid `claim_ids`. Zero acquisition or 100% churn are valid stress cases.
- `assumptions`: nonempty list explaining input provenance, timing, omissions and cost boundaries.
- `interpretation`, `reversal`: explain the result and what evidence or resource change would alter the recommendation.

Shared costs, support minutes and monthly support capacity come from `analysis.economics`. Do not attach dynamics when that model is null. Scenario inputs are assumptions unless separately sourced; claim links explain the research question, not empirical validation of the chosen values.

## Equations and timing

Let opening accounts be A, new accounts N, churn c, monthly price P, fee rate f, variable service cost V, support minutes s, labor rate w, onboarding hours h, acquisition spend K and monthly fixed budget F.

- Closing accounts: A × (1 − c) + N.
- Delivery hours: closing accounts × s / 60 + N × h.
- Contribution per account: P × (1 − f) − V − s / 60 × w.
- Monthly balance: closing accounts × contribution − F − N × h × w − N × K.
- Cumulative balance starts at −upfront_cost and adds monthly balances.

Churn happens before new accounts are added; closing accounts receive a full modeled month of billing/support. Fractional accounts are expected workload. State this simplification rather than rounding repeatedly or implying observed customers. Fixed costs must exclude the variable labor above. Acquisition spending must cover its labor or disclose the omission. A resource-budget model with imputed labor is not an audited cash-flow statement.

## What the figures mean

Charts show delivery hours and cumulative balance on separate axes. A hollow point marks the first capacity breach; the dashed continuation is an infeasible unconstrained scenario. Do not quietly increase capacity or call profitability beyond that point achievable. Distinguish first monthly nonnegative balance, cumulative recovery, and feasibility before the first breach.

Use changes in one input to isolate a mechanism; when several inputs change, identify the bundle and do not attribute the whole effect to one variable. A constant acquisition assumption across prices does not establish price-insensitive demand. Explicitly discuss buyer value, switching and price elasticity separately.

## Other visual encodings

`dossier.layout` can be `matrix` (default), `chain` (cells are a reasoned sequence), `filters` (rows are successive qualification gates), or `options` (mutually compared paths). Use only when those relationships match the content. Equal-width gates are not measured funnels. A source inventory groups pages by publisher labels and claim status; those counts are not independent-study counts, market shares or confidence probabilities.

The report retains full monthly model rows in its visible audit appendix and Markdown. Review arithmetic, graph boundaries and prose against the same computed outputs. Maintain current preview assets together with release HTML so screenshots cannot silently present an earlier edition.
