"""The managing's pass, read from the set and deciding nothing: the one table's rows by state, the rows the compare reads apart, the rows no column fills, the rows with no gathered mark on the project's side and on the other-than side, the gathering files that moved today with their added lines, every address in the project's gathering file a file in the set or not, and the set's own check. Executed from the set's root: python3 -I "incoming/v430 help prime/instruments/the_managing_s_pass_from_the_set.py" """
import re, os, subprocess, glob
T = 'The_tour_a_value_a_row_a_session_a_column.md'
L = open(T, encoding='utf-8').read().split('\n')
names = ['v427captain', 'v428living-object', 'v430 help prime', 'v431 help captain']
rows = []
for i, l in enumerate(L):
    if not l.startswith('| v4'):
        continue
    c = [x.strip() for x in l.strip()[1:-1].split('|')]
    if len(c) != 12:
        continue
    rows.append((i + 1, c))
print('The managing\'s pass, read from the set.\n')
print(f'## The one table: {len(rows)} rows')
kinds = {}
for n, c in rows:
    kinds[c[3]] = kinds.get(c[3], 0) + 1
print('by kind: ' + ', '.join(f'{k} {v}' for k, v in sorted(kinds.items(), key=lambda x: -x[1])))
empties = {nm: [n for n, c in rows if c[4 + j].strip() == ''] for j, nm in enumerate(names)}
print('a column empty at rows: ' + '; '.join(f'{nm} {len(v)}' for nm, v in empties.items()))
apart = [(n, c[0], c[1][:50], c[8][:90]) for n, c in rows if 'apart' in c[8].lower() and 'the same' not in c[8].lower()[:12]]
print(f'\n## The compare reads apart at {len(apart)} rows')
for a in apart:
    print(f'- row {a[0]} · {a[1]} · {a[2]} · {a[3]}')
nocomp = [n for n, c in rows if c[8].strip() == '']
print(f'\n## The compare not yet read at {len(nocomp)} rows' + (f': rows {nocomp[:12]}{"…" if len(nocomp) > 12 else ""}' if nocomp else ''))
nogath = [(n, c[0], c[1][:45], c[3]) for n, c in rows if c[11].strip() == '']
print(f'\n## No gathered mark at {len(nogath)} rows')
for g in nogath[:40]:
    print(f'- row {g[0]} · {g[1]} · {g[2]} · {g[3]}')
if len(nogath) > 40:
    print(f'- and {len(nogath) - 40} more')
print('\n## The gathering files that moved today')
out = subprocess.run(['git', 'log', '--since=midnight', '--numstat', '--format=%h %s', '--', 'gathering-value/'], capture_output=True, text=True).stdout
added = {}
for l in out.split('\n'):
    m = re.match(r'^(\d+)\t(\d+)\t(gathering-value/.+)$', l)
    if m:
        added[m.group(3)] = added.get(m.group(3), 0) + int(m.group(1))
for f, a in sorted(added.items(), key=lambda x: -x[1]):
    print(f'- {f}: {a} lines added')
G = open('gathering-value/The_Prime_and_Other-than_Numbers.md', encoding='utf-8').read()
paths = set(re.findall(r'`([^`]+)`', G))
missing = [q for q in (p.split(',')[0].strip() for p in paths) if ('/' in q or q.endswith(('.md', '.png', '.py', '.lean', '.txt', '.html', '.csv'))) and not os.path.exists(q.rstrip('/'))]
secs = re.findall(r'^### (\d\.\d .+)$', G, re.M)
fed = {}
for s in secs:
    i = G.index('### ' + s); j = G.find('\n### ', i + 5); j = j if j > 0 else G.find('\n## ', i + 5)
    fed[s] = G[i:j].count('\n- **')
unfed = [s for s, v in fed.items() if v == 0]
print(f"\n## The project's gathering file: {sum(fed.values())} droplets under {len(secs)} sections; sections with none: {unfed if unfed else 'none'}")
print(f"addresses not a file in the set: {missing if missing else 'none'}")
chk = subprocess.run(['python3', '-I', 'kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/check_set.py', '.'], capture_output=True, text=True).stdout.strip().split('\n')[-1]
print(f"\n## The set's check: {chk}")
