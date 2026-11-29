"""Visual decision analysis. Short labels expose mechanisms and decision thresholds."""
from html import escape
from math import ceil
from analysis_depth import unit_economics
from report_diagrams import start, text


def depth_html(analysis, section, cite, zh=False):
    if not analysis:
        return ''
    def t(a, b):
        return a if zh else b
    def e(value):
        return escape(str(value), quote=True)
    def cell(label, value, cls=''):
        return '<div class="depth-cell ' + cls + '"><small>' + e(label) + '</small><p>' + e(value) + '</p></div>'
    body = '<div class="depth-summary">' + e(analysis['synthesis']) + '</div>'
    body += section('', t('谁会买，什么情况下会换', 'Who buys, and what makes them switch'), t('客户任务 → 当前替代 → 付费触发；客户画像是分析分组，不是已测得的市场份额。', 'Customer job → current substitute → paid switching trigger. These are analytical segments, not measured market shares.'))
    body += '<div class="segment-lanes" data-diagram="segment-switching">'
    for row in analysis['segments']:
        body += '<article class="segment-lane"><div class="segment-title"><h3>' + e(row['name']) + '</h3><p>' + e(row['buyer']) + '</p>' + cite(row['claim_ids']) + '</div><div class="segment-path">'
        for label, key in [(t('触发 / 损失', 'TRIGGER / LOSS'), 'trigger'), (t('现在怎么解决', 'CURRENT WORKAROUND'), 'workaround'), (t('为什么愿意付费', 'PAID SWITCH'), 'paid_switch')]:
            body += cell(label, row[key])
        body += '</div><div class="segment-verdict">' + e(row['verdict']) + '</div></article>'
    body += '</div>'
    body += section('', t('对手守住什么，我们要跨过什么', 'What incumbents defend; what an entrant must overcome'), t('不仅比较功能，还比较替换成本与竞争反应。下列进入判断属于分析推断。', 'Capabilities, switching costs and likely responses. Entry implications below are analytical judgments.'))
    body += '<div class="position-map" data-diagram="competitive-structure">'
    for row in analysis['positions']:
        body += '<article class="position-row"><div><h3>' + e(row['name']) + '</h3>' + cite(row['claim_ids']) + '</div>'
        for label, key in [(t('优势来源', 'DEFENDED VALUE'), 'wins_on'), (t('迁移阻力', 'SWITCHING FRICTION'), 'switching_cost'), (t('进入含义', 'ENTRY IMPLICATION'), 'entrant_response')]:
            body += cell(label, row[key])
        body += '</article>'
    body += '</div>'
    econ = analysis['economics']
    if econ:
        result = unit_economics(econ)
        currency = econ['currency']
        body += section('', t('需要多少客户，能否服务得过来', 'How many customers—and can the team serve them?'), t('以下所有商业输入均为显式规划假设；这是门槛测算，不是市场规模、销量或利润预测。', 'All business inputs below are explicit planning assumptions. These are thresholds, not market-size, sales or profit forecasts.'))
        body += '<div class="economics-board" data-diagram="unit-economics"><div class="econ-inputs">'
        for label, value in [(t('每账户月费', 'PRICE / ACCOUNT / MONTH'), f'{currency} {econ["base_price"]:g}'), (t('每月固定预算', 'FIXED MONTHLY BUDGET'), f'{currency} {econ["monthly_fixed_cost"]:,.0f}'), (t('每账户月支持时间', 'SUPPORT / ACCOUNT / MONTH'), str(econ['base_support_minutes']) + ' min'), (t('月支持时间上限', 'MONTHLY SUPPORT CAPACITY'), str(econ['monthly_support_hours']) + ' h')]:
            body += cell(label, value)
        body += '</div><div class="economics-main">'
        svg = start(t('盈亏门槛与支持能力', 'Break-even requirement versus support capacity'), 720, 200, 'breakeven-capacity')
        max_value = max([result['breakeven_accounts'] or 0, result['capacity_accounts'], 1])
        for i, (label, value, color) in enumerate([(t('盈亏所需账户', 'Break-even accounts'), result['breakeven_accounts'], '#b56c4c'), (t('可支持账户', 'Support capacity'), result['capacity_accounts'], '#416faa')]):
            y = 40 + i * 70
            svg += text(4, y + 20, label, size=14)
            if value is not None:
                svg += '<rect x="210" y="%s" width="%s" height="33" rx="4" fill="%s"/>' % (y, value / max_value * 400, color)
                svg += text(222 + value / max_value * 400, y + 22, str(value), size=15, weight='600')
            else:
                svg += text(210, y + 20, t('单账户亏损：无有限盈亏点', 'Non-positive contribution'), size=14, color=color)
        svg += text(210, 184, t('单位：付费账户；两条均从 0 起', 'Unit: paying accounts; both bars start at zero'), size=11) + '</svg>'
        body += '<figure>' + svg + '<figcaption>' + e(t('所需账户 / 支持容量：', 'Required accounts / support capacity: ') + str(result['breakeven_accounts'] if result['breakeven_accounts'] is not None else '—') + ' / ' + str(result['capacity_accounts'])) + '</figcaption></figure><aside class="econ-result"><small>' + e(t('每账户月贡献', 'MONTHLY CONTRIBUTION / ACCOUNT')) + '</small><strong>' + e(f'{currency} {result["contribution"]:.2f}') + '</strong><p>' + e((t('单账户贡献非正，无有限盈亏点', 'Non-positive contribution; no finite break-even') if result['breakeven_accounts'] is None else t('低于支持容量' if result['feasible'] else '所需客户数超出支持容量', 'Within support capacity' if result['feasible'] else 'Required accounts exceed support capacity'))) + '</p><p>' + e(t('容量内最低月费：', 'Minimum price at capacity: ') + (f'{currency} {ceil(result["minimum_price_at_capacity"] * 100) / 100:.2f}' if result['minimum_price_at_capacity'] is not None else t('无支持容量', 'No support capacity'))) + '</p></aside></div>'
        body += '<p class="formula">' + e(t('月贡献 = 月费 × (1 − 支付费率) − 变动服务成本 − 支持分钟 ÷ 60 × 时薪；盈亏账户 = 向上取整(固定预算 ÷ 月贡献)。', 'Contribution = price × (1 − payment fee) − variable service cost − support minutes ÷ 60 × hourly cost; break-even accounts = ceil(fixed budget ÷ contribution).')) + '</p>'
        body += '<h3>' + e(t('客单价 × 支持负担：盈亏所需账户', 'Price × support load: accounts required to break even')) + '</h3><div class="depth-scroll"><table class="sensitivity"><caption>' + e(currency + t(' / 账户 / 月；绿：容量内，橙：超容量，灰：单账户亏损', ' / account / month; green: within capacity; amber: over capacity; gray: non-positive contribution')) + '</caption><thead><tr><th>' + e(t('月费', 'Monthly price')) + '</th>'
        for minutes in econ['support_minutes']:
            body += '<th>' + e(str(minutes) + t(' 分钟支持 / 月', ' support min / month')) + '</th>'
        body += '</tr></thead><tbody>'
        for price in econ['monthly_prices']:
            body += '<tr><th>' + e(f'{currency} {price:g}') + '</th>'
            for minutes in econ['support_minutes']:
                value = unit_economics(econ, price, minutes)
                cls = 'viable' if value['feasible'] else ('loss' if value['breakeven_accounts'] is None else 'over')
                body += '<td class="' + cls + '"><strong>' + e(str(value['breakeven_accounts']) if value['breakeven_accounts'] is not None else '—') + '</strong><small>' + e(t('容量 ', 'capacity ') + str(value['capacity_accounts'])) + '</small></td>'
            body += '</tr>'
        body += '</tbody></table></div><div class="acquisition-math"><div><h3>' + e(t('获客预算上限', 'Acquisition spending ceiling')) + '</h3><strong>' + e(f'{currency} {max(0, result["acquisition_budget"]):.2f}') + '</strong><p>' + e(t('每个新客户；按 ', 'Per new account; ') + str(econ['payback_months']) + t(' 个月全额留存贡献，扣除上手工时后计算。', ' months of fully retained contribution, less onboarding labor.')) + '</p></div><div><h3>' + e(t('达到盈亏线，需要多少合格触达', 'Qualified contacts needed to reach break-even')) + '</h3><div class="reach-steps">'
        for rate, contacts in result['required_contacts']:
            body += '<div><small>' + e(f'{rate:.0%}' + t(' 转付费假设', ' assumed contact-to-paid')) + '</small><strong>' + e(f'{contacts:,}' if contacts is not None else '—') + '</strong></div>'
        body += '</div><p>' + e(t('这些是所需触达量，不代表实际可触达客户。', 'These are required contacts, not an estimate of reachable customers.')) + '</p></div></div>'
        body += '<details open><summary>' + e(t('核对全部假设、成本边界与公式', 'Inspect all assumptions and cost boundaries')) + '</summary><ul>'
        numeric = f'Variable cost: {currency} {econ["variable_cost_per_account"]}/account/month; fee: {econ["payment_fee_rate"]:.1%}; labor: {currency} {econ["hourly_support_cost"]}/hour; onboarding: {econ["onboarding_hours"]} hours/account.'
        body += '<li>' + e(numeric) + '</li>'
        for value in econ['assumptions'] + econ['limitations']:
            body += '<li>' + e(value) + '</li>'
        body += '</ul><p>' + e(t('支持容量 = 向下取整(月工时 × 60 ÷ 每账户支持分钟)。最低月费（向上取至分） = (固定预算 ÷ 容量 + 变动成本 + 支持人工) ÷ (1 − 费率)。获客预算 = 回收月数 × 月贡献 − 上手工时 × 时薪；负值显示为 0。触达量 = 向上取整(盈亏账户 ÷ 转付费率)。', 'Capacity = floor(monthly support hours × 60 ÷ minutes per account). Minimum price (rounded up to cents) = (fixed budget ÷ capacity + variable cost + support labor) ÷ (1 − fee rate). Acquisition budget = payback months × contribution − onboarding hours × hourly cost; display is floored at zero. Required contacts = ceil(break-even accounts ÷ contact-to-paid rate).')) + '</p></details></div>'
    body += section('', t('第一批客户从哪里来', 'Where the first customers could come from'), t('渠道存在不等于可低成本获客；明确入口、竞争阻力和下一步。', 'An available channel is not cheap acquisition. Identify the entry point, competitive friction and next action.'))
    body += '<div class="channel-grid" data-diagram="distribution-paths">'
    for row in analysis['channels']:
        body += '<article><h3>' + e(row['name']) + '</h3>' + cite(row['claim_ids'])
        for label, key in [(t('入口', 'ENTRY'), 'entry'), (t('对手优势', 'INCUMBENT ADVANTAGE'), 'incumbent_advantage'), (t('瓶颈', 'BOTTLENECK'), 'constraint'), (t('下一步', 'NEXT ACTION'), 'next_move')]:
            body += cell(label, row[key])
        body += '</article>'
    body += '</div>'
    body += section('', t('主动反驳：哪些证据会推翻结论', 'Challenge the thesis: what would reverse the decision?'))
    body += '<div class="thesis-grid" data-diagram="thesis-counterevidence">'
    for row in analysis['tests']:
        body += '<article><h3>' + e(row['thesis']) + '</h3>' + cite(row['claim_ids']) + '<div class="thesis-pair">'
        body += cell(t('支持理由', 'CASE FOR'), row['support'], 'case-for') + cell(t('最强反证', 'COUNTEREVIDENCE'), row['counterevidence'], 'case-against')
        body += '</div>' + cell(t('权衡后的结论', 'RESOLUTION'), row['resolution']) + cell(t('翻转条件', 'REVERSAL CONDITION'), row['reversal'], 'reversal') + '</article>'
    body += '</div>'
    body += section('', t('如果继续，最小投入怎么安排', 'If continuing, what is the smallest justified commitment?'), t('条件路线与工作量是规划判断；不代表已经验证需求或批准开发。', 'Conditional scope and effort are planning judgments, not validated demand or authorization to build.'))
    body += '<ol class="execution-flow" data-diagram="conditional-entry">'
    for row in analysis['execution']:
        body += '<li><span class="effort-tag">' + e(row['effort']) + '</span><h3>' + e(row['stage']) + '</h3>' + cell(t('交付', 'DELIVER'), row['deliverable']) + cell(t('关键依赖', 'DEPENDENCY'), row['dependency']) + cell(t('继续 / 停止条件', 'GATE'), row['gate']) + cite(row['claim_ids']) + '</li>'
    body += '</ol><p class="depth-limits">' + e(analysis['limits']) + '</p>'
    return body


DEPTH_CSS = '''
.citations{flex-wrap:wrap;max-width:100%}.depth-summary{margin-top:30px;padding:18px 24px;border-left:4px solid #b57550;background:#fff8ee;font-size:15px;font-weight:600}.depth-cell{min-width:0;padding:14px 16px}.depth-cell small,.econ-result small{font-size:10px;letter-spacing:.9px;color:#748296;display:block}.depth-cell p{font-size:13px;line-height:1.6;margin:5px 0 0}.segment-lanes{display:grid;gap:15px}.segment-lane{border:1px solid #dce4ef;background:#fff;border-radius:12px;overflow:hidden}.segment-title{display:flex;gap:12px;align-items:center;background:#edf2f9;padding:12px 17px}.segment-title h3{font-size:16px;margin:0;min-width:150px}.segment-title p{font-size:12px;color:#617087;flex:1}.segment-path{display:grid;grid-template-columns:repeat(3,1fr)}.segment-path .depth-cell{position:relative;border-right:1px solid #e5eaf2;padding-right:28px}.segment-path .depth-cell:not(:last-child):after{content:'→';position:absolute;right:8px;top:45%;color:#90a5c0}.segment-verdict{padding:10px 17px;background:#f8fafc;border-top:1px solid #e6ebf2;font-size:12px;color:#9b6948}.position-map{border:1px solid #dce4ef;border-radius:12px;overflow:hidden}.position-row{display:grid;grid-template-columns:160px 1fr 1fr 1.1fr;background:#fff;border-bottom:1px solid #e3e8ef;align-items:start}.position-row>div:first-child{padding:16px}.position-row:nth-child(even){background:#f4f7fb}.position-row h3{font-size:14px}.economics-board{border:1px solid #dce4ef;background:#fff;border-radius:14px;padding:24px}.econ-inputs{display:grid;grid-template-columns:repeat(4,1fr);background:#edf2f8;border-radius:8px}.econ-inputs .depth-cell p{font-size:20px;font-weight:600;color:#24466e}.economics-main{display:grid;grid-template-columns:2fr 1fr;gap:24px;align-items:center;margin:20px 0}.economics-main svg{width:100%}.econ-result{padding:20px;border-left:1px solid #dce4ef}.econ-result strong{display:block;font-size:32px;color:#24466e}.econ-result p{font-size:12px}.formula{font:12px/1.7 ui-monospace,monospace;color:#697b92;background:#f6f8fb;padding:14px;margin-bottom:22px}.depth-scroll{overflow:auto}.sensitivity{width:100%;border-spacing:5px;border-collapse:separate;font-size:12px;min-width:570px}.sensitivity th,.sensitivity td{padding:12px;text-align:center;border-radius:6px;border:0}.sensitivity caption{text-align:left;font-size:11px;color:#7a8899;padding:8px}.sensitivity td strong{display:block;font-size:23px}.sensitivity td small{display:block;font-size:10px}.viable{background:#e5f2ea;color:#256e4d}.over{background:#fff0dc;color:#93631b}.loss{background:#eff1f5;color:#788494}.acquisition-math{display:grid;grid-template-columns:1fr 2fr;gap:28px;margin:24px 0}.acquisition-math>div{padding:18px;background:#f4f7fb;border-radius:10px}.acquisition-math h3{font-size:14px}.acquisition-math strong{font-size:25px;display:block;color:#24466e}.acquisition-math p{font-size:12px;color:#697b92}.reach-steps{display:flex;gap:20px}.reach-steps small{font-size:10px}.channel-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.channel-grid article{background:#fff;border:1px solid #dce4ef;border-radius:12px;padding:18px}.channel-grid .depth-cell{padding:12px 0;border-bottom:1px dashed #dce4ef}.channel-grid .depth-cell:last-child{border:0}.thesis-grid{display:grid;gap:18px}.thesis-grid article{background:white;border:1px solid #dce4ef;border-radius:12px;padding:20px}.thesis-pair{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px}.case-for{background:#edf5ef;border-radius:8px}.case-against{background:#fff5e8;border-radius:8px}.reversal{border-left:3px solid #6b8cad;background:#f2f5fa}.execution-flow{list-style:none;counter-reset:step;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:0}.execution-flow li{counter-increment:step;background:#fff;border:1px solid #dce4ef;border-top:4px solid #4775ad;border-radius:10px;padding:20px;position:relative}.execution-flow li:before{content:'0' counter(step);font:24px ui-monospace,monospace;color:#8ba2bf;display:block;margin-bottom:12px}.execution-flow li:not(:last-child):after{content:'→';position:absolute;right:-18px;top:30px;color:#6c87a9}.execution-flow .depth-cell{padding:12px 0}.effort-tag{font-size:10px;float:right;color:#7a8899}.depth-limits{padding:18px;border:1px dashed #bdcadb;font-size:12px;color:#6b7c91}
@media(max-width:700px){.segment-title{display:block}.segment-path,.position-row,.economics-main,.acquisition-math,.channel-grid,.thesis-pair,.execution-flow{grid-template-columns:1fr}.segment-path .depth-cell:not(:last-child):after{content:'↓';top:auto;bottom:2px;right:50%}.segment-path .depth-cell{border-bottom:1px solid #e5eaf2;border-right:0;padding-bottom:24px}.econ-inputs{grid-template-columns:1fr 1fr}.economics-board{padding:14px}.economics-main figure{overflow:auto}.economics-main svg{min-width:0;width:100%}.econ-result{border-left:0;border-top:1px solid #dce4ef}.reach-steps{flex-wrap:wrap}.execution-flow li:not(:last-child):after{content:'↓';right:50%;top:auto;bottom:-24px}.position-row>div:first-child{background:#edf2f9}.position-row .depth-cell{padding-top:8px}.segment-title h3{min-width:0}.econ-inputs .depth-cell p{font-size:17px}}
'''
