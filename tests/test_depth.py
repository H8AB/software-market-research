import copy
import sys
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/software-market-research/scripts'))
import research
from analysis_depth import unit_economics


class DecisionDepthTests(unittest.TestCase):
    def setUp(self):
        self.data = research.load(ROOT / 'examples/uptime-scan.json')
        self.econ = self.data['analysis']['economics']

    def test_contribution_and_capacity_reveal_unserviceable_break_even(self):
        result = unit_economics(self.econ)
        self.assertAlmostEqual(result['contribution'], 19.13)
        self.assertEqual(result['breakeven_accounts'], 314)
        self.assertEqual(result['capacity_accounts'], 240)
        self.assertFalse(result['feasible'])
        self.assertAlmostEqual(result['acquisition_budget'], 54.78)
        self.assertAlmostEqual(result['minimum_price_at_capacity'], 34 / .97)
        self.assertEqual(result['required_contacts'], [(.01, 31400), (.03, 10467), (.05, 6280)])

    def test_price_and_support_sensitivity_change_viability(self):
        self.assertTrue(unit_economics(self.econ, 79, 10)['feasible'])
        self.assertFalse(unit_economics(self.econ, 79, 30)['feasible'])
        self.assertEqual(unit_economics(self.econ, 29, 30)['breakeven_accounts'], 658)

    def test_zero_and_negative_contribution_have_no_finite_break_even(self):
        for price in (0, 9 / .97):
            result = unit_economics(self.econ, price=price)
            self.assertIsNone(result['breakeven_accounts'])
            self.assertFalse(result['feasible'])
            self.assertTrue(all(value is None for rate, value in result['required_contacts']))

    def test_zero_support_capacity_has_no_feasible_price(self):
        self.econ['monthly_support_hours'] = 0
        result = unit_economics(self.econ)
        self.assertEqual(result['capacity_accounts'], 0)
        self.assertIsNone(result['minimum_price_at_capacity'])
        self.assertFalse(result['feasible'])

    def test_invalid_rates_and_nonfinite_inputs_are_rejected(self):
        for field, value in [('payment_fee_rate', 1), ('base_price', True), ('base_support_minutes', 0), ('monthly_fixed_cost', float('inf')), ('acquisition_rates', [0]), ('support_minutes', [-1])]:
            with self.subTest(field=field):
                data = copy.deepcopy(self.data)
                data['analysis']['economics'][field] = value
                self.assertTrue(research.validate(data).errors)

    def test_missing_structure_and_unknown_references_are_rejected(self):
        for value in ([], {}, {'economics': []}):
            data = copy.deepcopy(self.data)
            data['analysis'] = value
            self.assertTrue(research.validate(data).errors)
        self.data['analysis']['segments'][0]['claim_ids'] = ['missing']
        self.assertTrue(research.validate(self.data).errors)

    def test_unknown_competitors_and_unexplained_assumptions_are_rejected(self):
        self.data['analysis']['positions'][0]['name'] = 'Invented vendor'
        self.econ['assumptions'] = []
        self.assertTrue(research.validate(self.data).errors)
        self.data['analysis']['positions'][0]['name'] = 'UptimeRobot'
        self.econ['assumptions'] = ['Explicit assumptions']
        self.econ['base_price'] = 40
        self.assertTrue(research.validate(self.data).errors)

    def test_legacy_scan_is_readable_but_missing_depth_is_visible(self):
        del self.data['analysis']
        self.data.pop('dynamics', None)
        result = research.validate(self.data)
        self.assertEqual(result.errors, [])
        self.assertTrue(any('Quick scan' in warning for warning in result.warnings))

    def test_economics_may_be_unknown_without_blocking_public_analysis(self):
        self.data['analysis']['economics'] = None
        self.data.pop('dynamics', None)
        self.assertEqual(research.validate(self.data).errors, [])
        with tempfile.TemporaryDirectory() as target:
            research.render(self.data, target, ROOT / 'examples')
            page = (Path(target) / 'report.html').read_text(encoding='utf-8')
            self.assertIn('data-diagram="segment-switching"', page)
            self.assertNotIn('data-diagram="unit-economics"', page)

    def test_depth_text_is_escaped_and_survives_markdown_export(self):
        self.data['analysis']['segments'][0]['paid_switch'] = '<img src=x onerror=alert(1)>'
        with tempfile.TemporaryDirectory() as target:
            research.render(self.data, target, ROOT / 'examples')
            page = (Path(target) / 'report.html').read_text(encoding='utf-8')
            self.assertNotIn('<img src=x', page)
            self.assertIn('&lt;img src=x', page)
            markdown = (Path(target) / 'report.md').read_text(encoding='utf-8')
            self.assertIn('Break-even accounts', markdown)
            self.assertIn('counterevidence', markdown)

    def test_bilingual_examples_share_evidence_and_model_not_just_titles(self):
        cn = research.load(ROOT / 'examples/uptime-scan.zh-CN.json')
        self.assertEqual(research.validate(cn).errors, [])
        self.assertEqual(research.validate(cn).warnings, [])
        for collection in ('sources', 'evidence', 'claims'):
            self.assertEqual([x['id'] for x in cn[collection]], [x['id'] for x in self.data[collection]])
        self.assertEqual(cn['meta']['as_of'], self.data['meta']['as_of'])
        self.assertEqual(cn['sections'], self.data['sections'])
        for collection, keys in [('sources', ('url', 'accessed_at', 'published_at', 'publisher', 'source_type')),
                                 ('evidence', ('source_id', 'dimension', 'kind')),
                                 ('claims', ('evidence_ids', 'confidence', 'status'))]:
            for left, right in zip(cn[collection], self.data[collection]):
                for key in keys:
                    self.assertEqual(left[key], right[key], (collection, left['id'], key))
        self.assertEqual(unit_economics(cn['analysis']['economics']), unit_economics(self.econ))


if __name__ == '__main__':
    unittest.main()
