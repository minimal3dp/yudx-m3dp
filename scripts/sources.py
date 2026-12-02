#!/usr/bin/env python3
"""
Sources register for yudx-m3dp: render SOURCES.md and check third-party sources for updates.

Master data: data/sources.json (edit that, not SOURCES.md).

Usage (run from anywhere; Python 3.8+, git; no extra packages):
  python3 scripts/sources.py render              # rebuild SOURCES.md from data/sources.json
  python3 scripts/sources.py check               # compare recorded versions with upstream; writes data/checks/YYYY-MM-DD_sources-check.txt
  python3 scripts/sources.py check --pin         # also fill in versions that were never recorded (null)
  python3 scripts/sources.py accept <id>         # record the current upstream version for one source (after you've pulled the new files)

GitHub sources are checked per tracked path with the GitHub API (60 requests/hour without a token;
set GITHUB_TOKEN for more). Printables and manual sources can't be checked automatically: the report
lists their links and the 'page_updated' date to compare by eye.
"""
import datetime, json, os, subprocess, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'sources.json')
TODAY = datetime.date.today().isoformat()


def load():
    with open(DATA) as f:
        return json.load(f)


def save(d):
    with open(DATA, 'w') as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
        f.write('\n')


def gh_last_commit(repo, branch, path):
    q = {'sha': branch, 'per_page': '1'}
    if path:
        q['path'] = path
    url = f'https://api.github.com/repos/{repo}/commits?' + urllib.parse.urlencode(q)
    req = urllib.request.Request(url, headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'yudx-m3dp-sources'})
    tok = os.environ.get('GITHUB_TOKEN')
    if tok:
        req.add_header('Authorization', f'Bearer {tok}')
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.load(r)
    if not data:
        return None, None
    c = data[0]
    return c['sha'][:7], c['commit']['committer']['date'][:10]


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True, timeout=60)


def check_local_clone(s, out):
    path = os.path.expanduser(s.get('local_clone', ''))
    if not path:
        return
    if not os.path.isdir(os.path.join(path, '.git')):
        out.append(f'    local clone {s["local_clone"]}: not found')
        return
    local = git('-C', path, 'rev-parse', '--short=7', 'HEAD').stdout.strip()
    remote = git('-C', path, 'ls-remote', 'origin', f'refs/heads/{s.get("branch", "main")}').stdout.split()
    remote = remote[0][:7] if remote else '?'
    state = 'up to date' if local == remote else f'DIFFERS from upstream {remote} -> run `git -C {s["local_clone"]} pull`'
    out.append(f'    local clone {s["local_clone"]}: {local} ({state})')


def check(pin=False):
    d = load()
    out = [f'# Sources check {TODAY}', '# OK = unchanged since we took the files; UPDATED = upstream changed, review before using.', '']
    changed = False
    for s in d['sources']:
        out.append(f'[{s["id"]}] {s["name"]}')
        if s['kind'] == 'github':
            for path, rec in s['paths'].items():
                label = path or '(whole repo)'
                try:
                    sha, date = gh_last_commit(s['repo'], s.get('branch', 'main'), path)
                except Exception as e:
                    out.append(f'    {label}: CHECK FAILED ({e.__class__.__name__}: {e})')
                    continue
                if rec.get('commit') is None:
                    if pin:
                        rec.update(commit=sha, date=date); changed = True
                        out.append(f'    {label}: NOT RECORDED -> pinned {sha} ({date})')
                    else:
                        out.append(f'    {label}: NOT RECORDED; upstream is {sha} ({date}); run with --pin to record')
                elif sha and sha.startswith(rec['commit'][:7]):
                    out.append(f'    {label}: OK {sha} ({date})')
                else:
                    out.append(f'    {label}: UPDATED upstream {sha} ({date}); ours {rec["commit"]} ({rec.get("date")})')
            check_local_clone(s, out)
        else:
            out.append(f'    manual check: {s["url"]}  (recorded page date: {s.get("page_updated") or "none"})')
        out.append('')
    if changed:
        save(d)
    report = '\n'.join(out)
    print(report)
    os.makedirs(os.path.join(ROOT, 'data', 'checks'), exist_ok=True)
    with open(os.path.join(ROOT, 'data', 'checks', f'{TODAY}_sources-check.txt'), 'w') as f:
        f.write(report + '\n')


def accept(sid):
    d = load()
    s = next((x for x in d['sources'] if x['id'] == sid), None)
    if not s or s['kind'] != 'github':
        sys.exit(f'no GitHub source with id {sid}')
    for path, rec in s['paths'].items():
        sha, date = gh_last_commit(s['repo'], s.get('branch', 'main'), path)
        rec.update(commit=sha, date=date)
        print(f'{path or "(whole repo)"}: {sha} ({date})')
    s['retrieved'] = TODAY
    save(d)
    render()


def render():
    d = load()
    L = ['# Sources', '',
         'Every third-party file, design or idea used in this build. Generated from `data/sources.json` by '
         '`python3 scripts/sources.py render`; edit the JSON, not this file. '
         'Run `python3 scripts/sources.py check` to see whether anything changed upstream.', '',
         '## Used in the build', '',
         '| Source | Author | Version used | Retrieved | License | Used for | Local copy |',
         '|---|---|---|---|---|---|---|']
    for s in d['sources']:
        if s['kind'] == 'github':
            ver = '<br>'.join(f'`{p or "repo"}`: {r.get("commit") or "not recorded"}'
                              + (f' ({r["date"]})' if r.get('date') else '') for p, r in s['paths'].items())
        else:
            ver = f'page updated {s["page_updated"]}' if s.get('page_updated') else 'n/a'
        loc = '<br>'.join(f'`{p}`' for p in s.get('local_paths', [])) or '-'
        L.append(f'| [{s["name"]}]({s["url"]}) | {s["author"]} | {ver} | {s["retrieved"]} | {s["license"]} | {s["used_for"]} | {loc} |')
    notes = [s for s in d['sources'] if s.get('notes')]
    if notes:
        L += ['', '## Notes', '']
        L += [f'- **{s["name"]}:** {s["notes"]}' for s in notes]
    L += ['', '## Credits for video descriptions and posts', '', '```']
    L += [s['credit'] for s in d['sources'] if s.get('credit') and 'FILL IN' not in s['credit']]
    L += ['```']
    todo = [s['name'] for s in d['sources'] if 'FILL IN' in json.dumps(s)]
    if todo:
        L += ['', '## Missing source details', '']
        L += [f'- {n}: link, author or license not recorded. Fill in `data/sources.json`.' for n in todo]
    L += ['', '## Reviewed, not used', '', '| Design | Page updated | Why not |', '|---|---|---|']
    L += [f'| [{r["name"]}]({r["url"]}) | {r.get("page_updated") or "-"} | {r["why"]} |' for r in d.get('reviewed_not_used', [])]
    with open(os.path.join(ROOT, 'SOURCES.md'), 'w') as f:
        f.write('\n'.join(L) + '\n')
    print('wrote SOURCES.md')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('render', 'check', 'accept'):
        sys.exit(__doc__)
    if a[0] == 'render':
        render()
    elif a[0] == 'check':
        check(pin='--pin' in a)
    else:
        accept(a[1])
