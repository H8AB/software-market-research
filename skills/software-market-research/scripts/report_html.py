"""Image-led offline reports. Images are embedded; evidence stays in the appendix."""
import base64
import html
import json
import re
from report_diagrams import mindmap, reasoning_flow, comparison_matrix
from report_depth import decision_overview, depth_html, DEPTH_CSS
from report_dossier import dossier_html, DOSSIER_CSS
from report_dynamics import dynamics_html, evidence_profile, DYNAMICS_CSS
from pathlib import Path


REPORT_VERSION = json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'version.json').read_text(encoding='utf-8'))['version']

def esc(value):
    return html.escape(str(value), quote=True)


def image_uri(path):
    path = Path(path)
    if path.stat().st_size > 8 * 1024 * 1024:
        raise ValueError("Image exceeds 8 MiB: " + path.name)
    raw = path.read_bytes()
    if raw.startswith(b'\x89PNG\r\n\x1a\n'):
        mime = 'image/png'
    elif raw.startswith(b'\xff\xd8\xff'):
        mime = 'image/jpeg'
    elif raw.startswith(b'RIFF') and raw[8:12] == b'WEBP':
        mime = 'image/webp'
    else:
        raise ValueError("Only PNG, JPEG and WebP assets are supported: " + path.name)
    return 'data:' + mime + ';base64,' + base64.b64encode(raw).decode('ascii')


def load_media(visuals, source_dir, default_cover):
    result = {'default_cover': image_uri(default_cover)}
    if not visuals:
        return result
    root, total = Path(source_dir).resolve(), 0
    items = [visuals.get('hero_image')] + [c.get('image') for c in visuals['competitor_cards']]
    for item in items:
        if not item or item['path'] in result:
            continue
        relative = Path(item['path'])
        if relative.is_absolute() or '..' in relative.parts or '\\' in item['path']:
            raise ValueError("Image path must stay inside the research directory")
        path = (root / relative).resolve()
        try:
            path.relative_to(root)
        except ValueError:
            raise ValueError("Image path escapes research directory") from None
        total += path.stat().st_size
        if total > 20 * 1024 * 1024:
            raise ValueError("Combined image assets exceed 20 MiB")
        result[item['path']] = image_uri(path)
    return result


PATHS = {
    'search': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
    'team': '<circle cx="9" cy="8" r="3"/><path d="M3 21v-3a6 6 0 0 1 12 0v3M16 5a3 3 0 0 1 0 6M19 14a5 5 0 0 1 3 5v2"/>',
    'monitor': '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 22h8M12 17v5M5 11h3l2-5 4 8 2-4h3"/>',
    'bell': '<path d="M6 9a6 6 0 0 1 12 0c0 7 3 7 3 8H3c0-1 3-1 3-8ZM9 21h6"/>',
    'lock': '<rect x="4" y="10" width="16" height="12" rx="2"/><path d="M7 10V6a5 5 0 0 1 10 0v4M12 15v3"/>',
    'layers': '<path d="m12 2 10 5-10 5L2 7l10-5ZM2 12l10 5 10-5M2 17l10 5 10-5"/>',
    'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    'chart': '<path d="M3 3v18h19M7 16l5-5 4 2 5-8"/>',
    'route': '<circle cx="5" cy="4" r="2"/><circle cx="19" cy="20" r="2"/><path d="M5 6v8a6 6 0 0 0 6 6h6M9 4h7a4 4 0 0 1 0 8h-4"/>',
    'shield': '<path d="m12 2 9 4v6c0 5-9 10-9 10S3 17 3 12V6l9-4ZM8 12l3 3 5-6"/>',
    'code': '<path d="m8 5-6 7 6 7M16 5l6 7-6 7M14 2l-4 20"/>',
    'check': '<path d="m4 12 5 5L21 5"/>',
    'stop': '<path d="m7 2-5 5v10l5 5h10l5-5V7l-5-5H7ZM8 8l8 8M16 8l-8 8"/>',
    'arrow': '<path d="M3 12h18m-7-7 7 7-7 7"/>',
    'question': '<circle cx="12" cy="12" r="10"/><path d="M9 8a3 3 0 0 1 6 0c0 2-3 3-3 5M12 17v.1"/>',
    'coin': '<circle cx="12" cy="12" r="10"/><path d="M12 5v14M16 8h-6a2 2 0 0 0 0 4h4a2 2 0 0 1 0 4H8"/>',
}


def icon(name):
    return '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">' + PATHS.get(name, PATHS['search']) + '</svg>'


def decision_html(data, appendix, warnings, media, brief_pages=None):
    zh = data['meta']['language'] == 'zh'
    def t(a, b):
        return a if zh else b
    meta, decision = data['meta'], data['decision']
    visuals = data.get('visuals') or {}
    sources = {s['id']: s for s in data['sources']}
    evidence = {e['id']: e for e in data['evidence']}
    claims = {c['id']: c for c in data['claims']}
    states = {'supported': t('有材料支持', 'Supported'), 'hypothesis': t('推断 / 待验证', 'Hypothesis'), 'unknown': t('未知', 'Unknown')}
    dimensions = [('demand', t('市场需求', 'Demand'), 'team'), ('competition', t('竞争情况', 'Competition'), 'layers'), ('potential', t('市场潜力', 'Potential'), 'chart'), ('distribution', t('获客渠道', 'Distribution'), 'route'), ('risks', t('进入风险', 'Risks'), 'shield')]
    verdicts = {'proceed': t('值得进入下一阶段', 'Proceed to the next stage'), 'validate': t('有条件值得探索', 'Promising under conditions'), 'pivot': t('换个切入点', 'Change the approach'), 'stop': t('不建议投入当前方案', 'Do not pursue this approach'), 'inconclusive': t('暂不足以判断', 'Insufficient evidence')}
    glyph = {'proceed': 'check', 'validate': 'search', 'pivot': 'route', 'stop': 'stop', 'inconclusive': 'question'}[decision['recommendation']]
    def p(value, cls=''):
        return '<p class="' + cls + '">' + esc(value) + '</p>'
    def bullets(values):
        return '<ul>' + ''.join('<li>' + esc(v) + '</li>' for v in values) + '</ul>' if values else ''
    def citations(ids):
        sids = dict.fromkeys(evidence[eid]['source_id'] for eid in ids)
        return '<span class="citations">' + ' '.join('<a rel="noreferrer" href="' + esc(sources[sid]['url']) + '">' + esc(sid) + '</a>' for sid in sids) + '</span>'
    def claim_citations(ids):
        return citations(list(dict.fromkeys(eid for cid in ids for eid in claims[cid]['evidence_ids'])))
    section_index = 0
    contents = []
    def section(number, heading, subtitle=''):
        nonlocal section_index
        section_index += 1
        number = f"{section_index:02d}"
        contents.append(("section-" + number, heading))
        return '<div id="section-' + number + '" class="section-head"><span class="section-number">' + number + '</span><div><h2>' + esc(heading) + '</h2>' + (p(subtitle, 'muted') if subtitle else '') + '</div></div>'
    def picture(item, cls=''):
        if not item:
            return ''
        caption = esc(item['caption'])
        if item['source_url']:
            caption += ' · <a rel="noreferrer" href="' + esc(item['source_url']) + '">' + esc(t('来源', 'Source')) + '</a> · ' + esc(item['captured_at'])
        return '<figure class="' + cls + '"><img loading="eager" src="' + media[item['path']] + '" alt="' + esc(item['alt']) + '"><figcaption>' + caption + '</figcaption></figure>'


    maps = (claims, evidence, sources)
    diagram_items = visuals.get('highlights') or [
        dict(dimension=key, title=label, caption=states[claims[data['sections'][key][0]]['status']], claim_ids=[data['sections'][key][0]])
        for key, label, _ in dimensions if data['sections'][key]]
    body = '<header id="decision"><a class="wordmark" href="#decision">' + icon('chart') + ' SOFTWARE MARKET RESEARCH</a><div class="report-stamp">v' + REPORT_VERSION + ' / ' + esc(t('图表分析版', 'ANALYTICAL EDITION')) + '</div><time>' + esc(meta['as_of']) + '</time></header>'
    body += '<section class="decision-intro"><div><span class="eyebrow">' + esc(t('公开信息研究 · 开发决策', 'PUBLIC EVIDENCE / BUILD DECISION')) + '</span><h1>' + esc(visuals.get('headline') or meta['topic']) + '</h1>' + p(visuals.get('summary') or decision['rationale'], 'intro-note') + '</div><aside class="verdict-panel verdict-' + decision['recommendation'] + '">' + icon(glyph) + '<span>' + esc(t('当前结论', 'RECOMMENDATION')) + '</span><strong>' + esc(verdicts[decision['recommendation']]) + '</strong></aside></section>'
    body += '<div class="scope-strip"><span>' + esc(' / '.join(meta['markets'])) + '</span><span>' + str(len(data['competitors'])) + esc(t(' 个替代方案', ' alternatives')) + '</span>'
    if meta['demo']:
        body += '<b>' + esc(t('演示样本 · 非全市场调查', 'DEMO SAMPLE / NOT A CENSUS')) + '</b>'
    if meta['status'] == 'draft':
        body += '<b>' + esc(t('草稿', 'DRAFT')) + '</b>'
    if meta['coverage'] != 'live':
        body += '<b>' + (t('离线资料，未重新核实', 'Offline · sources not refreshed')
                         if meta['coverage'] == 'offline' else t('资料覆盖有限', 'Limited coverage')) + '</b>'
    body += '</div>'
    body += decision_overview(data, zh)
    overview = body
    analysis = data.get('analysis') or {}
    jumps = [('contents', t('完整目录', 'Contents'))]
    if visuals.get('comparison'):
        jumps.append(('alternatives', t('竞品对照', 'Alternatives')))
    if analysis.get('economics'):
        jumps.append(('economics', t('成本与假设', 'Costs & assumptions')))
    if analysis.get('execution'):
        jumps.append(('execution', t('执行条件', 'Action plan')))
    jumps.append(('sources', t('来源', 'Sources') + f" ({len(sources)})"))
    body += '<nav class="jump-links" aria-label="' + t('快速导航', 'Report shortcuts') + '">' + ''.join(
        f'<a href="#{anchor}">{esc(label)}</a>' for anchor, label in jumps) + '</nav>'
    body += section('01', t('结论如何得出', 'Decision reasoning flow'), t('基于本报告证据的推理路径，不是因果模型或成功率评分。', 'A reasoning path through the evidence, not a causal model or success score.'))
    body += '<figure class="diagram-board"><div class="diagram-scroll">' + reasoning_flow(diagram_items, verdicts[decision['recommendation']], maps, zh) + '</div></figure>'
    body += '<!--CONTENTS-->'
    body += section('02', t('机会与约束思维图', 'Opportunity and constraints mind map'))
    body += '<figure class="diagram-board"><div class="diagram-scroll">' + mindmap(diagram_items, verdicts[decision['recommendation']], maps, zh) + '</div><figcaption class="state-legend"><span class="observed">' + esc(t('有证据支持', 'Supported')) + '</span><span class="inferred">' + esc(t('分析推断', 'Hypothesis')) + '</span><span class="unresolved">' + esc(t('尚未知', 'Unknown')) + '</span> · ' + esc(t('节点位置与连线不表示分数或权重。', 'Position and connectors do not encode scores or weights.')) + '</figcaption></figure>'
    if visuals.get('comparison'):
        body += section('03', t('竞品证据矩阵', 'Competitor evidence matrix'), t('只比较已读取的公开信息；未发现不等于不支持。', 'Compare observed public evidence; unverified does not mean unavailable.'))
        body += '<figure id="alternatives" class="diagram-board"><div class="diagram-scroll">' + comparison_matrix(visuals['comparison'], maps, zh) + '</div><figcaption>' + esc(t('绿点：已观察；黄点：有限条件；灰点：未核实。来源标记可点击。', 'Green: observed; amber: constrained; gray: unverified. Source markers are clickable.')) + '</figcaption></figure>'
    body += dossier_html(data.get('dossier'), section, citations, 'context', zh)
    body += dossier_html(data.get('dossier'), section, citations, 'demand', zh)
    body += depth_html(data.get("analysis"), section, claim_citations, zh)
    body += dynamics_html(data, section, claim_citations, zh)
    body += dossier_html(data.get('dossier'), section, citations, 'options', zh)
    body += dossier_html(data.get('dossier'), section, citations, 'delivery', zh)
    gallery = '<details open id="source-gallery"><summary>' + icon('monitor') + esc(t('补充证据：查看官网截图', 'Supporting evidence: inspect public-page screenshots')) + icon('arrow') + '</summary>'
    body += gallery
    if visuals.get('hero_image'):
        body += picture(visuals['hero_image'], 'reference-illustration')

    cards = {c['name']: c for c in visuals.get('competitor_cards', [])}
    body += '<div class="competitor-gallery">'
    for comp in data['competitors']:
        card = cards.get(comp['name'])
        body += '<article class="product-card">'
        if card and card['image']:
            body += picture(card['image'], 'product-image')
        else:
            body += '<div class="product-symbol">' + icon('code' if comp['relationship'] == 'substitute' else 'monitor') + '</div>'
        relationship = {'direct': t('直接竞品', 'Direct'), 'adjacent': t('相邻平台', 'Adjacent'), 'substitute': t('替代方案', 'Substitute')}[comp['relationship']]
        body += '<div class="product-info"><div class="product-heading"><h3>' + esc(comp['name']) + '</h3><span class="tag">' + esc(card['badge'] if card else relationship) + '</span></div>'
        if card:
            body += '<div class="price-label">' + icon('coin') + esc(card['price_label']) + '</div><div class="feature-chips">' + ''.join('<span>' + icon('check') + esc(f) + '</span>' for f in card['features']) + '</div>' + citations(card['evidence_ids'])
        else:
            body += p(comp['positioning'], 'muted') + citations(comp['evidence_ids'])
        body += '</div></article>'
    body += '</div></details>'

    prices = visuals.get('pricing_points') or []
    if len(prices) >= 2 and len({(v['currency'], v['unit']) for v in prices}) == 1:
        body += '<figure class="price-chart"><div class="chart-heading">' + icon('coin') + '<div><h3>' + esc(t('公开套餐价格参照', 'Published plan price reference')) + '</h3>' + p(prices[0]['currency'] + ' / ' + prices[0]['unit'], 'muted') + '</div></div>'
        maximum = max([point['amount'] for point in prices] + [1])
        svg = '<svg role="img" aria-labelledby="price-chart-title" viewBox="0 0 840 ' + str(100 + 64 * len(prices)) + '"><title id="price-chart-title">' + esc(t('公开套餐价格，配置不同，不作等价比价', 'Published prices; configurations differ')) + '</title>'
        for i, point in enumerate(prices):
            y, width = 15 + i * 64, point['amount'] / maximum * 430
            svg += f'<text x="0" y="{y + 20}">{esc(point["name"])}</text><rect x="250" y="{y}" width="{width:.2f}" height="30" rx="4" fill="#39785e"/><text x="{260 + width:.2f}" y="{y + 21}">{point["amount"]:g}</text>'
        bottom = 15 + len(prices) * 64
        svg += f'<line x1="250" x2="680" y1="{bottom}" y2="{bottom}" stroke="#b8c8ba"/><text x="250" y="{bottom + 24}">0</text><text x="640" y="{bottom + 24}">{maximum:g}</text><text x="465" text-anchor="middle" y="{bottom + 49}">{esc(prices[0]["currency"] + " / " + prices[0]["unit"])}</text></svg>'
        body += '<div class="diagram-scroll">' + svg + '</div><figcaption>' + esc(t('配置与配额不同；折算价不代表等价性或最低总成本。', 'Quotas and features differ; normalized prices do not imply equivalent value or total cost.'))
        for point in prices:
            body += '<div>' + esc(point['billing_note']) + ' ' + citations(point['evidence_ids']) + '</div>'
        body += '</figcaption></figure>'

    model = data['market_model']
    if model:
        from research import calculate
        scenarios = sorted(model['scenarios'], key=lambda s: ('low', 'base', 'high').index(s['name']))
        values = [calculate(s)['som_arr'] for s in scenarios]
        maximum = max(values + [1])
        body += section('04', t('市场潜力：收入情景', 'Potential: revenue scenarios'), t('期末 ARR，不是累计收入；输入与假设见附录。', 'ARR at horizon, not cumulative revenue; assumptions are in the appendix.'))
        svg = '<svg role="img" aria-labelledby="scenario-title" viewBox="0 0 840 230"><title id="scenario-title">' + esc(f"SOM ARR ({model['currency']}) at {model['horizon_months']} months") + '</title>'
        for i, (s, value) in enumerate(zip(scenarios, values)):
            y, width = 16 + i * 53, 520 * value / maximum
            svg += f'<text x="0" y="{y + 24}">{s["name"]}</text><rect x="100" y="{y}" width="{width:.2f}" height="34" rx="4" fill="#39785e"/><text x="{112 + width:.2f}" y="{y + 24}">{value:,.2f}</text>'
        svg += '<text x="100" y="213">' + esc('SOM ARR (' + model['currency'] + ')') + '</text></svg>'
        body += '<figure class="model-chart">' + svg + '<figcaption>' + esc(str(model['horizon_months']) + t(' 个月末 · 情景推算', ' months · scenario estimates')) + '</figcaption></figure>'

    plan = data['build_plan']
    if plan:
        body += section('05', t('值得做时，按这条路线开始', 'How to start building'))
        if decision['recommendation'] != 'proceed':
            body += p(t('条件路线：前置验证通过后执行。', 'Conditional roadmap: proceed only after validation.'), 'notice')
        body += '<div class="build-map"><div>' + icon('target') + p(plan['customer']) + p(plan['wedge'], 'muted') + '</div><div>' + icon('code') + '<h3>' + esc(t('最小版本', 'Minimum product')) + '</h3>' + bullets(plan['mvp_features']) + '</div></div><ol class="roadmap">'
        for step in plan['milestones']:
            body += '<li><h3>' + esc(step['name']) + '</h3>' + p(step['deliverable']) + p(step['gate'], 'muted') + '<small>' + esc(str(step['effort_days']) + t(' 人天（估计）', ' person-days (estimate)')) + '</small></li>'
        body += '</ol>' + p(plan['pricing_hypothesis'], 'caption') + p(plan['first_channel'], 'caption')

    body += section('', t('证据结构：哪些结论还脆弱', 'Evidence structure: where conclusions remain fragile'), t('图中计数来自本次研究台账，不代表市场份额或信心分数。', 'Counts describe this research ledger, not market shares or confidence scores.'))
    body += '<div class="audit-board"><div class="diagram-scroll">' + evidence_profile(data, zh) + '</div><p class="audit-caption">' + t('同一发布者的多篇页面不能当成多项独立研究；支持状态表示存在引用，并不证明因果、支付意愿或盈利。请结合完整来源台账核查相关方与抽样偏差。', 'Multiple pages from one publisher are not independent studies. Supported means cited evidence exists, not that causality, payment or profitability is proven. Check related parties and selection effects in the full source ledger.') + '</p></div>'
    body += section('', t('完整分析与来源审计', 'Full analysis and source audit'))
    audit_links = [('limitations', t('局限', 'Limits')), ('claims', t('判断', 'Claims')),
                   ('evidence', t('证据', 'Evidence')), ('sources', t('来源', 'Sources')),
                   ('decision', t('返回结论', 'Back to decision'))]
    body += '<nav class="jump-links" aria-label="' + t('核查依据', 'Audit trail') + '">' + ''.join(
        f'<a href="#{anchor}">{label}</a>' for anchor, label in audit_links) + '</nav>'
    body += '<section id="full-analysis" class="appendix">' + appendix + '</section>'
    if warnings:
        body += '<details><summary>' + icon('shield') + esc(t('资料检查提示', 'Research check notices')) + '</summary>' + bullets(warnings) + '</details>'
    body += '<footer>' + icon('shield') + esc(t('公开信息研究 · 插画与截图均已标注性质 · 样本不代表全市场', 'Public-source research · image origins are labelled · samples are not a census')) + '</footer>'
    css = """
    :root{color-scheme:light;--ink:#22372d;--green:#39785e;--paper:#f4f5ef;--muted:#68756c;--line:#dce2d7;--orange:#cc7a51}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:15px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}main{max-width:1240px;padding:22px 40px;margin:auto}header{display:flex;align-items:center;justify-content:space-between;font-size:11px;letter-spacing:1.7px;color:var(--muted);margin-bottom:24px}.wordmark{display:flex;align-items:center;gap:9px;text-decoration:none}.icon{width:24px;height:24px;flex-shrink:0;vertical-align:middle}header .icon{width:19px;height:19px}a{color:var(--green)}p{margin:7px 0;overflow-wrap:anywhere}h1{font-size:30px;line-height:1.4;margin:16px 0 25px;max-width:400px;letter-spacing:-.7px}h2{font-size:22px;line-height:1.4;margin:0}h3{font-size:17px;line-height:1.45;margin:0 0 7px}figure{margin:0}img{display:block;width:100%;height:auto}.hero{display:grid;grid-template-columns:.78fr 1.22fr;background:#f4ead8;border:1px solid #e8dfcc;min-height:350px;overflow:hidden}.hero-copy{padding:30px 0 30px 32px;align-self:center}.eyebrow{font-size:11px;letter-spacing:1.7px;color:#6e785e}.hero-summary{font-size:14px;color:#64705b;max-width:365px;margin:16px 0}.verdict{display:flex;align-items:flex-start;gap:9px;color:#a65133;font-size:20px;line-height:1.4}.verdict-proceed{color:var(--green)}.verdict .icon{width:25px;height:25px}.detail-link{display:inline-flex;align-items:center;gap:10px;text-decoration:none;font-size:12px}.detail-link .icon{width:18px}.cover-art{display:flex;flex-direction:column;justify-content:center}.cover-art img{height:100%;min-height:315px;object-fit:cover}.cover-art figcaption{font-size:9px;color:#8a8774;padding:4px 10px;text-align:right;background:#f4ead8}.scope-strip{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;padding:16px 0;font-size:11px;color:var(--muted);border-bottom:1px solid var(--line)}.scope-strip .icon{width:18px}.scope-strip b{font-size:10px;color:#9b7048;font-weight:500;margin-left:auto}.section-head{display:flex;gap:18px;align-items:flex-start;margin:36px 0 18px}.section-number{font:13px/1.8 ui-monospace,monospace;color:var(--orange);padding-top:2px}.section-head p{font-size:12px}.muted,.caption{color:var(--muted);font-size:12px}.journey{display:flex;align-items:center;justify-content:space-between;background:#e9eee2;padding:30px 32px;gap:12px}.journey-step{text-align:center;flex:1;min-width:0}.step-art{display:flex;align-items:center;justify-content:center;width:100px;height:90px;margin:0 auto 14px;background:#d6e1cb;border-radius:24px 7px 24px 7px;color:#3b6550}.step-art .icon{width:53px;height:53px;stroke-width:1.25}.step-index{font:10px ui-monospace,monospace;color:#7b8a70}.journey h3{font-size:16px;margin:3px 0}.journey p{font-size:12px;color:var(--muted)}.flow-arrow{color:#8ea17c;align-self:flex-start;margin-top:35px}.flow-arrow .icon{width:30px;height:30px}.citations{font-size:10px;display:inline-flex;gap:7px}.citations a{text-decoration:underline;text-underline-offset:3px}.competitor-gallery{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}.product-card{background:white;border:1px solid var(--line);overflow:hidden}.product-image{background:#ecede6}.product-image img{height:225px;object-fit:cover;object-position:top}.product-image figcaption{padding:6px 14px;font-size:10px;color:var(--muted);border-bottom:1px solid var(--line)}.product-symbol{background:#dfe8d8;height:200px;display:flex;align-items:center;justify-content:center}.product-symbol .icon{width:84px;height:84px;stroke-width:.9;color:#6e9073}.product-info{padding:17px 20px 18px}.product-heading{display:flex;align-items:center;justify-content:space-between;gap:10px}.tag{font-size:10px;color:#798471;white-space:nowrap}.price-label{display:flex;gap:8px;align-items:center;font-size:17px;margin:8px 0}.price-label .icon{width:19px;color:var(--orange)}.feature-chips{display:flex;flex-wrap:wrap;gap:7px 14px;font-size:11px;color:var(--muted);margin:10px 0}.feature-chips .icon{width:13px;height:13px;margin-right:5px}.price-chart,.model-chart{margin-top:24px;background:white;padding:24px 28px;border:1px solid var(--line)}.chart-heading{display:flex;gap:10px;align-items:center}.chart-heading>.icon{width:36px;height:36px;color:var(--orange)}.price-chart svg[role],.model-chart svg{width:100%;height:auto;max-width:900px;display:block;margin:15px 0}.price-chart svg text,.model-chart svg text{font:16px system-ui,sans-serif;fill:#4d6353}figcaption{font-size:11px;color:var(--muted)}figcaption>div{margin-top:6px}.opportunity-map{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.signal{display:flex;gap:15px;padding:21px 17px;background:#fff;border:1px solid var(--line);min-width:0}.signal-art{width:58px;height:65px;display:flex;align-items:center;justify-content:center;background:#e1ebd9;border-radius:5px 20px 5px 20px;flex-shrink:0;color:#4f7858}.signal-art .icon{width:36px;height:36px;stroke-width:1.3}.signal-hypothesis .signal-art{background:#eee4ce;color:#9b855b}.signal-unknown .signal-art{background:#e8eae4;color:#8e9788}.small-label{font-size:10px;color:var(--muted)}.signal h3{font-size:15px;margin:5px 0}.signal p{font-size:11px;color:var(--muted)}.state{font-size:9px;color:#8b9586}.decision-node{display:flex;align-items:center;justify-content:center;flex-direction:column;gap:10px;background:#294d3b;color:#fff;padding:24px;text-align:center}.decision-node .icon{width:44px;height:44px;stroke-width:1.2}.decision-node span{font-size:11px;color:#b7ccac}.decision-node strong{font-size:19px}.build-map{display:grid;grid-template-columns:1fr 1fr;gap:20px}.build-map>div{background:#e7eedf;padding:28px}.build-map .icon{width:60px;height:60px;color:#608168;stroke-width:1.1;margin-bottom:15px}.build-map ul{font-size:13px;padding-left:20px}.roadmap{display:flex;list-style:none;gap:20px;padding:0;counter-reset:stage}.roadmap li{flex:1;border-top:3px solid #9cb38f;padding:20px 12px 10px 0;min-width:0}.roadmap li:before{counter-increment:stage;content:counter(stage,decimal-leading-zero);display:block;font:30px/1.4 ui-monospace,monospace;color:#99ae8e}.roadmap h3{font-size:15px}.roadmap p,.roadmap small{font-size:12px}.notice{background:#eee4ce;padding:12px;font-size:12px}details{margin-top:30px;border-top:1px solid #cdd7c6}summary{display:flex;align-items:center;gap:12px;cursor:pointer;padding:20px 0;font-size:13px;color:var(--green)}summary>.icon:last-child{margin-left:auto;width:18px}details[open]>summary>.icon:last-child{transform:rotate(90deg)}.appendix{background:white;padding:25px;font-size:14px}.appendix h1{font-size:25px;max-width:none}.appendix h2{margin:30px 0 13px;font-size:20px}.appendix h3{margin:18px 0 8px}.appendix ul{padding-left:20px}.appendix .scroll{overflow:auto}.appendix table{border-collapse:collapse;width:100%;font-size:12px}.appendix th,.appendix td{text-align:left;vertical-align:top;border-bottom:1px solid var(--line);padding:9px;min-width:90px}footer{display:flex;align-items:center;gap:9px;font-size:10px;color:#84917e;margin:22px 0 8px}footer .icon{width:16px;height:16px}@media(max-width:900px){.opportunity-map{grid-template-columns:repeat(2,minmax(0,1fr))}.hero{grid-template-columns:1fr 1.1fr}.hero-copy{padding-left:22px}h1{font-size:25px}.journey{padding:22px 16px}.step-art{width:76px;height:76px}.journey h3{font-size:14px}}@media(max-width:650px){main{padding:15px}.hero{grid-template-columns:1fr}.hero-copy{padding:24px 24px 10px}h1{font-size:26px;max-width:none;margin:10px 0 16px}.hero-summary{max-width:none;margin:12px 0}.cover-art img{min-height:0;max-height:255px;object-fit:cover;object-position:center}.cover-art figcaption{text-align:center}.scope-strip{gap:8px 12px;font-size:10px}.scope-strip b{margin-left:0}.section-head{margin:28px 0 14px;gap:10px}h2{font-size:19px}.journey{display:grid;grid-template-columns:1fr 1fr;gap:22px 12px}.flow-arrow{display:none}.step-art{width:88px;height:75px;margin-bottom:7px}.journey-step h3{font-size:15px}.competitor-gallery{grid-template-columns:1fr;gap:18px}.product-image img{height:auto;aspect-ratio:1.6;object-fit:cover}.product-info{padding:14px 16px}.opportunity-map{grid-template-columns:1fr}.signal{padding:16px;gap:18px}.signal-art{width:69px;height:69px}.signal-art .icon{width:42px;height:42px}.signal h3{font-size:17px}.signal p{font-size:12px}.decision-node{flex-direction:row;flex-wrap:wrap;padding:20px}.decision-node .icon{width:31px;height:31px}.decision-node span{display:none}.price-chart,.model-chart{padding:18px 14px}.model-chart svg text{font-size:22px}.build-map{grid-template-columns:1fr}.roadmap{flex-direction:column;gap:5px}.roadmap li{padding:15px}.roadmap li:before{font-size:22px}footer{align-items:flex-start}.appendix{padding:16px}summary{font-size:12px}}@media print{body{background:white}main{padding:0}.hero,.journey,.decision-node{-webkit-print-color-adjust:exact;print-color-adjust:exact}.product-card,.signal,figure{break-inside:avoid}h2,h3{break-after:avoid}details{display:block}details>summary{font-weight:bold}a{color:inherit;text-decoration:none}}
    """
    css += '\n    body{background:#f3f6fb;color:#20344f;font-size:14px}main{max-width:1400px;padding:22px 38px}header{gap:15px;margin-bottom:20px;color:#71809a}.wordmark{color:#2b4774;font-weight:600;letter-spacing:1px}.report-stamp{font-size:10px;letter-spacing:.9px;background:#e7eef9;color:#43628f;padding:6px 12px;border:1px solid #d0def3;border-radius:20px}h1{max-width:none;font-size:28px;margin:10px 0 14px;line-height:1.35;color:#193354}.decision-intro{display:grid;grid-template-columns:1fr 310px;gap:40px;align-items:center;background:white;padding:26px 30px;border:1px solid #dbe4ef;border-radius:13px}.intro-note{font-size:13px;color:#6a7d98;max-width:770px}.eyebrow{font-size:10px;color:#6485ae;letter-spacing:1.8px}.verdict-panel{display:grid;grid-template-columns:40px 1fr;gap:5px 12px;align-items:center;border-left:1px solid #e0e7f0;padding:18px 0 18px 25px;color:#a1623e}.verdict-panel .icon{grid-row:span 2;width:35px;height:35px;stroke-width:1.2}.verdict-panel span{font-size:10px;letter-spacing:1.3px}.verdict-panel strong{font-size:20px;line-height:1.4}.verdict-panel.verdict-proceed{color:#237556}.scope-strip{font-size:10px;padding:12px 2px;border-bottom:0}.scope-strip b{color:#8c6e43;font-size:9px}.section-head{margin:23px 0 12px;gap:12px}.section-number{color:#6286bd;font-size:11px}h2{font-size:18px;color:#29456d}.section-head p{font-size:11px;color:#7a8ba2;margin:4px 0 0}.diagram-board{background:white;border:1px solid #dbe4ef;border-radius:12px;padding:15px 22px}.analysis-svg{display:block;width:100%;height:auto;font-family:system-ui,-apple-system,sans-serif}.diagram-scroll{overflow-x:auto}.state-legend{display:flex;flex-wrap:wrap;align-items:center;gap:13px;font-size:10px;padding-top:8px;color:#7d8aa0}.state-legend span:before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:5px}.observed:before{background:#1c7756}.inferred:before{background:#b78b38}.unresolved:before{background:#8995a7}.price-chart,.model-chart{border-color:#dbe4ef;border-radius:12px;margin-top:22px}.price-chart svg[role]{max-width:none;max-height:330px}.chart-heading>.icon{color:#5b80b4}details{border:1px solid #dbe4ef;border-radius:11px;background:#fff;padding:0 20px;margin-top:20px}summary{font-size:12px;color:#4c6890;padding:15px 0}.reference-illustration{max-width:500px;margin:0 auto 20px}.reference-illustration img{max-height:240px;object-fit:contain}.reference-illustration figcaption{text-align:center;font-size:10px;margin:7px}.competitor-gallery{padding-bottom:20px}.product-image img{height:210px}.product-info{padding:13px 18px}.product-info h3{font-size:16px}.price-label{font-size:14px}.appendix{padding:10px 4px 22px}footer{color:#8796ac;font-size:9px;margin-top:18px}figcaption{color:#7a8ba2;font-size:10px}.build-map>div{background:#ecf2fa}.roadmap li{border-color:#91adcf}.roadmap li:before{color:#799bc5}\n    @media(max-width:650px){main{padding:13px}.wordmark{font-size:9px;letter-spacing:0}.report-stamp{font-size:8px;padding:5px 7px;white-space:nowrap}header>span{display:none}.decision-intro{grid-template-columns:1fr;padding:21px;gap:10px}.decision-intro h1{font-size:23px}.verdict-panel{border-left:0;border-top:1px solid #e0e7f0;padding:14px 0 0;grid-template-columns:30px 1fr}.verdict-panel .icon{width:26px;height:26px}.verdict-panel strong{font-size:18px}.intro-note{font-size:12px}.diagram-board{padding:12px}.diagram-scroll{scrollbar-width:thin}h2{font-size:17px}.section-head p{font-size:10px}.state-legend{font-size:9px;gap:8px}.model-chart svg{min-width:620px}.price-chart,.model-chart{padding:17px}.model-chart{overflow:auto}details{padding:0 13px}.product-image img{height:auto}.scope-strip{font-size:9px}}\n'
    # Ordinary sections preserve all content even in viewers that omit closed disclosures.
    body = re.sub(r'<details(?: open)?([^>]*)>', r'<section class="document-panel"\1>', body)
    body = body.replace('</details>', '</section>').replace('<summary>', '<h3 class="panel-title">').replace('</summary>', '</h3>')
    # Limit scrolling to the plot. Keep captions and source notes in page flow.
    css += '''
    header time{font-variant-numeric:tabular-nums;color:#465b79;white-space:nowrap;letter-spacing:.4px}
    .decision-intro h1,.verdict-panel strong{text-wrap:balance}
    .intro-note{font-size:15px;color:#405572}
    .scope-strip{font-size:12px;color:#4c6381;justify-content:flex-start;gap:6px 16px}
    .scope-strip b{font-size:11px;color:#82612b}
    .workload{background:#fff;padding:18px 24px;border-radius:12px;border:1px solid #dbe4ef;margin:16px 0;break-inside:avoid}
    .workload h2,.workload p{margin:4px 0}.workload p{font-size:13px;color:#445e77}
    .lane{margin:14px 0;display:grid;grid-template-columns:1fr 2fr 1.4fr;gap:18px;align-items:center;overflow-wrap:anywhere}
    .lane div{background:#e5edf6;border-radius:2px}.lane b{height:11px;display:block;position:relative;background:#277469;border-radius:2px}
    .lane i{position:absolute;right:-2px;top:-3px;width:4px;height:17px;background:#ae4917}
    @media(max-width:800px){.lane{grid-template-columns:1fr;gap:6px}.workload{padding:14px}.lane span{font-size:13px}}
    @media print{.lane *{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
    .decision-overview{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,430px),1fr));gap:16px}
    .decision-overview article{min-width:0;padding:20px 24px;background:white;border:1px solid #dbe4ef;border-radius:12px;break-inside:avoid}
    .decision-overview .next-action{background:#e6effc;border-color:#d4e2f5}
    .next-action p{font-size:17px;line-height:1.55;margin:12px 0 0;color:#193354}
    .next-action .action-gate{font-size:14px;border-top:1px solid #c2d3ec;padding-top:12px;color:#314d73}
    .model-inputs,.decision-limits{color:#435974;font-size:13px}
    .decision-limits{margin:14px 0 0}.decision-limits strong{color:#274e80;margin-right:6px}
    .jump-links{display:flex;flex-wrap:wrap;gap:4px 22px;margin:10px 0;border-bottom:1px solid #d4deed}
    .jump-links a,.back-link{display:inline-block;color:#305a91;font-size:13px;font-weight:600;padding:8px 0;text-underline-offset:4px}
    .appendix h2[id]{scroll-margin-top:15px;border-top:1px solid #d7e0ef;margin:26px 0 10px;padding-top:18px}
    @media(max-width:900px){.decision-intro{grid-template-columns:1fr;gap:8px}.verdict-panel{border:0;padding:0}}
    @media(max-width:650px){
        header{flex-wrap:wrap;gap:5px 10px;margin-bottom:12px}.wordmark{flex-basis:100%}
        .decision-intro,.decision-overview article{padding:16px}.intro-note,.next-action p{font-size:14px}
        .scope-strip b{margin-left:0}.scope-strip{display:flex;padding:10px 1px}
        .decision-overview{gap:10px}.jump-links{gap:0 16px}.decision-overview h2{font-size:16px}
    }
    @media print{.jump-links,.back-link{display:none}.decision-overview{grid-template-columns:1fr 1fr}}
    .diagram-board .analysis-svg{min-width:1080px}
    .price-chart svg[role]{min-width:670px}
    .price-chart figcaption,.trajectory figcaption,.evidence-chart figcaption,.diagram-board figcaption{font-size:12px;color:#475e7e}
    '''.rstrip()
    css += DEPTH_CSS + DOSSIER_CSS + DYNAMICS_CSS
    body = body.replace('<!--CONTENTS-->', '<nav id="contents" class="contents" aria-label="Contents"><strong>' + t('完整报告目录', 'CONTENTS / COMPLETE REPORT') + '</strong><div>' + ''.join('<a href="#' + anchor + '"><span>' + str(i + 1).zfill(2) + '</span> ' + esc(title) + '</a>' for i, (anchor, title) in enumerate(contents)) + '</div><p>' + t('图表、完整分析和来源均在本文件中，无需联网加载。', 'Charts, complete analysis and source records are included in this file; no network loading required.') + '</p></nav>')
    body += '<a class="back-link" href="#decision">↑ ' + t('返回结论', 'Back to decision') + '</a>'
    body += '<p class="report-end">' + t('报告结束 · 完整来源与检索记录见上方', 'END OF REPORT · complete sources and search records above') + ' · v' + REPORT_VERSION + '</p>'
    shell = '<!doctype html><html lang="' + meta['language'] + '"><head><meta charset="utf-8"><meta name="report-version" content="' + REPORT_VERSION + '"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'"><title>' + esc(meta['topic'] + ' | v' + REPORT_VERSION + ' | Visual Decision Brief') + '</title><style>' + css + '</style></head><body><main>'
    end = '</main></body></html>'
    if brief_pages is not None:
        note = t('查看完整报告、假设与来源', 'Open the full report, assumptions and sources')
        if warnings:
            overview += '<p>' + esc(t('数据检查提示见完整报告', 'See full report for data warnings')) + '</p>'
        overview += '<a class="back-link" href="report.html">' + note + ' →</a>'
        brief_pages.append(shell + overview + end)
    return shell + body + end

