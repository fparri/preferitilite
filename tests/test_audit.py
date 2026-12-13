import sys,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import check_links as c
class AuditTest(unittest.TestCase):
 def test_private(self):
  with patch.object(c.socket,'getaddrinfo',return_value=[(0,0,0,'',('127.0.0.1',443))]):
   with self.assertRaises(ValueError):c.addresses('test',443)
 def test_redirect(self):
  a=c.Auditor();a.request=lambda u: {'http':302,'location':'/next'} if u.endswith('/start') else {'http':200,'location':None}
  r=a.check('https://example.org/start');self.assertEqual(r['final_url'],'https://example.org/next');self.assertEqual(r['result'],'http_response')
 def test_loop(self):
  a=c.Auditor();a.request=lambda u:{'http':302,'location':'/start'};self.assertEqual(a.check('https://example.org/start')['result'],'inconclusive')
 def test_downgrade(self):self.assertEqual(c.Auditor().check('http://example.org/')['result'],'inconclusive')
 def test_throttle(self):
  a=c.Auditor();a.request=lambda u:{'http':429,'location':None};self.assertEqual(a.check('https://example.org/')['result'],'blocked_or_limited')

 def test_review_selection(self):
  rows=[dict(essential=False,emergency=False,risk=False,evidence=[]),dict(essential=True,emergency=False,risk=False,evidence=[]),dict(essential=False,emergency=False,risk=True,evidence=[]),dict(essential=False,emergency=False,risk=False,evidence=[{}])]
  self.assertEqual(c.select_rows(rows,'priority'),rows[1:2]);self.assertEqual(c.select_rows(rows,'review'),rows[1:]);self.assertEqual(c.select_rows(rows,'all'),rows)
 def test_checkpoint(self):
  import tempfile,json
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'audit.json';c.write_report(p,{'complete':False,'items':[]});self.assertFalse(json.loads(p.read_text())['complete']);c.write_report(p,{'complete':True,'items':[{'result':'inconclusive'}]});self.assertTrue(json.loads(p.read_text())['complete']);self.assertFalse(p.with_name(p.name+'.tmp').exists())

 def test_sensitive_redirect(self):
  a=c.Auditor(excluded_hosts={'example.org'})
  original=a.request
  a.request=lambda u: {'http':302,'location':'https://www.example.org./login'} if u=='https://public.test/' else original(u)
  with patch.object(c,'addresses') as dns:
   r=a.check('https://public.test/');self.assertEqual(r['result'],'skipped_sensitive_redirect');dns.assert_not_called()
 def test_sensitive_hosts(self):
  rows=[{'category':'Email','url':'https://www.example.org/'},{'category':'Tecnologia','url':'https://other.example/'}]
  self.assertEqual(c.sensitive_hosts(rows),{'example.org'})
  self.assertTrue(c.sensitive({'category':'Acquisti, tracking e pagamenti'}))
 def test_budget_checkpoint(self):
  import tempfile,json
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'audit.json';row={'id':'b005','url':'https://example.org/','category':'Ricerca','essential':True,'emergency':False,'risk':False,'evidence':[]}
   with patch.object(c,'load',return_value={'items':[row]}),patch.object(c.sys,'argv',['check_links.py','--output',str(p),'--budget-seconds','1']),patch.object(c.time,'monotonic',side_effect=[0,2]),patch.object(c.Auditor,'check') as check:
    self.assertEqual(c.main(),2);check.assert_not_called()
   report=json.loads(p.read_text());self.assertEqual(report['stop_reason'],'time_budget');self.assertFalse(report['complete']);self.assertEqual(report['planned'],1);self.assertEqual(report['items'],[])
