#!/usr/bin/env python3
"""Build the complete offline example bundle and stable latest-release HTML assets."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT=Path(__file__).resolve().parents[1]

def add_images(payload, data):
    root = (ROOT / 'examples').resolve()
    visuals = data.get('visuals') or {}
    images = [visuals.get('hero_image')] + [c.get('image') for c in visuals.get('competitor_cards', [])]
    for image in images:
        if not image:
            continue
        relative = Path(image['path'])
        if relative.is_absolute() or '..' in relative.parts or '\\' in image['path']:
            raise ValueError('Image path must stay inside the research directory')
        source = (root / relative).resolve()
        source.relative_to(root)
        name = relative.as_posix()
        raw = source.read_bytes()
        if name in payload and payload[name] != raw:
            raise ValueError('Conflicting bundle image: ' + name)
        payload[name] = raw

def build(out=None):
    out=Path(out or ROOT/'dist')
    out.mkdir(parents=True,exist_ok=True)
    version=json.loads((ROOT/'skills/software-market-research/assets/version.json').read_text(encoding='utf-8'))['version']
    report=ROOT/'examples/uptime-report'
    payload={}
    for lang,source in [('en','uptime-scan.json'),('zh-CN','uptime-scan.zh-CN.json')]:
        html=(report/f'report-v{version}.{lang}.html').read_bytes()
        if b'END OF REPORT' not in html and '报告结束'.encode() not in html:
            raise ValueError('Report end marker missing')
        if b'<details' in html:
            raise ValueError('Report contains hidden disclosure content')
        payload[f'report.{lang}.html']=html
        payload[f'research.{lang}.json']=(ROOT/'examples'/source).read_bytes()
        add_images(payload, json.loads(payload[f'research.{lang}.json']))
        payload[f'report.{lang}.md']=(report/f'report.{lang}.md').read_bytes()
        payload[f'evidence.{lang}.csv']=(report/f'evidence.{lang}.csv').read_bytes()
        (out/f'report.{lang}.html').write_bytes(html)
    payload['index.html']=b'<!doctype html><html lang="en"><meta charset="utf-8"><title>Complete market research reports</title><h1>Complete offline reports</h1><p><a href="report.en.html">English report</a> | <a href="report.zh-CN.html">Chinese report</a></p><p>All charts, images, analysis and source records are included in each HTML. Open in a browser. Research JSON, original referenced images, Markdown and CSV are included for audit and reuse. See README.txt to regenerate a report.</p></html>'
    payload['README.txt']=(
        'Software Market Research ' + version + '\n\n'
        'Open index.html, report.en.html or report.zh-CN.html in a browser.\n'
        'The reports are self-contained: no internet connection or JavaScript is required.\n'
        'Source links need internet only when you choose to follow them.\n\n'
        'Research JSON and visual-assets/ preserve the inputs needed to regenerate either report.\n'
        'Use the matching version of the skill from https://github.com/H8AB/software-market-research\n'
        'and Python 3.9+; replace /path/to/skill with the installed skill directory:\n'
        'python /path/to/skill/scripts/research.py render research.en.json --out regenerated-en\n'
        'python /path/to/skill/scripts/research.py render research.zh-CN.json --out regenerated-zh\n\n'
        'manifest.json lists the SHA-256 digest of every payload file.\n'
        'Third-party screenshots and trademarks retain their original rights; attribution is in the research JSON.\n'
    ).encode('utf-8')
    manifest={name:hashlib.sha256(raw).hexdigest() for name,raw in payload.items()}
    payload['manifest.json']=(json.dumps({'version':version,'algorithm':'sha256','files':manifest},indent=2)+'\n').encode()
    target=out/'market-research-reports.zip'
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as archive:
        for name,raw in sorted(payload.items()):
            entry=zipfile.ZipInfo('market-research-reports/'+name,(2026,1,1,0,0,0));entry.compress_type=zipfile.ZIP_DEFLATED;entry.external_attr=0o100644<<16
            archive.writestr(entry,raw)
    return target

if __name__=='__main__':
    print(build())
