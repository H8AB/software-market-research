"""Evidence-linked research chapters; visible offline and in printed documents."""
from html import escape


def validate_dossier(data, c):
    chapters = data.get('dossier')
    if chapters is None:
        return
    known = {e['id'] for e in data['evidence']}
    def refs(value, path):
        ids = c.array(value, path, True)
        for eid in ids:
            if isinstance(eid, str) and eid not in known:
                c.error(path, 'unknown evidence ID: ' + eid)
    for i, chapter in enumerate(c.array(chapters, 'dossier')):
        path = f'dossier[{i}]'
        keys = ('group','title','takeaway','columns','rows','reasoning','counterpoint','implication','chart')
        if isinstance(chapter, dict) and 'layout' in chapter:
            keys += ('layout',)
        if not c.obj(chapter, path, keys):
            continue
        if 'layout' in chapter:
            c.choice(chapter['layout'], path+'.layout', ('matrix','chain','filters','options'))
        c.choice(chapter.get('group'), path+'.group', ('context','demand','options','delivery'))
        for key in ('title','takeaway','reasoning','counterpoint','implication'):
            c.text(chapter.get(key), path+'.'+key)
        cols = c.array(chapter.get('columns'), path+'.columns', True)
        if not 2 <= len(cols) <= 5:
            c.error(path, 'use 2–5 columns')
        for j, row in enumerate(c.array(chapter.get('rows'), path+'.rows')):
            rp = f'{path}.rows[{j}]'
            if not c.obj(row, rp, ('cells','evidence_ids')):
                continue
            cells = c.array(row.get('cells'), rp+'.cells', True)
            if len(cells) != len(cols):
                c.error(rp, 'cell count must match columns')
            refs(row.get('evidence_ids'), rp+'.evidence_ids')
        chart = chapter.get('chart')
        if chart is not None and c.obj(chart, path+'.chart', ('title','unit','maximum','basis','items')):
            for key in ('title','unit','basis'):
                c.text(chart.get(key), path+'.chart.'+key)
            c.number(chart.get('maximum'), path+'.chart.maximum', .000001)
            for j, item in enumerate(c.array(chart.get('items'), path+'.chart.items')):
                ip=f'{path}.chart.items[{j}]'
                if c.obj(item, ip, ('label','value','evidence_ids')):
                    c.text(item.get('label'), ip+'.label')
                    maximum = chart.get('maximum')
                    c.number(item.get('value'), ip+'.value', 0, maximum if isinstance(maximum,(int,float)) else None)
                    refs(item.get('evidence_ids'), ip+'.evidence_ids')
                    if not item.get('evidence_ids'):
                        c.error(ip, 'numerical charts require evidence, including explicit assumptions')


def dossier_html(chapters, section, cite, group, zh):
    def e(v): return escape(str(v), quote=True)
    body=''
    for chapter in chapters or []:
        if chapter['group'] != group:
            continue
        body += section('', chapter['title'], chapter['takeaway'])
        layout = chapter.get('layout', 'matrix')
        body += '<article class="research-chapter layout-'+layout+'" data-diagram="research-'+group+'">'
        chart=chapter['chart']
        if chart:
            body += '<figure class="evidence-chart"><h3>'+e(chart['title'])+'</h3>'
            for item in chart['items']:
                width=100*item['value']/chart['maximum']
                body += '<div class="evidence-bar"><span>'+e(item['label'])+'</span><div class="bar-track"><i style="width:'+str(width)+'%"></i></div><b>'+e(f"{item['value']:g} {chart['unit']}")+'</b>'+cite(item['evidence_ids'])+'</div>'
            body += '<figcaption>'+e(chart['basis'])+'</figcaption></figure>'
        body += '<div class="chapter-rows">'
        for row in chapter['rows']:
            body += '<div class="chapter-row" style="--cols:'+str(len(chapter['columns']))+'">'
            for i,(label,value) in enumerate(zip(chapter['columns'],row['cells'])):
                body += '<div><small>'+e(label)+'</small><p>'+e(value)+'</p>'+(cite(row['evidence_ids']) if i==0 else '')+'</div>'
            body += '</div>'
        body += '</div><div class="reasoning-note">'
        for label,key in [('推理' if zh else 'INTERPRETATION','reasoning'),('反面解释 / 边界' if zh else 'COUNTERCASE / BOUNDARY','counterpoint'),('对决策的影响' if zh else 'DECISION IMPLICATION','implication')]:
            body += '<div><small>'+label+'</small><p>'+e(chapter[key])+'</p></div>'
        body += '</div></article>'
    return body


def append_dossier(report, chapters, links):
    for chapter in chapters or []:
        report.heading(chapter['title'])
        report.para(chapter['takeaway'])
        for row in chapter['rows']:
            report.para(' · '.join(f'{label}: {value}' for label,value in zip(chapter['columns'],row['cells'])), links(row['evidence_ids']))
        chart=chapter['chart']
        if chart:
            report.para(chart['title']+' — '+chart['basis'])
            for item in chart['items']:
                report.para(f"{item['label']}: {item['value']:g} {chart['unit']}", links(item['evidence_ids']))
        for key in ('reasoning','counterpoint','implication'):
            report.para(chapter[key])


DOSSIER_CSS = '''
.document-panel{padding:22px;background:white;border:1px solid #dbe4ef;border-radius:12px;margin-top:24px}.panel-title{font-size:16px;margin-bottom:18px}.panel-title .icon{margin-right:8px}.contents{margin:15px 0 25px;border-top:2px solid #25496f;border-bottom:1px solid #ced8e4;padding:18px 0}.contents>strong{font-size:11px;letter-spacing:1.4px}.contents>div{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px 24px;margin:14px 0}.contents a{font-size:12px;text-decoration:none;color:#334f72}.contents a span{color:#8797ad;margin-right:5px}.contents p{font-size:11px;color:#718298}.section-head{scroll-margin-top:20px}.research-chapter{background:white;border:1px solid #dbe4ef;border-radius:12px;overflow:hidden}.chapter-row{display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));border-bottom:1px solid #e1e7ef}.chapter-row:nth-child(even){background:#f7f9fc}.chapter-row>div{padding:17px;border-right:1px solid #e7ecf3}.chapter-row>div:first-child{border-left:3px solid #5c83b2}.chapter-row small,.reasoning-note small{font-size:10px;letter-spacing:.5px;color:#6f839e}.chapter-row p{font-size:13px;line-height:1.65}.chapter-row>div:first-child p{font-weight:650;color:#29476e}.reasoning-note{padding:16px 20px;background:#eef3f9;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px}.reasoning-note p{font-size:12px;line-height:1.7}.reasoning-note>div:last-child{border-left:3px solid #b5814c;padding-left:15px}.evidence-chart{padding:22px;border-bottom:1px solid #dbe4ef}.evidence-bar{display:grid;grid-template-columns:155px 1fr 80px 40px;align-items:center;gap:12px;margin:18px 0;font-size:12px}.bar-track{height:17px;background:#edf1f6;border-radius:3px;overflow:hidden}.bar-track i{display:block;height:100%;background:#4778aa;min-width:1px}.evidence-bar b{text-align:right}.appendix{background:white;padding:28px;border:1px solid #dbe4ef;overflow-wrap:anywhere}.appendix table{width:100%;table-layout:fixed;border-collapse:collapse}.appendix td,.appendix th{overflow-wrap:anywhere;font-size:11px;padding:9px;border-bottom:1px solid #e3e8ef}.report-end{padding:22px;text-align:center;border-top:2px solid #375c88;font-size:12px}.product-image img{height:auto;max-height:none;object-fit:contain}.product-symbol{height:74px}.product-symbol .icon{width:42px;height:42px}
.layout-chain .chapter-rows,.layout-filters .chapter-rows,.layout-options .chapter-rows{padding:20px;display:grid;gap:18px}.layout-chain .chapter-row,.layout-filters .chapter-row,.layout-options .chapter-row{border:1px solid #dbe4ef;border-radius:9px;position:relative}.layout-chain .chapter-row{gap:22px;border:0;background:white}.layout-chain .chapter-row>div{background:#f2f6fb;border:1px solid #e1e7ef;border-radius:8px;position:relative}.layout-chain .chapter-row>div:not(:last-child):after{content:'→';position:absolute;right:-21px;top:45%;font-size:20px;color:#6c8caf}.layout-chain .chapter-row>div:last-child{background:#edf6f1;border-color:#cbded4}.layout-filters .chapter-row{grid-template-columns:190px 1fr 1fr;margin-left:24px}.layout-filters .chapter-row:not(:last-child):after{content:'↓';position:absolute;left:-25px;bottom:-24px;color:#5b7ea8;font-size:23px}.layout-filters .chapter-row>div:first-child{background:#eaf0f8;border-left:4px solid #4d74a3}.layout-options .chapter-row{grid-template-columns:.8fr 1fr 1fr 1.1fr}.layout-options .chapter-row>div:first-child{background:#243f63;border:0}.layout-options .chapter-row>div:first-child p,.layout-options .chapter-row>div:first-child small,.layout-options .chapter-row>div:first-child a{color:#fff}.layout-options .chapter-row>div:last-child{background:#fff6e8;border-left:3px solid #b58c50}
@media(max-width:700px){.contents>div{grid-template-columns:1fr 1fr}.chapter-row{grid-template-columns:1fr}.chapter-row>div{padding:12px 16px}.reasoning-note{grid-template-columns:1fr;gap:12px}.evidence-bar{grid-template-columns:1fr 70px 35px;gap:8px}.evidence-bar>span{grid-column:1/-1}.appendix{padding:14px}.appendix table{display:block;overflow:auto;table-layout:auto}.appendix td{min-width:130px}}
@media(max-width:700px){.layout-chain .chapter-row,.layout-filters .chapter-row,.layout-options .chapter-row{grid-template-columns:1fr}.layout-chain .chapter-row>div:not(:last-child):after{content:'↓';top:auto;bottom:-25px;right:50%}.layout-filters .chapter-rows,.layout-options .chapter-rows,.layout-chain .chapter-rows{padding:13px}.layout-filters .chapter-row{margin-left:14px}}
@media print{@page{size:A4;margin:14mm}body{background:white;color:#172b45;font-size:10pt}main{max-width:none;padding:0}.contents{break-after:page}.contents>div{grid-template-columns:1fr 1fr}.section-head{break-after:avoid;margin-top:20px}.research-chapter,.appendix,.position-map,.economics-board,.thesis-grid article{break-inside:auto;overflow:visible}.chapter-row,.reasoning-note>div,.segment-lane,.position-row,.execution-flow li,.product-card,.evidence-chart{break-inside:avoid}.chapter-row p,.depth-cell p{font-size:9pt}.reasoning-note{grid-template-columns:1fr}.diagram-scroll,.depth-scroll,.price-chart,.model-chart{overflow:visible}.analysis-svg,.economics-main svg,.price-chart svg[role],.model-chart svg{min-width:0!important;width:100%}.sensitivity{min-width:0;font-size:8pt}.appendix table{display:table;table-layout:fixed}.appendix td{min-width:0}.channel-grid,.execution-flow,.competitor-gallery{grid-template-columns:1fr 1fr}details{display:block!important}summary{list-style:none}.evidence-bar,.viable,.over,.loss,.bar-track,.chapter-row,.reasoning-note{-webkit-print-color-adjust:exact;print-color-adjust:exact}a{text-decoration:underline;color:#29496e}.report-end{break-before:avoid}}
'''
