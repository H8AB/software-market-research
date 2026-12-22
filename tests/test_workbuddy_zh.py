from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import package_workbuddy_zh
import package_skill

PORTABLE = 'software-market-research-zh'
REGISTERED = 'example-' + PORTABLE


def registration_file(root, **changes):
    record = dict(platform='WorkBuddy', name=REGISTERED, skill_id='fixture-listing-id',
                  management_url='https://example.org/private-console', version='0.1.0')
    path = root / 'registration.json'
    path.write_text(json.dumps(dict(record, **changes)), encoding='utf-8')
    return path


class ChineseMarketplaceTests(unittest.TestCase):
    def test_portable_review_metadata_is_separate_from_registered_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = package_workbuddy_zh.build(tmp, share=True)
            metadata = json.loads((Path(tmp) / package_workbuddy_zh.MANIFEST).read_bytes())
            name = metadata['name']
            self.assertEqual(name, 'software-market-research-zh')
            with zipfile.ZipFile(path) as bundle:
                self.assertTrue(all(k.startswith(name + '/') for k in bundle.namelist()))
                for filename in ('SKILL.md', 'agents/openai.yaml', 'references/start-here.zh-CN.md'):
                    text = bundle.read(name + '/' + filename).decode()
                    self.assertNotIn(REGISTERED, text)
                    self.assertNotIn('/Users/', text)
                self.assertIn('name: ' + name + '\n', bundle.read(name + '/SKILL.md').decode())
                self.assertIn('$' + name, bundle.read(name + '/agents/openai.yaml').decode())

    def test_private_upgrade_preserves_only_the_registered_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            record = registration_file(root)
            original = record.read_bytes()
            private = package_workbuddy_zh.build(root / 'upgrade', registration=record)
            portable = package_workbuddy_zh.build(root / 'public')
            explicit = package_workbuddy_zh.build(root / 'share', share=True)
            self.assertEqual(portable.read_bytes(), explicit.read_bytes())
            self.assertEqual(record.read_bytes(), original)
            self.assertNotEqual(private.name, portable.name)
            self.assertTrue(private.name.endswith('-workbuddy-zh-upgrade.zip'))
            self.assertTrue(portable.name.endswith('-workbuddy-zh-share.zip'))
            for target, name in [(portable, PORTABLE), (private, REGISTERED)]:
                purpose = 'upgrade' if name == REGISTERED else 'share'
                raw = (target.parent / f'workbuddy-zh-{purpose}-manifest.json').read_bytes()
                manifest = json.loads(raw)
                self.assertEqual(manifest['purpose'], purpose)
                self.assertEqual(manifest['package'], target.name)
                self.assertEqual(manifest['name'], name)
                self.assertEqual(manifest['sha256'], hashlib.sha256(target.read_bytes()).hexdigest())
                self.assertEqual(manifest['bytes'], target.stat().st_size)
                self.assertNotEqual(manifest['version'], '0.1.0')
                with zipfile.ZipFile(target) as bundle:
                    self.assertTrue(all(n.startswith(name + '/') for n in bundle.namelist()))
                    self.assertIn(f'name: {name}\n', bundle.read(name + '/SKILL.md').decode())
                    self.assertIn('$' + name, bundle.read(name + '/agents/openai.yaml').decode())
                    contents = raw + b''.join(bundle.read(n) for n in bundle.namelist())
                    self.assertNotIn(b'fixture-listing-id', contents)
                    self.assertNotIn(b'private-console', contents)
                    self.assertNotIn(str(record).encode(), contents)
                    if name == PORTABLE:
                        self.assertNotIn(REGISTERED.encode(), contents)
            with zipfile.ZipFile(private) as a, zipfile.ZipFile(portable) as b:
                def normalize(z):
                    return {n.split('/', 1)[1]: z.read(n).replace(REGISTERED.encode(), PORTABLE.encode())
                            for n in z.namelist()}
                self.assertEqual(normalize(a), normalize(b))

    def test_private_build_fails_closed_and_keeps_existing_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            out = root / 'upgrade'
            for changes in [dict(name=PORTABLE), dict(name='../' + REGISTERED), dict(platform='Other'),
                            dict(skill_id=''), dict(name=None), dict(name='bad\n' + REGISTERED)]:
                with self.subTest(changes=changes), self.assertRaises(ValueError):
                    package_workbuddy_zh.build(out, registration=registration_file(root, **changes))
            with self.assertRaises(ValueError):
                package_workbuddy_zh.build(out, registration=root / 'missing.json')
            ambiguous = registration_file(root)
            ambiguous.write_bytes(b'{"name": "ambiguous",' + ambiguous.read_bytes()[1:])
            with self.assertRaises(ValueError):
                package_workbuddy_zh.build(out, registration=ambiguous)
            self.assertFalse(out.exists())
            record = registration_file(root)
            for kwargs in [dict(share=True, out=out), {}, dict(out=ROOT / 'dist' / 'share')]:
                with self.assertRaises(ValueError):
                    package_workbuddy_zh.build(registration=record, **kwargs)
            with self.assertRaisesRegex(ValueError, 'outside the checkout'):
                package_workbuddy_zh.build(out, registration=ROOT / 'README.md')
            private = package_workbuddy_zh.build(out, registration=record)
            public = package_workbuddy_zh.build(root / 'public')
            before = [p.read_bytes() for p in (private, public)]
            with self.assertRaises(ValueError):
                package_workbuddy_zh.build(out, share=True)
            with self.assertRaises(ValueError):
                package_workbuddy_zh.build(public.parent, registration=record)
            self.assertEqual(before, [p.read_bytes() for p in (private, public)])

    def test_public_tree_and_packages_exclude_administrative_records(self):
        record = 'platforms/workbuddy-zh/submission.json'
        self.assertFalse((ROOT / record).exists())
        self.assertFalse((ROOT / record).is_symlink())
        if (ROOT / '.git').exists():
            tracked = subprocess.run(['git', 'ls-files', '--cached', '--', record],
                                     cwd=ROOT, check=True, capture_output=True)
            self.assertEqual(tracked.stdout, b'', 'The registration is still tracked in Git')
        for f in ('README.md', 'README.zh-CN.md', 'docs/INSTALL.md'):
            self.assertNotIn('submission.json', (ROOT / f).read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / 'skills/software-market-research'
            shutil.copytree(package_skill.SKILL, skill)
            shutil.copytree(ROOT / 'platforms/workbuddy-zh', root / 'platforms/workbuddy-zh')
            for f in ['.hidden', 'assets/submission.json', 'references/private-notes.md',
                      'scripts/extra.py', 'assets/workbuddy-zh-manifest.json']:
                (skill / f).write_text('private-fixture', encoding='utf-8')
            with patch.object(package_skill, 'SKILL', skill), patch.object(package_workbuddy_zh, 'ROOT', root):
                packages = package_skill.build(root / 'dist')
                default = package_workbuddy_zh.build()
                self.assertEqual(default.parent, root / 'dist/share')
                for path in packages + [default]:
                    with zipfile.ZipFile(path) as z:
                        for n in z.namelist():
                            self.assertNotIn(b'private-fixture', z.read(n))
                (skill / 'scripts/research.py').unlink()
                with self.assertRaisesRegex(ValueError, 'regular skill file'):
                    package_skill.build(root / 'missing')
                with self.assertRaisesRegex(ValueError, 'regular skill file'):
                    package_workbuddy_zh.build(root / 'missing')

    def test_legacy_outputs_block_default_without_overwriting(self):
        for old_name in ['software-market-research-0.6.1-workbuddy-zh.zip',
                         'workbuddy-zh-manifest.json', 'share/old-workbuddy-zh.zip',
                         'renamed.zip', 'share/archive/old.zip', 'share/renamed.JSON']:
            with self.subTest(file=old_name), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                shutil.copytree(package_skill.SKILL, root / 'skills/software-market-research')
                shutil.copytree(ROOT / 'platforms/workbuddy-zh', root / 'platforms/workbuddy-zh')
                old = root / 'dist' / old_name
                old.parent.mkdir(parents=True)
                old.write_bytes(b'original')
                with patch.object(package_workbuddy_zh, 'ROOT', root):
                    for kwargs in ({}, {'share': True}, {'check': True}):
                        with self.assertRaisesRegex(ValueError, 'Legacy or conflicting'):
                            package_workbuddy_zh.build(**kwargs)
                    self.assertFalse((root / 'dist/share'/package_workbuddy_zh.MANIFEST).exists())
                    out = root / 'runs/portable'
                    target = package_workbuddy_zh.build(out, share=True)
                    self.assertEqual(target, package_workbuddy_zh.build(out, check=True))
                    self.assertEqual(old.read_bytes(), b'original')

    def test_extra_archives_block_both_checks_without_changing_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            record = registration_file(root)
            private = package_workbuddy_zh.build(root / 'upgrade', registration=record)
            portable = package_workbuddy_zh.build(root / 'portable')
            for package, options in [(private, {'registration': record}), (portable, {'share': True})]:
                other = package.parent / 'backup.zip'
                other.write_bytes(private.read_bytes())
                before = {p.name: p.read_bytes() for p in package.parent.iterdir()}
                with self.assertRaisesRegex(ValueError, 'Legacy or conflicting'):
                    package_workbuddy_zh.build(package.parent, check=True, **options)
                self.assertEqual(before, {p.name: p.read_bytes() for p in package.parent.iterdir()})

    def test_renamed_registered_archive_cannot_impersonate_companion(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            out = root / 'public'
            standard, _ = package_skill.build(out)
            portable = package_workbuddy_zh.build(out)
            self.assertEqual(portable, package_workbuddy_zh.build(out, check=True))
            private = package_workbuddy_zh.build(root / 'private', registration=registration_file(root))
            Path(standard).write_bytes(private.read_bytes())
            with self.assertRaisesRegex(ValueError, 'Legacy or conflicting'):
                package_workbuddy_zh.build(out, check=True)
            self.assertEqual(Path(standard).read_bytes(), private.read_bytes())

    def test_check_rejects_wrong_purpose_and_changed_or_missing_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            record = registration_file(root)
            for purpose, options in [('share', {'share': True}), ('upgrade', {'registration': record})]:
                out = root / purpose
                with self.assertRaises(ValueError):
                    package_workbuddy_zh.build(out, check=True, **options)
                self.assertFalse(out.exists())
                target = package_workbuddy_zh.build(out, **options)
                self.assertEqual(target, package_workbuddy_zh.build(out, check=True, **options))
                manifest = out / f'workbuddy-zh-{purpose}-manifest.json'
                data = manifest.read_bytes()
                manifest.write_bytes(data.replace(f'"purpose": "{purpose}"'.encode(), b'"purpose": "other"'))
                with self.assertRaises(ValueError):
                    package_workbuddy_zh.build(out, check=True, **options)
                manifest.write_bytes(data)
                target.write_bytes(b'unexpected bytes')
                for check in (True, False):
                    with self.assertRaises(ValueError):
                        package_workbuddy_zh.build(out, check=check, **options)
                self.assertEqual(target.read_bytes(), b'unexpected bytes')
                self.assertEqual(manifest.read_bytes(), data)

    def test_guide_links_in_source_and_installed_bundle(self):
        guide = ROOT / 'platforms/workbuddy-zh/start-here.zh-CN.md'
        text = guide.read_text(encoding='utf-8')
        self.assertIn('英国市场', text)
        self.assertIn('report.zh-CN.html', text)
        for rel in re.findall(r'\]\(([^)]+)\)', text):
            self.assertTrue((guide.parent / rel).is_file(), rel)
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(package_workbuddy_zh.build(tmp)) as archive:
                doc = PORTABLE + '/references/start-here.zh-CN.md'
                installed = archive.read(doc).decode()
                self.assertIn('英国市场', installed)
                self.assertNotIn('../../', installed)
                self.assertIn('](evidence-contract.md)', installed)
                for rel in re.findall(r'\]\(([^)]+)\)', installed):
                    self.assertIn(PORTABLE + '/references/' + rel, archive.namelist())

    def test_mismatched_marketplace_examples_are_rejected_before_upload(self):
        entry = '---\nexamples_zh:\n  - First\n  - Second\nexamples_en:\n  - First\n---\n'
        with self.assertRaisesRegex(ValueError, 'equal length'):
            package_workbuddy_zh.validate_marketplace_examples(entry)

    def test_marketplace_package_is_portable_and_uses_the_tested_runtime(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive=package_workbuddy_zh.build(tmp)
            with zipfile.ZipFile(archive) as bundle:
                prefix=package_workbuddy_zh.NAME+'/'
                self.assertTrue(all(name.startswith(prefix) and len(Path(name).parts)<=3 for name in bundle.namelist()))
                entry=bundle.read(prefix+'SKILL.md').decode('utf-8')
                header=entry.split('---',2)[1]
                for key in ['name','display_name','display_name_en','description','description_zh','description_en','version','author']:
                    self.assertRegex(header,r'(?m)^'+key+r':\s*\S')
                for reference in re.findall(r'@((?:references|scripts)/[\w./-]+)',entry):
                    self.assertIn(prefix+reference,bundle.namelist())
                for module in (ROOT/'skills/software-market-research/scripts').glob('*.py'):
                    self.assertEqual(bundle.read(prefix+'scripts/'+module.name),module.read_bytes().replace(b'\r\n',b'\n'))
                self.assertNotIn('/Users/',entry)
                bundle.extractall(Path(tmp)/'extracted')
            skill=Path(tmp)/'extracted'/package_workbuddy_zh.NAME
            run=Path(tmp)/'sample'
            result=subprocess.run([sys.executable,str(skill/'scripts/research.py'),'render',str(ROOT/'examples/uptime-scan.zh-CN.json'),'--out',str(run)],capture_output=True,text=True,encoding='utf-8')
            self.assertEqual(result.returncode,0,result.stderr+result.stdout)
            page=(run/'report.html').read_text(encoding='utf-8')
            self.assertIn('报告结束',page)
            self.assertIn('data-diagram="delivery-trajectory"',page)
