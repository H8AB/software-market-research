"""Data-driven, offline SVG charts for evidence quality and operating scenarios."""
from collections import Counter
from html import escape
import math

from decision_dynamics import simulate
from report_diagrams import start, text

PALETTE = ('#3568a8', '#bd713d', '#258773', '#8a6aaa', '#68798b')


def evidence_profile(data, zh=False):
    tr = lambda a, b: a if zh else b
    publishers = Counter(s['publisher'] for s in data['sources'])
    ranked = publishers.most_common(7)
    remaining = len(data['sources']) - sum(n for _, n in ranked)
    if remaining:
        ranked.append((tr('其他发布者', 'Other publishers'), remaining))
    height = max(340, 102 + len(ranked) * 37)
    svg = start(tr('来源集中度与判断状态', 'Source concentration and claim status'), 1100, height, 'evidence-profile')
    svg += text(15, 25, tr('来源页数 / 按发布者标签归组', 'SOURCE PAGES / GROUPED BY PUBLISHER LABEL'), width=65, size=12, weight='600')
    maximum = max([n for _, n in ranked] + [1])
    for i, (label, count) in enumerate(ranked):
        y = 65 + i * 37
        svg += text(15, y + 5, label, width=26, size=11)
        svg += f'<rect x="220" y="{y-12}" width="{count/maximum*235:.2f}" height="20" rx="3" fill="#4a709f"/>'
        svg += text(467, y + 3, str(count), size=12, weight='600')
    svg += text(565, 25, tr('判断数量 / 状态不等于置信概率', 'CLAIM COUNTS / STATUS IS NOT A PROBABILITY'), width=65, size=12, weight='600')
    labels = [('demand', tr('需求', 'Demand')), ('competition', tr('竞争', 'Competition')), ('potential', tr('潜力', 'Potential')), ('distribution', tr('获客', 'Distribution')), ('risks', tr('风险', 'Risk'))]
    colors = {'supported': '#258773', 'hypothesis': '#c39647', 'unknown': '#97a5b6'}
    max_claims = max([len(data['sections'][key]) for key, _ in labels] + [1])
    claims = {c['id']: c for c in data['claims']}
    for i, (key, label) in enumerate(labels):
        y = 63 + i * 42
        svg += text(565, y + 4, label, size=12)
        counts = Counter(claims[cid]['status'] for cid in data['sections'][key])
        x = 680
        for state in ('supported', 'hypothesis', 'unknown'):
            count = counts[state]
            width = count / max_claims * 330
            if count:
                svg += f'<rect x="{x}" y="{y-14}" width="{width}" height="24" fill="{colors[state]}"/>'
                svg += text(x + width/2, y + 3, str(count), size=11, color='white', anchor='middle', weight='600')
            x += width
    for i, (state, label) in enumerate(zip(colors, [tr('有证据支持', 'Supported'), tr('推断', 'Hypothesis'), tr('未知', 'Unknown')])):
        x = 565 + i * 155
        svg += f'<circle cx="{x}" cy="300" r="4" fill="{colors[state]}"/>' + text(x+10, 304, label, size=11)
    return svg + '</svg>'


def trajectory_chart(econ, model, key, zh=False):
    tr = lambda a, b: a if zh else b
    hours = key == 'hours'
    title = tr('每月交付工时', 'Monthly delivery hours') if hours else tr('累计预算余额', 'Cumulative modeled budget balance')
    identity = 'delivery-trajectory' if hours else 'budget-trajectory'
    results = [simulate(econ, model, s) for s in model['scenarios']]
    initial = 0 if hours else -model['upfront_cost']
    series = [[initial] + [r[key if hours else 'cumulative_balance'] for r in result['rows']] for result in results]
    low = min([0] + [v for values in series for v in values])
    high = max([econ['monthly_support_hours'] if hours else 0] + [v for values in series for v in values])
    span = max(high-low, 1)
    tick = 10 ** math.floor(math.log10(span / 4))
    tick *= next(v for v in (1, 2, 5, 10) if v * tick >= span / 4)
    low, high = math.floor(low/tick)*tick, math.ceil(high/tick)*tick
    if high == low:
        high += tick
    left, top, width, height = 85, 60, 790, 230
    x = lambda month: left + month/model['months']*width
    y = lambda value: top + height - (value-low)/(high-low)*height
    svg = start(title, 930, 395, identity)
    svg += text(16, 24, title + (' · h / month' if hours else ' · ' + econ['currency']), width=80, size=15, weight='600')
    value = low
    while value <= high + tick/100:
        yy = y(value)
        svg += f'<line x1="{left}" y1="{yy}" x2="{left+width}" y2="{yy}" stroke="#9cacc0" stroke-width="{1.4 if value==0 else .5}"/>'
        label = f'{value/1000:g}k' if abs(value) >= 1000 else f'{value:g}'
        svg += text(left-12, yy+4, label, size=11, anchor='end')
        value += tick
    months = sorted(set([0, model['months']] + [round(model['months']*i/4) for i in range(1,4)]))
    for month in months:
        svg += text(x(month), 311, 'M'+str(month), size=11, anchor='middle')
    if hours:
        yy = y(econ['monthly_support_hours'])
        svg += f'<line x1="{left}" y1="{yy}" x2="{left+width}" y2="{yy}" stroke="#a84343" stroke-dasharray="5 4"/>'
        svg += text(left+width, yy-7, tr('容量 ', 'Capacity ') + f'{econ["monthly_support_hours"]:g} h', size=10, anchor='end', color='#a84343')
    for i, (values, result, scenario) in enumerate(zip(series, results, model['scenarios'])):
        color = PALETTE[i]
        breach = result['first_capacity_breach']
        for month in range(1, len(values)):
            dash = ' stroke-dasharray="5 4"' if breach is not None and month >= breach else ''
            svg += f'<path d="M{x(month-1):.2f} {y(values[month-1]):.2f} L{x(month):.2f} {y(values[month]):.2f}" fill="none" stroke="{color}" stroke-width="2.5"{dash}/>'
        if breach:
            svg += f'<circle cx="{x(breach)}" cy="{y(values[breach])}" r="5" fill="white" stroke="{color}" stroke-width="2"/>'
        legend_y = 338 + (i//3)*23
        legend_x = 18 + (i%3)*300
        svg += f'<line x1="{legend_x}" y1="{legend_y-4}" x2="{legend_x+22}" y2="{legend_y-4}" stroke="{color}" stroke-width="3"/>'
        svg += text(legend_x+30, legend_y, scenario['name'], width=40, size=11)
    svg += text(18, 383, tr('空心点 = 首次超容量；其后虚线仅为未约束外推。', 'Hollow point = first capacity breach; dashed paths beyond it are unconstrained extrapolations.'), width=125, size=10, color='#697c91')
    return svg + '</svg>'


def contribution_bridge(econ, zh=False):
    tr = lambda a, b: a if zh else b
    price = econ['base_price']
    fee = price * econ['payment_fee_rate']
    service = econ['variable_cost_per_account']
    support = econ['base_support_minutes']/60*econ['hourly_support_cost']
    contribution = price - fee - service - support
    values = [(tr('月费', 'Monthly price'), 0, price, price),
              (tr('支付费', 'Payment fee'), price-fee, price, -fee),
              (tr('服务成本', 'Service cost'), price-fee-service, price-fee, -service),
              (tr('支持人工', 'Support labor'), contribution, price-fee-service, -support),
              (tr('月贡献', 'Contribution'), 0, contribution, contribution)]
    high = max(price, 1); low = min(contribution, 0)
    yy = lambda v: 230 - (v-low)/(high-low)*160
    svg = start(tr('每账户贡献拆解', 'Per-account contribution bridge'), 930, 300, 'contribution-bridge')
    svg += text(18, 24, tr('每账户每月 · ', 'PER ACCOUNT / MONTH · ') + econ['currency'], width=80, size=13, weight='600')
    svg += f'<line x1="40" y1="{yy(0)}" x2="890" y2="{yy(0)}" stroke="#b8c4d2"/>'
    for i, (label, lower, upper, amount) in enumerate(values):
        x = 50+i*175
        top, bottom = min(yy(lower),yy(upper)), max(yy(lower),yy(upper))
        color = '#bd713d' if 0 < i < 4 else ('#258773' if amount >= 0 else '#a84343')
        svg += f'<rect x="{x}" y="{top}" width="110" height="{max(bottom-top,.8)}" rx="3" fill="{color}"/>'
        svg += text(x+55, top-10, f'{amount:+.2f}' if 0<i<4 else f'{amount:.2f}', size=14, anchor='middle', weight='600')
        svg += text(x+55, 262, label, width=21, size=12, anchor='middle')
    return svg + '</svg>'


def dynamics_html(data, section, cite, zh=False):
    model = data.get('dynamics')
    if model is None:
        return ''
    tr = lambda a, b: a if zh else b
    e = lambda value: escape(str(value), quote=True)
    econ = data['analysis']['economics']
    body = section('', tr('增长不等于可交付：把时间放进决策', 'Growth is not delivery: put time into the decision'),
                   tr('显式假设压力测试，不是销售预测；同一工时池同时承担新客上手和存量支持。', 'Assumption-driven stress test, not a sales forecast. Onboarding and support share one delivery-hour budget.'))
    body += '<div class="dynamics-board"><div class="scenario-inputs">'
    for i, scenario in enumerate(model['scenarios']):
        body += '<article style="--scenario:'+PALETTE[i]+'"><small>'+e(tr('情景 ', 'SCENARIO ')+str(i+1))+'</small><h3>'+e(scenario['name'])+'</h3>'
        for label, value in [(tr('月费 / 账户', 'Price / account / month'), f'{econ["currency"]} {scenario["price"]:g}'),
                             (tr('新增账户 / 月', 'New accounts / month'), f'{scenario["monthly_new_accounts"]:g}'),
                             (tr('月流失率', 'Monthly churn'), f'{scenario["monthly_churn"]:.1%}'),
                             (tr('上手工时 / 新客', 'Onboarding hours / new account'), f'{scenario["onboarding_hours"]:g} h'),
                             (tr('获客投入 / 新客', 'Acquisition spend / new account'), f'{econ["currency"]} {scenario["acquisition_cost"]:g}')]:
            body += '<p><span>'+e(label)+'</span><b>'+e(value)+'</b></p>'
        body += cite(scenario['claim_ids'])+'</article>'
    body += '</div><div class="trajectory-grid">'
    for key in ('hours', 'cumulative_balance'):
        body += '<figure class="trajectory">'+trajectory_chart(econ,model,key,zh)
        if key == 'hours':
            body += '<figcaption>'+e(tr('价格变化本身不改变交付工时；输入相同的路径会完全重合。', 'A price change alone does not release delivery hours; paths with identical workload inputs overlap exactly.'))+'</figcaption>'
        body += '</figure>'
    body += '</div><div class="scenario-outcomes">'
    for i, scenario in enumerate(model['scenarios']):
        result = simulate(econ, model, scenario)
        month = lambda v: 'M'+str(v) if v is not None else tr('期内未达到', 'Not reached')
        body += '<article style="--scenario:'+PALETTE[i]+'"><h3>'+e(scenario['name'])+'</h3><dl>'
        for label, value in [(tr('首次超交付容量', 'First delivery breach'), month(result['first_capacity_breach'])),
                             (tr('容量内首次月收支非负', 'First nonnegative month before breach'), month(result['feasible_positive_month'])),
                             (tr('容量内首次累计回本', 'First recovery before breach'), month(result['feasible_recovery_month'])),
                             (tr('首次超限时缺少工时', 'Hours short at first breach'), f"{result['first_capacity_gap']:.2f} h" if result['first_capacity_breach'] else '—'),
                             (tr('期末模型账户数', 'Modeled accounts at horizon'), f'{result["end_active"]:.1f}'),
                             (tr('未约束累计余额' if result['first_capacity_breach'] else '累计模型余额', 'Unconstrained cumulative balance' if result['first_capacity_breach'] else 'Cumulative modeled balance'), f'{econ["currency"]} {result["end_balance"]:,.0f}')]:
            body += '<div><dt>'+e(label)+'</dt><dd>'+e(value)+'</dd></div>'
        body += '</dl></article>'
    body += '</div><p class="dynamics-takeaway">'+e(model['interpretation'])+'</p><div class="diagram-scroll">'+contribution_bridge(econ,zh)+'</div>'
    body += '<p class="muted">'+e(tr('贡献还需支付固定预算、新客上手和获客成本，并非利润。', 'Contribution must still fund the fixed budget, onboarding and acquisition; it is not profit.'))+'</p>'
    body += '<div class="model-assumptions"><h3>'+e(tr('可复算的模型边界', 'Reproducible model boundaries'))+'</h3><ul>'+''.join('<li>'+e(v)+'</li>' for v in model['assumptions'])+'</ul>'
    body += '<p>'+e(tr('期长：', 'Horizon: ')+str(model['months'])+tr(' 月；一次性启动预算：', ' months; upfront budget: ')+econ['currency']+' '+str(model['upfront_cost']))+'</p>'
    body += '<p class="formula">'+e(tr('期末账户 = 上期账户 × (1 − 流失率) + 本期新增；交付工时 = 期末账户 × 支持分钟 ÷ 60 + 新增 × 上手小时。', 'Closing accounts = opening accounts × (1 − churn) + new accounts; delivery hours = closing accounts × support minutes / 60 + new accounts × onboarding hours.'))+'</p></div>'
    body += '<p class="reversal-note">'+e(tr('改变结论需要：', 'To change the recommendation: ')+model['reversal'])+'</p></div>'
    return body


DYNAMICS_CSS = '''
.audit-board,.dynamics-board{background:#fff;border:1px solid #d8e3ee;border-radius:14px;padding:24px}.audit-board svg{width:100%;min-width:1100px}.audit-caption{border-left:3px solid #b68845;padding:12px 16px;background:#fff8e9;font-size:12px}.scenario-inputs,.scenario-outcomes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.scenario-inputs article,.scenario-outcomes article{border-top:3px solid var(--scenario);padding:16px;background:#f4f7fb;border-radius:6px}.scenario-inputs h3,.scenario-outcomes h3{font-size:15px}.scenario-inputs small{font-size:10px;letter-spacing:1px;color:var(--scenario)}.scenario-inputs p{display:flex;justify-content:space-between;gap:12px;font-size:11px;border-bottom:1px solid #e1e7ef;padding:5px 0}.scenario-inputs b{white-space:nowrap}.trajectory-grid{display:grid;grid-template-columns:1fr;gap:18px;margin:24px 0}.trajectory{padding:12px;border:1px solid #e1e7ef;border-radius:9px;overflow:auto}.trajectory svg{width:100%;min-width:930px}.scenario-outcomes dl{margin:0}.scenario-outcomes dl>div{padding:8px 0;border-bottom:1px solid #dce4ee}.scenario-outcomes dt{font-size:10px;color:#6b809b}.scenario-outcomes dd{font-size:19px;font-weight:650;margin:3px 0;color:var(--scenario)}.dynamics-takeaway{padding:20px 0;font-size:15px;font-weight:600}.model-assumptions{font-size:12px;border-top:1px solid #dce4ee;margin-top:15px;padding-top:20px}.model-assumptions li{margin:8px 0}.reversal-note{background:#eef5f1;border-left:4px solid #258773;padding:18px;font-size:13px}.dynamics-board>.diagram-scroll svg{width:100%;min-width:930px}
@media(max-width:700px){.scenario-inputs,.scenario-outcomes{grid-template-columns:1fr}.dynamics-board,.audit-board{padding:14px}.scenario-inputs p{font-size:12px}.scenario-outcomes dl{display:grid;grid-template-columns:1fr 1fr;gap:10px}.scenario-outcomes dd{font-size:17px}}
@media print{.dynamics-board,.audit-board{padding:12px;break-inside:auto}.trajectory,.audit-board>.diagram-scroll{overflow:visible;break-inside:avoid}.trajectory svg,.audit-board svg,.dynamics-board>.diagram-scroll svg{min-width:0!important;width:100%}.scenario-inputs,.scenario-outcomes{grid-template-columns:repeat(3,minmax(0,1fr))}.scenario-inputs article,.scenario-outcomes article{padding:8px;break-inside:avoid}.scenario-outcomes dd{font-size:12pt}.scenario-inputs article,.scenario-outcomes article{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
'''
