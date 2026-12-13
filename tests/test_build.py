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
  self.assertTrue({'b001','b010','b063','b065','b215','b231','b236','b237','b238'}<=ids)
 def test_archived_not_exported(self):
  import json
  retired=json.loads((build.ROOT/'baseline/retired-v2.json').read_text());urls={r['record']['url'] for r in retired};self.assertIn('https://manpages.debian.org/',urls)
  for text in (build.render(self.data),build.render(self.data,True),build.browser_bookmarks(self.data)):
   self.assertFalse(urls & set(Parser(text).urls))
  self.assertFalse(any(r['id']=='b230' for r in self.data['items']))
 def test_retired_url_reserved(self):
  import json
  retired=json.loads((build.ROOT/'baseline/retired-v2.json').read_text());d=copy.deepcopy(self.data);d['items'][0]['url']=retired[-1]['record']['url'];self.assertRaises(ValueError,build.validate_retired,d,retired)
 def test_alphabetical_exports(self):
  import unicodedata
  def key(r):return (''.join(c for c in unicodedata.normalize('NFD',r['name'].casefold()) if not unicodedata.category(c).startswith('M')),r['id'])
  expected=[r['url'] for c in self.data['categories'] for r in sorted((r for r in self.data['items'] if r['category']==c),key=key)]
  for text in (build.render(self.data),build.render(self.data,True),build.browser_bookmarks(self.data)):
   self.assertEqual(Parser(text).urls,expected)
  d=copy.deepcopy(self.data);d['items'].reverse()
  self.assertEqual(build.render(d),build.render(self.data));self.assertEqual(build.browser_bookmarks(d),build.browser_bookmarks(self.data))
 def test_accent_case_tiebreak(self):
  rows=[{'name':'ÉCOLE','id':'b003'},{'name':'ecole','id':'b002'},{'name':'àbc','id':'b004'},{'name':'Zebra','id':'b001'}]
  self.assertEqual([r['id'] for r in sorted(rows,key=build.alphabetical_key)],['b004','b002','b003','b001'])
 def test_r5_editorial_decisions(self):
  active={r['id']:r for r in self.data['items']}
  self.assertFalse(set(active)&{'b218','b017','b229','b036','b134','b222','b201','b209','b152','b210','b014','b015','b068','b077'})
  self.assertTrue({'b027','b037','b122','b181','b004','b005','b233'}<=set(active))
  for i,url in {'b050':'https://cycle.travel/map','b063':'https://github.com/ParniDEO/alternative-front-ends-unofficial','b139':'https://www.autostrade.it/','b056':'https://routing.heigit.org/','b233':'https://syncmedia.it/'}.items():self.assertEqual(active[i]['url'],url)
  from urllib.parse import urlsplit
  for text in (build.render(self.data),build.render(self.data,True),build.browser_bookmarks(self.data)):
   self.assertEqual([u for u in Parser(text).urls if urlsplit(u).hostname=='lite.duckduckgo.com'],['https://lite.duckduckgo.com/'])
 def test_r5_aliases_and_archive(self):
  import json
  active={r['id']:r for r in self.data['items']};retired={e['record']['id']:e for e in json.loads((build.ROOT/'baseline/retired-v2.json').read_text())}
  for i,url in {'b050':'https://cycle.travel/','b063':'https://github.com/mendel5/alternative-front-ends','b139':'https://www.autostrade.it/it/news','b056':'https://maps.openrouteservice.org/'}.items():self.assertIn(url,active[i]['legacy_urls'])
  self.assertEqual(retired['b210']['target_id'],'b233');self.assertNotIn(retired['b210']['record']['url'],active['b233']['legacy_urls'])
  for i in ('b014','b015','b068','b077'):self.assertIn(i,retired)
 def test_r6_requested_services(self):
  import json
  active={r['id']:r for r in self.data['items']}
  retired={e['record']['id'] for e in json.loads((build.ROOT/'baseline/retired-v2.json').read_text())}
  expected={'b020':'https://wikimore.private.coffee/','b241':'https://wayback-classic.net/','b242':'https://www.etools.ch/','b243':'https://dotnom.com/','b244':'https://www.cbc.ca/lite/','b245':'https://hackerweb.app/','b246':'https://skimfeed.com/','b247':'https://jsfree.btxx.org/'}
  self.assertNotIn('b020',retired);self.assertIn('https://wp.dc09.ru/',active['b020']['legacy_urls']);self.assertEqual(active['b247']['admission']['mode'],'index')
  for i,url in expected.items():
   self.assertEqual(active[i]['url'],url);self.assertEqual(active[i]['status'],'unchecked');self.assertTrue(active[i]['evidence'])
  for text in (build.render(self.data),build.render(self.data,True),build.browser_bookmarks(self.data)):
   urls=Parser(text).urls
   for url in expected.values():self.assertEqual(urls.count(url),1)
 def test_r8_evidence_and_updates(self):
  active={r['id']:r for r in self.data['items']}
  self.assertTrue(all(r['evidence'] for r in active.values()))
  for i,url,old in [('b034','https://www.deepl.com/it/translator','https://www.deepl.com/'),('b083','https://app.tuta.com/','https://tuta.com/'),('b166','https://www.justwatch.com/it','https://www.justwatch.com/'),('b182','https://www.eurospin.com/it-it/','https://www.eurospin.it/'),('b032','https://it.wikisource.org/wiki/Pagina_principale','https://wikisource.org/wiki/Main_Page')]:
   self.assertEqual(active[i]['url'],url);self.assertIn(old,active[i]['legacy_urls'])
  self.assertEqual(active['b248']['url'],'https://www.tvmaze.com/')
  self.assertEqual(active['b249']['admission']['mode'],'direct');self.assertIn('https://www.normattiva.it/staticPage/codici',active['b249']['legacy_urls'])
  self.assertEqual(active['b044']['javascript'],'required')
 def test_r9_requested_and_excluded_services(self):
  from urllib.parse import urlsplit
  expected={'b250':'https://www.retrogateway.net/','b251':'https://www.trexfind.com/','b252':'https://plaintext.today/','b253':'https://www.plainews.com/','b254':'https://intlheadlines.com/','b255':'https://vahrplan.de/'}
  active={r['id']:r for r in self.data['items']}
  for i,url in expected.items():
   r=active[i];self.assertEqual(r['url'],url);self.assertEqual(r['status'],'unchecked');self.assertIsNone(r['last_checked']);self.assertTrue(r['evidence']);self.assertEqual(r['weight'],'unknown');self.assertEqual(r['javascript'],'unknown')
  for text in (build.render(self.data),build.render(self.data,True),build.browser_bookmarks(self.data)):
   urls=Parser(text).urls
   for url in expected.values():self.assertEqual(urls.count(url),1)
   self.assertFalse(any((urlsplit(u).hostname or '').removeprefix('www.') in {'rssrdr.com','lite.poandpo.com'} for u in urls))
 def test_r10_author_selected(self):
  expected={'b256': 'https://webdave.app/', 'b257': 'https://lumo.proton.me/', 'b258': 'https://www.eurotopics.net/en/', 'b259': 'https://bibliotecheromagna.medialibrary.it/', 'b260': 'https://antenati.cultura.gov.it/', 'b261': 'https://www.virustotal.com/gui/', 'b262': 'https://www.familysearch.org/it/search/', 'b263': 'https://www.pressreader.com/', 'b264': 'https://scoprirete.bibliotecheromagna.it/opac/.do', 'b265': 'https://www.checkmybus.it/', 'b266': 'https://www.flixbus.it/', 'b267': 'https://www.itabus.it/', 'b268': 'https://www.dovesiamonelmondo.it/', 'b269': 'https://emiliaromagnaturismo.it/it', 'b270': 'https://www.visitromagna.it/', 'b271': 'https://www.adriabus.eu/', 'b272': 'https://www.emiliaromagnacultura.it/', 'b273': 'https://www.google.com/alerts', 'b274': 'https://www.sanmarinortv.sm/', 'b275': 'https://feedly.com/i/'}
  active={r['id']:r for r in self.data['items']}
  for i,url in expected.items():
   r=active[i];self.assertEqual(r['url'],url);self.assertEqual(r['status'],'unchecked');self.assertIsNone(r['last_checked']);self.assertTrue(r['evidence']);self.assertEqual(r['weight'],'unknown')
  for text in (build.render(self.data),build.render(self.data,True),build.browser_bookmarks(self.data)):
   urls=Parser(text).urls
   for url in expected.values():self.assertEqual(urls.count(url),1)
 def test_r11_core(self):
  expected=[r['url'] for c in self.data['categories'] for r in build.category_items(self.data,c) if build.core_candidate(r)]
  p=Parser(build.render(self.data,core=True));self.assertEqual(p.urls,expected);self.assertGreater(len(expected),0);self.assertLess(len(expected),len(self.data['items']));self.assertFalse(p.remote);self.assertNotIn('script',p.tags);self.assertNotIn('style',p.tags)
  for r in self.data['items']:
   if build.core_candidate(r):self.assertFalse(r['risk']);self.assertNotEqual(r['javascript'],'required')
 def test_r11_groups(self):
  self.assertEqual(sorted(i for _,idx in build.GROUPS for i in idx),list(range(len(self.data['categories']))))
  self.assertTrue(all(build.render(self.data).count('<h3>'+build.E(title)+'</h3>')==1 for title,_ in build.GROUPS))
 def test_r11_decisions(self):
  from urllib.parse import urlsplit
  active={r['id']:r for r in self.data['items']};self.assertTrue({'b018','b252',*('b'+str(i) for i in range(276,286))}<=set(active));self.assertFalse(set(active)&{'b199','b197','b203','b204','b144','b016','b075','b022','b211'})
  self.assertFalse(any(urlsplit(r['url']).hostname in ('ocwtogo.mit.edu','www.inaturalist.org','inaturalist.org') for r in active.values()))
  self.assertEqual(active['b249']['url'],'https://www.normattiva.it/');self.assertEqual(active['b262']['url'],'https://www.familysearch.org/it/search/');self.assertIn('https://www.familysearch.org/en/search/',active['b262']['legacy_urls'])
 def test_r11_archived_aliases(self):
  a=build.archived_aliases(self.data);self.assertEqual(a['https://farside.link/'],'b064');self.assertNotIn('https://farside.link/redlib/',a);self.assertEqual(a['https://it.search.yahoo.com/'],'b199');self.assertNotIn('https://www.wired.it/',Parser(build.render(self.data)).urls)
 def test_r11_evidence_state(self):
  r=copy.deepcopy(self.data['items'][0]);self.assertEqual(build.evidence_state(r),'doc');r['evidence']=[];self.assertEqual(build.evidence_state(r),'untested');r['status']='ok';self.assertEqual(build.evidence_state(r),'ok')
if __name__=='__main__':unittest.main()
