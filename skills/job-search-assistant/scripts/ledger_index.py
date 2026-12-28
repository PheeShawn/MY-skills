#!/usr/bin/env python3
"""Version and verify the local workbook index. MD5 is a file-change checksum only."""
import argparse
from contextlib import ExitStack, contextmanager
from datetime import datetime
import hashlib
import fcntl
import json
import os
from pathlib import Path
import shutil
import tempfile
from zoneinfo import ZoneInfo
from check_coverage import check, config, read_rows
from validate_workbook import inspect, rows_by_id, norm
from openpyxl import load_workbook

TYPES={'初始合并','完整扫描','部分核查','指定范围','标记更新'}
CURRENT={'初始合并','完整扫描','标记更新'}


def md5(path):
    digest=hashlib.md5(usedforsecurity=False)
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):digest.update(chunk)
    return digest.hexdigest()


def read_index(out):
    index=json.loads((out/'index.json').read_text(encoding='utf-8'))
    if index['version']!=1:raise ValueError('索引版本不支持')
    seen=set()
    for row in index['files']:
        n=row['filename']
        if not n or n!=Path(n).name or not n.endswith('.xlsx') or n in seen or row['type'] not in TYPES:raise ValueError(f'非法索引记录：{n}')
        seen.add(n);p=out/n
        if p.is_symlink() or not p.is_file() or md5(p)!=row['md5']:raise ValueError(f'文件缺失或 MD5 不匹配：{n}')
    cur=index['current']
    if (cur is not None and not any(r['filename']==cur and r['type'] in CURRENT for r in index['files'])) or (cur is None and any(r['type'] in CURRENT for r in index['files'])):
        raise ValueError('当前账本指向无效')
    return index


@contextmanager
def lock(out):
    # Leave the lock inode in place; OS releases the lock even if a process exits.
    with (out/'.publish.lock').open('a+b') as f:
        fcntl.flock(f.fileno(),fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:yield
        finally:fcntl.flock(f.fileno(),fcntl.LOCK_UN)


def link_target(ws, row, column):
    link = ws.cell(row, column).hyperlink if column else None
    return (link.target, link.location) if link else None


def mark_update_errors(current_path, candidate_path):
    """Reject a mark-only publication that drops ledger rows or changes job facts."""
    problems = []
    with ExitStack() as stack:
        old_wb = load_workbook(current_path, data_only=False)
        stack.callback(old_wb.close)
        new_wb = load_workbook(candidate_path, data_only=False)
        stack.callback(new_wb.close)
        required = {'在招全表','已确认下架','投递状态'}
        if not required.issubset(old_wb.sheetnames) or not required.issubset(new_wb.sheetnames):
            return ['标记更新缺少账本明细表']
        for sheet_name in ('在招全表','已确认下架','投递状态'):
            old_sheet, new_sheet = old_wb[sheet_name], new_wb[sheet_name]
            old_rows, new_rows = rows_by_id(old_sheet), rows_by_id(new_sheet)
            if sheet_name != '投递状态' and old_rows.keys() != new_rows.keys():
                problems.append(f'{sheet_name}: 岗位 ID 集合变化')
                continue
            if sheet_name == '投递状态':
                existing_jobs = rows_by_id(old_wb['在招全表']).keys() | rows_by_id(old_wb['已确认下架']).keys()
                if old_rows.keys() - new_rows.keys() or (new_rows.keys() - old_rows.keys()) - existing_jobs:
                    problems.append(f'{sheet_name}: 历史记录遗漏或新增了未知岗位')
                    continue
            old_cols = {cell.value:cell.column for cell in old_sheet[1]}
            new_cols = {cell.value:cell.column for cell in new_sheet[1]}
            for job_id, (old_row, old) in old_rows.items():
                new_row, new = new_rows[job_id]
                for key in sorted((old.keys() | new.keys()) - {None}):
                    if sheet_name == '在招全表' and key in {'用户标记','标记日期','用户备注','投递建议'}:
                        continue
                    if sheet_name == '已确认下架' and key == '备注':
                        continue
                    if sheet_name == '投递状态' and key in {'状态','日期','备注'}:
                        continue
                    if norm(old.get(key)) != norm(new.get(key)):
                        problems.append(f'{sheet_name} {job_id}: {key} 变化')
                        break
                    if key.endswith('链接') and (link_target(old_sheet, old_row, old_cols.get(key))
                                                 != link_target(new_sheet, new_row, new_cols.get(key))):
                        problems.append(f'{sheet_name} {job_id}: {key} 地址变化')
                        break
    return problems


def publish(out, src, name, kind, expected_current, marks, coverage=None):
    if name!=Path(name).name or not name.endswith('.xlsx') or kind not in TYPES:raise ValueError('发布文件名或类型无效')
    errors=inspect(src,expected=marks)
    if errors:raise ValueError('工作簿校验失败：'+'；'.join(errors))
    w=load_workbook(src,read_only=True)
    try: actual=str(w['使用说明']['A2'].value).split('·',1)[0].strip()
    finally:w.close()
    if actual!=kind:raise ValueError('索引类型与工作簿范围不一致')
    if kind=='完整扫描':
        if not coverage:raise ValueError('完整扫描缺本轮矩阵和配置')
        co,cf,ma=coverage
        if not check(read_rows(co),config(cf),read_rows(ma))['matrix_complete']:raise ValueError('扫描未达 100% 覆盖')
        # A smaller run snapshot must not be promoted as a full run.
        root=out.parent
        if (root/'references/companies.csv').read_bytes()!=Path(co).read_bytes() or (root/'scan-config.yaml').read_bytes()!=Path(cf).read_bytes():
            raise ValueError('范围快照与工作目录整表或配置不符；先确认范围，不能发布为全量')
    with lock(out):
        idx=read_index(out)
        if idx['current']!=expected_current:raise ValueError('当前账本已更新；重读并合并后再发布')
        if kind=='标记更新':
            if not expected_current:raise ValueError('标记更新必须基于现有当前账本')
            changes=mark_update_errors(out/expected_current,src)
            if changes:raise ValueError('标记更新改变了岗位集合或非标记字段：'+'；'.join(changes[:8]))
        if (kind=='初始合并')!=(idx['current'] is None) and kind in CURRENT:raise ValueError('首版与后续版类型不符')
        target=out/name
        if target.exists():raise FileExistsError('文件名已存在，另选版本号')
        row={'filename':name,'md5':md5(src),'created_at':datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(timespec='seconds'),'type':kind,'parent':expected_current}
        idx['files'].append(row)
        if kind in CURRENT:idx['current']=name
        tmp=None
        try:
            with target.open('xb') as f,src.open('rb') as stream:shutil.copyfileobj(stream,f)
            if md5(target)!=row['md5']:raise ValueError('复制前后 MD5 不一致')
            with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=out,delete=False) as f:
                tmp=Path(f.name);json.dump(idx,f,ensure_ascii=False,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
            os.replace(tmp,out/'index.json')
        except Exception:
            target.unlink(missing_ok=True)
            raise
        finally:
            if tmp:tmp.unlink(missing_ok=True)
    return idx


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('output',type=Path);p.add_argument('--publish',type=Path);p.add_argument('--name');p.add_argument('--type',choices=sorted(TYPES));p.add_argument('--expected-current');p.add_argument('--expected-marks',type=Path);p.add_argument('--coverage',nargs=3,type=Path,metavar=('COMPANIES','CONFIG','MATRIX'));a=p.parse_args()
    try:
        if a.publish and (not a.expected_marks or not a.name or not a.type):p.error('发布时须提供文件名、类型和标记预期')
        result=publish(a.output,a.publish,a.name,a.type,a.expected_current,a.expected_marks,a.coverage) if a.publish else read_index(a.output)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (ValueError,KeyError,OSError,TypeError) as exc:p.exit(2,f'{exc}\n')


if __name__=='__main__':main()
