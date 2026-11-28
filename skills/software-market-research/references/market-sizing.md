# Market potential: accounts, price, and reach

## Units and baselines

Define the paying unit: organization, team, seat, or person. Do not mix companies and their seats in one account total. Prefer auditable counts or qualified account lists with relevant dates, geography, and definitions.

A broad industry revenue estimate is not automatically a software TAM. If no credible baseline exists, explain the gap and keep the dollar figure unknown.

## Included model

This model applies to annual subscriptions per paying account. Usage billing, transaction fees, advertising, and one-time licenses require a separate formula.

~~~text
TAM_ARR = potential_accounts × annual_price
SAM_accounts = potential_accounts × serviceable_share
SAM_ARR = SAM_accounts × annual_price
SOM_accounts_at_horizon = min(reachable_accounts × conversion,
                              capacity_accounts,
                              SAM_accounts)
SOM_ARR_at_horizon = SOM_accounts_at_horizon × annual_price
gross_profit_run_rate = SOM_ARR_at_horizon × gross_margin
~~~

Reach cannot exceed serviceable accounts. SOM is the expected paying-account/ARR run rate at horizon_months, not cumulative revenue, net profit, or signed orders. Gross profit excludes acquisition and fixed engineering costs.

The simple model omits within-period churn and expansion. State this assumption; use a cohort model when these factors change the decision.

## Scenarios and sensitivity

Low/base/high are coherent scenarios, not confidence intervals. Label each input as observed, estimated, or assumed, and map it to evidence.

The exporter changes base-case conversion and annual price by ±20%, one at a time; conversion is capped at 1. Capacity bottlenecks can eliminate the upside from higher conversion. If resulting SOM ARR is not ordered low/base/high, investigate and explain rather than silently changing inputs.

Top-down reports are a scale sanity check. Do not average incompatible definitions or assume an arbitrary 1% share.

## Commercial follow-up

Start from customers the team can actually reach and serve. A qualified-account × response × trial × payment chain is useful only when each factor is explicit.

Calculate CAC, payback, and LTV only with business-appropriate evidence. Without retention data, do not manufacture certainty using an infinite ARPU/churn formula.
