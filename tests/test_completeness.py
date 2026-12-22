import copy
import hashlib
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'skills/software-market-research/scripts'))
sys.path.insert(0,str(ROOT/'tools'))
import research
import package_reports

class Structure(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.anchors=[];self.media=[];self.disclosures=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and a.get('href','').startswith('#') and a['href']!='#':self.anchors.append(a['href'][1:])
        if tag=='img':self.media.append(a.get('src',''))
        if tag=='details':self.disclosures.append(a)

class CompletenessTests(unittest.TestCase):
    def setUp(self):self.data=research.load(ROOT/'examples/uptime-scan.json')
    def test_chapter_references_and_shapes_are_validated(self):
        for mutate in (lambda c:c['rows'][0].update(evidence_ids=['missing']),lambda c:c['rows'][0]['cells'].pop(),lambda c:c.update(columns=[])):
            data=copy.deepcopy(self.data);mutate(data['dossier'][0]);self.assertTrue(research.validate(data).errors)
    def test_chart_bounds_and_sources_are_validated(self):
        for field,value in [('value',float('nan')),('value',True),('value',101),('value',-1),('evidence_ids',[])]:
            data=copy.deepcopy(self.data);data['dossier'][2]['chart']['items'][0][field]=value
            self.assertTrue(research.validate(data).errors)
    def test_complete_offline_document_has_resolvable_navigation(self):
        with tempfile.TemporaryDirectory() as tmp:
            research.render(self.data,tmp,ROOT/'examples');html=(Path(tmp)/'report.html').read_text(encoding='utf-8')
            parser=Structure();parser.feed(html)
            self.assertEqual(parser.disclosures,[])
            self.assertEqual(len(parser.ids),len(set(parser.ids)))
            self.assertTrue(all(a in parser.ids for a in parser.anchors))
            self.assertTrue(all(x.startswith('data:image/') for x in parser.media))
            for record in self.data['evidence']+self.data['sources']+self.data['claims']:
                self.assertIn('['+record['id']+']',html)
            self.assertIn('END OF REPORT',html)
            for value in [self.data['brief']['buyer']] + self.data['brief']['constraints'] + self.data['brief']['assumptions']:
                self.assertIn(escape(value),html)
            for competitor in self.data['competitors']:
                for value in [competitor['positioning'],competitor['pricing']] + competitor['unknowns']:
                    self.assertIn(escape(value),html)
            for chapter in self.data['dossier']:
                self.assertIn(chapter['reasoning'],html.replace('&#x27;',"'"))
    def test_chapter_content_is_escaped_and_exported(self):
        self.data['dossier'][0]['rows'][0]['cells'][0]='<script>alert(1)</script>'
        with tempfile.TemporaryDirectory() as tmp:
            research.render(self.data,tmp,ROOT/'examples')
            html=(Path(tmp)/'report.html').read_text(encoding='utf-8');md=(Path(tmp)/'report.md').read_text(encoding='utf-8')
            self.assertNotIn('<script>',html);self.assertIn('&lt;script&gt;',html);self.assertIn('alert(1)',md)
    def test_bundle_manifest_verifies_every_payload(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=package_reports.build(tmp)
            first=target.read_bytes();self.assertEqual(first,package_reports.build(tmp).read_bytes())
            with zipfile.ZipFile(target) as archive:
                prefix='market-research-reports/'
                manifest=json.loads(archive.read(prefix+'manifest.json'))
                self.assertEqual(set(archive.namelist()),{prefix+k for k in manifest['files']}|{prefix+'manifest.json'})
                for name,expected in manifest['files'].items():self.assertEqual(hashlib.sha256(archive.read(prefix+name)).hexdigest(),expected)
                for lang in ['en','zh-CN']:self.assertEqual(archive.read(prefix+f'report.{lang}.html'),(Path(tmp)/f'report.{lang}.html').read_bytes())
                archive.extractall(Path(tmp)/'extracted')
            bundle=Path(tmp)/'extracted'/'market-research-reports'
            for lang in ['en','zh-CN']:
                data=research.load(bundle/f'research.{lang}.json')
                self.assertEqual(data['meta']['as_of'], manifest['as_of'])
                source = 'uptime-scan.json' if lang == 'en' else 'uptime-scan.zh-CN.json'
                self.assertEqual((bundle/f'research.{lang}.json').read_bytes(), (ROOT/'examples'/source).read_bytes())
                output=Path(tmp)/('regenerated-'+lang)
                research.render(data,output,bundle)
                self.assertEqual((output/'report.html').read_bytes(),(bundle/f'report.{lang}.html').read_bytes())
                for stem, ext in [('report', 'html'), ('report', 'md'), ('evidence', 'csv')]:
                    name = f'{stem}.{lang}.{ext}'
                    self.assertEqual((bundle/name).read_bytes(), (ROOT/'examples/uptime-report'/name).read_bytes())
                    self.assertEqual((output/f'{stem}.{ext}').read_bytes(), (bundle/name).read_bytes())
