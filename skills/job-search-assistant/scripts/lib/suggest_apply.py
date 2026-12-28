"""Write recommendations from separately evaluated competitiveness and growth."""
from __future__ import annotations
import re
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

GROUPS = ('优先推进', '稳健投递', '战略冲刺', '先核实')
LEVELS = ('高', '中', '低', '待核')
MARKS = ('已投', '待定', '放弃', '')
OPEN_HEADERS = [
    '状态','ID','公司','岗位','企业分类','地点','上线日期','薪资范围',
    '匹配度','账本分区','投递建议','用户标记','标记日期','扫描备注','用户备注',
    '岗位简要介绍','标签','岗位来源','官网链接','猎聘链接',
    '竞争力','升级价值','薪酬判断','决策依据','开放证据','决策限制',
]
DECISION_HEADERS = ['ID','公司','岗位','地点','竞争力','升级价值','薪酬判断','决策依据','用户标记','用户备注']
ID_RE = re.compile(r'JD\d+\Z')
MIRROR_RE = re.compile(r'镜像\s*(?:[=＝]\s*JD\d+|(?:[；;，,]|$))|随\s*(?:主记录|JD\d+)', re.I)
SALARY = ('达标', '需谈', '待核', '未达底线')
OPEN_STATES = ('已核实在招','待核','已关闭')
LIMITS = ('无','资格硬缺口','资格待核','身份待核','冲突','用户暂缓','市场试探','镜像')


def header_map(ws):
    return {cell.value: cell.column for cell in ws[1] if cell.value is not None}


def fixed(cell, value):
    """Keep external text literal, including strings beginning with '='."""
    cell.value = value if value != '' else None
    if isinstance(cell.value, str):
        cell.data_type = 's'


def group(row):
    mark = row.get('用户标记') or ''
    if mark not in MARKS:
        raise ValueError(f'非法用户标记：{mark!r}')
    tags = str(row.get('标签') or '')
    if row.get('状态') == '历史待复核':
        return ''
    if (str(row.get('匹配度') or '').startswith('=') or str(row.get('决策依据') or '').startswith('=')):
        raise ValueError('匹配度与决策依据不得从未核实公式迁移')
    if (row.get('账本分区') != '主表' or mark in ('已投','放弃') or MIRROR_RE.search(tags)
            or '市场试探' in tags or row.get('薪酬判断') == '未达底线'
            or row.get('开放证据') == '已关闭'
            or row.get('决策限制') in ('资格硬缺口','冲突','用户暂缓','市场试探','镜像')):
        return ''
    a,b = row.get('竞争力'),row.get('升级价值')
    availability, limit = row.get('开放证据'),row.get('决策限制')
    if a not in LEVELS or b not in LEVELS or availability not in OPEN_STATES or limit not in LIMITS or row.get('薪酬判断') not in SALARY:
        raise ValueError('主表候选缺有效的结构化决策字段')
    if '待核' in (a,b,availability) or limit in ('身份待核','资格待核'):
        return '先核实'
    return {('高','高'):'优先推进',('高','中'):'稳健投递',('中','高'):'战略冲刺'}.get((a,b),'')


def apply_to_workbook(wb):
    ws = wb['在招全表']
    if [c.value for c in ws[1]] != OPEN_HEADERS:
        raise ValueError('在招全表列与新版 OPEN_HEADERS 不一致；从权威记录构建新表，不直接套在历史表上')
    rows = {g: [] for g in GROUPS}
    seen = set()
    header = header_map(ws)
    for n, cells in enumerate(ws.iter_rows(min_row=2),2):
        row = dict(zip(OPEN_HEADERS,(c.value for c in cells)))
        jid = row['ID']
        if not ID_RE.fullmatch(str(jid)) or jid in seen:
            raise ValueError(f'缺少有效 ID 或重复：第 {n} 行 {jid!r}')
        seen.add(jid)
        label = group(row)
        if label and not row['决策依据']:
            raise ValueError(f'{jid} 缺少决策依据')
        fixed(ws.cell(n,header['投递建议']),label)
        if label:
            rows[label].append(tuple(row[h] for h in DECISION_HEADERS))
    ws.freeze_panes = 'E2'
    ws.auto_filter.ref = ws.dimensions
    # Fresh output sheet: drop inherited validations, then add literal-mark dropdown.
    ws.data_validations.dataValidation.clear()
    if ws.max_row >= 2:
        dv = DataValidation(type='list',formula1='"已投,待定,放弃"',allow_blank=True,showErrorMessage=True)
        c = get_column_letter(header['用户标记'])
        ws.add_data_validation(dv); dv.add(f'{c}2:{c}{ws.max_row}')
    return rows
