#!/usr/bin/env python3
"""Build and verify the independent official-site and Liepin-search queues."""
import argparse
import csv
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit
import yaml

CHANNELS = ('official', 'liepin')
STATUSES = ('命中','无匹配','无官网','部分','受限','入口缺失','未查')
DONE = {'命中','无匹配','无官网'}
FIELDS = ('channel','unit_id','city','keyword','status','batch_id','checked_at','evidence_url','reason','checkpoint','accepted_by_main')


def read_rows(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def config(path):
    with Path(path).open(encoding='utf-8') as f:
        out = yaml.safe_load(f)
    if not isinstance(out,dict) or out.get('version') != 1:
        raise ValueError('扫描配置版本无效')
    cities = []
    for k in ('main','observation'):
        part = out['cities'][k]
        if not isinstance(part,dict): raise ValueError('城市配置必须为城市到别名的映射')
        for city,aliases in part.items():
            if not isinstance(city,str) or not city.strip() or not isinstance(aliases,list) or not all(isinstance(x,str) and x.strip() for x in aliases):
                raise ValueError('城市名称或别名无效')
            cities.append(city)
    words = out['liepin']['broad_keywords']
    if not isinstance(words,list) or not words or not all(isinstance(w,str) and w.strip()==w and w for w in words):
        raise ValueError('猎聘宽词缺失或无效')
    if not cities or len(cities)!=len(set(cities)) or len(words)!=len(set(words)):
        raise ValueError('城市或宽词缺失／重复')
    for k in ('include','observation','exclude'):
        v=out['roles'][k]
        if not isinstance(v,list) or not all(isinstance(x,str) and x.strip() for x in v):raise ValueError('岗位规则无效')
    return out


def get_scope(rows, cfg):
    units = [r['unit_id'].strip() for r in rows if r.get('business_line_split') != '渠道／匿名线索']
    if not units or not all(units) or len(set(units)) != len(units):raise ValueError('名单为空、单位缺失或重复')
    cities = list(cfg['cities']['main']) + list(cfg['cities']['observation'])
    return {('official',u,'','') for u in units} | {('liepin','',c,k) for c in cities for k in cfg['liepin']['broad_keywords']}


def check(scope, cfg, rows):
    expected = get_scope(scope,cfg)
    seen = set(); counts={c:Counter({s:0 for s in STATUSES}) for c in CHANNELS}
    pending=[]
    for row in rows:
        key=tuple(row[field] for field in FIELDS[:4]); ch=key[0]
        if key not in expected or key in seen:raise ValueError(f'范围外或重复：{key}')
        seen.add(key)
        status=row['status']
        if status not in STATUSES or status=='无官网' and ch!='official':raise ValueError(f'非法状态：{key} {status}')
        if status!='未查':
            try: stamp=datetime.fromisoformat(row.get('checked_at','').replace('Z','+00:00'))
            except ValueError as exc:raise ValueError(f'缺有效核查时间：{key}') from exc
            src=urlsplit(row.get('evidence_url',''))
            if stamp.tzinfo is None or src.scheme not in ('https','http') or not src.netloc or not row.get('reason','').strip():
                raise ValueError(f'缺时区、公开证据或理由：{key}')
        accepted=row.get('accepted_by_main','').strip()
        if status in DONE:
            if accepted!='是' or not row.get('batch_id','').strip():raise ValueError(f'缺主 Agent 验收或批次：{key}')
        else:
            if accepted:raise ValueError(f'未完成项不能标主 Agent 已验收：{key}')
            pending.append({k:row.get(k,'') for k in FIELDS})
        counts[ch][status]+=1
    if missing:=expected-seen:raise ValueError(f'缺少 {len(missing)} 项，例如 {min(missing)}')
    complete={c:all(not n for s,n in counts[c].items() if s not in DONE) for c in CHANNELS}
    return {'counts':counts,'channel_complete':complete,'matrix_complete':all(complete.values()),
            'planned':{c:sum(counts[c].values()) for c in CHANNELS},'pending':pending}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('scope');p.add_argument('matrix');p.add_argument('--config',required=True);p.add_argument('--init',action='store_true');p.add_argument('--pending',type=Path);a=p.parse_args()
    try:
        rows=read_rows(a.scope); cfg=config(a.config)
        if a.init:
            with Path(a.matrix).open('x',encoding='utf-8-sig',newline='') as f:
                w=csv.writer(f);w.writerow(FIELDS);w.writerows((*x,'未查','','','','','','') for x in sorted(get_scope(rows,cfg)))
        summary=check(rows,cfg,read_rows(a.matrix));pending=summary.pop('pending');summary['pending_count']=len(pending)
        if a.pending: a.pending.write_text(json.dumps(pending,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps(summary,ensure_ascii=False,indent=2))
    except (OSError,KeyError,TypeError,ValueError,yaml.YAMLError) as exc:p.exit(2,f'覆盖矩阵无效：{exc}\n')


if __name__=='__main__':main()
