import copy, unittest, sys
from pathlib import Path
from html.parser import HTMLParser
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import build
class Parser(HTMLParser):
 def __init__(self,src):
  super().__init__();self.urls=[];self.ids=[];self.remote=[];self.tags=[];self.feed(src)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);self.tags.append(tag)
  if tag=='a' and a.get('href','').startswith(('https:','http:')):self.urls.append(a['href'])
  if 'id' in a:self.ids.append(a['id'])
  for k in ('src','srcset','poster','action'):
   if k in a:self.remote.append((tag,k,a[k]))
class BuildTest(unittest.TestCase):
 def setUp(self):self.data=build.load()
 def test_catalog(self):self.assertEqual(len(self.data['items']),len({r['url'] for r in self.data['items']}))
 def test_both_outputs(self):
  expected={r['url'] for r in self.data['items']}
  for lite in (False,True):
   p=Parser(build.render(self.data,lite));self.assertEqual(set(p.urls),expected);self.assertEqual(len(p.urls),len(expected));self.assertEqual(len(p.ids),len(set(p.ids)));self.assertFalse(p.remote)
   if lite:self.assertNotIn('script',p.tags);self.assertNotIn('style',p.tags);self.assertNotIn('button',p.tags)
 def test_deterministic(self):self.assertEqual(build.render(self.data),build.render(build.load()))
 def test_baseline(self):
  import json
  p=Parser((build.ROOT/'baseline/preferiti2.0.html').read_text());retired=json.loads((build.ROOT/'baseline/retired-v2.json').read_text());covered={r['url'] for r in self.data['items']}|{u for r in self.data['items'] for u in r['legacy_urls']}|{u for r in retired for u in [r['record']['url'],*r['record']['legacy_urls']]};self.assertTrue(set(p.urls)<=covered)
  self.assertTrue(all(r['record']['status']=='retired' and r['record']['evidence'] for r in retired))
  old=Parser((build.ROOT/'baseline/preferiti.html').read_text());ledger=json.loads((build.ROOT/'baseline/reconciliation.json').read_text());self.assertEqual(set(old.urls),{r['url'] for r in ledger});ids={r['id'] for r in self.data['items']};self.assertTrue(all(r['target_id'] in ids or r['decision']=='archived' for r in ledger))
 def test_retired_id_reserved(self):
  import json
  retired=json.loads((build.ROOT/'baseline/retired-v2.json').read_text());d=copy.deepcopy(self.data);d['items'][0]['id']=retired[-1]['record']['id'];self.assertRaises(ValueError,build.validate_retired,d,retired)
 def test_xcancel_retired(self):
  import json
  retired=json.loads((build.ROOT/'baseline/retired-v2.json').read_text());self.assertTrue(any(r['record']['id']=='b074' and r['reason'] for r in retired));self.assertFalse(any(r['id']=='b074' for r in self.data['items']))
 def test_invalid_urls(self):
  for u in ['javascript:alert(1)','http://example.org','https://foo:pass@example.org','https://x\\evil','https://x:bad','https://x:80','https://@x','https://','https://x\n']:
   self.assertFalse(build.valid_url(u))
 def test_duplicate(self):
  d=copy.deepcopy(self.data);d['items'].append(d['items'][0]);self.assertRaises(ValueError,build.validate,d)
 def test_escaping(self):
  d=copy.deepcopy(self.data);d['items'][0]['description']='<script>alert(1)</script>';self.assertIn('&lt;script&gt;alert(1)&lt;/script&gt;',build.render(d));self.assertNotIn('<script>alert(1)</script>',build.render(d))
 def test_browser_export(self):self.assertEqual(set(Parser(build.browser_bookmarks(self.data)).urls),{r['url'] for r in self.data['items']})
 def test_admission_required(self):
  for change in ('missing','project','mismatch','retired'):
   d=copy.deepcopy(self.data);r=d['items'][0]
   if change=='missing':del r['admission']
   elif change=='project':r['type']='project'
   elif change=='mismatch':r['admission']['mode']='direct' if r['type']=='index' else 'index'
   else:r['status']='retired';r['last_checked']='2026-12-13'
   with self.subTest(change=change):self.assertRaises(ValueError,build.validate,d)
 def test_indices_preserved(self):
  ids={r['id'] for r in self.data['items'] if r['admission']['mode']=='index'}
  self.assertTrue({'b001','b010','b036','b063','b065','b215','b218','b222','b229','b231'}<=ids)
 def test_archived_not_exported(self):
  import json
  retired=json.loads((build.ROOT/'baseline/retired-v2.json').read_text());urls={r['record']['url'] for r in retired};self.assertIn('https://manpages.debian.org/',urls)
  for text in (build.render(self.data),build.render(self.data,True),build.browser_bookmarks(self.data)):
   self.assertFalse(urls & set(Parser(text).urls))
  self.assertFalse(any(r['id']=='b230' for r in self.data['items']))
 def test_retired_url_reserved(self):
  import json
  retired=json.loads((build.ROOT/'baseline/retired-v2.json').read_text());d=copy.deepcopy(self.data);d['items'][0]['url']=retired[-1]['record']['url'];self.assertRaises(ValueError,build.validate_retired,d,retired)
if __name__=='__main__':unittest.main()
