#!/usr/bin/env python3
"""Build the Chinese marketplace edition without forking the tested runtime."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile

if __package__:
    from .package_skill import skill_files
else:
    from package_skill import skill_files

ROOT = Path(__file__).resolve().parents[1]
NAME = 'software-market-research-zh'
MANIFEST = 'workbuddy-zh-share-manifest.json'
UPGRADE_MANIFEST = 'workbuddy-zh-upgrade-manifest.json'


def validate_marketplace_examples(entry):
    """WorkBuddy requires matching localized prompt lists before accepting a ZIP."""
    header = entry.split('---', 2)[1]
    counts = []
    for language in ('zh', 'en'):
        section = re.search(r'(?m)^examples_' + language + r':\s*\n((?:[ \t]+[^\n]*\n)+)', header)
        counts.append(len(re.findall(r'(?m)^\s+-\s+\S', section.group(1))) if section else 0)
    if not counts[0] or counts[0] != counts[1]:
        raise ValueError('WorkBuddy requires nonempty examples_zh and examples_en lists of equal length')


def registered_name(registration):
    """Accept the original listing record, never copy its administrative fields."""
    def unique_fields(pairs):
        fields = dict(pairs)
        if len(fields) != len(pairs):
            raise ValueError('Ambiguous registration')
        return fields

    path = Path(registration)
    if path.is_symlink() or path.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError('Keep the registration file outside the checkout')
    try:
        record = json.loads(path.read_bytes(), object_pairs_hook=unique_fields)
    except (OSError, ValueError):
        raise ValueError('Cannot read the external registration JSON') from None
    if not isinstance(record, dict) or str(record.get('platform')).lower() != 'workbuddy':
        raise ValueError('Expected a WorkBuddy registration')
    name = record.get('name')
    skill_id = record.get('skill_id')
    if (not isinstance(skill_id, str) or not skill_id.strip()
            or not isinstance(name, str) or len(name) > 64
            or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*-' + re.escape(NAME), name)):
        raise ValueError('Expected an existing skill ID and registered Chinese skill name')
    return name


def companion_package(path, version):
    """Recognize the other public ZIPs built by this project without extracting them."""
    prefix = f'software-market-research-{version}-'
    if path.name in (prefix + 'standard.zip', prefix + 'workbuddy.zip'):
        folder, marker = 'software-market-research/', 'SKILL.md'
    elif path.name == 'market-research-reports.zip':
        folder, marker = 'market-research-reports/', 'manifest.json'
    else:
        return False
    try:
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()
            return (folder + marker in names and
                    all(n.startswith(folder) and '..' not in n.split('/') and '\\' not in n for n in names))
    except (OSError, zipfile.BadZipFile):
        return False


def check_destination(out, target, manifest, private, check, version):
    """A legacy dist must never look like the result of a fresh portable build."""
    dist = ROOT / 'dist'
    if out.is_symlink() or (out.exists() and not out.is_dir()):
        raise ValueError('Choose a regular output directory')
    if private:
        if out.resolve().is_relative_to(ROOT.resolve()):
            raise ValueError('Private upgrades require an output directory outside the checkout')
        if not check and out.exists() and any(out.iterdir()):
            raise ValueError('Use an empty private output directory')
    out = out.absolute()
    expected = {target.absolute(), manifest.absolute()}
    directories = [out]
    if not private and out.resolve().is_relative_to(dist.resolve()) and out.resolve() != dist.resolve():
        if dist.is_symlink():
            raise ValueError('Choose a regular output directory')
        if out.parent.resolve() != dist.resolve():
            raise ValueError('Use the dedicated dist/share directory or a separate output folder')
        directories.append(dist)
    for directory in directories:
        if not directory.exists():
            continue
        for item in directory.iterdir():
            if not item.is_symlink():
                if directory == dist and item == out and item.is_dir():
                    continue
                if item.is_file():
                    if item in expected:
                        continue
                    if not private and (item.name in ('report.en.html', 'report.zh-CN.html', 'SHA256SUMS.txt')
                                        or companion_package(item, version)):
                        continue
            # Never guess which archive to use based on a filename or its age.
            # Reject unexpected subdirectories without reading their contents.
            raise ValueError(
                'Legacy or conflicting files detected. No files changed. '
                'Do not upload an old ZIP. Use --share --out runs/portable in a fresh folder '
                'or --registration with a separate private --out for upgrades.')


def build(out=None, *, share=False, registration=None, check=False):
    # Never infer a private identity from the checkout, an account or the environment.
    if registration is not None:
        if share or out is None:
            raise ValueError('Private upgrades require a separate --out and cannot use --share')
        out = Path(out)
        name = registered_name(registration)
    else:
        name = NAME
        out = Path(out) if out else ROOT / 'dist' / 'share'
    skill = ROOT/'skills/software-market-research'
    version = json.loads((skill/'assets/version.json').read_text(encoding='utf-8'))['version']
    private = registration is not None
    purpose = 'upgrade' if private else 'share'
    target = out / f'software-market-research-{version}-workbuddy-zh-{purpose}.zip'
    manifest = out / (UPGRADE_MANIFEST if private else MANIFEST)
    check_destination(out, target, manifest, private, check, version)
    payload = {}
    for path in skill_files(skill):
        relative = path.relative_to(skill).as_posix()
        if len(Path(relative).parts) > 2:
            raise ValueError('Marketplace package exceeds supported directory depth')
        raw=path.read_bytes()
        if path.suffix in ('.md','.json','.yaml','.yml','.py','.txt') or path.name=='LICENSE':
            raw=raw.replace(b'\r\n',b'\n')
        payload[relative]=raw
    overlay=ROOT/'platforms/workbuddy-zh'
    if overlay.is_symlink() or any((overlay / f).is_symlink() for f in ('SKILL.md', 'start-here.zh-CN.md')):
        raise ValueError('Expected regular Chinese skill files')
    entry=(overlay/'SKILL.md').read_text(encoding='utf-8')
    header = entry.partition('---\n')[2].partition('\n---')[0].splitlines()
    if ([line for line in header if line.startswith('name:')] != [f'name: {NAME}']
            or [line for line in header if line.startswith('version:')] != [f'version: "{version}"']):
        raise ValueError('Chinese package identity/version is out of sync')
    entry = entry.replace(f'name: {NAME}\n', f'name: {name}\n', 1)
    validate_marketplace_examples(entry)
    payload['SKILL.md']=entry.encode('utf-8')
    guide = (overlay/'start-here.zh-CN.md').read_text(encoding='utf-8')
    # Repository-relative links cannot resolve inside an installed skill.
    guide = guide.partition('<!-- repository navigation -->')[0].rstrip()
    payload['references/start-here.zh-CN.md'] = (
        guide + '\n\n[研究与证据约定](evidence-contract.md)\n').encode('utf-8')
    payload['agents/openai.yaml']=(
        'interface:\n  display_name: "软件市场决策分析"\n'
        '  short_description: "用公开资料判断软件值不值得做，生成图表决策报告"\n'
        f'  default_prompt: "使用 ${name} 调研这个软件市场，输出中文图表报告，说明是否值得做和怎样切入。"\n'
    ).encode('utf-8')
    for reference in re.findall(r'@((?:references|scripts)/[\w./-]+)',entry):
        if reference not in payload:
            raise ValueError('Missing referenced file: '+reference)
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer,'w',zipfile.ZIP_DEFLATED) as archive:
        for relative,raw in sorted(payload.items()):
            info=zipfile.ZipInfo(name+'/'+relative,(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644<<16
            archive.writestr(info,raw)
    raw = buffer.getvalue()
    metadata = dict(purpose=purpose, name=name, display_name='软件市场决策分析',
                    version=version, package=target.name, sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw))
    record = (json.dumps(metadata, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    if check or target.exists() or manifest.exists():
        if (not target.is_file() or not manifest.is_file()
                or manifest.read_bytes() != record or target.read_bytes() != raw):
            raise ValueError('Missing, stale or mismatched ZIP and manifest. Use a fresh output directory.')
        return target
    out.mkdir(parents=True, exist_ok=True)
    for path, data in ((target, raw), (manifest, record)):
        with path.open('xb') as handle:
            handle.write(data)
    return target


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--check', action='store_true', help='Verify this exact ZIP and manifest without writing')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--share', action='store_true', help='Build the neutral portable package (default)')
    mode.add_argument('--registration', type=Path, help='External registration JSON for a private upgrade')
    args = parser.parse_args()
    try:
        target = build(args.out, share=args.share, registration=args.registration, check=args.check)
    except ValueError as error:
        parser.error(str(error))
    except OSError:
        parser.error('Cannot access the selected package files. Existing artifacts were not replaced.')
    import sys
    print('PRIVATE UPGRADE only' if args.registration else 'SHARE only. Never use this ZIP to update a listing.',
          file=sys.stderr)
    print(target)
