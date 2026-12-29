#!/usr/bin/env python3
"""Build and verify the independent official-site and Liepin-search queues."""
import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit
import yaml

CHANNELS = ('official', 'liepin')
STATUSES = ('命中','无匹配','无官网','部分','受限','入口缺失','未查')
DONE = {'命中','无匹配','无官网'}
FIELDS = ('channel','company_id','city','keyword','status','batch_id','checked_at','evidence_url','reason','checkpoint','accepted_by_main')


FIELDS_MD = ('company_id','name','scan','related_entities','former_unit_ids','scope_group','source_aliases',
             'source_refs','source_company_ids','official_entry_status','liepin_entry_status',
             'official_cn_urls','official_global_urls','official_candidate_urls','corporate_website_urls',
             'official_job_urls','liepin_company_urls','summary_class_hint','company_brand_hint',
             'business_description_hint','notes','recruiting_notes','entry_evidence')
LABELS = {'相关主体':'related_entities','中国区':'official_cn_urls','全球':'official_global_urls',
          '候选入口':'official_candidate_urls','公司主页':'corporate_website_urls','单岗':'official_job_urls',
          '猎聘公司页':'liepin_company_urls','不扫与筛选':'recruiting_notes','备注':'notes','别名':'source_aliases',
          '原编号':'former_unit_ids','来源':'scope_group','来源编号':'source_refs','来源公司编号':'source_company_ids',
          '官网状态':'official_entry_status','猎聘状态':'liepin_entry_status','归类提示':'summary_class_hint',
          '品牌':'company_brand_hint','业务':'business_description_hint'}
SCAN_OF = {'有中国区社招':'官网','只有全球站':'官网','只有候选入口':'官网','暂无招聘站':'仅猎聘','渠道':'渠道'}


def read_markdown(path):
    text = Path(path).read_text(encoding='utf-8')
    rows, section, heading, body = [], '', None, []
    def finish():
        nonlocal heading, body
        if heading is None: return
        title, cid = heading
        row = {field: '' for field in FIELDS_MD}
        row.update(company_id=cid, name=title, scan=SCAN_OF[section])
        chunks = re.split(r'\n```json\n', ''.join(body), maxsplit=1)
        for line in chunks[0].splitlines():
            if not line.startswith('- ') or '：' not in line: continue
            label, value = line[2:].split('：', 1)
            if label not in LABELS: raise ValueError(f'{cid} 有无法识别的字段：{label}')
            field = LABELS[label]
            if field in URL_FIELDS and '；' in value:
                parts = [part.strip() for part in value.split('；') if part.strip()]
                if not parts or any(not part.startswith(('http://','https://')) for part in parts):
                    raise ValueError(f'{cid} 的地址被中文分号拆开：{label}')
                value = '\n'.join(parts)
            row[field] = value
        if len(chunks) == 2:
            row['entry_evidence'] = json.dumps(json.loads(chunks[1].split('\n```', 1)[0]), ensure_ascii=False, separators=(',', ':'))
        rows.append(row)
        heading, body = None, []
    for line in text.splitlines(keepends=True):
        if line.startswith('## '):
            finish(); section = line[3:].strip(); continue
        if line.startswith('### ') and section in SCAN_OF:
            finish()
            matched = re.fullmatch(r'### (.+) `(C\d{4})`\n', line)
            if not matched: raise ValueError(f'公司标题缺少名称或编号：{line.strip()}')
            heading = matched.groups()
            body = []
            continue
        if heading is not None: body.append(line)
    finish()
    if not rows: raise ValueError('名单为空')
    return rows


def read_rows(path):
    path = Path(path)
    if path.suffix == '.md': return read_markdown(path)
    with path.open(encoding='utf-8-sig', newline='') as f:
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


CAREER = ('official_cn_urls','official_global_urls','official_candidate_urls')
URL_FIELDS = CAREER + ('corporate_website_urls','official_job_urls','liepin_company_urls')


def career_urls(row):
    return {line.strip() for col in CAREER if col in row for line in (row.get(col) or '').splitlines() if line.strip()}


def get_scope(rows, cfg):
    rows=list(rows)
    if rows and 'scan' in rows[0]:
        units=[(r.get('company_id') or '').strip() for r in rows if r.get('scan')=='官网' and r.get('company_id')]
        if any(r.get('scan')=='官网' and not career_urls(r) for r in rows):
            raise ValueError('官网行缺少招聘站')
        seen=set()
        for row in rows:
            overlap=career_urls(row) & seen
            if overlap: raise ValueError(f'招聘站重复：{row.get("company_id")} {min(overlap)}')
            seen |= career_urls(row)
    else:
        units=[r['unit_id'].strip() for r in rows if r.get('business_line_split') != '渠道／匿名线索']
        if not units: raise ValueError('名单为空、单位缺失或重复')
    if not all(units) or len(set(units)) != len(units): raise ValueError('名单为空、单位缺失或重复')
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
