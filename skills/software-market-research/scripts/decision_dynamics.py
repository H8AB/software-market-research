"""Explicit acquisition/retention scenarios, with a shared onboarding/support constraint."""


def validate_dynamics(data, check):
    model = data.get('dynamics')
    if model is None:
        return
    if not check.obj(model, 'dynamics', ('months', 'upfront_cost', 'scenarios', 'assumptions', 'interpretation', 'reversal')):
        return
    check.number(model.get('months'), 'dynamics.months', 1, 120, integer=True)
    check.number(model.get('upfront_cost'), 'dynamics.upfront_cost')
    for key in ('interpretation', 'reversal'):
        check.text(model.get(key), 'dynamics.' + key)
    if not check.array(model.get('assumptions'), 'dynamics.assumptions', True):
        check.error('dynamics.assumptions', 'state timing, cost boundaries and uncertainty')
    scenarios = check.array(model.get('scenarios'), 'dynamics.scenarios')
    if not 1 <= len(scenarios) <= 5:
        check.error('dynamics.scenarios', 'use 1–5 explicit scenarios')
    for i, row in enumerate(scenarios):
        path = f'dynamics.scenarios[{i}]'
        if not check.obj(row, path, ('name', 'monthly_new_accounts', 'monthly_churn', 'price', 'onboarding_hours', 'acquisition_cost', 'claim_ids')):
            continue
        check.text(row.get('name'), path + '.name')
        for key in ('monthly_new_accounts', 'price', 'onboarding_hours', 'acquisition_cost'):
            check.number(row.get(key), path + '.' + key)
        check.number(row.get('monthly_churn'), path + '.monthly_churn', 0, 1)
        check.array(row.get('claim_ids'), path + '.claim_ids', True)
    analysis = data.get('analysis')
    econ = analysis.get('economics') if isinstance(analysis, dict) else None
    if not econ:
        check.error('dynamics', 'requires analysis.economics for common costs and capacity')
    if check.errors:
        return
    known = {c['id'] for c in data['claims']}
    names = [row['name'] for row in scenarios]
    if len(names) != len(set(names)):
        check.error('dynamics.scenarios', 'scenario names must be unique')
    for i, row in enumerate(scenarios):
        for cid in row['claim_ids']:
            if cid not in known:
                check.error(f'dynamics.scenarios[{i}].claim_ids', 'unknown claim: ' + cid)


def simulate(econ, model, scenario):
    """Retention applies to opening accounts; new accounts receive a full modeled month.

    Fractional accounts express expected workload, not observed customers. Demand is
    not capped at capacity: the first breach marks the path infeasible under these
    inputs. Do not present post-breach profit as achievable without changing inputs.
    """
    active, balance = 0.0, -model['upfront_cost']
    rows = []
    contribution = (scenario['price'] * (1 - econ['payment_fee_rate'])
                    - econ['variable_cost_per_account']
                    - econ['base_support_minutes'] / 60 * econ['hourly_support_cost'])
    for month in range(1, model['months'] + 1):
        lost = active * scenario['monthly_churn']
        active = active - lost + scenario['monthly_new_accounts']
        onboarding = scenario['monthly_new_accounts'] * scenario['onboarding_hours']
        support = active * econ['base_support_minutes'] / 60
        profit = (active * contribution - econ['monthly_fixed_cost']
                  - onboarding * econ['hourly_support_cost']
                  - scenario['monthly_new_accounts'] * scenario['acquisition_cost'])
        balance += profit
        rows.append(dict(month=month, active=active, lost=lost, revenue=active * scenario['price'],
                         support_hours=support, onboarding_hours=onboarding,
                         hours=support + onboarding, operating_balance=profit, cumulative_balance=balance,
                         over_capacity=support + onboarding > econ['monthly_support_hours'] + 1e-9))
    first_breach = next((r['month'] for r in rows if r['over_capacity']), None)
    first_positive = next((r['month'] for r in rows if r['operating_balance'] >= 0), None)
    recover = next((r['month'] for r in rows if r['cumulative_balance'] >= 0), None)
    valid_rows = [r for r in rows if first_breach is None or r['month'] < first_breach]
    gap = (rows[first_breach - 1]['hours'] - econ['monthly_support_hours']
           if first_breach is not None else 0.0)
    feasible_recovery = next((r['month'] for r in valid_rows if r['cumulative_balance'] >= 0), None)
    return dict(rows=rows, contribution=contribution, first_capacity_breach=first_breach,
                feasible_recovery_month=feasible_recovery, first_capacity_gap=gap,
                first_positive_month=first_positive, recovery_month=recover,
                feasible_positive_month=next((r['month'] for r in valid_rows if r['operating_balance'] >= 0), None),
                peak_deficit=max([model['upfront_cost']] + [-r['cumulative_balance'] for r in rows]),
                end_balance=balance, end_active=active)


def append_dynamics(report, data, tr):
    model = data.get('dynamics')
    if model is None:
        return
    econ = data['analysis']['economics']
    report.heading(tr('增长、预算与交付约束：情景压力测试', 'Growth, budget and delivery: scenario stress test'))
    report.para(model['interpretation'])
    report.bullets(model['assumptions'])
    for scenario in model['scenarios']:
        result = simulate(econ, model, scenario)
        report.heading(scenario['name'], 3)
        money = lambda value: f"{econ['currency']} {value:,.2f}"
        month = lambda value: f'M{value}' if value is not None else tr('期内未达到', 'Not reached within horizon')
        report.table([tr('假设输入', 'Assumed input'), tr('取值', 'Value')], [
            [tr('每月新增账户', 'New accounts / month'), scenario['monthly_new_accounts']],
            [tr('月流失率', 'Monthly churn'), f"{scenario['monthly_churn']:.1%}"],
            [tr('每账户月费', 'Price / account / month'), money(scenario['price'])],
            [tr('每新账户接入工时', 'Onboarding hours / new account'), scenario['onboarding_hours']],
            [tr('每新账户获客投入', 'Acquisition spend / new account'), money(scenario['acquisition_cost'])]])
        report.table([tr('模型输出', 'Modeled output'), tr('结果', 'Result')], [
            [tr('每账户月贡献', 'Monthly contribution / account'), money(result['contribution'])],
            [tr('首次超过交付容量', 'First delivery capacity breach'), month(result['first_capacity_breach'])],
            [tr('超限前首次月度收支非负', 'First nonnegative month before breach'), month(result['feasible_positive_month'])],
            [tr('容量内首次累计回本', 'First cumulative recovery before breach'), month(result['feasible_recovery_month'])],
            [tr('首次超限时缺少工时', 'Hours short at first breach'), f"{result['first_capacity_gap']:.2f} h" if result['first_capacity_breach'] else '—'],
            [tr('不限制容量的首次累计回本', 'First cumulative recovery, unconstrained'), month(result['recovery_month'])],
            [tr('不限制容量的最大累计缺口', 'Peak cumulative deficit, unconstrained'), money(result['peak_deficit'])],
            [tr('不限制容量的期末累计余额', 'End cumulative balance, unconstrained'), money(result['end_balance'])]])
        report.para(tr('超限后的行仅为不限制容量的外推；含劳动估值，不是现金流预测。',
                       'Rows after a capacity breach are unconstrained extrapolations. Balances include valued labor, not a cash-flow forecast.'))
        report.table([tr('月份', 'Month'), tr('活跃账户', 'Active accounts'), tr('接入与支持工时', 'Onboarding + support h'), tr('月度余额', 'Operating balance') + ' / ' + econ['currency'], tr('累计余额', 'Cumulative balance') + ' / ' + econ['currency'], tr('超过容量', 'Over capacity')], [
            [r['month'], f"{r['active']:,.2f}", f"{r['hours']:,.2f}", f"{r['operating_balance']:,.2f}", f"{r['cumulative_balance']:,.2f}", tr('是', 'Yes') if r['over_capacity'] else tr('否', 'No')]
            for r in result['rows']])
    report.para(model['reversal'])
