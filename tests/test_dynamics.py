import copy
import json
from pathlib import Path
import sys
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'skills/software-market-research/scripts'))
import research
from decision_dynamics import simulate
from report_dynamics import trajectory_chart, contribution_bridge, evidence_profile


class DynamicsTests(unittest.TestCase):
    def setUp(self):
        self.data = research.load(ROOT/'examples/uptime-scan.json')
        self.econ = self.data['analysis']['economics']
        self.model = self.data['dynamics']

    def test_retention_timing_and_all_costs_are_reconciled(self):
        econ = dict(monthly_fixed_cost=100, payment_fee_rate=.1, variable_cost_per_account=2,
                    base_support_minutes=30, hourly_support_cost=20, monthly_support_hours=10)
        scenario = dict(price=50, monthly_new_accounts=2, monthly_churn=.5, onboarding_hours=1, acquisition_cost=10)
        result = simulate(econ, dict(months=2, upfront_cost=50), scenario)
        self.assertEqual(result['contribution'], 33)
        self.assertEqual([r['active'] for r in result['rows']], [2, 3])
        self.assertEqual([r['hours'] for r in result['rows']], [3, 3.5])
        self.assertEqual([r['operating_balance'] for r in result['rows']], [-94, -61])
        self.assertEqual(result['end_balance'], -205)
        self.assertEqual(result['peak_deficit'], 205)

    def test_capacity_breach_does_not_masquerade_as_viable_break_even(self):
        result = simulate(self.econ,self.model,self.model['scenarios'][1])
        self.assertEqual(result['first_capacity_breach'],15)
        self.assertEqual(result['first_positive_month'],15)
        self.assertIsNone(result['feasible_positive_month'])
        lean = simulate(self.econ,self.model,self.model['scenarios'][2])
        self.assertIsNone(lean['first_capacity_breach'])
        self.assertEqual(lean['feasible_positive_month'],14)
        self.assertIsNone(lean['recovery_month'])
        self.assertAlmostEqual(lean['end_balance']-result['end_balance'],24*10*1.5*30)

    def test_paid_pilot_capacity_and_recovery(self):
        econ = dict(payment_fee_rate=0, variable_cost_per_account=20, base_support_minutes=60,
                    hourly_support_cost=50, monthly_fixed_cost=1200, monthly_support_hours=20)
        scenario = dict(price=199, monthly_new_accounts=5, onboarding_hours=1,
                        acquisition_cost=0, monthly_churn=0)
        model = dict(months=12, upfront_cost=3000)
        result = simulate(econ, model, scenario)
        self.assertEqual([r['hours'] for r in result['rows'][:4]], [10,15,20,25])
        self.assertEqual(result['first_capacity_breach'], 4)
        self.assertEqual(result['first_capacity_gap'], 5)
        self.assertEqual(result['feasible_positive_month'], 3)
        self.assertEqual(result['recovery_month'], 6)
        self.assertIsNone(result['feasible_recovery_month'])
        for hours, month in [(9, None), (34, None), (35, 6), (65, 6)]:
            result = simulate(dict(econ, monthly_support_hours=hours), model, scenario)
            self.assertEqual(result['feasible_recovery_month'], month)

    def test_churn_extremes_and_zero_acquisition(self):
        scenario=copy.deepcopy(self.model['scenarios'][0])
        scenario['monthly_churn']=1
        rows=simulate(self.econ,self.model,scenario)['rows']
        self.assertTrue(all(r['active']==10 for r in rows))
        scenario['monthly_churn']=0
        self.assertEqual(simulate(self.econ,self.model,scenario)['end_active'],240)
        scenario['monthly_new_accounts']=0
        result=simulate(self.econ,self.model,scenario)
        self.assertEqual(result['end_active'],0)
        self.assertEqual(result['end_balance'],-8000-24*6000)

    def test_bad_inputs_return_errors_without_crashing(self):
        for key,value in [('monthly_churn',1.01),('price',True),('onboarding_hours',float('nan')),('monthly_new_accounts',-1),('claim_ids',['missing'])]:
            data=copy.deepcopy(self.data);data['dynamics']['scenarios'][0][key]=value
            self.assertTrue(research.validate(data).errors)
        for key,value in [('months',0),('months',2.5),('scenarios',[]),('assumptions',[])]:
            data=copy.deepcopy(self.data);data['dynamics'][key]=value
            self.assertTrue(research.validate(data).errors)
        data=copy.deepcopy(self.data);data['analysis']['economics']=None
        self.assertTrue(research.validate(data).errors)
        for value in ('invalid', [], None):
            data=copy.deepcopy(self.data);data['analysis']=value
            self.assertTrue(research.validate(data).errors)

    def test_charts_are_valid_xml_with_distinct_accessible_titles(self):
        charts=[trajectory_chart(self.econ,self.model,key) for key in ('hours','cumulative_balance')]
        charts += [contribution_bridge(self.econ),evidence_profile(self.data)]
        ids=[]
        for chart in charts:
            root=ElementTree.fromstring(chart)
            self.assertEqual(root.attrib['role'],'img')
            ids.append(root.attrib['aria-labelledby'])
            self.assertNotIn('nan',chart.lower())
        self.assertEqual(len(ids),len(set(ids)))
        self.assertIn('stroke-dasharray',charts[0])

    def test_bilingual_scenario_inputs_and_calculations_match(self):
        zh=research.load(ROOT/'examples/uptime-scan.zh-CN.json')
        for en_s,zh_s in zip(self.model['scenarios'],zh['dynamics']['scenarios']):
            self.assertEqual({k:v for k,v in en_s.items() if k!='name'},{k:v for k,v in zh_s.items() if k!='name'})
            self.assertEqual(simulate(self.econ,self.model,en_s),simulate(zh['analysis']['economics'],zh['dynamics'],zh_s))
