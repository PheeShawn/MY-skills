#!/usr/bin/env python3
"""Maintain a resumable, auditable scan task queue in JSON.

This script manages task state only. It does not fetch websites, bypass access
controls, or decide whether evidence satisfies the semantic acceptance rules.
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

STATUSES = ('PENDING', 'RUNNING', 'PARTIAL', 'RETRY', 'BLOCKED', 'REVIEW', 'DONE', 'FAILED')
ACTIVE = {'PENDING', 'RUNNING', 'PARTIAL', 'RETRY', 'REVIEW'}
TERMINAL_COMPLETE = {'DONE'}


def now():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec='seconds')


def load(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(data, dict) or data.get('schema_version') != 1 or not isinstance(data.get('tasks'), list):
        raise ValueError('队列结构无效或版本不支持')
    seen = set()
    for task in data['tasks']:
        if not isinstance(task, dict) or not task.get('task_id') or task['task_id'] in seen:
            raise ValueError('任务缺少唯一 task_id')
        if not isinstance(task.get('key'), dict) or not isinstance(task.get('owner', ''), str):
            raise ValueError(f"任务字段结构无效：{task.get('task_id')}")
        if not isinstance(task.get('attempt_count', 0), int) or task.get('attempt_count', 0) < 0:
            raise ValueError(f"attempt_count 无效：{task.get('task_id')}")
        seen.add(task['task_id'])
        if task.get('status') not in STATUSES:
            raise ValueError(f"非法状态：{task.get('task_id')}")
        task.setdefault('attempt_count', 0)
        task.setdefault('owner', '')
        task.setdefault('last_error', '')
        task.setdefault('next_action', '')
        task.setdefault('checkpoint', '')
        task.setdefault('updated_at', '')
    return data


def save(path, data):
    target = Path(path)
    tmp = target.with_name(target.name + '.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    tmp.replace(target)


def summary(data):
    counts = {s: 0 for s in STATUSES}
    for task in data['tasks']:
        counts[task['status']] += 1
    all_done = bool(data['tasks']) and all(t['status'] in TERMINAL_COMPLETE for t in data['tasks'])
    blocked = sum(t['status'] in {'BLOCKED', 'FAILED'} for t in data['tasks'])
    return {'run_id': data.get('run_id', ''), 'total': len(data['tasks']), 'counts': counts,
            'all_tasks_marked_done': all_done,
            'actionable': sum(t['status'] in ACTIVE for t in data['tasks']), 'gaps': blocked}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='cmd', required=True)
    init = sub.add_parser('init', help='从覆盖矩阵建立队列')
    init.add_argument('matrix'); init.add_argument('queue'); init.add_argument('--run-id', required=True)
    init.add_argument('--key-fields', default='channel,company_id,city,keyword')
    status = sub.add_parser('status', help='显示队列统计')
    status.add_argument('queue')
    claim = sub.add_parser('claim', help='领取一批任务')
    claim.add_argument('queue'); claim.add_argument('--owner', required=True); claim.add_argument('--limit', type=int, default=10)
    update = sub.add_parser('update', help='更新任务状态与检查点')
    update.add_argument('queue'); update.add_argument('--task-id', required=True); update.add_argument('--status', choices=STATUSES, required=True)
    update.add_argument('--owner', default=None); update.add_argument('--checkpoint', default=None); update.add_argument('--error', default=None); update.add_argument('--next-action', default=None); update.add_argument('--accepted-by-main', action='store_true', help='主 Agent 已完成覆盖与证据验收')
    recover = sub.add_parser('recover', help='将指定旧负责人遗留的 RUNNING 任务恢复为 RETRY')
    recover.add_argument('queue'); recover.add_argument('--owner', required=True); recover.add_argument('--to-owner', default='')
    args = p.parse_args()
    try:
        if args.cmd == 'init':
            import csv
            fields = [x.strip() for x in args.key_fields.split(',')]
            if not fields or any(not field for field in fields):
                raise ValueError('key-fields 不能为空')
            with Path(args.matrix).open(encoding='utf-8-sig', newline='') as f:
                reader = csv.DictReader(f)
                if not reader.fieldnames or any(field not in reader.fieldnames for field in fields):
                    raise ValueError('覆盖矩阵缺少任务键字段')
                rows = list(reader)
            tasks = []
            for row in rows:
                key = {k: (row[k] or '') for k in fields}
                task_id = json.dumps([key[k] for k in fields], ensure_ascii=False, separators=(',', ':'))
                old = row.get('status', '未查')
                accepted = row.get('accepted_by_main', '').strip() == '是'
                status_map = {'命中':'DONE' if accepted else 'REVIEW', '无匹配':'DONE' if accepted else 'REVIEW', '无官网':'DONE' if accepted else 'REVIEW', '部分':'PARTIAL', '受限':'BLOCKED', '入口缺失':'REVIEW', '未查':'PENDING'}
                tasks.append({'task_id': task_id, 'key': key, 'status': status_map.get(old, 'PENDING'),
                              'owner': row.get('batch_id', ''), 'attempt_count': 0,
                              'last_error': row.get('reason', '') if old in ('部分','受限') else '',
                              'next_action': '', 'checkpoint': row.get('checkpoint', ''), 'updated_at': row.get('checked_at', '')})
            if len({t['task_id'] for t in tasks}) != len(tasks):
                raise ValueError('生成的 task_id 重复；请检查 key-fields')
            data = {'schema_version': 1, 'run_id': args.run_id, 'created_at': now(), 'tasks': tasks}
            save(args.queue, data)
            print(json.dumps(summary(data), ensure_ascii=False, indent=2))
            return
        data = load(args.queue)
        if args.cmd == 'status':
            print(json.dumps(summary(data), ensure_ascii=False, indent=2)); return
        if args.cmd == 'recover':
            recovered = []
            for task in data['tasks']:
                if task['status'] == 'RUNNING' and task['owner'] == args.owner:
                    task['status'] = 'RETRY'
                    if args.to_owner:
                        task['last_error'] = f"运行中断，已从 {args.owner} 交接给 {args.to_owner}"
                    task['owner'] = args.to_owner
                    task['updated_at'] = now()
                    recovered.append(task['task_id'])
            save(args.queue, data)
            print(json.dumps({'recovered': recovered, 'summary': summary(data)}, ensure_ascii=False, indent=2)); return
        if args.cmd == 'claim':
            if args.limit < 1: raise ValueError('limit 必须大于 0')
            claimed = []
            for task in data['tasks']:
                if task['status'] in {'PENDING','RETRY','PARTIAL'} and len(claimed) < args.limit:
                    task['status'] = 'RUNNING'; task['owner'] = args.owner
                    task['attempt_count'] += 1; task['updated_at'] = now(); claimed.append(task)
            save(args.queue, data)
            print(json.dumps({'claimed': claimed, 'summary': summary(data)}, ensure_ascii=False, indent=2)); return
        matches = [t for t in data['tasks'] if t['task_id'] == args.task_id]
        if len(matches) != 1: raise ValueError('task_id 不存在或不唯一')
        task = matches[0]
        if args.status == 'DONE' and not task.get('key', {}).get('channel'):
            p.exit(2, 'DONE 任务必须包含渠道键\n')
        if args.status == 'DONE' and not args.owner:
            p.exit(2, '标记 DONE 必须提供 --owner，记录主 Agent 验收责任人\n')
        if args.status == 'DONE' and not args.accepted_by_main:
            p.exit(2, '标记 DONE 必须显式提供 --accepted-by-main\n')
        if task['status'] == 'DONE' and args.status != 'DONE':
            p.exit(2, '已验收任务不能由队列更新降级；先在覆盖矩阵留审计记录并由主 Agent决定是否重开\n')
        if args.owner is not None: task['owner'] = args.owner
        if args.checkpoint is not None: task['checkpoint'] = args.checkpoint
        if args.error is not None: task['last_error'] = args.error
        if args.next_action is not None: task['next_action'] = args.next_action
        task['status'] = args.status; task['updated_at'] = now()
        if args.status == 'DONE':
            task['next_action'] = ''
        save(args.queue, data)
        print(json.dumps({'task': task, 'summary': summary(data)}, ensure_ascii=False, indent=2))
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        p.exit(2, f'队列操作失败：{exc}\n')


if __name__ == '__main__':
    main()
