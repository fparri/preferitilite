import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from merge_audits import merge_reports

class MergeAuditTest(unittest.TestCase):
    def setUp(self):
        self.rows=[dict(id='b'+str(i),url='https://example.org/'+str(i),category='Email' if i==2 else 'Ricerca',essential=True,emergency=False,risk=False,evidence=[]) for i in range(5)]
    def report(self,start,end,planned=None):
        return {'catalog_sha256':'test','scope':'all','selected':5,'offset':start,
                'planned':end-start if planned is None else planned,
                'complete':planned is None,'next_offset':end if end<5 else None,
                'items':[dict(id=r['id'],url=r['url'],result='skipped_sensitive' if r['category']=='Email' else 'inconclusive') for r in self.rows[start:end]]}
    def merge(self,*reports):
        return merge_reports(self.rows,'test','all',reports)
    def test_complete_including_skips(self):
        result=self.merge(self.report(3,5),self.report(0,3))
        self.assertTrue(result['coverage_complete']);self.assertEqual(result['covered'],5)
        self.assertEqual(result['result_counts'],{'inconclusive':4,'skipped_sensitive':1})
    def test_partial_and_gap(self):
        result=self.merge(self.report(0,1,2),self.report(3,4))
        self.assertFalse(result['coverage_complete']);self.assertEqual(result['missing_ranges'],[{'offset':1,'limit':2},{'offset':4,'limit':1}])
    def test_overlap(self):
        with self.assertRaises(ValueError):self.merge(self.report(0,3),self.report(2,5))
    def test_inconsistent_metadata(self):
        for key,value in [('catalog_sha256','different'),('scope','priority'),('next_offset',3),('selected',4),('planned',1)]:
            with self.subTest(key=key):
                r=self.report(0,2);r[key]=value
                with self.assertRaises(ValueError):self.merge(r)
    def test_incorrect_item(self):
        for key,value in [('id','b9'),('url','https://other.example/'),('result','working')]:
            r=self.report(0,2);r['items'][0][key]=value
            with self.assertRaises(ValueError):self.merge(r)
