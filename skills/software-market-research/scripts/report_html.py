"""Decision-first, self-contained HTML with inline vector charts. No JavaScript."""
import html


def esc(value):
    return html.escape(str(value), quote=True)


def decision_html(data, appendix, warnings):
    zh = data["meta"]["language"] == "zh"
    def t(a, b):
        return a if zh else b
    meta, decision = data["meta"], data["decision"]
    state_labels = {'supported': t('有材料支持', 'Supported'), 'hypothesis': t('待验证', 'Hypothesis'), 'unknown': t('未知', 'Unknown')}
    sources = {s["id"]: s for s in data["sources"]}
    evidence = {e["id"]: e for e in data["evidence"]}
    claims = {c["id"]: c for c in data["claims"]}
    def p(value, cls=""):
        return '<p class="' + cls + '">' + esc(value) + '</p>'
    def bullets(values):
        return '<ul>' + ''.join('<li>' + esc(v) + '</li>' for v in values) + '</ul>' if values else ''
    def citations(ids):
        sids = dict.fromkeys(evidence[eid]["source_id"] for eid in ids)
        return '<span class="citations">' + ' '.join('<a rel="noreferrer" href="' + esc(sources[sid]["url"]) + '">' + esc(sid) + '</a>' for sid in sids) + '</span>'
    def title(num, text):
        return '<h2><span class="section-num">' + num + '</span>' + esc(text) + '</h2>'
    verdicts = {
        'proceed': t('值得进入下一阶段', 'Proceed to the next stage'),
        'validate': t('先验证，再决定开发', 'Validate before building'),
        'pivot': t('调整切入点，再评估', 'Change the approach, then reassess'),
        'stop': t('当前不值得投入', 'Do not invest in this approach'),
        'inconclusive': t('证据不足，暂不下结论', 'Insufficient evidence for a decision'),
    }
    labels = list(zip(('demand', 'competition', 'potential', 'distribution', 'risks'),
                      (t('需求', 'Demand'), t('竞争', 'Competition'), t('潜力', 'Potential'), t('获客', 'Distribution'), t('风险', 'Risks'))))
    body = '<header><span>SOFTWARE MARKET RESEARCH</span><span>' + esc(meta['as_of']) + '</span></header>'
    body += '<section class="hero"><div class="eyebrow">' + esc(t('开发决策报告', 'BUILD DECISION BRIEF')) + '</div><h1>' + esc(meta['topic']) + '</h1>'
    body += '<div class="verdict">' + esc(verdicts[decision['recommendation']]) + '</div>' + p(decision['rationale'])
    stage_label = t('产品构想', 'Product idea') if meta['stage'] == 'idea' else t('已有产品', 'Existing product')
    coverage_label = {'live': t('公开资料检索', 'Live research'), 'limited': t('资料获取受限', 'Limited access'), 'offline': t('离线资料分析', 'Offline analysis')}[meta['coverage']]
    body += '<div class="hero-meta">' + esc(' / '.join(meta['markets']) + ' · ' + stage_label + ' · ' + coverage_label) + '</div></section>'
    notices = []
    if meta['demo']:
        notices.append(t('演示试跑 · 定向公开资料样本，不能当作完整市场结论。', 'DEMO · Targeted public-source scan, not a complete market study.'))
    if meta['status'] == 'draft':
        notices.append(t('草稿 · 研究尚未完成。', 'DRAFT · Research is incomplete.'))
    if notices:
        body += '<aside class="notice">' + '<br>'.join(esc(n) for n in notices) + '</aside>'
    body += '<div class="scope">' + p(t('研究对象', 'Scope'), 'small-label') + p(data['brief']['buyer']) + p(data['brief']['decision_question'], 'muted') + '</div>'
    body += title('01', t('为什么这样判断', 'Why this decision'))
    body += '<div class="findings">'
    for dimension, label in labels:
        if not data['sections'][dimension]:
            continue
        claim = claims[data['sections'][dimension][0]]
        body += '<article class="finding"><div class="small-label">' + esc(label) + ' <span class="tag">' + esc(state_labels[claim['status']]) + '</span></div>'
        body += p(claim['text']) + citations(claim['evidence_ids']) + p(claim['implication'], 'muted') + '</article>'
    body += '</div>'
    body += title('02', t('竞争版图：用户还可以选什么', 'Competitive landscape: available alternatives'))
    for relationship, label in [('direct', t('直接竞品', 'Direct')), ('adjacent', t('相邻平台', 'Adjacent')), ('substitute', t('替代方案', 'Substitutes'))]:
        comps = [c for c in data['competitors'] if c['relationship'] == relationship]
        if comps:
            body += '<div class="lane"><div class="lane-label">' + esc(label) + '</div><div class="lane-items">'
            for c in comps:
                body += '<article class="competitor"><h3>' + esc(c['name']) + '</h3>' + p(c['positioning']) + p(c['pricing'], 'muted') + citations(c['evidence_ids']) + '</article>'
            body += '</div></div>'
    body += p(t('图示按替代关系分组，不代表份额、排名或产品质量。', 'Grouped by relationship; no market share, ranking or quality is implied.'), 'caption')
    body += title('03', t('证据覆盖：哪里仍需验证', 'Evidence coverage: what still needs validation'))
    statuses = [('supported', '#236b55'), ('hypothesis', '#aaa16c'), ('unknown', '#d8ddd7')]
    counts = {dim: {status: sum(claims[cid]['status'] == status for cid in data['sections'][dim]) for status, _ in statuses} for dim, _ in labels}
    maximum = max([sum(v.values()) for v in counts.values()] + [1])
    chart = '<svg role="img" aria-labelledby="evidence-chart-title" viewBox="0 0 720 252"><title id="evidence-chart-title">' + esc(t('本报告各维度的结论状态数量，单位：条', 'Claim status counts by dimension, unit: claims')) + '</title>'
    for i, (dim, label) in enumerate(labels):
        y = 24 + i * 37
        chart += f'<text x="0" y="{y + 16}">{esc(label)}</text>'
        x = 105
        for status, color in statuses:
            count = counts[dim][status]
            width = 480 * count / maximum
            if width:
                chart += f'<rect x="{x:.2f}" y="{y}" width="{width:.2f}" height="23" fill="{color}"></rect>'
                x += width
        chart += f'<text x="{x + 10:.2f}" y="{y + 16}">{sum(counts[dim].values())}</text>'
    chart += '<line x1="105" y1="217" x2="585" y2="217" stroke="#b9c3b9"></line><text x="105" y="241">0</text><text x="575" y="241">' + str(maximum) + '</text><text x="310" y="241">' + esc(t('结论数（条）', 'Claim count')) + '</text></svg>'
    body += '<figure>' + chart + '<div class="legend">' + ''.join('<span><i style="background:' + color + '"></i>' + esc(state_labels[status]) + '</span>' for status, color in statuses) + '</div><figcaption>'
    body += esc(t('来源：本报告结论台账 · ', 'Source: this report’s claim ledger · ') + meta['as_of']) + '<br>' + esc(t('数量仅描述报告内容，不代表市场置信度；材料是否支持结论仍需审查。', 'Counts describe this report, not market confidence. Supported claims still require semantic review.')) + '</figcaption></figure>'
    model = data['market_model']
    if model:
        from research import calculate
        scenarios = sorted(model['scenarios'], key=lambda s: ('low', 'base', 'high').index(s['name']))
        values = [calculate(s)['som_arr'] for s in scenarios]
        scale = max(values + [1])
        body += title('04', t('市场潜力：期末年化收入情景', 'Potential: ARR scenarios at horizon'))
        svg = '<svg role="img" aria-labelledby="scenario-title" viewBox="0 0 720 200"><title id="scenario-title">' + esc(f"SOM ARR ({model['currency']}) at {model['horizon_months']} months") + '</title>'
        for i, (s, value) in enumerate(zip(scenarios, values)):
            y = 16 + i * 46
            width = 420 * value / scale
            svg += f'<text x="0" y="{y + 20}">{s["name"]}</text><rect x="90" y="{y}" width="{width:.2f}" height="28" fill="#236b55"></rect><text x="{100 + width:.2f}" y="{y + 20}">{value:,.2f}</text>'
        svg += '<text x="90" y="184">' + esc('SOM ARR (' + model['currency'] + ')') + '</text></svg>'
        body += '<figure>' + svg + '<figcaption>' + esc(t('情景推算，非预测保证或累计收入；输入、假设、TAM/SAM 和敏感性见附录。', 'Scenarios, not guaranteed or cumulative revenue; inputs, assumptions, TAM/SAM and sensitivity are in the appendix.')) + '</figcaption></figure>'
    else:
        body += title('04', t('市场潜力：规模有待验证', 'Potential: sizing remains unresolved'))
        body += p(t('本次未获得可靠的付费账户与转化基数，规模金额保留未知；当前方向建议仍可依据竞争、需求与触达条件给出。', 'Reliable account and conversion baselines are unavailable, so market size remains unknown. Directional recommendations can still use competition, demand and distribution evidence.'), 'callout')
    plan = data['build_plan']
    if plan or data['experiments']:
        body += title('05', t('怎么做：下一步路线', 'How to proceed: next steps') if plan else t('后续可选建议', 'Optional follow-up'))
    if plan:
        if decision['recommendation'] != 'proceed':
            body += p(t('以下为条件路线：前置实验通过后再投入开发。', 'Conditional roadmap: build only after validation passes.'), 'notice')
        body += '<div class="plan"><div>' + p(t('首个客群与切入点', 'First customer and wedge'), 'small-label') + p(plan['customer']) + p(plan['wedge']) + '</div><div>'
        body += p(t('最小版本', 'Minimum product'), 'small-label') + bullets(plan['mvp_features']) + '</div></div>'
        body += p(t('定价假设：', 'Pricing hypothesis: ') + plan['pricing_hypothesis']) + p(t('首批客户：', 'First customers: ') + plan['first_channel'])
        body += '<ol class="roadmap">'
        for step in plan['milestones']:
            body += '<li><strong>' + esc(step['name']) + '</strong>' + p(step['deliverable']) + p(t('验收门槛：', 'Gate: ') + step['gate'], 'muted') + p(str(step['effort_days']) + t(' 人天（估计）', ' person-days (estimate)'), 'caption') + '</li>'
        body += '</ol>'
    for i, exp in enumerate(data['experiments'], 1):
        body += '<article class="experiment"><div class="small-label">' + esc(t('验证实验 ', 'Experiment ') + str(i)) + '</div><h3>' + esc(exp['hypothesis']) + '</h3>'
        body += p(exp['method']) + '<dl><dt>' + esc(t('衡量', 'Measure')) + '</dt><dd>' + esc(exp['metric']) + '</dd><dt>' + esc(t('通过', 'Pass')) + '</dt><dd>' + esc(exp['pass_threshold']) + '</dd><dt>' + esc(t('未通过', 'If failed')) + '</dt><dd>' + esc(exp['fail_action']) + '</dd></dl></article>'
    body += '<div class="closing"><div><h3>' + esc(t('什么可能推翻判断', 'What could overturn the decision')) + '</h3>' + bullets(decision['counterarguments'] + decision['revisit_triggers']) + '</div><div><h3>' + esc(t('当前边界', 'Current limitations')) + '</h3>' + bullets(data['brief']['constraints'][:1] + data['gaps'][:3]) + p(t('完整范围与资料缺口见附录。', 'Full scope and gaps are listed in the appendix.'), 'caption') + '</div></div>'
    if warnings:
        body += '<aside class="notice"><strong>' + esc(t('机械检查提示', 'Mechanical check warnings')) + '</strong>' + bullets(warnings) + '</aside>'
    body += '<details><summary>' + esc(t('展开完整分析、证据与检索记录', 'Expand full analysis, evidence and search log')) + '</summary><div class="appendix">' + appendix + '</div></details>'
    body += '<footer>' + esc(t('可追溯的开发决策 · 来源数量不等于结论正确 · 所有图表均由本报告数据生成', 'Traceable build decisions · Source counts do not prove correctness · All charts use this report’s data')) + '</footer>'
    style = '''
    :root{color-scheme:light}*{box-sizing:border-box}body{margin:0;background:#f5f6f1;color:#1f3028;font:16px/1.75 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}main{max-width:1100px;margin:auto;padding:28px 36px}header{display:flex;justify-content:space-between;font-size:11px;letter-spacing:1.6px;color:#637066;margin:0 0 25px}.hero{background:#203d31;color:#fff;padding:38px 40px}.eyebrow{font-size:12px;letter-spacing:2px;color:#c2d8bc}h1{font-size:24px;line-height:1.45;font-weight:500;margin:14px 0 28px;max-width:800px}.verdict{font-size:32px;line-height:1.35;font-weight:650}.hero p{max-width:850px;color:#e4ece3;margin:20px 0}.hero-meta{font-size:12px;color:#c0d2c2}h2{font-size:21px;font-weight:600;margin:44px 0 22px;line-height:1.45}h3{font-size:17px;margin:0 0 8px}.section-num{display:inline-block;color:#758574;font-size:12px;margin-right:18px;font-weight:400}p{margin:8px 0;overflow-wrap:anywhere}a{color:#236b55}ul{padding-left:22px}li{margin-bottom:7px}.scope{border-bottom:1px solid #cbd3c8;padding:24px 0}.small-label{font-size:12px;font-weight:600;letter-spacing:1px;color:#4e6759}.muted,.caption,figcaption{color:#68766c;font-size:13px}.notice{padding:12px 18px;background:#eee9d7;color:#615c40;font-size:13px;margin-top:16px}.findings{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 32px}.finding{border-top:1px solid #cbd3c8;padding:13px 0}.finding p{font-size:15px}.tag{font-size:10px;margin-left:8px;color:#6e786c;font-weight:400;letter-spacing:0}.citations{font-size:11px}.citations a{margin-right:7px}.lane{display:grid;grid-template-columns:105px 1fr;border-top:1px solid #cbd3c8;padding:18px 0;gap:20px}.lane-label{font-size:12px;color:#617261;padding-top:4px}.lane-items{display:flex;flex-wrap:wrap;gap:22px}.competitor{flex:1 1 260px;background:#fff;padding:18px}.competitor p{font-size:14px}figure{margin:0;background:#fff;padding:24px}svg{display:block;width:100%;height:auto;max-width:760px}svg text{font-size:14px;fill:#3d5143;font-family:system-ui,sans-serif}.legend{display:flex;gap:22px;font-size:12px;margin:5px 0 12px}.legend i{display:inline-block;width:10px;height:10px;margin-right:7px}figcaption{border-top:1px solid #e0e5db;padding-top:12px}.callout{border-left:3px solid #849e83;padding:15px 22px;background:#eef1e8}.plan,.closing{display:grid;grid-template-columns:1fr 1fr;gap:32px}.roadmap{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:25px;list-style:none;counter-reset:step;padding:0;margin:24px 0}.roadmap li{border-top:3px solid #849e83;padding:15px 0}.roadmap li:before{counter-increment:step;content:counter(step,decimal-leading-zero);display:block;color:#6c826d;font-size:13px;margin-bottom:8px}.experiment{background:#fff;padding:24px;margin-top:20px}dl{display:grid;grid-template-columns:65px 1fr;gap:8px 15px;font-size:14px}dt{color:#6a7b6b}dd{margin:0}.closing{border-top:1px solid #cbd3c8;margin-top:36px;padding-top:24px;font-size:14px}.closing h3{font-size:15px}details{border-top:1px solid #cbd3c8;margin-top:28px}summary{cursor:pointer;padding:18px 0;font-size:14px;color:#236b55}.appendix{background:#fff;padding:24px;font-size:14px}.appendix h1{color:#203d31}.appendix h2{font-size:19px}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:12px}th,td{text-align:left;vertical-align:top;border-bottom:1px solid #d9dfd5;padding:9px;min-width:90px}footer{font-size:11px;color:#748171;margin:30px 0 10px}@media(max-width:650px){main{padding:16px}.hero{padding:25px}.verdict{font-size:26px}.findings,.plan,.closing{grid-template-columns:1fr}.lane{grid-template-columns:1fr;gap:8px}.legend{gap:12px}figure{padding:12px}}@media print{body{background:white}main{padding:0}.hero{background:white;color:#203d31;border-bottom:2px solid #203d31}.hero p,.hero-meta,.eyebrow{color:#425b49}h2,h3{break-after:avoid}.experiment,.competitor{break-inside:avoid}details{display:none}}
    '''
    return '<!doctype html><html lang="' + meta['language'] + '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'"><title>' + esc(meta['topic']) + '</title><style>' + style + '</style></head><body><main>' + body + '</main></body></html>'
