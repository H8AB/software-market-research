from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import package_workbuddy_zh


class ChineseMarketplaceTests(unittest.TestCase):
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
