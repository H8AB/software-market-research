# Evidence contract v1

Use assets/research-template.json. String values follow the requested report language; keys and enums stay fixed. Dates use YYYY-MM-DD in the user's timezone. IDs are unique within each collection.

## Root fields

- schema_version: "1.0".
- meta: topic, stage (idea/existing), markets (string list), as_of, language (en/zh), status (draft/complete), coverage (live/limited/offline), demo (boolean).
- brief: buyer, job, decision_question, constraints (strings), assumptions (strings), product_url (public HTTP(S) URL or null).
- sources: id, title, url, publisher, source_type (official/customer/industry/secondary), accessed_at, published_at (date or null), note.
- evidence: id, source_id, observation, kind (fact/estimate/opinion), dimension (demand/competition/potential/distribution/risks), period, limitations.
- claims: id, text, status (supported/hypothesis/unknown), evidence_ids, confidence (low/medium/high), confidence_reason, implication. A supported claim needs evidence. High confidence requires supported status, at least two publishers, and a reason; the researcher must still assess independence and semantic support.
- sections: demand, competition, potential, distribution, risks, each containing claim IDs.
- competitors: name, relationship (direct/adjacent/substitute), positioning, pricing (currency/unit/billing/observation date or explicit unknown), evidence_ids, unknowns (strings).
- market_model: null or the subscription model below.
- build_plan: null or customer, wedge, mvp_features (strings), pricing_hypothesis, first_channel, claim_ids, milestones. Each milestone has name, deliverable, gate, effort_days (nonnegative estimate). Proceed requires a plan; other recommendations can include a conditional plan.
- decision: recommendation (proceed/validate/pivot/stop/inconclusive), rationale, claim_ids, counterarguments (strings), revisit_triggers (strings).
- experiments: hypothesis, method, metric, pass_threshold, fail_action, cost_days (nonnegative estimate), claim_ids. This list may be empty.
- gaps: missing data, failed access, conflicts, and sampling limitations as strings.
- search_log: query, channel, outcome (read/blocked/no_results/not_run), note.
- visuals: optional object or null, as below. Older files remain supported.

## Analytical visuals

When visuals is present, include all the following keys; leave a list empty rather than inventing content:

- headline: at most 60 characters.
- summary: at most 180 characters; one concise decision annotation.
- hero_image: image object or null. Custom imagery is supporting material, not the primary analytical view.
- journey: title, caption, icon, claim_ids per step. Describe a customer job, not measured conversion.
- highlights: dimension, title, caption, claim_ids. Titles are at most 60 characters and captions at most 120; prefer much shorter labels. These nodes feed the source-linked reasoning flow and opportunity mind map.
- competitor_cards: name (matching competitors), image (object or null), badge, price_label, features (short strings), evidence_ids. The screenshot gallery is expandable supporting evidence.
- pricing_points: name, amount (nonnegative), currency, unit, billing_note, evidence_ids. Numeric values require evidence. Chart together only matching currency and unit; quotas/features may still differ and must be disclosed. State normalization formulas and original billed amounts.
- comparison: optional object with columns (1–5 concise labels) and rows. Each row has name (matching competitors) and cells (one per column). Each cell has label, state (observed/limited/unknown), and evidence_ids. Observed/limited cells require evidence. Unverified features are unknown, never automatically absent.

Mind-map connections and flow layout are qualitative. They do not encode weights, causality, confidence scores, or success probabilities. A price reference is not automatically a value-for-money ranking.

## Images

An image object contains path, alt, kind (screenshot/illustration), caption, source_url (public URL or null), captured_at (date or null). Screenshots require a source and date; distinguish public marketing pages from hands-on product testing.

Paths are relative to research.json and must remain inside its directory, including after symlink resolution. No absolute paths, parent-directory escapes, automatic remote fetching, or active SVG images. PNG/JPEG/WebP only; 8 MiB per custom image and 20 MiB combined.

Icons are generic concept symbols, not competitor logos. Third-party screenshots and trademarks retain their original rights. AI illustrations are labelled and never evidence.

## Market model

currency is a three-letter uppercase code; horizon_months is 1–120; scenarios contains exactly low, base, and high.

Each scenario has name, accounts (nonnegative integer), annual_price (nonnegative), serviceable_share (0–1), reachable_accounts (nonnegative integer), conversion (0–1), capacity_accounts (nonnegative integer), gross_margin (0–1), evidence_ids, assumptions (nonempty strings).

Map each input to its evidence or explicitly mark it assumed. Empty evidence_ids means all inputs must be labelled assumptions. Use the formulas in market-sizing.md. Reach cannot exceed serviceable accounts. SOM is ARR at the horizon, not cumulative revenue or net profit.

## Check boundaries

The validator checks fields, types, enums, dates, IDs, numerical bounds, selected coverage gaps, and matrix/image constraints. Strict mode turns warnings into failure.

It cannot establish source authenticity, semantic support, independent corroboration, or sample representativeness. Complete research may still be inconclusive with explicit gaps. Public-source reports do not require interviews or experiments.

Demonstrations and synthetic data stay demo: true. Never fabricate evidence to suppress warnings.

## Output identity

The exporter produces report.html plus report-v<version>.<locale>.html. The page title, metadata, and visible badge all show the renderer version. A separately versioned filename is the recommended download/share link.

