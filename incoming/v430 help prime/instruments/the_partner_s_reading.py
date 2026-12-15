"""The partner's reading, made from the set at a pass and deciding nothing: what moved since a moment, a session a line in its own commit words; what the compare reads apart, named; the sections of the project's document with no droplet; the rows with no gathered mark, named by folder and kind; the set's check. Names and states, no number as progress. Executed from the set's root: python3 -I "incoming/v430 help prime/instruments/the_partner_s_reading.py" [since, e.g. 2026-12-15T20:00:00Z] """
import re, os, subprocess, sys, datetime
since = sys.argv[1] if len(sys.argv) > 1 else (datetime.datetime.utcnow() - datetime.timedelta(hours=1)).strftime('%Y-%m-%dT%H:%M:%SZ')
T = 'The_tour_a_value_a_row_a_session_a_column.md'
L = open(T, encoding='utf-8').read().split('\n')
rows = []
for i, l in enumerate(L):
    if l.startswith('| v4'):
        c = [x.strip() for x in l.strip()[1:-1].split('|')]
        if len(c) == 12: rows.append((i + 1, c))
print(f"The partner's reading, from the set, since {since}.\n")
print('## What moved, a session a line, in its own words')
log = subprocess.run(['git', 'log', f'--since={since}', '--format=%an\t%s'], capture_output=True, text=True).stdout.strip().split('\n')
by = {}
for l in log:
    if '\t' not in l: continue
    who, msg = l.split('\t', 1)
    m = re.match(r'^(v4\d\d[a-z -]*?):\s*(.*)$', msg)
    who2, what = (m.group(1).strip(), m.group(2)) if m else ('the set', msg)
    by.setdefault(who2, []).append(what)
for who, msgs in by.items():
    print(f'- **{who}**: ' + '; '.join(msgs[:8]) + ('; and more' if len(msgs) > 8 else '') + '.')
if not by: print('- nothing at main since then.')
print('\n## What the compare reads apart, each a state and not settled')
apart = [(c[0], c[1], c[8]) for n, c in rows if 'apart' in c[8].lower() and not c[8].lower().startswith('the same')]
seen = set()
for f, pg, cmp_ in apart:
    k = (f, pg.split(',')[0])
    if k in seen: continue
    seen.add(k); print(f'- {f}, {pg[:70]}: {cmp_.split("·")[0].strip()}')
if not apart: print('- none.')
G = open('gathering-value/The_Prime_and_Other-than_Numbers.md', encoding='utf-8').read()
secs = re.findall(r'^### (\d\.\d .+)$', G, re.M)
unfed = []
for s in secs:
    i = G.index('### ' + s); j = G.find('\n### ', i + 5); j = j if j > 0 else G.find('\n## ', i + 5)
    if G[i:j].count('\n- **') == 0: unfed.append(s)
print("\n## The project's document: sections with no droplet yet")
print('- ' + ('; '.join(unfed) if unfed else 'none; every section is fed.'))
print('\n## Rows of the one table with no gathered mark, by folder and kind')
grp = {}
for n, c in rows:
    if c[11].strip() == '': grp.setdefault(c[0], set()).add(c[3])
for f, ks in grp.items(): print(f"- {f}: {', '.join(sorted(ks))}")
if not grp: print('- none; every row says its state.')
miss = [q for q in (p.split(',')[0].strip() for p in set(re.findall(r'`([^`]+)`', G))) if ('/' in q or q.endswith(('.md', '.png', '.py', '.lean', '.txt', '.html', '.csv'))) and not os.path.exists(q.rstrip('/'))]
chk = subprocess.run(['python3', '-I', 'kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/check_set.py', '.'], capture_output=True, text=True).stdout.strip().split('\n')[-1]
print(f"\n## The set\n- every address in the project's gathering file a file in the set: {'yes' if not miss else 'no, ' + ', '.join(miss)}\n- the set's own check: {chk}")
