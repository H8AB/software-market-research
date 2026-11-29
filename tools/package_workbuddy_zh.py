#!/usr/bin/env python3
"""Build the Chinese marketplace edition without forking the tested runtime."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = 'h8ab-software-market-research-zh'


def validate_marketplace_examples(entry):
    """WorkBuddy requires matching localized prompt lists before accepting a ZIP."""
    header = entry.split('---', 2)[1]
    counts = []
    for language in ('zh', 'en'):
        section = re.search(r'(?m)^examples_' + language + r':\s*\n((?:[ \t]+[^\n]*\n)+)', header)
        counts.append(len(re.findall(r'(?m)^\s+-\s+\S', section.group(1))) if section else 0)
    if not counts[0] or counts[0] != counts[1]:
        raise ValueError('WorkBuddy requires nonempty examples_zh and examples_en lists of equal length')


def build(out=None):
    out = Path(out or ROOT/'dist')
    out.mkdir(parents=True, exist_ok=True)
    skill = ROOT/'skills/software-market-research'
    version = json.loads((skill/'assets/version.json').read_text(encoding='utf-8'))['version']
    payload = {}
    for path in sorted(skill.rglob('*')):
        if not path.is_file() or '__pycache__' in path.parts or path.suffix == '.pyc':
            continue
        if path.is_symlink():
            raise ValueError('Symlinks are not permitted in marketplace packages')
        relative = path.relative_to(skill).as_posix()
        if len(Path(relative).parts) > 2:
            raise ValueError('Marketplace package exceeds supported directory depth')
        raw=path.read_bytes()
        if path.suffix in ('.md','.json','.yaml','.yml','.py','.txt') or path.name=='LICENSE':
            raw=raw.replace(b'\r\n',b'\n')
        payload[relative]=raw
    overlay=ROOT/'platforms/workbuddy-zh'
    entry=(overlay/'SKILL.md').read_text(encoding='utf-8')
    if f'name: {NAME}' not in entry or f'version: "{version}"' not in entry:
        raise ValueError('Chinese package identity/version is out of sync')
    validate_marketplace_examples(entry)
    payload['SKILL.md']=entry.encode('utf-8')
    payload['references/start-here.zh-CN.md']=(overlay/'start-here.zh-CN.md').read_bytes().replace(b'\r\n',b'\n')
    payload['agents/openai.yaml']=(
        'interface:\n  display_name: "软件市场决策分析"\n'
        '  short_description: "用公开资料判断软件值不值得做，生成图表决策报告"\n'
        f'  default_prompt: "使用 ${NAME} 调研这个软件市场，输出中文图表报告，说明是否值得做和怎样切入。"\n'
    ).encode('utf-8')
    for reference in re.findall(r'@((?:references|scripts)/[\w./-]+)',entry):
        if reference not in payload:
            raise ValueError('Missing referenced file: '+reference)
    target=out/f'software-market-research-{version}-workbuddy-zh.zip'
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as archive:
        for relative,raw in sorted(payload.items()):
            info=zipfile.ZipInfo(NAME+'/'+relative,(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644<<16
            archive.writestr(info,raw)
    manifest=dict(name=NAME,display_name='软件市场决策分析',version=version,package=target.name,
                  sha256=hashlib.sha256(target.read_bytes()).hexdigest(),bytes=target.stat().st_size)
    (out/'workbuddy-zh-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return target


if __name__=='__main__':
    print(build())
