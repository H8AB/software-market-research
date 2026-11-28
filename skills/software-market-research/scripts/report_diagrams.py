"""Accessible analytical SVGs. Geometry never encodes invented scores."""
import html
import re
import textwrap


def e(value):
    return html.escape(str(value), quote=True)


def lines(value, width):
    value = str(value)
    if re.search(r'[\u4e00-\u9fff]', value):
        return [value[i:i + max(8, width // 2)] for i in range(0, len(value), max(8, width // 2))] or ['']
    return textwrap.wrap(value, width=width, break_long_words=False) or ['']


def text(x, y, value, width=34, size=14, color='#334155', weight='400', anchor='start'):
    chunks = lines(value, width)
    return '<text x="%s" y="%s" text-anchor="%s" fill="%s" font-size="%s" font-weight="%s">' % (x, y, anchor, color, size, weight) + ''.join(
        '<tspan x="%s" dy="%s">%s</tspan>' % (x, 0 if i == 0 else size * 1.45, e(chunk))
        for i, chunk in enumerate(chunks)) + '</text>'


COLORS = {'supported': ('#eef6f2', '#1c7756'), 'hypothesis': ('#fff7e8', '#956d21'), 'unknown': ('#f1f4f8', '#768395')}


def start(title, width, height, identity):
    return '<svg role="img" class="analysis-svg" data-diagram="%s" aria-labelledby="%s-title" viewBox="0 0 %s %s"><title id="%s-title">%s</title><defs><marker id="%s-arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#8493a4" stroke-width="1.3"/></marker></defs>' % (identity, identity, width, height, identity, e(title), identity)


def source_links(x, y, ids, claims, evidence, sources):
    sids = list(dict.fromkeys(evidence[eid]['source_id'] for cid in ids for eid in claims[cid]['evidence_ids']))
    return ''.join('<a href="%s" rel="noreferrer">%s</a>' % (e(sources[sid]['url']), text(x + i * 34, y, sid, size=11, color='#4266b2')) for i, sid in enumerate(sids))


def node(x, y, w, h, title, detail, state, ids, maps):
    fill, ink = COLORS.get(state, COLORS['unknown'])
    out = '<g><rect x="%s" y="%s" width="%s" height="%s" rx="12" fill="%s" stroke="#d9e2ed"/><rect x="%s" y="%s" width="4" height="%s" rx="2" fill="%s"/>' % (x, y, w, h, fill, x, y + 16, h - 32, ink)
    out += text(x + 17, y + 29, title, width=int(w / 8), size=15, color='#172c45', weight='600')
    title_rows = len(lines(title, int(w / 8)))
    out += text(x + 17, y + 34 + title_rows * 21, detail, width=int(w / 7.1), size=12, color='#617187')
    out += source_links(x + 17, y + h - 12, ids, *maps)
    return out + '</g>'


def mindmap(highlights, root_label, maps, zh=False):
    title = '机会思维图' if zh else 'Opportunity mind map'
    out = start(title, 1060, 510, 'opportunity-mindmap')
    positions = [(20, 24), (20, 290), (770, 12), (770, 178), (770, 344)]
    cx, cy, rw, rh = 386, 204, 285, 100
    for item, (x, y) in zip(highlights[:5], positions):
        center_y = y + 72
        if x < cx:
            path = 'M %s %s C %s %s %s %s %s %s' % (cx, cy + rh / 2, 325, cy + rh / 2, 330, center_y, x + 270, center_y)
        else:
            path = 'M %s %s C %s %s %s %s %s %s' % (cx + rw, cy + rh / 2, 725, cy + rh / 2, 710, center_y, x, center_y)
        out += '<path d="%s" fill="none" stroke="#b7c7dc" stroke-width="2"/>' % path
    out += '<rect x="%s" y="%s" width="%s" height="%s" rx="18" fill="#203f6b"/>' % (cx, cy, rw, rh)
    out += text(cx + rw / 2, cy + 39, root_label, width=28, size=17, color='white', weight='600', anchor='middle')
    claims, evidence, sources = maps
    for item, (x, y) in zip(highlights[:5], positions):
        state = claims[item['claim_ids'][0]]['status'] if item['claim_ids'] else 'unknown'
        out += node(x, y, 270, 144, item['title'], item['caption'], state, item['claim_ids'], maps)
    return out + '</svg>'


def reasoning_flow(highlights, conclusion, maps, zh=False):
    keys = ['demand', 'competition', 'distribution']
    selected = [next((h for h in highlights if h['dimension'] == key), None) for key in keys]
    selected = [item for item in selected if item]
    if not selected:
        return ''
    count = len(selected) + 1
    out = start('决策推理流程' if zh else 'Decision reasoning flow', count * 260, 190, 'decision-flow')
    claims, evidence, sources = maps
    for i, item in enumerate(selected):
        x = i * 260 + 8
        out += node(x, 18, 226, 150, item['title'], item['caption'], claims[item['claim_ids'][0]]['status'], item['claim_ids'], maps)
        out += '<path d="M %s 92 H %s" fill="none" stroke="#8493a4" stroke-width="1.8" marker-end="url(#decision-flow-arrow)"/>' % (x + 229, x + 247)
    x = len(selected) * 260 + 8
    out += '<rect x="%s" y="18" width="226" height="150" rx="12" fill="#203f6b"/>' % x
    out += text(x + 18, 53, '当前建议' if zh else 'RECOMMENDATION', size=11, color='#b9cef0')
    out += text(x + 18, 86, conclusion, width=22, size=18, color='white', weight='600')
    return out + '</svg>'


def comparison_matrix(comparison, maps, zh=False):
    columns, rows = comparison['columns'], comparison['rows']
    width, row_height = 1080, 86
    start_x, cell_w = 210, 850 / max(1, len(columns))
    height = 100 + row_height * len(rows)
    out = start('竞品证据矩阵' if zh else 'Competitor evidence matrix', width, height, 'competitor-matrix')
    out += text(14, 38, '方案 / 公开证据' if zh else 'ALTERNATIVE / EVIDENCE', size=11, color='#718097')
    for i, column in enumerate(columns):
        out += text(start_x + i * cell_w + 13, 33, column, width=int(cell_w / 8), size=12, color='#475e7e', weight='600')
    claims, evidence, sources = maps
    for r, row in enumerate(rows):
        y = 70 + r * row_height
        out += '<rect x="0" y="%s" width="%s" height="%s" rx="6" fill="%s"/>' % (y, width, row_height - 7, '#f3f6fb' if r % 2 == 0 else '#ffffff')
        out += text(14, y + 37, row['name'], width=23, size=14, weight='600')
        for i, cell in enumerate(row['cells']):
            x = start_x + i * cell_w + 14
            state = cell['state']
            color = {'observed': '#1c7756', 'limited': '#a27826', 'unknown': '#8491a3'}[state]
            out += '<circle cx="%s" cy="%s" r="4" fill="%s"/>' % (x, y + 25, color)
            out += text(x + 13, y + 29, cell['label'], width=int((cell_w - 24) / 7.5), size=12, color='#40526a')
            sids = list(dict.fromkeys(evidence[eid]['source_id'] for eid in cell['evidence_ids']))
            out += ''.join('<a href="%s">%s</a>' % (e(sources[sid]['url']), text(x + 13 + j * 32, y + 68, sid, size=10, color='#4266b2')) for j, sid in enumerate(sids))
    return out + '</svg>'

