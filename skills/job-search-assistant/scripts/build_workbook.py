#!/usr/bin/env python3
"""Build a staged XLSX from a JSON run document. Does not publish or access the network."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from build_decision_sheet import render
from lib.suggest_apply import OPEN_HEADERS, apply_to_workbook, fixed
from validate_workbook import workbook_counts
from check_coverage import check, config, read_rows

CLOSED = ['状态','ID','公司','岗位','企业分类','地点','上线日期','薪资范围','匹配度',
          '岗位简要介绍','标签','岗位来源','官网链接','猎聘链接','确认日期','依据','备注']
HISTORY = ['ID','公司','岗位','地点','状态','日期','渠道','备注']
PENDING = ['类别','公司','岗位','地点','日期或线索','说明','链接']
STALE = CLOSED[:14] + ['口径说明']


def add_row(ws, row, hyperlink_columns=()):
    i = ws.max_row + 1 if ws['A1'].value is not None else 1
    for j, v in enumerate(row, 1):
        c = ws.cell(i,j)
        fixed(c,v)
        if j in hyperlink_columns and isinstance(v,str) and v.startswith(('https://','http://')):
            c.hyperlink = v
            fixed(c,'打开链接')
            c.font = Font(name='Calibri',color='FF0563C1',underline='single')


def populate(ws, headers, rows):
    add_row(ws,headers)
    cols = {i for i,h in enumerate(headers,1) if h.endswith('链接')}
    for vals in rows:
        add_row(ws,[vals.get(h) for h in headers], cols)
        if '用户备注' in headers:
            ws.cell(ws.max_row,headers.index('用户备注')+1).font = Font(name='Calibri',color='FFFF0000')
    for i,h in enumerate(headers,1):
        ws.cell(1,i).font = Font(name='Calibri', bold=True, color='FF1B365D')
        ws.column_dimensions[get_column_letter(i)].width = 36 if h in ('岗位','岗位简要介绍','扫描备注','用户备注','决策依据','依据','备注','说明') else 15


def coverage_for_run(run, base=None):
    label = run['scope_date'].split('·',1)[0].strip()
    if label not in ('完整扫描','部分核查','指定范围','初始合并','标记更新'):
        raise ValueError('scope_date 必须以标准范围标签开头，并用 · 分隔日期')
    files = run.get('coverage_files')
    if label == '完整扫描' and not files:
        raise ValueError('完整扫描必须核对本轮范围与覆盖矩阵')
    if not files:
        return run['coverage_note']
    if base is None:
        raise ValueError('未提供覆盖文件定位目录')
    summary = check(read_rows(base / files['scope']), config(base / files['config']), read_rows(base / files['matrix']))
    if label == '完整扫描' and (not summary['matrix_complete'] or run.get('coverage_accepted_by_main') is not True):
        raise ValueError('两路发现覆盖未完成或未获主 Agent 验收，不得生成完整扫描结果')
    lines = [f"官网单位 {summary['planned']['official']}；猎聘城市×宽词 {summary['planned']['liepin']}。旧岗复核另记。"]
    for name, counts in summary['counts'].items():
        lines.append(('官网' if name == 'official' else '猎聘')+'：'+ '，'.join(f'{k} {v}' for k,v in counts.items()))
    return '\n'.join(lines + [run['coverage_note']])


def build(run, base=None):
    coverage_note = coverage_for_run(run, base)
    wb = Workbook()
    info = wb.active; info.title = '使用说明'
    ds, inv, cls, hist = (wb.create_sheet(n) for n in ('今日决策','在招全表','已确认下架','投递状态'))
    entries = sorted(run['open_rows'],key=lambda r: str(r.get('上线日期') or '') if r.get('上线日期') not in ('—','-') else '',reverse=True)
    populate(inv,OPEN_HEADERS,entries)
    populate(cls,CLOSED,run.get('closed_rows',[]))
    populate(hist,HISTORY,run.get('history_rows',[]))
    if run.get('stale_rows'):
        populate(wb.create_sheet('因上线过久忽略'),STALE,run['stale_rows'])
    if run.get('pending_rows'):
        populate(wb.create_sheet('待审附录'),PENDING,run['pending_rows'])
    groups = apply_to_workbook(wb)
    order = {jid:n for n,jid in enumerate(run.get('priority_ids',[]))}
    for rows in groups.values():
        rows.sort(key=lambda row:(order.get(row[0],len(order)),int(row[0][2:])))
    render(ds,run['decision'],groups)
    add_row(info,['使用说明'])
    add_row(info,[run['scope_date']])
    add_row(info,[coverage_note])
    add_row(info,['可修改两页的用户标记、用户备注后回传。标记日期由回传合并时更新。'])
    for k,n in workbook_counts(wb).items():
        add_row(info,[k,n])
    info['A3'].alignment = Alignment(wrap_text=True,vertical='top')
    info.row_dimensions[3].height = min(300, max(36, 18 * (1 + len(coverage_note) // 48 + coverage_note.count('\n'))))
    info.column_dimensions['A'].width = 110; info.column_dimensions['B'].width = 14
    return wb


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path); p.add_argument('output',type=Path)
    a=p.parse_args()
    if a.output.exists():
        p.error('暂存文件已存在；请指定新路径')
    with a.input.open(encoding='utf-8') as f:
        build(json.load(f),a.input.parent).save(a.output)


if __name__ == '__main__':
    main()
