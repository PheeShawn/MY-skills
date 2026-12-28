import json
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from ledger_index import publish, read_index
from build_workbook import build
from validate_workbook import repair


class Index(unittest.TestCase):
    def test_mark_update_keeps_whole_ledger(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t); out = d/'output'; out.mkdir()
            (out/'index.json').write_text('{"version":1,"current":null,"files":[]}')
            marks = d/'expected.json'; marks.write_text('{}')
            jobs = [{'ID':f'JD{i:03}', '状态':'历史待复核', '公司':'示例', '岗位':f'产品 {i}',
                     '账本分区':'主表', '官网链接':f'https://example.org/jobs?positionId={i}'} for i in (1, 2)]
            (d/'job-ids.md').write_text(''.join(f'| {row["ID"]} | 示例 | 产品 | 在招 | {row["官网链接"]} |\n' for row in jobs),
                                         encoding='utf-8')

            def stage(kind, rows):
                path = d/'stage.xlsx'
                build({'scope_date':kind+' · 测试', 'coverage_note':'测试', 'open_rows':rows,
                       'decision':{'title':'测试','conclusion':'测试','context':'测试'}}).save(path)
                repair(path)
                return path

            publish(out,stage('初始合并',jobs),'orig.xlsx','初始合并',None,marks)
            with self.assertRaisesRegex(ValueError,'岗位 ID 集合变化'):
                publish(out,stage('标记更新',jobs[:1]),'bad.xlsx','标记更新','orig.xlsx',marks)
            with self.assertRaisesRegex(ValueError,'岗位 变化'):
                publish(out,stage('标记更新',[jobs[0], jobs[1]|{'岗位':'不同岗位'}]),
                        'bad.xlsx','标记更新','orig.xlsx',marks)
            self.assertEqual(read_index(out)['current'],'orig.xlsx')
            self.assertFalse((out/'bad.xlsx').exists())
            marks.write_text(json.dumps({'JD002':{'用户标记':'已投'}}))
            publish(out,stage('标记更新',[jobs[0],jobs[1]|{'用户标记':'已投'}]),
                    'new.xlsx','标记更新','orig.xlsx',marks)
            self.assertEqual(read_index(out)['current'],'new.xlsx')

    def test_history_and_index(self):
        with tempfile.TemporaryDirectory() as t:
            d=Path(t); out=d/'output';out.mkdir()
            (out/'index.json').write_text('{"version":1,"current":null,"files":[]}')
            (d/'job-ids.md').write_text(''); marks=d/'expected.json';marks.write_text('{}')
            doc={'coverage_note':'测试','open_rows':[], 'decision':{'title':'测试','conclusion':'测试','context':'测试'}}
            def stage(kind):
                p=d/'stage.xlsx'; build(doc|{'scope_date':kind+' · 测试'}).save(p);repair(p);return p
            publish(out,stage('初始合并'),'v001.xlsx','初始合并',None,marks)
            publish(out,stage('部分核查'),'v002.xlsx','部分核查','v001.xlsx',marks)
            self.assertEqual(read_index(out)['current'],'v001.xlsx')
            with self.assertRaisesRegex(ValueError,'已更新'):
                publish(out,stage('标记更新'),'v003.xlsx','标记更新','v999.xlsx',marks)
            with self.assertRaisesRegex(ValueError,'类型'):
                publish(out,stage('部分核查'),'v003.xlsx','完整扫描','v001.xlsx',marks)
            publish(out,stage('标记更新'),'v003.xlsx','标记更新','v001.xlsx',marks)
            self.assertEqual(read_index(out)['current'],'v003.xlsx')
            (out/'v001.xlsx').write_bytes(b'invalid')
            with self.assertRaisesRegex(ValueError,'MD5'):read_index(out)
