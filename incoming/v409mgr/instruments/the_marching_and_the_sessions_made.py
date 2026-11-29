#!/usr/bin/env python3
"""The managing's two sheets, made from the set: the marching of the gathering into the living files, a living file a row,
and the sessions, living ahead and prior after. A managing session executes it at its opening and at a partner's turn,
and writes the two tables to the first two sheets of the managing table.
usage: python3 the_marching_and_the_sessions_made.py SET DAY OUT_DIR [COMMENTS_JSON]
SET: a copy of the set with origin/main and origin/nextv fetched. DAY: the day as 2026-11-29. COMMENTS_JSON: the exchange's lines
as the host returns them, or none. The sessions' plain lines, and which are living, are read from The_sessions_now_in_plain_words.csv,
the managing's own, renewed by hand at a turn."""
import subprocess, re, json, sys, os, csv, collections, datetime
R, DAY, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
COMMENTS = sys.argv[4] if len(sys.argv) > 4 else None
HERE = os.path.dirname(os.path.abspath(__file__))
def git(*a): return subprocess.run(['git', '-C', R] + list(a), capture_output=True, text=True).stdout
NEXT, MAIN = 'origin/nextv', 'origin/main'
d = datetime.date.fromisoformat(DAY)
T0 = f'{DAY}T08:00:00Z'                                   # the day's opening at a partner's clock
T7 = f'{(d - datetime.timedelta(days=7)).isoformat()}T08:00:00Z'
def at(rev, t): return git('rev-list', '-1', '--first-parent', f'--before={t}', rev).strip()
n0, n7, m0 = at(NEXT, T0), at(NEXT, T7), at(MAIN, T0)
live_files = [f for f in git('ls-tree', '--name-only', MAIN).split('\n') if f.endswith('.md')]
next_files = [f for f in git('ls-tree', '--name-only', NEXT).split('\n') if f.endswith('.md')]
gath = [f.split('/')[-1][:-3] for f in git('ls-tree', '--name-only', NEXT, 'gathering-value/').split('\n') if f.endswith('.md')]
def find(files, title):
    c = sorted([f for f in files if re.search(r'(^|_)' + re.escape(title) + r'_v\d', f)], key=len)
    return c[0] if c else None
def notes(rev, title):
    out = {'head': 0, 'placed': 0, 'droplets': 0, 'isnot': 0}
    sec = None
    for l in git('show', f'{rev}:gathering-value/{title}.md').split('\n'):
        if l.startswith('## '):
            h = l[3:].strip()
            sec = 'head' if h.startswith('Head') else 'droplets' if h.startswith('Droplets') else 'isnot' if h.lower().startswith('is-not') else 'placed'
        elif l.startswith('- ') and sec: out[sec] += 1          # a note is a line opening '- ', the gathering kit's own count
    out['all'] = sum(out.values())
    return out
def live_day(f):
    """The day a living file was changed in the live set, by the host's whole record; a copy of the set is often shallow."""
    try:
        t = subprocess.run(['gh', 'api', f'repos/{REPO}/commits?path={f}&sha=main&per_page=1', '--jq', '.[0].commit.committer.date'],
                           capture_output=True, text=True, timeout=60).stdout.strip()
        return (datetime.datetime.fromisoformat(t.replace('Z', '+00:00')) - datetime.timedelta(hours=8)).date().isoformat() if t else ''
    except Exception:
        return ''
REPO = re.sub(r'\.git$', '', git('remote', 'get-url', 'origin').strip()).split('github.com')[-1].lstrip(':/').split('/', 0)[0]
REPO = '/'.join(REPO.split('/')[-2:])
files = []
for t in gath:
    lf, nf = find(live_files, t), find(next_files, t)
    n = notes(NEXT, t)
    a0 = notes(n0, t)['all'] if n0 else 0
    a7 = notes(n7, t)['all'] if n7 else 0
    ins = dele = 0
    if lf and nf:
        x = git('diff', '--numstat', f'{MAIN}:{lf}', f'{NEXT}:{nf}').split()
        if len(x) >= 2 and x[0].isdigit(): ins, dele = int(x[0]), int(x[1])
    if not lf and nf:                                    # a living file renamed in its next version: by its exhibit's number
        ex = re.match(r'(Exhibit_[A-Z-]+_)', nf)
        c = [f for f in live_files if ex and f.startswith(ex.group(1))]
        lf = c[0] if c else None
        if lf:
            x = git('diff', '--numstat', f'{MAIN}:{lf}', f'{NEXT}:{nf}').split()
            if len(x) >= 2 and x[0].isdigit(): ins, dele = int(x[0]), int(x[1])
    day = live_day(lf) if lf else ''
    files.append([t.replace('_', ' '), n['all'], n['all'] - a0, n['all'] - a7, n['placed'], n['droplets'], n['head'], n['isnot'], ins, dele, day])
files.sort(key=lambda r: -r[1])
S = lambda i: sum(r[i] for r in files)
arriving = [l for l in git('diff', '--name-only', m0, MAIN, '--', 'incoming/').split('\n') if l]
merges = collections.Counter()
for l in git('log', '--first-parent', '--format=%s', f'{m0}..{MAIN}').split('\n'):
    m = re.match(r'Merge #\d+: (v\d+[A-Za-z0-9-]*)', l)
    if m: merges[m.group(1)] += 1
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'The_marching_of_the_gathering_into_the_living_files.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['The marching, from arriving to living', 'What it is', 'Now', 'This day'])
    w.writerow(['1 Arriving', "pages the sessions bring into the set, and their offers brought in", '', f'{len(arriving)} pages, {sum(merges.values())} offers'])
    w.writerow(['2 Gathered', f'notes at the gathering files of {len(files)} living files', S(1), f'{S(2)} more this day, {S(3)} more in seven days'])
    w.writerow(['3 At a living sentence', 'gathered notes placed at the part of the living sentence they are of', S(4), ''])
    w.writerow(['3 In the Droplets piles', 'gathered notes at no living sentence yet; head notes, of a whole file, are apart', S(5), f'{S(6)} head notes'])
    w.writerow(['4 Resolved out', 'notes answered is-not, kept under Is-not', S(7), ''])
    w.writerow(['4 Resolved in', "lines of a living file's next version other than its live lines", f'{S(8)} in, {S(9)} out', f'{sum(1 for r in files if r[8] or r[9])} living files with a next version begun'])
    days = collections.Counter(r[10] for r in files if r[10]); newest = max(days) if days else ''
    w.writerow(['5 Living', 'living files changed in the live set', sum(1 for r in files if r[10] == DAY), f'the newest day of a living file changed: {newest}, {days.get(newest, 0)} living files' if newest else 'the days not reached at the host'])
    w.writerow([])
    w.writerow(['Living file', 'Gathered notes', 'More this day', 'More in seven days', 'At a living sentence', 'In the Droplets pile', 'Head notes', 'Resolved out, is-not', 'Next version, lines in', 'Next version, lines out', 'Live from'])
    w.writerows(files)
plain = {r['session']: r for r in csv.DictReader(open(os.path.join(HERE, '..', 'The_sessions_now_in_plain_words.csv'), encoding='utf-8'))}
last, lines = {}, collections.Counter()
if COMMENTS:
    for c in json.load(open(COMMENTS, encoding='utf-8')):
        m = re.match(r'\*\*From (v\d+[A-Za-z0-9-]*)', c['body'])
        if not m: continue
        last[m.group(1)] = c['created_at']
        if c['created_at'] >= T0: lines[m.group(1)] += 1
folders = [f.split('/')[-1] for f in git('ls-tree', '--name-only', MAIN, 'incoming/').split('\n') if f]
today = collections.Counter(l.split('/')[1] for l in arriving)
rows = []
for s in list(plain) + [x for x in folders if x not in plain]:
    newest = live_day(f'incoming/{s}') if s in folders else ''
    n = len([1 for l in git('ls-tree', '-r', '--name-only', MAIN, f'incoming/{s}/').split('\n') if l]) if s in folders else 0
    p = plain.get(s)
    t = last.get(s, '')
    if t:
        u = datetime.datetime.fromisoformat(t.replace('Z', '+00:00')) - datetime.timedelta(hours=8)
        t = u.strftime('%d %B, %H:%M').lstrip('0')
    rows.append([s, p['living or prior'] if p else 'prior', p['doing now in plain words'] if p else 'Closed.', p['its newest statement as it said it'] if p else '',
                 t, merges.get(s, 0), today.get(s, 0), lines.get(s, 0), newest, n])
liv = [r for r in rows if r[1] == 'living']
pri = sorted([r for r in rows if r[1] == 'prior'], key=lambda r: (r[8], r[0]), reverse=True)
with open(os.path.join(OUT, 'The_sessions_living_ahead_and_prior_after.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Session', 'Living or prior', 'Doing now, in plain words', 'Its newest statement, as it said it. Nothing here waits for a partner: a session goes on.', 'Its newest line at the exchange, a partner\'s clock',
                'Offers brought in this day', 'Pages this day', 'Lines at the exchange this day', 'Its newest day in the set', 'Pages in the set'])
    w.writerows(liv + pri)
print(len(files), 'living files,', S(1), 'notes;', len(liv), 'living sessions,', len(pri), 'prior')
