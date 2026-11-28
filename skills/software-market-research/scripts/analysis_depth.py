"""Decision-depth checks and transparent planning arithmetic; no market forecasts."""
import math
import re

RECORDS = {
    "segments": ("name", "buyer", "trigger", "workaround", "paid_switch", "verdict", "claim_ids"),
    "positions": ("name", "wins_on", "switching_cost", "entrant_response", "claim_ids"),
    "channels": ("name", "entry", "incumbent_advantage", "constraint", "next_move", "claim_ids"),
    "tests": ("thesis", "support", "counterevidence", "resolution", "reversal", "claim_ids"),
    "execution": ("stage", "deliverable", "effort", "dependency", "gate", "claim_ids"),
}


def validate_depth(data, check):
    analysis = data.get("analysis")
    if analysis is None:
        if data.get("meta", {}).get("status") == "complete":
            check.warnings.append("Quick scan only: decision-depth analysis is absent")
        return
    keys = tuple(RECORDS) + ("economics", "synthesis", "limits")
    before = len(check.errors)
    if not check.obj(analysis, "analysis", keys):
        return
    for key in ("synthesis", "limits"):
        check.text(analysis.get(key), "analysis." + key)
    for name, fields in RECORDS.items():
        items = check.array(analysis.get(name), "analysis." + name)
        if not items:
            check.warnings.append("Decision depth lacks " + name)
        for i, item in enumerate(items):
            path = f"analysis.{name}[{i}]"
            if not check.obj(item, path, fields):
                continue
            for field in fields:
                if field == "claim_ids":
                    check.array(item.get(field), path + ".claim_ids", True)
                else:
                    check.text(item.get(field), path + "." + field)
    econ = analysis.get("economics")
    if econ is not None and check.obj(econ, "analysis.economics", (
        "currency", "paying_unit", "monthly_prices", "base_price", "monthly_fixed_cost",
        "variable_cost_per_account", "payment_fee_rate", "hourly_support_cost", "support_minutes",
        "base_support_minutes", "monthly_support_hours", "onboarding_hours", "payback_months",
        "acquisition_rates", "assumptions", "limitations", "claim_ids")):
        if not isinstance(econ.get("currency"), str) or not re.fullmatch(r"[A-Z]{3}", econ["currency"]):
            check.error("analysis.economics.currency", "expected three-letter currency code")
        check.text(econ.get("paying_unit"), "analysis.economics.paying_unit")
        for key in ("monthly_fixed_cost", "variable_cost_per_account", "hourly_support_cost", "monthly_support_hours", "onboarding_hours"):
            check.number(econ.get(key), "analysis.economics." + key)
        check.number(econ.get("payment_fee_rate"), "analysis.economics.payment_fee_rate", 0, .999999)
        for key in ("base_price", "base_support_minutes", "payback_months"):
            check.number(econ.get(key), "analysis.economics." + key, .000001)
        for key in ("monthly_prices", "support_minutes", "acquisition_rates"):
            values = check.array(econ.get(key), "analysis.economics." + key)
            if not values:
                check.error("analysis.economics." + key, "at least one value required")
            for i, value in enumerate(values):
                check.number(value, f"analysis.economics.{key}[{i}]", .000001, 1 if key == "acquisition_rates" else None)
        for key in ("assumptions", "limitations", "claim_ids"):
            values = check.array(econ.get(key), "analysis.economics." + key, True)
            if key != "claim_ids" and not values:
                check.error("analysis.economics." + key, "explicit planning assumptions and limitations are required")
    if len(check.errors) != before:
        return
    claims = {item["id"] for item in data["claims"]}
    competitors = {item["name"] for item in data["competitors"]}
    for name in RECORDS:
        for i, item in enumerate(analysis[name]):
            if name == "positions" and item["name"] not in competitors:
                check.error(f"analysis.{name}[{i}]", "unknown competitor")
            for cid in item["claim_ids"]:
                if cid not in claims:
                    check.error(f"analysis.{name}[{i}]", "unknown claim ID: " + cid)
            if not item["claim_ids"]:
                check.warnings.append(f"analysis.{name}[{i}] has no linked analysis claims")
    if econ:
        for cid in econ["claim_ids"]:
            if cid not in claims:
                check.error("analysis.economics", "unknown claim ID: " + cid)
        if econ["base_price"] not in econ["monthly_prices"] or econ["base_support_minutes"] not in econ["support_minutes"]:
            check.error("analysis.economics", "base inputs must appear in sensitivity values")


def unit_economics(econ, price=None, minutes=None):
    """Amounts are monthly per account; contacts are required inputs, never reachable forecasts."""
    price = econ["base_price"] if price is None else price
    minutes = econ["base_support_minutes"] if minutes is None else minutes
    contribution = price * (1 - econ["payment_fee_rate"]) - econ["variable_cost_per_account"] - minutes / 60 * econ["hourly_support_cost"]
    accounts = math.ceil(econ["monthly_fixed_cost"] / contribution) if contribution > 0 else None
    capacity = math.floor(econ["monthly_support_hours"] * 60 / minutes)
    acquisition_budget = econ["payback_months"] * contribution - econ["onboarding_hours"] * econ["hourly_support_cost"]
    floor_price = ((econ["monthly_fixed_cost"] / capacity + econ["variable_cost_per_account"] + minutes / 60 * econ["hourly_support_cost"]) / (1 - econ["payment_fee_rate"])) if capacity else None
    return dict(contribution=contribution, breakeven_accounts=accounts, capacity_accounts=capacity,
                feasible=accounts is not None and accounts <= capacity, acquisition_budget=acquisition_budget,
                minimum_price_at_capacity=floor_price,
                required_contacts=[(rate, math.ceil(accounts / rate) if accounts is not None else None) for rate in econ["acquisition_rates"]])


def append_depth(r, analysis, tr, links, claims):
    if not analysis:
        return
    r.heading(tr("深度分析与条件", "Decision-depth analysis"))
    r.para(analysis["synthesis"])
    labels = {"segments": tr("客户与付费触发", "Segments and switching triggers"), "positions": tr("竞争结构", "Competitive structure"), "channels": tr("获客机制", "Acquisition mechanisms"), "tests": tr("反证与结论翻转", "Thesis tests and reversal conditions"), "execution": tr("条件执行路径", "Conditional execution path")}
    for key, fields in RECORDS.items():
        r.heading(labels[key], 3)
        for row in analysis[key]:
            r.bullets([field.replace("_", " ") + ": " + row[field] for field in fields if field != "claim_ids"])
            ids = list(dict.fromkeys(eid for cid in row["claim_ids"] for eid in claims[cid]["evidence_ids"]))
            r.para("Claims: " + ", ".join(row["claim_ids"]), links(ids))
    econ = analysis["economics"]
    if econ:
        r.heading(tr("经济门槛：假设测算，非预测", "Economic thresholds: assumed inputs, not forecasts"), 3)
        r.para(json_description(econ))
        r.bullets(econ["assumptions"] + econ["limitations"])
        rows = []
        for price in econ["monthly_prices"]:
            for minutes in econ["support_minutes"]:
                result = unit_economics(econ, price, minutes)
                rows.append([price, minutes, round(result["contribution"], 2), result["breakeven_accounts"] if result["breakeven_accounts"] is not None else "not attainable", result["capacity_accounts"], result["feasible"]])
        r.table(["Monthly price", "Support min/account/month", "Contribution", "Break-even accounts", "Support capacity", "Within capacity"], rows)
        r.para(str(unit_economics(econ)))
    r.para(analysis["limits"])


def json_description(econ):
    import json
    return json.dumps({k: v for k, v in econ.items() if k not in ("assumptions", "limitations", "claim_ids")}, ensure_ascii=False)
