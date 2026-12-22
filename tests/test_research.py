import copy
import csv
from datetime import date, timedelta
import importlib.util
import json
from pathlib import Path
import subprocess
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/software-market-research/scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(ROOT / "tools"))
import research
import package_skill
import install


class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.data = research.load(ROOT / "examples/uptime-scan.json")

    def test_public_demo_has_no_structural_gaps(self):
        result = research.validate(self.data)
        self.assertEqual(result.errors, [])
        self.assertEqual(result.warnings, [])

    def test_broken_citation_is_an_error(self):
        self.data['claims'][0]['evidence_ids'] = ['missing']
        self.assertTrue(research.validate(self.data).errors)

    def test_supported_claim_cannot_be_uncited(self):
        self.data['claims'][0]['evidence_ids'] = []
        self.assertIn('requires evidence', ' '.join(research.validate(self.data).errors))

    def test_duplicate_ids_rejected(self):
        self.data['sources'].append(copy.deepcopy(self.data['sources'][0]))
        self.assertIn('duplicate IDs', ' '.join(research.validate(self.data).errors))

    def test_high_confidence_needs_independent_publishers(self):
        self.data['claims'][0]['confidence'] = 'high'
        self.assertTrue(research.validate(self.data).errors)

    def test_hypothesis_cannot_have_high_confidence(self):
        self.data['claims'][3].update(confidence='high', evidence_ids=['E1', 'E2'])
        self.assertTrue(research.validate(self.data).errors)

    def test_dates_follow_snapshot_boundary(self):
        # Freeze the clock used by init. Validation itself uses the saved as_of,
        # so neither the machine date nor a refresh of the example can move it.
        class FrozenDate(date):
            @classmethod
            def today(cls):
                return cls(2024, 2, 29)

        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / 'boundary'
            args = ['research.py', 'init', str(run), '--topic', 'Dates', '--market', 'Global']
            with patch.object(research.dt, 'date', FrozenDate), patch.object(sys, 'argv', args), patch('builtins.print'):
                self.assertEqual(research.main(), 0)
            data = research.load(run / 'research.json')

        today = FrozenDate.today()
        self.assertEqual(data['meta']['as_of'], today.isoformat())
        source = dict(id='S1', title='Calendar fixture', publisher='Example', source_type='official',
                      url='https://example.org/', published_at=None, note='Date boundary test')
        data['sources'] = [source]
        for offset in (-1, 0, 1):
            with self.subTest(offset=offset):
                source['accessed_at'] = (today + timedelta(days=offset)).isoformat()
                expected = ['S1: access date is after research as_of'] if offset > 0 else []
                self.assertEqual(research.validate(data).errors, expected)
        source['accessed_at'] = '2024-02-30'
        self.assertEqual(research.validate(data).errors, ['sources[0].accessed_at: expected YYYY-MM-DD'])
        source.update(accessed_at=today.isoformat(), published_at=today.isoformat())
        self.assertEqual(research.validate(data).errors, [])
        source['published_at'] = (today + timedelta(days=1)).isoformat()
        self.assertEqual(research.validate(data).errors, ['S1: publication date is after access date'])

    def test_malformed_inputs_return_errors(self):
        for payload in (None, [], {'meta': []}):
            with self.subTest(payload=payload):
                self.assertTrue(research.validate(payload).errors)

    def test_missing_and_unknown_fields_rejected(self):
        del self.data['decision']['rationale']
        self.data['decision']['undocumented'] = True
        self.assertEqual(len(research.validate(self.data).errors), 3)

    def test_live_collection_cannot_have_only_unexecuted_searches(self):
        for query in self.data['search_log']:
            query['outcome'] = 'not_run'
        self.assertTrue(research.validate(self.data).errors)

    def test_urls_reject_active_schemes_credentials_and_controls(self):
        for value in ('javascript:alert(1)', 'https://user:secret@example.com', 'https://example.com/\n', 'https://example.com/<script>', 'https://[bad'):
            self.assertFalse(research.safe_url(value))
        self.assertTrue(research.safe_url('https://example.com/path?a=1&b=2'))

    def test_proceed_requires_delivery_plan(self):
        self.data['decision']['recommendation'] = 'proceed'
        self.data['build_plan'] = None
        self.assertIn('actionable build plan', ' '.join(research.validate(self.data).errors))

    def test_actionable_plan_renders_customer_mvp_and_gates(self):
        self.data['build_plan'] = dict(customer='Small teams', wedge='Specific workflow',
            mvp_features=['One workflow'], pricing_hypothesis='USD 10/month, untested',
            first_channel='Existing qualified contacts', claim_ids=['C1'],
            milestones=[dict(name='Prototype', deliverable='One usable flow', gate='Two teams complete it', effort_days=2)])
        self.assertEqual(research.validate(self.data).errors, [])
        with tempfile.TemporaryDirectory() as directory:
            research.render(self.data, directory, ROOT / 'examples')
            page = (Path(directory) / 'report.html').read_text(encoding='utf-8')
            for value in ('Small teams', 'One workflow', 'Two teams complete it'):
                self.assertIn(value, page)

    def test_public_research_does_not_require_interviews_or_experiments(self):
        self.data['experiments'] = []
        result = research.validate(self.data)
        self.assertEqual(result.errors, [])
        self.assertEqual(result.warnings, [])

    def scenario(self):
        return dict(name='base', accounts=10000, annual_price=120,
                    serviceable_share=0.2, reachable_accounts=1000, conversion=0.1,
                    capacity_accounts=80, gross_margin=0.75, evidence_ids=[],
                    assumptions=['Synthetic inputs for arithmetic tests, not market data.'])

    def test_sizing_respects_capacity_and_units(self):
        result = research.calculate(self.scenario())
        self.assertEqual(result['tam_arr'], 1200000)
        self.assertEqual(result['sam_arr'], 240000)
        self.assertEqual(result['som_accounts'], 80)
        self.assertEqual(result['som_arr'], 9600)
        self.assertEqual(result['gross_profit_run_rate'], 7200)

    def test_sensitivity_reveals_capacity_limit(self):
        rows = research.sensitivity(self.scenario())
        self.assertEqual(rows[1][3], 9600)
        self.assertEqual(rows[3][3], 11520)

    def test_scenario_validation_handles_bad_bounds_and_duplicates(self):
        scenarios = [dict(self.scenario(), name=name) for name in ('low', 'base', 'high')]
        self.data['market_model'] = dict(currency='USD', horizon_months=12, scenarios=scenarios)
        self.assertEqual(research.validate(self.data).errors, [])
        scenarios[0]['reachable_accounts'] = 2500
        self.assertIn('exceed serviceable', ' '.join(research.validate(self.data).errors))
        scenarios[0]['reachable_accounts'] = 1000
        scenarios[0]['name'] = 'high'
        self.assertIn('exactly one', ' '.join(research.validate(self.data).errors))

    def test_bool_is_not_a_number_and_infinity_is_rejected(self):
        for value in (True, float('nan'), float('inf'), -1):
            self.data['experiments'][0]['cost_days'] = value
            self.assertTrue(research.validate(self.data).errors)

    def test_json_rejects_duplicate_keys_and_nonfinite_literals(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'bad.json'
            for payload in ('{"a":1,"a":2}', '{"a":NaN}', '{"a":Infinity}'):
                path.write_text(payload)
                with self.assertRaises(ValueError):
                    research.load(path)

    def test_renderer_escapes_external_content_and_csv_formulas(self):
        self.data['meta']['topic'] = '<script>alert(1)</script>'
        self.data['claims'][0]['text'] = '<img src=x onerror=alert(1)>'
        self.data['evidence'][0]['observation'] = '=HYPERLINK("https://evil.invalid")'
        with tempfile.TemporaryDirectory() as directory:
            research.render(self.data, directory, ROOT / 'examples')
            page = (Path(directory) / 'report.html').read_text(encoding='utf-8')
            self.assertNotIn('<script>', page)
            self.assertNotIn('<img src=x', page)
            self.assertTrue('data:image/jpeg;base64,' in page, 'Screenshots must be embedded offline')
            self.assertIn('&lt;script&gt;', page)
            self.assertIn('<svg role="img"', page)
            self.assertIn('id="full-analysis"', page)
            self.assertNotIn('<details', page, 'The complete report must not depend on disclosures')
            with (Path(directory) / 'evidence.csv').open(encoding='utf-8-sig', newline='') as f:
                rows = list(csv.reader(f))
            self.assertTrue(rows[1][3].startswith("'="))
            with self.assertRaises(ValueError):
                research.render(self.data, directory, ROOT / 'examples')

    def test_scenario_html_and_english_report_render(self):
        self.data['meta']['language'] = 'en'
        self.data['market_model'] = dict(currency='USD', horizon_months=12,
            scenarios=[dict(self.scenario(), name=name) for name in ('low', 'base', 'high')])
        with tempfile.TemporaryDirectory() as directory:
            research.render(self.data, directory, ROOT / 'examples')
            page = (Path(directory) / 'report.html').read_text(encoding='utf-8')
            self.assertIn('scenario-title', page)
            self.assertIn('SOM ARR (USD)', page)

    def test_cli_init_refuses_to_overwrite_and_strict_exposes_gaps(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory) / 'run'
            args = [sys.executable, str(SCRIPTS / 'research.py'), 'init', str(run), '--topic', 'Test', '--market', 'Global', '--as-of', '2026-11-28']
            first = subprocess.run(args, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(subprocess.run(args, capture_output=True).returncode, 2)
            check = subprocess.run([sys.executable, str(SCRIPTS / 'research.py'), 'validate', str(run / 'research.json'), '--strict'], capture_output=True, text=True)
            self.assertEqual(check.returncode, 1)
            self.assertIn('warnings', check.stdout)

    def test_package_has_one_top_level_skill_and_workbuddy_fields(self):
        with tempfile.TemporaryDirectory() as directory:
            archives = package_skill.build(directory)
            first_bytes = [Path(p).read_bytes() for p in archives]
            self.assertEqual(first_bytes, [Path(p).read_bytes() for p in package_skill.build(directory)])
            for path in archives:
                with zipfile.ZipFile(path) as archive:
                    self.assertTrue(all(n.startswith('software-market-research/') for n in archive.namelist()))
                    content = archive.read('software-market-research/SKILL.md').decode()
                    self.assertNotIn('__pycache__', ' '.join(archive.namelist()))
                    if 'workbuddy' in path:
                        for field in ('display_name:', 'display_name_en:', 'description_zh:', 'description_en:', 'author:', 'version:'):
                            self.assertIn(field, content)
                        self.assertIn('@references/evidence-contract.md', content)
                    else:
                        self.assertNotIn('display_name:', content)

    def test_project_install_preserves_existing_skill(self):
        with tempfile.TemporaryDirectory() as directory:
            for agent, expected in [('codex', '.agents'), ('claude', '.claude')]:
                target = install.install(agent, directory)
                self.assertEqual(target.parent.parent.name, expected)
                self.assertTrue((target / 'SKILL.md').exists())
                with self.assertRaises(ValueError):
                    install.install(agent, directory)

    def test_visual_assets_are_embedded_and_sourced(self):
        class Images(HTMLParser):
            def __init__(self):
                super().__init__()
                self.images = []
                self.scripts = 0
            def handle_starttag(self, tag, attrs):
                if tag == 'img':
                    self.images.append(dict(attrs))
                if tag == 'script':
                    self.scripts += 1
        with tempfile.TemporaryDirectory() as directory:
            research.render(self.data, directory, ROOT / 'examples')
            page = (Path(directory) / 'report.html').read_text(encoding='utf-8')
            parsed = Images()
            parsed.feed(page)
            self.assertEqual(len(parsed.images), 4)
            self.assertEqual(parsed.scripts, 0)
            self.assertTrue(all(i.get('src', '').startswith('data:image/') and i.get('alt') for i in parsed.images))
            for card in self.data['visuals']['competitor_cards']:
                self.assertTrue(card['image']['source_url'] in page, 'Screenshot provenance must be visible')

    def test_visual_image_path_cannot_escape_research_directory(self):
        self.data['visuals']['competitor_cards'][0]['image']['path'] = '../secret.png'
        self.assertTrue(research.validate(self.data).errors)
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                research.render(self.data, directory, ROOT / 'examples')

    def test_active_image_formats_are_rejected(self):
        import report_html
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'active.svg'
            path.write_text('<svg onload="alert(1)"></svg>', encoding='utf-8')
            with self.assertRaises(ValueError):
                report_html.image_uri(path)

    def test_visual_numbers_need_sources_and_matching_references(self):
        self.data['visuals']['pricing_points'][0]['evidence_ids'] = []
        self.assertTrue(research.validate(self.data).errors)
        self.data['visuals']['pricing_points'][0]['evidence_ids'] = ['missing']
        self.assertTrue(research.validate(self.data).errors)

    def test_old_research_gets_analytical_diagrams(self):
        self.data.pop('visuals')
        with tempfile.TemporaryDirectory() as directory:
            research.render(self.data, directory)
            page = (Path(directory) / 'report.html').read_text(encoding='utf-8')
            self.assertTrue('data-diagram="opportunity-mindmap"' in page, 'Old files should get a qualitative mind map')
            self.assertTrue('data-diagram="decision-flow"' in page, 'Old files should get a reasoning flow')

    def test_versioned_reports_expose_renderer_identity(self):
        import report_html
        with tempfile.TemporaryDirectory() as directory:
            outputs = research.render(self.data, directory, ROOT / 'examples')
            versioned = Path(directory) / ('report-v' + report_html.REPORT_VERSION + '.en.html')
            self.assertTrue(versioned.exists())
            self.assertIn(str(versioned), outputs)
            page = versioned.read_text(encoding='utf-8')
            self.assertTrue('content="' + report_html.REPORT_VERSION + '"' in page)
            self.assertTrue('v' + report_html.REPORT_VERSION in page.split('</header>')[0])

    def test_matrix_cells_require_evidence_and_column_alignment(self):
        self.data['visuals']['comparison']['rows'][0]['cells'][0]['evidence_ids'] = []
        self.assertTrue(research.validate(self.data).errors)
        self.data['visuals']['comparison']['rows'][0]['cells'][0]['evidence_ids'] = ['E1']
        self.data['visuals']['comparison']['rows'][0]['cells'].pop()
        self.assertTrue(research.validate(self.data).errors)

    def test_primary_report_contains_real_diagrams_before_screenshots(self):
        with tempfile.TemporaryDirectory() as directory:
            research.render(self.data, directory, ROOT / 'examples')
            page = (Path(directory) / 'report.html').read_text(encoding='utf-8')
            gallery = page.index('id="source-gallery"')
            for diagram in ('decision-flow', 'opportunity-mindmap', 'competitor-matrix'):
                self.assertLess(page.index('data-diagram="' + diagram + '"'), gallery)

    def test_package_handles_crlf_checkouts_reproducibly(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / 'skill'
            shutil.copytree(package_skill.SKILL, skill)
            normal = [Path(p).read_bytes() for p in package_skill.build(root / 'lf')]
            for path in skill.rglob('*'):
                if path.is_file() and path.suffix in ('.md', '.py', '.json', '.yaml'):
                    path.write_bytes(path.read_bytes().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n'))
            with patch.object(package_skill, 'SKILL', skill):
                converted = [Path(p).read_bytes() for p in package_skill.build(root / 'crlf')]
            self.assertEqual(normal, converted)


if __name__ == '__main__':
    unittest.main()
