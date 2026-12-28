"""Company-source schema, evidence and historic migration regression checks."""
import csv
import json
import re
from pathlib import Path
import sys
import unittest
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'scripts'))
from check_coverage import get_scope, config


class Catalog(unittest.TestCase):
    def setUp(self):
        with (root / 'references/companies.csv').open(newline='', encoding='utf-8-sig') as f:
            self.rows = {r['unit_id']:r for r in csv.DictReader(f)}

    def test_scope_unchanged(self):
        self.assertEqual(list(self.rows), [f'U{i:04}' for i in range(1,523)])
        counts = get_scope(self.rows.values(), config(root / 'scan-config.yaml'))
        self.assertEqual(sum(row[0]=='official' for row in counts),519)
        self.assertEqual(sum(row[0]=='liepin' for row in counts),44)
        self.assertFalse({'official_status','liepin_status','checked_at','candidate_job_ids','official_listing_result'} & self.rows['U0001'].keys())

    def test_entry_statuses_are_documented_and_separate_from_run_coverage(self):
        doc = (root / 'references/company-source-fields.md').read_text(encoding='utf-8')
        for status in ('入口已核实','可见职位列表','页面可读·归属或列表待核','历史线索·未访问','历史访问受限','入口失效'):
            self.assertIn(status, doc)
        self.assertIn('不能代替本轮覆盖验收', doc)

    def test_links_partitioned_and_traceable(self):
        fields = ['official_cn_urls','official_global_urls','official_candidate_urls','corporate_website_urls',
                  'official_job_urls','liepin_company_urls']
        for row in self.rows.values():
            entries = json.loads(row['entry_evidence'] or '[]')
            default = {(e['url'],e.get('bucket')) for e in entries if e['status'] not in ('入口失效','非招聘入口','主体不符·移出扫描入口')}
            actual = {(u,k) for k in fields for u in row[k].splitlines()}
            self.assertEqual(default, actual, row['unit_id'])
            self.assertTrue(all(e.get('source') for e in entries),row['unit_id'])
            for u,k in actual:
                path = urlsplit(u).path
                self.assertTrue(u.startswith(('http://','https://')) and urlsplit(u).hostname)
                if k=='liepin_company_urls': self.assertRegex(path,r'^/company(?:-jobs)?/\d+(?:/|$)')
            self.assertNotIn('liepin_job_urls', row)
            confirmed = [e for e in entries if e['status'] in ('入口已核实','可见职位列表') and e.get('bucket','').startswith('official_')]
            if row['official_entry_status']=='有已核实入口': self.assertTrue(confirmed)
            if confirmed: self.assertTrue(all(e['observed_on'] and e['bucket'] in ('official_cn_urls','official_global_urls','official_candidate_urls') for e in confirmed))

    def test_disambiguation(self):
        all_official=lambda i: '\n'.join(self.rows[i][k] for k in ('official_cn_urls','official_global_urls','official_candidate_urls'))
        self.assertNotIn('kelunbotai.zhiye.com',all_official('U0453'))
        self.assertIn('kelunbotai.zhiye.com',all_official('U0454'))
        self.assertIn('uii-ai.com/socialrecruitment/',all_official('U0022'))
        self.assertNotIn('uii-ai.zhiye.com/social/jobs',all_official('U0022'))
        self.assertNotIn('United+States',all_official('U0410'))
        for row in self.rows.values():
            entries = json.loads(row['entry_evidence'] or '[]')
            active = set(row['liepin_company_urls'].splitlines())
            for e in entries:
                if e['status'] == '主体不符·移出扫描入口':
                    self.assertNotIn(e['url'],active,row['unit_id'])
                    self.assertNotIn('bucket',e)



if __name__ == '__main__':
    unittest.main()
