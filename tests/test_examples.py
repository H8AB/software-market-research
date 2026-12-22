"""Current reports, historical snapshots and offline reader entry points."""
import csv
from datetime import date, timedelta
from html import unescape
from html.parser import HTMLParser
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / 'examples'
REPORTS = EXAMPLES / 'uptime-report'
SCRIPTS = ROOT / 'skills/software-market-research/scripts'
sys.path.insert(0, str(ROOT / 'tools'))
import build_examples
import package_reports
from report_depth import capacity_chart


class ReportLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'a':
            self.links.append(a['href'])


class ExampleTests(unittest.TestCase):
    def test_previous_search_trail_is_separate_from_current_evidence(self):
        for lang, filename in build_examples.INPUTS.items():
            data = json.loads((EXAMPLES / filename).read_bytes())
            log = data['search_log']
            current = [r for r in log if not r['note'].startswith('2026-11-29 ')]
            archive = [r for r in log if r['note'].startswith('2026-11-29 ')]
            self.assertEqual(log, current + archive)
            self.assertEqual((len(current), len(archive)), (8, 13))
            self.assertEqual(sum(r['outcome'] == 'no_results' for r in current), 3)
            self.assertTrue(any(r['outcome'] == 'blocked' and '410' in r['note'] for r in archive))
            self.assertEqual(len(data['sources']), 25)
            page = (REPORTS / f'report.{lang}.html').read_text(encoding='utf-8')
            self.assertLess(page.index('id="sources"'), page.index('Oh Dear marketing retrospective URL'))
            self.assertIn('HTTP 410', page)

    def test_readme_examples_and_project_navigation(self):
        for name in ('README.md', 'README.zh-CN.md'):
            text = (ROOT / name).read_text(encoding='utf-8')
            self.assertIn('10–50', text)
            self.assertIn('](docs/PLAN.md)', text)
            self.assertIn('init runs/my-market', text)
            self.assertLess(text.index('examples/uptime-report/'), text.index('init runs/my-market'))
            for link in re.findall(r'\]\(([^)]+)\)', text):
                if link.startswith('https://'):
                    continue
                path, _, anchor = link.partition('#')
                doc = ROOT / path
                self.assertTrue(doc.is_file(), link)
                if anchor:
                    headings = re.findall(r'(?m)^#{1,6} (.+)$', doc.read_text(encoding='utf-8'))
                    self.assertIn(anchor, [s.lower().replace(' ', '-') for s in headings])

    def test_rebuild_preserves_pins_and_detects_snapshot_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            examples = root / 'examples'
            shutil.copytree(EXAMPLES, examples)
            pins = examples / 'uptime-snapshots.json'
            original = pins.read_bytes()
            build_examples.check_snapshots(examples)
            path = examples / 'uptime-report/report-v0.6.1.en.html'
            path.write_bytes(b'corrupt fixture')
            with patch.object(build_examples, 'ROOT', root):
                build_examples.build()
            self.assertEqual(pins.read_bytes(), original)
            self.assertEqual(path.read_bytes(), b'corrupt fixture')
            build_examples.check_current(examples)
            with self.assertRaisesRegex(ValueError, 'checksum mismatch'):
                build_examples.check_snapshots(examples)
            path.unlink()
            with self.assertRaisesRegex(ValueError, 'missing.*report-v0.6.1.en.html'):
                build_examples.check_snapshots(examples)

    def test_stale_current_files_cannot_enter_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            examples = root / 'examples'
            shutil.copytree(EXAMPLES, examples)
            reports = examples / 'uptime-report'
            for name in ['report.en.html', 'report.zh-CN.md', 'evidence.csv']:
                with self.subTest(name=name), patch.object(package_reports, 'ROOT', root):
                    path = reports / name
                    original = path.read_bytes()
                    path.write_bytes((reports / 'report-v0.6.1.en.html').read_bytes())
                    with self.assertRaisesRegex(ValueError, 'Outdated current report: ' + name):
                        package_reports.build(root / 'bundle')
                    self.assertFalse((root / 'bundle').exists())
                    path.write_bytes(original)
            build_examples.check_snapshots(examples)
            path = examples / 'uptime-scan.zh-CN.json'
            data = json.loads(path.read_bytes())
            data['meta']['as_of'] = (date.fromisoformat(data['meta']['as_of']) + timedelta(days=1)).isoformat()
            path.write_text(json.dumps(data), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'share a research date'):
                build_examples.check_current(examples)

    def test_bilingual_report_navigation_sources_and_dates(self):
        record = (EXAMPLES / 'uptime-validation.md').read_text(encoding='utf-8')
        for language, filename in build_examples.INPUTS.items():
            with self.subTest(language=language):
                data = json.loads((EXAMPLES / filename).read_bytes())
                page = (REPORTS / f'report.{language}.html').read_text(encoding='utf-8')
                md = (REPORTS / f'report.{language}.md').read_text(encoding='utf-8')
                links = ReportLinks()
                links.feed(page)
                self.assertEqual(len(links.ids), len(set(links.ids)))
                for link in links.links:
                    if link.startswith('#'):
                        self.assertIn(link[1:], links.ids)
                self.assertNotIn('<details', page)
                self.assertNotIn('<script', page)
                first, rest = page.split('id="contents"', 1)
                for text in [data['meta']['as_of'], data['visuals']['summary'], data['analysis']['limits'],
                             data['analysis']['execution'][0]['deliverable'], data['analysis']['execution'][0]['gate']]:
                    self.assertIn(text, unescape(first))
                for target in ['alternatives', 'economics', 'execution', 'sources']:
                    self.assertIn(f'href="#{target}"', first)
                self.assertIn('id="sources"', rest)
                urls = {s['id']: s['url'] for s in data['sources']}
                for sid, url in urls.items():
                    self.assertIn(url, links.links)
                    self.assertIn(f'[{sid}](<{url}>)', md)
                    self.assertIn(f']({url})', record)
                with (REPORTS / f'evidence.{language}.csv').open(encoding='utf-8-sig', newline='') as f:
                    self.assertEqual(list(csv.DictReader(f)), [
                        dict(row, source_url=urls[row['source_id']]) for row in data['evidence']])

    def test_capacity_caption_and_bars_share_a_scale(self):
        chart = capacity_chart(dict(breakeven_accounts=314, capacity_accounts=240))
        self.assertIn('<figcaption>Paying accounts', chart)
        self.assertIn('>314</strong>', chart)
        self.assertIn('>240</strong>', chart)
        self.assertIn('width:100.000000%', chart)
        self.assertIn(f'width:{240 / 314 * 100:.6f}%', chart)
        unavailable = capacity_chart(dict(breakeven_accounts=None, capacity_accounts=0))
        self.assertIn('No finite break-even', unavailable)
        self.assertIn('width:0.000000%', unavailable)
        self.assertNotIn('width:100.000000%', unavailable)

    def test_offline_limits_are_visible_before_the_appendix(self):
        import research
        data = research.load(EXAMPLES / 'uptime-scan.json')
        data['meta']['coverage'] = 'offline'
        with tempfile.TemporaryDirectory() as tmp:
            research.render(data, tmp, EXAMPLES)
            page = (Path(tmp) / 'report.html').read_text(encoding='utf-8')
            self.assertIn('Offline · sources not refreshed', page.split('id="contents"', 1)[0])

    def test_minimal_draft_and_one_command_export_preserve_previous_runs(self):
        def cli(*args, expected=0):
            result = subprocess.run([sys.executable, str(SCRIPTS / 'research.py'), *args],
                                    capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
            return result.stdout

        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / 'idea with spaces'
            cli('init', run, '--topic', 'Uptime for agencies')
            source = run / 'research.json'
            self.assertEqual(json.loads(source.read_bytes())['meta']['status'], 'draft')
            self.assertIn('warnings', cli('render', source, '--strict', expected=1))
            self.assertFalse((run / 'report').exists())
            shutil.copyfile(EXAMPLES / 'uptime-scan.zh-CN.json', source)
            shutil.copytree(EXAMPLES / 'visual-assets', run / 'visual-assets')
            for name in ['report', 'report-2']:
                output = json.loads(cli('render', source, '--strict'))
                target = run / name / 'report.html'
                self.assertEqual(Path(output['report']), target.resolve())
                self.assertEqual(target.read_bytes(), (REPORTS / 'report.zh-CN.html').read_bytes())
                target.write_bytes(b'keep previous file')
            cli('render', source, '--out', run / 'report', expected=2)
            self.assertEqual((run / 'report/report.html').read_bytes(), b'keep previous file')
