import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from openpyxl import load_workbook
from build_workbook import build, coverage_for_run
from check_coverage import check, get_scope
from lib.decision_ux import resolve_return_field
from lib.job_identity import align
from lib.suggest_apply import group
from lib.title_filters import classify_title, is_presales
from validate_workbook import inspect, repair


def rows(i,city='上海',mark='',a='高',b='高',status='已核实在招',limit='无'):
    return {'ID':f'JD{i:03}', '状态':'🔵 Exist', '公司':'示例', '岗位':f'产品 {i}', '地点':city,
            '账本分区':'主表', '用户标记':mark, '竞争力':a, '升级价值':b, '薪酬判断':'待核',
            '决策依据':'直接经历、负责路线图', '开放证据':status, '决策限制':limit,
            '官网链接':f'https://example.org/jobs?positionId={i}'}


class Solo(unittest.TestCase):
    def test_roles(self):
        for t in ('IT Business Partner','CIO','Senior Manager, DDIT China FDE'):
            self.assertEqual(classify_title(t, channel='liepin')[0], 'need_body')
        self.assertFalse(is_presales('产品经理','和售前团队协作'))
        self.assertTrue(is_presales('售前解决方案经理'))

    def test_coverage(self):
        scope = [{'unit_id':'U1'},{'unit_id':'U2','business_line_split':'渠道／匿名线索'}]
        config = {'cities':{'main':{'上海':['上海']},'observation':{}},'liepin':{'broad_keywords':['数字健康']}}
        keys = get_scope(scope,config)
        self.assertEqual(keys,{('official','U1','',''),('liepin','','上海','数字健康')})
        data = [dict(channel=c,company_id=u,city=ci,keyword=k,status='未查') for c,u,ci,k in keys]
        self.assertFalse(check(scope,config,data)['matrix_complete'])
        with self.assertRaises(ValueError): check(scope,config,data[:1])
        for row in data:
            row.update(status='无匹配',checked_at='2026-12-24T10:00:00+08:00',
                       evidence_url='https://example.org',reason='核完该范围',batch_id='b1',accepted_by_main='是')
        self.assertTrue(check(scope,config,data)['matrix_complete'])
        data[0].update(status='受限',reason='页面限制',accepted_by_main='',checkpoint='第 2 页')
        pending = check(scope,config,data)
        self.assertFalse(pending['matrix_complete'])
        self.assertEqual(pending['pending'][0]['checkpoint'],'第 2 页')
        data[0].update(status='命中')
        with self.assertRaisesRegex(ValueError,'验收'): check(scope,config,data)
        with self.assertRaisesRegex(ValueError, '覆盖矩阵'):
            coverage_for_run({'scope_date':'完整扫描 · 测试日期','coverage_note':'测试'})

    def test_identity_and_marks(self):
        a={'id':'JD215','urls':['https://example.org/job?positionId=3']}
        b={'id':'JD215','urls':['https://example.org/job?positionId=4']}
        self.assertEqual(align(b,[a]),('id_conflict',()))
        self.assertEqual(align(dict(a,id='JD165'),[a]),('match',('JD215',)))
        x = dict(original_inventory='待定',original_decision='待定',returned_inventory='待定', returned_decision='已投',authoritative='待定')
        self.assertEqual(resolve_return_field(**x).value,'已投')
        self.assertTrue(resolve_return_field(**(x|{'returned_inventory':'放弃'})).conflict)
        self.assertTrue(resolve_return_field(**(x|{'authoritative':'放弃'})).conflict)
        self.assertEqual(resolve_return_field(**(x|{'returned_decision':''})).value,'待定')

    def test_groups(self):
        for city in ('成都','上海','北京'): self.assertEqual(group(rows(1,city)),'优先推进')
        self.assertEqual(group(rows(1,b='中')),'稳健投递')
        self.assertEqual(group(rows(1,a='中')),'战略冲刺')
        self.assertEqual(group(rows(1, status='待核')),'先核实')
        self.assertEqual(group(rows(1,mark='已投')),'')
        self.assertEqual(group(rows(1,limit='用户暂缓')),'')
        self.assertEqual(group(rows(1)|{'薪酬判断':'未达底线'}),'')

    def test_closed_decision_rows_accept_documented_dict_shape(self):
        with tempfile.TemporaryDirectory() as t:
            base = Path(t); xlsx = base / 'closed.xlsx'
            data = {'scope_date':'指定范围 · 测试日期','coverage_note':'测试', 'open_rows':[],
                    'closed_rows':[{'ID':'JD099','公司':'示例','岗位':'已关闭岗位','地点':'成都','依据':'官方页面显示关闭'}],
                    'decision':{'title':'测试','conclusion':'测试','context':'测试',
                                'closed_rows':[{'ID':'JD099','公司':'示例','岗位':'已关闭岗位','地点':'成都','依据':'官方页面显示关闭'}]}}
            build(data).save(xlsx)
            wb = load_workbook(xlsx, data_only=True)
            ws = wb['今日决策']
            heading = next(r for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value == '本轮确认下架')
            self.assertEqual([ws.cell(heading + 2, c).value for c in range(1, 6)],
                             ['JD099','示例','已关闭岗位','成都','官方页面显示关闭'])
            wb.close()

    def test_workbook_and_repair_gate(self):
        with tempfile.TemporaryDirectory() as t:
            base=Path(t); xlsx=base/'test.xlsx'; prev=base/'previous.xlsx'; exp=base/'expected.json'
            data={'scope_date':'部分核查 · 测试日期','coverage_note':'测试',
                  'open_rows':[rows(1,'成都'),rows(2,'上海'),rows(3,'北京',b='中'),rows(4,mark='已投'),rows(5,status='待核')],
                  'decision':{'title':'测试','conclusion':'测试','context':'测试'}}
            (base/'job-ids.md').write_text(''.join(f'| {row["ID"]} | 示例 | 产品 | 在招 | {row["官网链接"]} |\n' for row in data['open_rows']),encoding='utf-8')
            exp.write_text(json.dumps({'JD004':{'用户标记':'已投'}}),encoding='utf-8')
            build(data).save(xlsx)
            repair(xlsx)
            self.assertEqual(inspect(xlsx,expected=exp),[])
            w = load_workbook(xlsx)
            self.assertEqual([c.value for c in w['在招全表']['K'] if c.value == '优先推进'],['优先推进','优先推进'])
            w.save(prev)
            w['在招全表']['L5']='放弃'
            w.save(xlsx); w.close()
            cp = subprocess.run([sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/validate_workbook.py'),'--repair','--previous',str(prev),'--expected-marks',str(exp),str(xlsx)],capture_output=True,text=True)
            self.assertNotEqual(cp.returncode,0,cp.stdout)
            self.assertIn('用户字段相对 --previous 被改写', cp.stderr)
            self.assertIn('与权威值不同',cp.stderr)
            w=load_workbook(xlsx)
            w['今日决策']['A7'].hyperlink=None
            w['在招全表']['K5']='优先推进'
            w['使用说明']['B5']=999
            w.save(xlsx); w.close(); repair(xlsx)
            messages='\n'.join(inspect(xlsx,expected=exp))
            for msg in ('缺正确跳转','建议不符合业务规则','在招合计 应为'):
                self.assertIn(msg,messages)


if __name__=='__main__':
    unittest.main()
