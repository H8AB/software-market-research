#!/usr/bin/env python3
"""Local evidence checks and reports. Python 3.9+, standard library only."""
import argparse
import csv
import datetime as dt
import html
import json
import math
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

DIMENSIONS = ("demand", "competition", "potential", "distribution", "risks")
SKILL_DIR = Path(__file__).resolve().parents[1]


def load(path):
    def reject(value):
        raise ValueError("Non-finite JSON number: " + value)
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate JSON key: " + key)
            result[key] = value
        return result
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      parse_constant=reject, object_pairs_hook=unique)


def safe_url(value):
    if not isinstance(value, str) or re.search(r"[\s<>\x00-\x1f\x7f]", value):
        return False
    try:
        parsed = urlsplit(value)
        return (parsed.scheme in ("https", "http") and bool(parsed.hostname)
                and parsed.username is None and parsed.password is None)
    except ValueError:
        return False


class Check:
    def __init__(self):
        self.errors, self.warnings = [], []

    def error(self, path, message):
        self.errors.append(path + ": " + message)

    def obj(self, value, path, keys):
        if not isinstance(value, dict):
            self.error(path, "expected object")
            return False
        for key in keys:
            if key not in value:
                self.error(path, "missing " + key)
        for key in value.keys() - set(keys):
            self.error(path, "unknown field " + key)
        return True

    def text(self, value, path, empty=False):
        if not isinstance(value, str) or (not empty and not value.strip()):
            self.error(path, "expected " + ("string" if empty else "nonempty string"))

    def choice(self, value, path, choices):
        if value not in choices:
            self.error(path, "expected one of " + ", ".join(choices))

    def array(self, value, path, strings=False):
        if not isinstance(value, list):
            self.error(path, "expected array")
            return []
        if strings:
            for index, item in enumerate(value):
                self.text(item, f"{path}[{index}]")
        return value

    def number(self, value, path, low=0, high=None, integer=False):
        if (isinstance(value, bool) or not isinstance(value, (int, float))
                or not math.isfinite(value) or (integer and not isinstance(value, int))):
            self.error(path, "expected finite " + ("integer" if integer else "number"))
        elif value < low or (high is not None and value > high):
            self.error(path, "number outside allowed range")

    def date(self, value, path, nullable=False):
        if value is None and nullable:
            return
        try:
            if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                raise ValueError()
            dt.date.fromisoformat(value)
        except ValueError:
            self.error(path, "expected YYYY-MM-DD" + (" or null" if nullable else ""))


def validate(data):
    c = Check()
    root_keys = ("schema_version", "meta", "brief", "sources", "evidence", "claims",
                 "sections", "competitors", "market_model", "build_plan", "decision", "experiments",
                 "gaps", "search_log")
    if isinstance(data, dict) and "visuals" in data:
        root_keys += ("visuals",)
    if isinstance(data, dict) and "analysis" in data:
        root_keys += ("analysis",)
    if isinstance(data, dict) and "dossier" in data:
        root_keys += ("dossier",)
    if isinstance(data, dict) and "dynamics" in data:
        root_keys += ("dynamics",)
    if not c.obj(data, "$", root_keys):
        return c
    if data.get("schema_version") != "1.0":
        c.error("schema_version", "only version 1.0 is supported")
    meta = data.get("meta")
    if c.obj(meta, "meta", ("topic", "stage", "markets", "as_of", "language", "status", "coverage", "demo")):
        c.text(meta.get("topic"), "meta.topic")
        for key, values in {"stage": ("idea", "existing"), "language": ("zh", "en"),
                            "status": ("draft", "complete"),
                            "coverage": ("live", "limited", "offline")}.items():
            c.choice(meta.get(key), "meta." + key, values)
        if not c.array(meta.get("markets"), "meta.markets", True):
            c.error("meta.markets", "at least one market is required")
        c.date(meta.get("as_of"), "meta.as_of")
        if not isinstance(meta.get("demo"), bool):
            c.error("meta.demo", "expected boolean")
    brief = data.get("brief")
    if c.obj(brief, "brief", ("buyer", "job", "decision_question", "constraints", "assumptions", "product_url")):
        for key in ("buyer", "job", "decision_question"):
            c.text(brief.get(key), "brief." + key, empty=True)
        for key in ("constraints", "assumptions"):
            c.array(brief.get(key), "brief." + key, True)
        if brief.get("product_url") is not None and not safe_url(brief["product_url"]):
            c.error("brief.product_url", "expected public HTTP(S) URL or null")
    specs = {
        "sources": (("id", "title", "url", "publisher", "source_type", "accessed_at", "published_at", "note"),
                    ("id", "title", "publisher", "note")),
        "evidence": (("id", "source_id", "observation", "kind", "dimension", "period", "limitations"),
                     ("id", "source_id", "observation", "period", "limitations")),
        "claims": (("id", "text", "status", "evidence_ids", "confidence", "confidence_reason", "implication"),
                   ("id", "text", "confidence_reason", "implication")),
        "competitors": (("name", "relationship", "positioning", "pricing", "evidence_ids", "unknowns"),
                        ("name", "positioning", "pricing")),
        "experiments": (("hypothesis", "method", "metric", "pass_threshold", "fail_action", "cost_days", "claim_ids"),
                        ("hypothesis", "method", "metric", "pass_threshold", "fail_action")),
        "search_log": (("query", "channel", "outcome", "note"), ("query", "channel", "note")),
    }
    for collection, (keys, texts) in specs.items():
        for index, item in enumerate(c.array(data.get(collection), collection)):
            p = f"{collection}[{index}]"
            if not c.obj(item, p, keys):
                continue
            for key in texts:
                c.text(item.get(key), p + "." + key)
            for key in ("evidence_ids", "claim_ids", "unknowns"):
                if key in keys:
                    c.array(item.get(key), p + "." + key, True)
            if collection == "sources":
                if not safe_url(item.get("url")):
                    c.error(p + ".url", "expected HTTP(S) URL without credentials or whitespace")
                c.choice(item.get("source_type"), p + ".source_type", ("official", "customer", "industry", "secondary"))
                c.date(item.get("accessed_at"), p + ".accessed_at")
                c.date(item.get("published_at"), p + ".published_at", True)
            elif collection == "evidence":
                c.choice(item.get("kind"), p + ".kind", ("fact", "estimate", "opinion"))
                c.choice(item.get("dimension"), p + ".dimension", DIMENSIONS)
            elif collection == "claims":
                c.choice(item.get("status"), p + ".status", ("supported", "hypothesis", "unknown"))
                c.choice(item.get("confidence"), p + ".confidence", ("low", "medium", "high"))
            elif collection == "competitors":
                c.choice(item.get("relationship"), p + ".relationship", ("direct", "adjacent", "substitute"))
            elif collection == "experiments":
                c.number(item.get("cost_days"), p + ".cost_days")
            elif collection == "search_log":
                c.choice(item.get("outcome"), p + ".outcome", ("read", "blocked", "no_results", "not_run"))
    sections = data.get("sections")
    if c.obj(sections, "sections", DIMENSIONS):
        for key in DIMENSIONS:
            c.array(sections.get(key), "sections." + key, True)
    decision = data.get("decision")
    if c.obj(decision, "decision", ("recommendation", "rationale", "claim_ids", "counterarguments", "revisit_triggers")):
        c.choice(decision.get("recommendation"), "decision.recommendation", ("proceed", "validate", "pivot", "stop", "inconclusive"))
        c.text(decision.get("rationale"), "decision.rationale")
        for key in ("claim_ids", "counterarguments", "revisit_triggers"):
            c.array(decision.get(key), "decision." + key, True)
    c.array(data.get("gaps"), "gaps", True)
    plan = data.get("build_plan")
    if plan is not None and c.obj(plan, "build_plan", ("customer", "wedge", "mvp_features", "pricing_hypothesis", "first_channel", "claim_ids", "milestones")):
        for key in ("customer", "wedge", "pricing_hypothesis", "first_channel"):
            c.text(plan.get(key), "build_plan." + key)
        for key in ("mvp_features", "claim_ids"):
            if not c.array(plan.get(key), "build_plan." + key, True):
                c.error("build_plan." + key, "at least one item required")
        milestones = c.array(plan.get("milestones"), "build_plan.milestones")
        if not milestones:
            c.error("build_plan.milestones", "at least one milestone required")
        for i, milestone in enumerate(milestones):
            p = f"build_plan.milestones[{i}]"
            if c.obj(milestone, p, ("name", "deliverable", "gate", "effort_days")):
                for key in ("name", "deliverable", "gate"):
                    c.text(milestone.get(key), p + "." + key)
                c.number(milestone.get("effort_days"), p + ".effort_days")
    model = data.get("market_model")
    if model is not None and c.obj(model, "market_model", ("currency", "horizon_months", "scenarios")):
        if not isinstance(model.get("currency"), str) or not re.fullmatch(r"[A-Z]{3}", model["currency"]):
            c.error("market_model.currency", "expected three-letter currency code")
        c.number(model.get("horizon_months"), "market_model.horizon_months", 1, 120, True)
        for i, s in enumerate(c.array(model.get("scenarios"), "market_model.scenarios")):
            p = f"market_model.scenarios[{i}]"
            keys = ("name", "accounts", "annual_price", "serviceable_share", "reachable_accounts", "conversion", "capacity_accounts", "gross_margin", "evidence_ids", "assumptions")
            if not c.obj(s, p, keys):
                continue
            c.choice(s.get("name"), p + ".name", ("low", "base", "high"))
            for key in ("accounts", "reachable_accounts", "capacity_accounts"):
                c.number(s.get(key), p + "." + key, integer=True)
            c.number(s.get("annual_price"), p + ".annual_price")
            for key in ("serviceable_share", "conversion", "gross_margin"):
                c.number(s.get(key), p + "." + key, high=1)
            c.array(s.get("evidence_ids"), p + ".evidence_ids", True)
            if not c.array(s.get("assumptions"), p + ".assumptions", True):
                c.error(p + ".assumptions", "input provenance or assumptions are required")
    visuals = data.get("visuals")
    visual_keys = ("headline", "summary", "hero_image", "journey", "highlights", "competitor_cards", "pricing_points")
    if isinstance(visuals, dict) and "comparison" in visuals:
        visual_keys += ("comparison",)
    if visuals is not None and c.obj(visuals, "visuals", visual_keys):
        for key, limit in (("headline", 60), ("summary", 180)):
            c.text(visuals.get(key), "visuals." + key)
            if isinstance(visuals.get(key), str) and len(visuals[key]) > limit:
                c.error("visuals." + key, f"maximum {limit} characters; move detail to appendix")
        images = [("visuals.hero_image", visuals.get("hero_image"))]
        for collection, keys, texts in (
            ("journey", ("title", "caption", "icon", "claim_ids"), ("title", "caption", "icon")),
            ("highlights", ("dimension", "title", "caption", "claim_ids"), ("title", "caption")),
            ("competitor_cards", ("name", "image", "badge", "price_label", "features", "evidence_ids"), ("name", "badge", "price_label")),
            ("pricing_points", ("name", "amount", "currency", "unit", "billing_note", "evidence_ids"), ("name", "currency", "unit", "billing_note"))):
            for i, item in enumerate(c.array(visuals.get(collection), "visuals." + collection)):
                path = f"visuals.{collection}[{i}]"
                if not c.obj(item, path, keys):
                    continue
                for key in texts:
                    c.text(item.get(key), path + "." + key)
                for key in ("claim_ids", "evidence_ids", "features"):
                    if key in keys:
                        c.array(item.get(key), path + "." + key, True)
                for key, maximum in (("title", 60), ("caption", 120)):
                    if isinstance(item.get(key), str) and len(item[key]) > maximum:
                        c.error(path + "." + key, f"maximum {maximum} characters")
                if collection == "highlights":
                    c.choice(item.get("dimension"), path + ".dimension", DIMENSIONS)
                if collection in ("journey", "highlights") and not item.get("claim_ids"):
                    c.error(path, "visual interpretation requires linked claims")
                if collection == "competitor_cards":
                    images.append((path + ".image", item.get("image")))
                if collection == "pricing_points":
                    c.number(item.get("amount"), path + ".amount")
                    if not item.get("evidence_ids"):
                        c.error(path, "numeric price requires evidence")
        for path, image in images:
            if image is None:
                continue
            if not c.obj(image, path, ("path", "alt", "kind", "caption", "source_url", "captured_at")):
                continue
            for key in ("path", "alt", "caption"):
                c.text(image.get(key), path + "." + key)
            c.choice(image.get("kind"), path + ".kind", ("screenshot", "illustration"))
            c.date(image.get("captured_at"), path + ".captured_at", True)
            if image.get("source_url") is not None and not safe_url(image["source_url"]):
                c.error(path + ".source_url", "expected public HTTP(S) URL or null")
            if image.get("kind") == "screenshot" and (not image.get("source_url") or not image.get("captured_at")):
                c.error(path, "screenshot requires source URL and capture date")
            if isinstance(image.get("path"), str):
                asset = Path(image["path"])
                if asset.is_absolute() or ".." in asset.parts or "\\" in image["path"] or re.match(r"^[A-Za-z]:", image["path"]):
                    c.error(path + ".path", "must stay relative to the research JSON directory")
        comparison = visuals.get("comparison")
        if comparison is not None and c.obj(comparison, "visuals.comparison", ("columns", "rows")):
            columns = c.array(comparison.get("columns"), "visuals.comparison.columns", True)
            if not 1 <= len(columns) <= 5:
                c.error("visuals.comparison.columns", "use 1 to 5 concise evidence dimensions")
            for i, row in enumerate(c.array(comparison.get("rows"), "visuals.comparison.rows")):
                path = f"visuals.comparison.rows[{i}]"
                if not c.obj(row, path, ("name", "cells")):
                    continue
                c.text(row.get("name"), path + ".name")
                cells = c.array(row.get("cells"), path + ".cells")
                if len(cells) != len(columns):
                    c.error(path, "each row needs exactly one cell per column")
                for j, cell in enumerate(cells):
                    cp = path + f".cells[{j}]"
                    if c.obj(cell, cp, ("label", "state", "evidence_ids")):
                        c.text(cell.get("label"), cp + ".label")
                        c.choice(cell.get("state"), cp + ".state", ("observed", "limited", "unknown"))
                        ids = c.array(cell.get("evidence_ids"), cp + ".evidence_ids", True)
                        if cell.get("state") != "unknown" and not ids:
                            c.error(cp, "observed or limited cells require evidence")
    if c.errors:
        return c

    from analysis_depth import validate_depth
    validate_depth(data, c)
    from report_dossier import validate_dossier
    validate_dossier(data, c)
    from decision_dynamics import validate_dynamics
    validate_dynamics(data, c)
    if c.errors:
        return c

    # Cross-record checks run only after types and required fields are valid.
    maps = {}
    for name in ("sources", "evidence", "claims"):
        maps[name] = {item["id"]: item for item in data[name]}
        if len(maps[name]) != len(data[name]):
            c.error(name, "duplicate IDs")
    def refs(values, collection, path):
        for value in values:
            if value not in maps[collection]:
                c.error(path, "unknown " + collection + " ID: " + value)
        if len(set(values)) != len(values):
            c.error(path, "duplicate references")
    for s in data["sources"]:
        if s["accessed_at"] > meta["as_of"]:
            c.error(s["id"], "access date is after research as_of")
        if s["published_at"] and s["published_at"] > s["accessed_at"]:
            c.error(s["id"], "publication date is after access date")
    for e in data["evidence"]:
        refs([e["source_id"]], "sources", e["id"])
    for claim in data["claims"]:
        refs(claim["evidence_ids"], "evidence", claim["id"])
        if claim["status"] == "supported" and not claim["evidence_ids"]:
            c.error(claim["id"], "supported claim requires evidence")
        if claim["confidence"] == "high":
            publishers = {maps["sources"].get(maps["evidence"].get(eid, {}).get("source_id"), {}).get("publisher", "").strip().casefold()
                          for eid in claim["evidence_ids"]} - {""}
            if claim["status"] != "supported" or len(publishers) < 2:
                c.error(claim["id"], "high confidence requires supported status and two publishers")
    for dimension, values in sections.items():
        refs(values, "claims", "sections." + dimension)
        if not values:
            c.warnings.append("No claims for " + dimension)
    for index, item in enumerate(data["competitors"]):
        refs(item["evidence_ids"], "evidence", f"competitors[{index}]")
        if not item["evidence_ids"]:
            c.warnings.append("Competitor lacks evidence: " + item["name"])
    for i, item in enumerate(data["experiments"]):
        refs(item["claim_ids"], "claims", f"experiments[{i}]")
    refs(decision["claim_ids"], "claims", "decision")
    if visuals:
        for name in ("journey", "highlights"):
            for i, item in enumerate(visuals[name]):
                refs(item["claim_ids"], "claims", f"visuals.{name}[{i}]")
        competitor_names = {item["name"] for item in data["competitors"]}
        for i, card in enumerate(visuals["competitor_cards"]):
            refs(card["evidence_ids"], "evidence", f"visuals.competitor_cards[{i}]")
            if card["name"] not in competitor_names:
                c.error(f"visuals.competitor_cards[{i}]", "unknown competitor name")
            image = card["image"]
            if image and image["captured_at"] and image["captured_at"] > meta["as_of"]:
                c.error(f"visuals.competitor_cards[{i}].image", "capture date is after research as_of")
        for i, point in enumerate(visuals["pricing_points"]):
            refs(point["evidence_ids"], "evidence", f"visuals.pricing_points[{i}]")
        if visuals.get("comparison"):
            for i, row in enumerate(visuals["comparison"]["rows"]):
                if row["name"] not in competitor_names:
                    c.error(f"visuals.comparison.rows[{i}]", "unknown competitor")
                for j, cell in enumerate(row["cells"]):
                    refs(cell["evidence_ids"], "evidence", f"visuals.comparison.rows[{i}].cells[{j}]")
    if plan is not None:
        refs(plan["claim_ids"], "claims", "build_plan")
    if decision["recommendation"] == "proceed" and plan is None:
        c.error("build_plan", "proceed requires an actionable build plan")
    if model is not None:
        scenarios = model["scenarios"]
        if sorted(s["name"] for s in scenarios) != ["base", "high", "low"]:
            c.error("market_model.scenarios", "exactly one low, base and high scenario required")
        for s in scenarios:
            refs(s["evidence_ids"], "evidence", "scenario." + s["name"])
            if s["reachable_accounts"] > s["accounts"] * s["serviceable_share"] + 1e-9:
                c.error("scenario." + s["name"], "reachable accounts exceed serviceable accounts")
            if not s["evidence_ids"]:
                c.warnings.append("Scenario has no observed inputs; all inputs must be labelled assumptions: " + s["name"])
        if not c.errors:
            values = {s["name"]: calculate(s)["som_arr"] for s in scenarios}
            if not values["low"] <= values["base"] <= values["high"]:
                c.warnings.append("SOM ARR scenarios are not ordered low <= base <= high")
    for key in ("buyer", "job", "decision_question"):
        if not brief[key].strip():
            c.warnings.append("Brief is missing " + key)
    if meta["stage"] == "existing" and not brief["product_url"]:
        c.warnings.append("Existing-product research has no product URL; explain scope in gaps")
    for key in ("sources", "evidence", "claims", "competitors", "search_log"):
        if not data[key]:
            c.warnings.append("No " + key)
    if meta["coverage"] != "live":
        c.warnings.append("Collection coverage is " + meta["coverage"])
    if meta["coverage"] == "live" and not any(s["outcome"] == "read" for s in data["search_log"]):
        c.error("meta.coverage", "live requires at least one read search log entry")
    if not decision["counterarguments"]:
        c.warnings.append("Decision has no counterarguments")
    if not decision["revisit_triggers"]:
        c.warnings.append("Decision has no revisit triggers")
    if decision["recommendation"] != "inconclusive" and not decision["claim_ids"]:
        c.warnings.append("Decision has no linked claims")
    if decision["recommendation"] == "proceed":
        for key in ("demand", "competition", "potential"):
            if not any(maps["claims"].get(cid, {}).get("status") == "supported" for cid in sections[key]):
                c.warnings.append("Proceed lacks a supported " + key + " claim")
    if meta["status"] == "complete" and not data["claims"]:
        c.error("meta.status", "complete report requires claims, including explicit unknowns")
    return c


def calculate(s):
    tam = s["accounts"] * s["annual_price"]
    sam_accounts = s["accounts"] * s["serviceable_share"]
    paying = min(s["reachable_accounts"] * s["conversion"], s["capacity_accounts"], sam_accounts)
    som = paying * s["annual_price"]
    result = {"tam_arr": tam, "sam_accounts": sam_accounts,
              "sam_arr": sam_accounts * s["annual_price"], "som_accounts": paying,
              "som_arr": som, "gross_profit_run_rate": som * s["gross_margin"]}
    if not all(math.isfinite(value) for value in result.values()):
        raise ValueError("Market calculation overflow; reduce inputs")
    return result


def sensitivity(s):
    rows = []
    for key in ("conversion", "annual_price"):
        for multiplier in (0.8, 1.2):
            variant = dict(s)
            variant[key] = min(1, s[key] * multiplier) if key == "conversion" else s[key] * multiplier
            rows.append((key, multiplier, variant[key], calculate(variant)["som_arr"]))
    return rows


def md(value):
    value = str(value).replace("\\", "\\\\")
    for char in "`*_{}[]<>|#":
        value = value.replace(char, "\\" + char)
    return value.replace("\r", " ").replace("\n", " ")


class Report:
    def __init__(self):
        self.markdown, self.html = [], []

    def heading(self, value, level=2, anchor=None):
        self.markdown.append("#" * level + " " + md(value) + "\n")
        target = f' id="{html.escape(anchor)}"' if anchor else ''
        self.html.append(f"<h{level}{target}>" + html.escape(value) + f"</h{level}>")

    def para(self, value, links=()):
        self.markdown.append((md(value) + " " + " ".join(f"[{md(label)}](<{url}>)" for label, url in links)).rstrip() + "\n")
        self.html.append("<p>" + html.escape(str(value)) + " " + " ".join(
            '<a rel="noreferrer" href="' + html.escape(url, quote=True) + '">' + html.escape(label) + "</a>"
            for label, url in links) + "</p>")

    def bullets(self, values):
        if values:
            self.markdown.append("\n".join("- " + md(v) for v in values) + "\n")
            self.html.append("<ul>" + "".join("<li>" + html.escape(str(v)) + "</li>" for v in values) + "</ul>")

    def table(self, headings, rows):
        self.markdown.append("| " + " | ".join(map(md, headings)) + " |\n| " + " | ".join("---" for _ in headings) + " |\n" +
                             "\n".join("| " + " | ".join(map(md, row)) + " |" for row in rows) + "\n")
        self.html.append("<div class=scroll><table><thead><tr>" + "".join("<th>" + html.escape(str(h)) + "</th>" for h in headings) +
                         "</tr></thead><tbody>" + "".join("<tr>" + "".join("<td>" + html.escape(str(v)) + "</td>" for v in row) + "</tr>" for row in rows) + "</tbody></table></div>")


def render(data, out, source_dir=None):
    out = Path(out)
    from report_html import REPORT_VERSION
    locale = "zh-CN" if data["meta"]["language"] == "zh" else "en"
    versioned_html = f"report-v{REPORT_VERSION}.{locale}.html"
    names = ("report.md", "report.html", "evidence.csv", versioned_html, "brief.html")
    if any((out / name).exists() for name in names):
        raise ValueError("Output files already exist; use a fresh --out directory")
    from report_html import load_media, decision_html
    media = load_media(data.get("visuals"), Path(source_dir or "."), SKILL_DIR / "assets" / "report-cover.png")
    r = Report()
    zh = data["meta"]["language"] == "zh"
    def tr(a, b):
        return a if zh else b
    meta, brief, decision = data["meta"], data["brief"], data["decision"]
    sources = {s["id"]: s for s in data["sources"]}
    evidence = {e["id"]: e for e in data["evidence"]}
    claims = {c["id"]: c for c in data["claims"]}
    def links(ids):
        unique = dict.fromkeys(evidence[eid]["source_id"] for eid in ids)
        return [(sid, sources[sid]["url"]) for sid in unique]
    r.heading(meta["topic"], 1)
    r.para(f"{meta['as_of']} · {', '.join(meta['markets'])} · {meta['stage']} · {meta['status']} · {meta['coverage']}")
    if meta["demo"]:
        r.para(tr("演示案例：仅用于验证技能与报告流程，不是完整市场调查。", "DEMO: workflow demonstration, not a complete market study."))
    if meta["status"] == "draft":
        r.para(tr("草稿：尚未完成研究。", "DRAFT: research is not complete."))
    r.heading(tr("决策建议", "Decision"))
    r.para(decision["recommendation"] + ": " + decision["rationale"])
    r.para(tr("依据结论：", "Claim references: ") + ", ".join(decision["claim_ids"]))
    scope_start = len(r.html)
    r.heading(tr("范围与假设", "Scope and assumptions"))
    r.bullets([tr("付费者：", "Buyer: ") + brief["buyer"], tr("任务：", "Job: ") + brief["job"],
               tr("决策问题：", "Question: ") + brief["decision_question"]] + brief["constraints"] + brief["assumptions"])
    if brief["product_url"]:
        r.para(tr("研究产品", "Product"), [("Product", brief["product_url"])])
    detail_blocks = list(r.html[scope_start:])
    labels = ("市场需求", "竞争情况", "市场潜力", "分发与获客", "风险") if zh else ("Demand", "Competition", "Market potential", "Distribution", "Risks")
    for key, label in zip(DIMENSIONS, labels):
        r.heading(label)
        for cid in data["sections"][key]:
            claim = claims[cid]
            r.para(f"[{cid}] {claim['status']} · {claim['confidence']} — {claim['text']}", links(claim["evidence_ids"]))
            r.para(claim["confidence_reason"] + " / " + claim["implication"])
            r.para(tr("证据：", "Evidence: ") + ", ".join(claim["evidence_ids"]))
    catalog_start = len(r.html)
    if data["competitors"]:
        r.heading(tr("竞品与替代方案", "Competitors and substitutes"))
        for comp in data["competitors"]:
            r.heading(comp["name"] + " · " + comp["relationship"], 3)
            r.para(comp["positioning"])
            r.para(comp["pricing"], links(comp["evidence_ids"]))
            r.bullets(comp["unknowns"])
    model = data["market_model"]
    if model:
        r.heading(tr("市场情景估算", "Market scenarios"))
        r.para(tr("金额单位：", "Currency: ") + model["currency"] + f" · horizon: {model['horizon_months']} months")
        r.para(tr("TAM / SAM 为年费口径市场金额；SOM 为期末 ARR，非累计收入或净利润。情景不是置信区间。", "TAM/SAM use annual pricing; SOM is ARR at horizon, not cumulative revenue or net profit. Scenarios are not confidence intervals."))
        rows = []
        for s in sorted(model["scenarios"], key=lambda v: ("low", "base", "high").index(v["name"])):
            calc = calculate(s)
            rows.append([s["name"]] + [f"{calc[k]:,.2f}" for k in ("tam_arr", "sam_arr", "som_accounts", "som_arr", "gross_profit_run_rate")])
            r.heading(s["name"], 3)
            r.para(json.dumps({k: v for k, v in s.items() if k not in ("assumptions", "evidence_ids")}, ensure_ascii=False), links(s["evidence_ids"]))
            r.bullets(s["assumptions"])
        r.table(["Scenario", "TAM annual", "SAM annual", "SOM accounts", "SOM ARR", "Gross profit run rate"], rows)
        base = next(s for s in model["scenarios"] if s["name"] == "base")
        r.heading(tr("Base 单变量敏感性", "Base one-variable sensitivity"), 3)
        r.table(["Input", "Multiplier", "Input value", "SOM ARR (" + model["currency"] + ")"],
                [[key, f"{mult:.1f}", f"{value:,.4f}", f"{arr:,.2f}"] for key, mult, value, arr in sensitivity(base)])
    else:
        r.para(tr("未建立量化市场模型；参见未知项。", "No quantitative market model; see gaps."))
    plan = data["build_plan"]
    if plan:
        r.heading(tr("怎么做：产品与交付路线", "How to build: product and delivery"))
        if decision["recommendation"] != "proceed":
            r.para(tr("条件路线：仅在前置验证通过后执行。", "Conditional plan: execute only after validation gates pass."))
        r.bullets([plan["customer"], plan["wedge"], plan["pricing_hypothesis"], plan["first_channel"]] + plan["mvp_features"])
        for step in plan["milestones"]:
            r.para(f"{step['name']}: {step['deliverable']} / gate: {step['gate']} / {step['effort_days']} person-days (estimate)")
        r.para("Claims: " + ", ".join(plan["claim_ids"]))
    detail_blocks.extend(r.html[catalog_start:])
    from analysis_depth import append_depth
    append_depth(r, data.get("analysis"), tr, links, claims)
    from report_dossier import append_dossier
    append_dossier(r, data.get("dossier"), links)
    dynamics_start = len(r.html)
    from decision_dynamics import append_dynamics
    append_dynamics(r, data, tr)
    detail_blocks.extend(r.html[dynamics_start:])
    audit_start = len(r.html)
    r.heading(tr("验证实验", "Validation experiments"))
    for i, exp in enumerate(data["experiments"], 1):
        r.heading(f"{i}. {exp['hypothesis']}", 3)
        r.bullets([exp["method"], exp["metric"], tr("通过阈值：", "Pass threshold: ") + exp["pass_threshold"],
                   tr("失败动作：", "If failed: ") + exp["fail_action"],
                   f"{exp['cost_days']} person-days (estimate)", "Claims: " + ", ".join(exp["claim_ids"])])
    r.heading(tr("反证与重新考虑条件", "Counterarguments and revisit triggers"))
    r.bullets(decision["counterarguments"] + decision["revisit_triggers"])
    r.heading(tr("未知项与采样限制", "Gaps and sampling limitations"), anchor="limitations")
    r.bullets(data["gaps"])
    r.heading(tr("判断台账", "Claim ledger"), anchor="claims")
    for claim in data['claims']:
        r.para(f"[{claim['id']}] {claim['status']} / {claim['confidence']} — {claim['text']}", links(claim['evidence_ids']))
        r.para(claim['confidence_reason'] + " " + claim['implication'])
    r.heading(tr("证据台账", "Evidence ledger"), anchor="evidence")
    for e in data["evidence"]:
        r.para(f"[{e['id']}] {e['kind']} / {e['dimension']} / {e['period']} — {e['observation']}", links([e["id"]]))
        r.para(e["limitations"])
    r.heading(tr("来源台账", "Sources"), anchor="sources")
    for s in data["sources"]:
        r.para(f"[{s['id']}] {s['title']} · {s['publisher']} · {s['source_type']} · accessed {s['accessed_at']} · published {s['published_at'] or 'unknown'}", [(s["id"], s["url"])])
        r.para(s["note"])
    if data["search_log"]:
        r.heading(tr("检索记录", "Search log"))
        r.table(["Query", "Channel", "Outcome", "Note"], [[s[k] for k in ("query", "channel", "outcome", "note")] for s in data["search_log"]])
    checks = validate(data)
    if checks.warnings:
        r.heading(tr("自动检查提示", "Mechanical check warnings"))
        r.bullets(checks.warnings)
    r.para(tr("检查仅覆盖结构与算术，不能证明来源真实性或结论正确。", "Checks cover structure and arithmetic, not source authenticity or semantic correctness."))
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_bytes("\n".join(r.markdown).encode("utf-8"))
    # Include the complete audit trail in ordinary visible document flow.
    briefs = []
    page = decision_html(data, "\n".join(detail_blocks + r.html[audit_start:]), checks.warnings, media, brief_pages=briefs)
    (out / "brief.html").write_bytes(briefs[0].encode("utf-8"))
    (out / "report.html").write_bytes(page.encode("utf-8"))
    (out / versioned_html).write_bytes(page.encode("utf-8"))
    def cell(value):
        value = str(value)
        return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n")) else value
    with (out / "evidence.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["id", "kind", "dimension", "observation", "period", "limitations", "source_id", "source_url"])
        for e in data["evidence"]:
            writer.writerow([cell(e[k]) for k in ("id", "kind", "dimension", "observation", "period", "limitations", "source_id")] + [sources[e["source_id"]]["url"]])
    return [str(out / name) for name in names]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init", help="Create a draft in a new directory")
    init.add_argument("directory")
    init.add_argument("--topic", required=True)
    init.add_argument("--stage", choices=("idea", "existing"), default="idea")
    init.add_argument("--market", action="append", help="Repeat for multiple markets. Defaults to the template scope.")
    init.add_argument("--as-of", default=dt.date.today().isoformat(), help="Date in the user's timezone (YYYY-MM-DD)")
    init.add_argument("--language", choices=("zh", "en"), default="en")
    for command in ("validate", "render"):
        p = sub.add_parser(command)
        p.add_argument("file")
        p.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors")
        if command == "render":
            p.add_argument("--out", help="Defaults to a fresh report folder beside the input JSON")
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            data = load(SKILL_DIR / "assets" / "research-template.json")
            data["meta"].update(topic=args.topic, stage=args.stage, markets=args.market or data["meta"]["markets"],
                                as_of=args.as_of, language=args.language)
            checks = validate(data)
            if checks.errors:
                raise ValueError("; ".join(checks.errors))
            directory = Path(args.directory)
            directory.mkdir(parents=True, exist_ok=False)
            target = directory / "research.json"
            target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(target)
            return 0
        data = load(args.file)
        checks = validate(data)
        failed = bool(checks.errors or (args.strict and checks.warnings))
        if args.command == 'validate' or failed:
            print(json.dumps({"errors": checks.errors, "warnings": checks.warnings}, ensure_ascii=False, indent=2))
            return int(failed)
        if args.command == "render":
            source = Path(args.file).resolve()
            if args.out:
                out = Path(args.out)
            else:
                # Reserve a fresh directory even when two runs start together.
                number = 1
                while True:
                    out = source.parent / ('report' if number == 1 else f'report-{number}')
                    try:
                        out.mkdir()
                        break
                    except FileExistsError:
                        number += 1
            outputs = render(data, out, source.parent)
            print(json.dumps({"report": str((out / 'report.html').resolve()), "brief": str((out / "brief.html").resolve()), "outputs": outputs,
                              "errors": checks.errors, "warnings": checks.warnings}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, OverflowError, RecursionError) as exc:
        print("Error: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
