import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path

OPENCODE = shutil.which('opencode')
FIELDS = ('input', 'output', 'reasoning', 'cache_read', 'cache_write')


def api(operation, **params):
    if not OPENCODE:
        raise RuntimeError('OpenCode not found in PATH')
    command = [OPENCODE, 'api', operation]
    for key, value in params.items():
        command.extend(['--param', f'{key}={value}'])
    return json.loads(subprocess.check_output(command).decode('utf-8-sig'))


def paginate(operation, **params):
    seen = set()
    cursor = None
    while True:
        query = {**params, 'limit': 50}
        if cursor:
            query['cursor'] = cursor
        response = api(operation, **query)
        yield from response['data']
        cursor = (response.get('cursor') or {}).get('next')
        if not cursor:
            return
        if cursor in seen:
            raise RuntimeError('Repeated pagination cursor')
        seen.add(cursor)


def flatten_tokens(tokens):
    cache = tokens.get('cache') or {}
    return {**{k: tokens.get(k) or 0 for k in FIELDS[:3]},
            'cache_read': cache.get('read') or 0,
            'cache_write': cache.get('write') or 0}


def collect_tree(session_id, visited=None):
    if visited is None:
        visited = set()
    if session_id in visited:
        raise RuntimeError('Repeated session ID: ' + session_id)
    visited.add(session_id)
    print(f'Collecting {session_id}', file=sys.stderr)
    session = api('session.get', sessionID=session_id)['data']
    contexts = []
    totals = dict.fromkeys(FIELDS, 0)
    seen_messages = set()
    for msg in paginate('session.message.list', sessionID=session_id):
        if msg['id'] in seen_messages:
            continue
        seen_messages.add(msg['id'])
        if msg.get('type') != 'assistant' or not msg.get('tokens'):
            continue
        usage = flatten_tokens(msg['tokens'])
        contexts.append(sum(usage.values()))
        for key in FIELDS:
            totals[key] += usage[key]
    t = session.get('time') or {}
    busy, idle = t.get('busy'), t.get('idle')
    duration = (idle - busy) / 1000 if busy is not None and idle is not None and idle >= busy else None
    reported = flatten_tokens(session['tokens']) if session.get('tokens') is not None else None
    if reported is not None and reported != totals:
        print(f'Warning: token totals differ from session.get: {session_id}', file=sys.stderr)
    if session.get('outcome') != 'succeeded':
        print(f'Warning: session not marked succeeded: {session_id}', file=sys.stderr)
    if not contexts:
        print(f'Warning: no token messages: {session_id}', file=sys.stderr)
    # Resuming a child changes its last activity but not its original position.
    children = sorted(paginate('session.list', parentID=session_id),
                      key=lambda child: child['time']['created'])
    return dict(session_id=session_id, agent=session.get('agent'),
                duration_sec=duration,
                total_input=totals['input']+totals['cache_read']+totals['cache_write'],
                total_output=totals['output'],
                peak_context=max(contexts, default=None), llm_steps=len(contexts),
                children=[collect_tree(child['id'], visited) for child in children])


def flatten_tree(node):
    yield node
    for child in node['children']:
        yield from flatten_tree(child)


def build_report(tree, architecture, project):
    sessions = list(flatten_tree(tree))
    peaks = [s['peak_context'] for s in sessions if s['peak_context'] is not None]
    return dict(project=project, architecture=architecture,
                duration_sec=tree['duration_sec'],
                main_peak_context=tree['peak_context'], max_context=max(peaks, default=None),
                total_input=sum(s['total_input'] for s in sessions),
                total_output=sum(s['total_output'] for s in sessions),
                llm_steps=sum(s['llm_steps'] for s in sessions),
                session_id=tree['session_id'])


def cell(value):
    if value is None:
        return '—'
    if isinstance(value, float):
        return f'{value:.3f}'
    if isinstance(value, int):
        return f'{value:,}'.replace(',', ' ')
    return str(value).replace('|', r'\|').replace('\r', ' ').replace('\n', ' ')


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(map(cell, headers)) + ' |',
                      '| ' + ' | '.join('---' for _ in headers) + ' |',
                      *['| ' + ' | '.join(map(cell, row)) + ' |' for row in rows]])


METRICS = [('duration_sec', 'Время, с'), ('main_peak_context', 'Пик контекста Main'),
           ('max_context', 'Максимальный контекст'), ('total_input', 'Входные токены'),
           ('total_output', 'Выходные токены'), ('llm_steps', 'LLM-шаги'),
           ('session_id', 'Сессия')]


def tree_rows(node, depth=0):
    yield ['↳ ' * depth + (node['agent'] or '—'), node['duration_sec'],
           node['peak_context'], node['total_input'], node['total_output'],
           node['llm_steps'], node['session_id']]
    for child in node['children']:
        yield from tree_rows(child, depth+1)


def save_results(report, tree):
    out = Path('benchmark')
    out.mkdir(exist_ok=True)
    sid = report['session_id']
    (out / f'{sid}.json').write_text(json.dumps({'summary': report, 'tree': tree}, ensure_ascii=False, indent=2), encoding='utf-8')
    # Rebuild summaries from unique per-session JSON files, avoiding duplicate rows.
    reports = []
    for path in sorted(out.glob('ses_*.json')):
        obj = json.loads(path.read_text(encoding='utf-8-sig'))
        if 'summary' in obj:
            reports.append({key: obj['summary'].get(key) for key in report})
    with (out / 'results.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(report), extrasaction='ignore')
        writer.writeheader()
        writer.writerows(reports)
    lines = ['# Результаты performance-тестирования', '',
             'Все токены учитываются по сообщениям каждой сессии отдельно. Кеш уже входит во входные токены. '
             'Время главной сессии включает ожидание субагентов; времена дочерних сессий не суммируются.', '']
    for project in sorted({r['project'] for r in reports}):
        group = [r for r in reports if r['project'] == project]
        headers = ['Метрика'] + [f"{r['architecture']} #{i+1}" for i, r in enumerate(group)]
        rows = [[label] + [r.get(key) for r in group] for key, label in METRICS]
        lines.extend([f'## {project}', '', table(headers, rows), ''])
    (out / 'results.md').write_text('\n'.join(lines), encoding='utf-8')
    detail = [f'# {report["project"]} — {report["architecture"]}', '',
              'Входные токены включают кешированные токены.', '',
              table(['Метрика', 'Значение'], [[label, report[key]] for key, label in METRICS]), '',
              '## Дерево сессий', '',
              'Показатели каждой строки относятся к собственной сессии; время включает ожидание её субагентов.', '',
              table(['Агент', 'Время, с', 'Пик контекста', 'Входные токены', 'Выходные токены', 'LLM-шаги', 'Сессия'], tree_rows(tree)), '']
    (out / f'{sid}.md').write_text('\n'.join(detail) + '\n', encoding='utf-8')


def main():
    if len(sys.argv) != 4:
        raise SystemExit('Usage: python collect_stats.py <session_id> <skills|subagents> <project>')
    sid, architecture, project = sys.argv[1:]
    if architecture not in ('skills', 'subagents'):
        raise SystemExit('Architecture must be skills or subagents')
    tree = collect_tree(sid)
    report = build_report(tree, architecture, project)
    save_results(report, tree)
    print(json.dumps(report, ensure_ascii=True, indent=2))
    print('Reports saved in benchmark/')


if __name__ == '__main__':
    main()
