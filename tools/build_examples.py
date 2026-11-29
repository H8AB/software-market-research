#!/usr/bin/env python3
"""Rebuild the maintained bilingual example files, or check that they are current."""
import argparse
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'skills/software-market-research/scripts'))
import research
from report_html import REPORT_VERSION


def build(check=False):
    destination = ROOT/'examples/uptime-report'
    for lang, filename in [('en','uptime-scan.json'),('zh-CN','uptime-scan.zh-CN.json')]:
        data = research.load(ROOT/'examples'/filename)
        result = research.validate(data)
        if result.errors or result.warnings:
            raise ValueError(str(result.errors + result.warnings))
        with tempfile.TemporaryDirectory() as tmp:
            research.render(data,tmp,ROOT/'examples')
            names = [('report.html',f'report-v{REPORT_VERSION}.{lang}.html'),
                     ('report.html',f'report.{lang}.html'),('report.md',f'report.{lang}.md'),
                     ('evidence.csv',f'evidence.{lang}.csv')]
            if lang == 'en':
                names += [(name,name) for name in ('report.html','report.md','evidence.csv')]
            for source, target in names:
                raw = (Path(tmp)/source).read_bytes()
                if check:
                    if not (destination/target).exists() or (destination/target).read_bytes() != raw:
                        raise ValueError('Outdated generated report: ' + target)
                else:
                    (destination/target).write_bytes(raw)
        print(lang + (' verified' if check else ' rebuilt'))


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    build(parser.parse_args().check)
