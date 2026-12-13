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
