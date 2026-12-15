"""The gems of the one table, by kind: a row carrying a gem in any session's column, printed by kind with its folder, its page, its value and the gem's words, read from the one table at the set's root. A maker deciding nothing. Executed from the set's root: python3 -I "incoming/v430 help prime/instruments/the_gems_by_kind_from_the_one_table.py" """
import re, sys
p = 'The_tour_a_value_a_row_a_session_a_column.md'
L = open(p, encoding='utf-8').read().split('\n')
kinds = ['logic', 'Lean proving', 'illustrating', 'kit', 'method', 'other']
names = ['v427captain', 'v428living-object', 'v430 help prime', 'v431 help captain']
gems = {k: [] for k in kinds}
for l in L:
    if not l.startswith('| v4'):
        continue
    c = [x.strip() for x in l.strip()[1:-1].split('|')]
    if len(c) < 9:
        continue
    cols = c[4:8]
    saying = ''
    for i, col in enumerate(cols):
        m = re.search(r'(a gem of [^;·|]+|gem of (?:value|method)[^;·|]*)', col)
        if m:
            saying = m.group(0).strip() + ' (' + names[i] + ')'
            break
    if not saying:
        continue
    who = [names[i] for i, col in enumerate(cols) if 'gem' in col]
    gems.setdefault(c[3], []).append((c[0], c[1], c[2], saying, who))
print('The gems of the one table, by kind, a gem a line: the folder, the page, the value, the gem as the first column naming it says it, and the sessions marking it.\n')
for k in kinds:
    rows = gems.get(k, [])
    print(f'## {k}: {len(rows)} gems\n')
    for f, pg, v, s, who in rows:
        print(f'- {f} · {pg} · {v}\n    {s}; marked by {", ".join(who)}')
    print()
