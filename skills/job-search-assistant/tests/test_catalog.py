"""Company-source schema, evidence and historic migration regression checks."""
import json
import tempfile
import re
from pathlib import Path
import sys
import unittest
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'scripts'))
from check_coverage import career_urls, get_scope, config, read_rows


def document(text):
    folder = Path(tempfile.mkdtemp())
    path = folder / 'companies.md'
    path.write_text(text, encoding='utf-8')
    return path


class Catalog(unittest.TestCase):
    def setUp(self):
        self.rows = [r for r in read_rows(root / 'references/companies.md') if r['company_id']]
        self.by_id = {r['company_id']: r for r in self.rows}

    def test_scope_follows_the_rebuilt_catalog(self):
        ids = [r['company_id'] for r in self.rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(r['scan']=='官网' for r in self.rows))
        self.assertTrue(all(career_urls(r) for r in self.rows))
        seen=set()
        for row in self.rows:
            if row['scan']!='官网': continue
            overlap=career_urls(row) & seen
            self.assertFalse(overlap, row['company_id'])
            seen |= career_urls(row)
        counts = get_scope(self.rows, config(root / 'scan-config.yaml'))
        self.assertEqual(sum(row[0]=='official' for row in counts), sum(r['scan']=='官网' for r in self.rows))
        self.assertEqual(sum(row[0]=='liepin' for row in counts),44)
        self.assertFalse({'official_status','liepin_status','checked_at','candidate_job_ids','official_listing_result','official_scan','scan_anchor'} & self.rows[0].keys())

    def test_entry_statuses_are_documented_and_separate_from_run_coverage(self):
        doc = (root / 'references/company-source-fields.md').read_text(encoding='utf-8')
        for status in ('入口已核实','可见职位列表','页面可读·归属或列表待核','历史线索·未访问','历史访问受限','入口失效'):
            self.assertIn(status, doc)
        self.assertIn('不能代替本轮覆盖验收', doc)

    def test_links_partitioned_and_traceable(self):
        fields = ['official_cn_urls','official_global_urls','official_candidate_urls','corporate_website_urls',
                  'official_job_urls','liepin_company_urls']
        for row in self.rows:
            entries = json.loads(row['entry_evidence'] or '[]')
            default = {(e['url'],e.get('bucket')) for e in entries if e['status'] not in ('入口失效','非招聘入口','主体不符·移出扫描入口')}
            actual = {(u,k) for k in fields for u in row[k].splitlines()}
            self.assertEqual(default, actual, row['company_id'])
            self.assertTrue(all(e.get('source') for e in entries),row['company_id'])
            for u,k in actual:
                path = urlsplit(u).path
                self.assertTrue(u.startswith(('http://','https://')) and urlsplit(u).hostname)
                if k=='liepin_company_urls': self.assertRegex(path,r'^/company(?:-jobs)?/\d+(?:/|$)')
            self.assertNotIn('liepin_job_urls', row)
            confirmed = [e for e in entries if e['status'] in ('入口已核实','可见职位列表') and e.get('bucket','').startswith('official_')]
            if row['official_entry_status']=='有已核实入口': self.assertTrue(confirmed)
            if confirmed: self.assertTrue(all(e['observed_on'] and e['bucket'] in ('official_cn_urls','official_global_urls','official_candidate_urls') for e in confirmed))

    def test_disambiguation(self):
        def row_for(former):
            return next(r for r in self.rows if former in r['former_unit_ids'].split('；'))
        def official(row):
            return '\n'.join(row[k] for k in ('official_cn_urls','official_global_urls','official_candidate_urls'))
        kelun, botai = row_for('U0453'), row_for('U0454')
        self.assertNotEqual(kelun['company_id'], botai['company_id'])
        self.assertNotIn('kelunbotai.zhiye.com', official(kelun))
        self.assertIn('kelunbotai.zhiye.com', official(botai))
        uii = row_for('U0022')
        self.assertIn('uii-ai.com/socialrecruitment/', official(uii))
        self.assertNotIn('uii-ai.zhiye.com/social/jobs', official(uii))
        self.assertNotIn('United+States', official(row_for('U0410')))
        for row in self.rows:
            entries = json.loads(row['entry_evidence'] or '[]')
            active = set(row['liepin_company_urls'].splitlines())
            for e in entries:
                if e['status'] == '主体不符·移出扫描入口':
                    self.assertNotIn(e['url'],active,row['company_id'])
                    self.assertNotIn('bucket',e)

    def test_malformed_catalogs_do_not_enter_the_scan(self):
        cfg = config(root / 'scan-config.yaml')
        def read(text):
            return read_rows(document(text))
        with self.assertRaises(ValueError):
            read('# 公司清单\n')
        with self.assertRaises(ValueError):
            read('## 有中国区社招\n### 没有编号\n- 中国区：https://example.com/jobs\n')
        with self.assertRaises(ValueError):
            read('## 有中国区社招\n### 示例 `C9001`\n- 中国招聘：https://example.com/jobs\n')
        with self.assertRaises(ValueError):
            read('## 有中国区社招\n### 示例 `C9001`\n- 中国区：https://example.com/a?x=1；2\n')
        rows = read('## 有中国区社招\n### 示例 `C9001`\n- 备注：无地址\n')
        with self.assertRaisesRegex(ValueError, '缺少招聘站'):
            get_scope(rows, cfg)
        rows = read('## 有中国区社招\n### 甲 `C9001`\n- 中国区：https://example.com/jobs\n### 乙 `C9002`\n- 中国区：https://example.com/jobs\n')
        with self.assertRaisesRegex(ValueError, '招聘站重复'):
            get_scope(rows, cfg)
        rows = read('## 有中国区社招\n### 示例 `C9001`\n- 中国区：https://example.com/a；https://example.com/b\n## 移出扫描的名称\n### 不该扫 `C9009`\n- 中国区：https://example.com/hidden\n')
        self.assertEqual(rows[0]['official_cn_urls'], 'https://example.com/a\nhttps://example.com/b')
        self.assertEqual([row['company_id'] for row in rows], ['C9001'])


if __name__ == '__main__':
    unittest.main()
