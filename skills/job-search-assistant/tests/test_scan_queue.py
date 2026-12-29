"""Regression checks for resumable scan queue state semantics."""
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'scan_queue.py'


class ScanQueue(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.matrix = self.dir / 'coverage.csv'
        self.queue = self.dir / 'queue.json'
        rows = [
            ['official','U1','','','命中','b1','2026-12-27T10:00:00+08:00','https://example.org/job','候选已回传','',''],
            ['official','U2','','','命中','b2','2026-12-27T10:00:00+08:00','https://example.org/job2','已验收','','是'],
            ['official','U3','','','未查','','','','','',''],
        ]
        with self.matrix.open('w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f); writer.writerow(['channel','company_id','city','keyword','status','batch_id','checked_at','evidence_url','reason','checkpoint','accepted_by_main']); writer.writerows(rows)

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        return subprocess.run([sys.executable, '-I', str(SCRIPT), *map(str,args)], capture_output=True, text=True, check=True)

    def test_unaccepted_hit_does_not_count_complete_and_claim_is_resumable(self):
        self.run_cli('init', self.matrix, self.queue, '--run-id', 'test')
        data = json.loads(self.queue.read_text())
        self.assertEqual([t['status'] for t in data['tasks']], ['REVIEW','DONE','PENDING'])
        claimed = json.loads(self.run_cli('claim', self.queue, '--owner','batch-x','--limit','2').stdout)
        self.assertEqual(len(claimed['claimed']), 1)
        self.assertEqual(claimed['claimed'][0]['key']['company_id'], 'U3')
        self.assertNotIn('coverage_complete', claimed['summary'])
        self.assertFalse(claimed['summary']['all_tasks_marked_done'])
        self.assertEqual(claimed['summary']['actionable'], 2)

    def test_update_preserves_checkpoint_and_marks_done_only_explicitly(self):
        self.run_cli('init', self.matrix, self.queue, '--run-id', 'test')
        task_id = json.loads(self.queue.read_text())['tasks'][0]['task_id']
        updated = json.loads(self.run_cli('update', self.queue, '--task-id', task_id, '--status','DONE','--owner','main','--accepted-by-main','--checkpoint','page-end').stdout)
        self.assertEqual(updated['task']['checkpoint'], 'page-end')
        self.assertEqual(updated['task']['owner'], 'main')
        self.assertFalse(updated['summary']['all_tasks_marked_done'])

    def test_recover_running_tasks_and_blocked_gaps_prevent_full_coverage(self):
        self.run_cli('init', self.matrix, self.queue, '--run-id', 'test')
        task_id = json.loads(self.queue.read_text())['tasks'][2]['task_id']
        self.run_cli('update', self.queue, '--task-id', task_id, '--status','RUNNING','--owner','old-agent','--checkpoint','page-2')
        recovered = json.loads(self.run_cli('recover', self.queue, '--owner','old-agent','--to-owner','new-agent').stdout)
        item = next(t for t in json.loads(self.queue.read_text())['tasks'] if t['task_id']==task_id)
        self.assertEqual(item['status'], 'RETRY')
        self.assertEqual(item['checkpoint'], 'page-2')
        self.assertEqual(item['owner'], 'new-agent')
        self.run_cli('update', self.queue, '--task-id', task_id, '--status','BLOCKED','--owner','new-agent','--error','access restricted')
        data = json.loads(self.queue.read_text())
        for t in data['tasks']:
            if t['status'] == 'REVIEW':
                self.run_cli('update', self.queue, '--task-id', t['task_id'], '--status','DONE','--owner','main','--accepted-by-main')
            elif t['status'] == 'PENDING':
                self.run_cli('update', self.queue, '--task-id', t['task_id'], '--status','DONE','--owner','main','--accepted-by-main')
        summary = json.loads(self.run_cli('status', self.queue).stdout)
        self.assertFalse(summary['all_tasks_marked_done'])
        self.assertEqual(summary['gaps'], 1)


if __name__ == '__main__':
    unittest.main()
