#!/usr/bin/env python3
"""Build standard and WorkBuddy ZIPs from one canonical skill. No network calls."""
import argparse
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "software-market-research"
VERSION = json.loads((SKILL / "assets" / "version.json").read_text(encoding="utf-8"))["version"]


def build(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    paths = sorted(p for p in SKILL.rglob("*") if p.is_file()
                   and "__pycache__" not in p.parts and p.suffix != ".pyc")
    results = []
    for platform in ("standard", "workbuddy"):
        target = out / f"software-market-research-{VERSION}-{platform}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in paths:
                if path.is_symlink():
                    raise ValueError("Skill packages must not contain symlinks")
                data = path.read_bytes()
                if path.suffix in ('.md', '.json', '.yaml', '.yml', '.py', '.txt') or path.name == 'LICENSE':
                    data = data.replace(b'\r\n', b'\n')
                if platform == "workbuddy" and path.name == "SKILL.md":
                    content = data.decode("utf-8")
                    metadata = {
                        "display_name": "软件市场调研",
                        "display_name_en": "Software Market Research",
                        "description_zh": "面向开发者的软件需求、竞争、市场潜力与验证实验调研。",
                        "description_en": "Evidence-based software market research for developers.",
                        "version": VERSION,
                        "author": "software-market-research contributors",
                        "examples_zh": ["调研轻量网站监控软件的需求、竞争和市场机会"],
                        "examples_en": ["Research demand and competitors for a lightweight uptime monitor"],
                    }
                    header, body = content[4:].split("\n---\n", 1)
                    extra = "\n".join(key + ": " + json.dumps(value, ensure_ascii=False) for key, value in metadata.items())
                    references = sorted(set(re.findall(r"\((references/[^)]+)\)", body)))
                    content = "---\n" + header + "\n" + extra + "\n---\n" + body
                    content += "\n## WorkBuddy reference entry points\n\n" + "\n".join("- @" + ref for ref in references) + "\n"
                    data = content.encode("utf-8")
                # Stable timestamps make release packages reproducible.
                info = zipfile.ZipInfo("software-market-research/" + path.relative_to(SKILL).as_posix(), (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                archive.writestr(info, data)
        results.append(str(target))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default=str(ROOT / "dist"))
    args = parser.parse_args()
    print(json.dumps(build(args.out), ensure_ascii=False, indent=2))
