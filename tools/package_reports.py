#!/usr/bin/env python3
"""Build the complete offline example bundle and stable latest-release HTML assets."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

if __package__:
    from .build_examples import INPUTS, check_current
else:
    from build_examples import INPUTS, check_current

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
    # Verify the entire current set before writing any assets. The renderer
    # version is not a key for selecting the research snapshot.
    current, as_of = check_current(ROOT / 'examples')
    version=json.loads((ROOT/'skills/software-market-research/assets/version.json').read_text(encoding='utf-8'))['version']
    payload={}
    for lang, source in INPUTS.items():
        html = current[f'report.{lang}.html']
        if b'END OF REPORT' not in html and '报告结束'.encode() not in html:
            raise ValueError('Report end marker missing')
        if b'<details' in html:
            raise ValueError('Report contains hidden disclosure content')
        payload[f'report.{lang}.html']=html
        payload[f'research.{lang}.json']=(ROOT/'examples'/source).read_bytes()
        data = json.loads(payload[f'research.{lang}.json'])
        add_images(payload, data)
        for name in (f'report.{lang}.md', f'evidence.{lang}.csv'):
            payload[name] = current[name]
    payload['index.html']=b'<!doctype html><html lang="en"><meta charset="utf-8"><title>Complete market research reports</title><h1>Complete offline reports</h1><p><a href="report.en.html">English report</a> | <a href="report.zh-CN.html">Chinese report</a></p><p>All charts, images, analysis and source records are included in each HTML. Open in a browser. Research JSON, original referenced images, Markdown and CSV are included for audit and reuse. See README.txt to regenerate a report.</p></html>'
    payload['README.txt']=(
        'Software Market Research ' + version + ' | Research as of ' + as_of + '\n\n'
        'Open index.html, report.en.html or report.zh-CN.html in a browser.\n'
        'The reports are self-contained: no internet connection or JavaScript is required.\n'
        'Source links need internet only when you choose to follow them.\n\n'
        'Research JSON and visual-assets/ preserve the inputs needed to regenerate either report.\n'
        'Use Python 3.9+ with the matching Software Market Research skill.\n'
        'Replace /path/to/skill with the local skill directory.\n'
        'python /path/to/skill/scripts/research.py render research.en.json --out regenerated-en\n'
        'python /path/to/skill/scripts/research.py render research.zh-CN.json --out regenerated-zh\n\n'
        'manifest.json lists the SHA-256 digest of every payload file.\n'
        'Third-party screenshots and trademarks retain their original rights; attribution is in the research JSON.\n'
    ).encode('utf-8')
    manifest={name:hashlib.sha256(raw).hexdigest() for name,raw in payload.items()}
    payload['manifest.json']=(json.dumps({'version':version,'as_of':as_of,'algorithm':'sha256','files':manifest},indent=2)+'\n').encode()
    out.mkdir(parents=True,exist_ok=True)
    for lang in INPUTS:
        name = f'report.{lang}.html'
        (out/name).write_bytes(payload[name])
    target=out/'market-research-reports.zip'
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as archive:
        for name,raw in sorted(payload.items()):
            entry=zipfile.ZipInfo('market-research-reports/'+name,(2026,1,1,0,0,0));entry.compress_type=zipfile.ZIP_DEFLATED;entry.external_attr=0o100644<<16
            archive.writestr(entry,raw)
    return target

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT / 'dist')
    print(build(parser.parse_args().out))
