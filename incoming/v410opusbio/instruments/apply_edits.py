"""Writes one living-file motion from a list of edits, all or none, deciding nothing.

Usage: python3 apply_edits.py PRIOR.md EDITS.json NEXT.md VERSION

An edit is {"id", "refs", "op", ...}:
  replace       "old" -> "new"; old stands once in the prior
  after_para    "anchor" stands once; "new" is laid as a paragraph of its own after the paragraph holding the anchor
  after_text    "anchor" stands once; "new" is laid straight after the anchor, in its paragraph (a sentence added)
Each anchor and each old is found in the prior as it is, before any edit, so two edits never lean on each other;
two edits at one place are laid in their list's order. The version line takes VERSION.
"""
import json, re, sys

prior_p, edits_p, next_p, version = sys.argv[1:5]
s = open(prior_p, encoding='utf-8').read()
E = json.load(open(edits_p, encoding='utf-8'))
errors, spots = [], []          # (position, order, kind, length, text)
for k, e in enumerate(E):
    key = e.get('old') if e['op'] == 'replace' else e.get('anchor')
    n = s.count(key) if key else 0
    if n != 1:
        errors.append(f"{e['id']}: stands {n} times: {(key or '')[:90]}")
        continue
    i = s.find(key)
    if e['op'] == 'replace':
        spots.append((i, k, 'replace', len(key), e['new']))
    elif e['op'] == 'after_text':
        spots.append((i + len(key), k, 'insert', 0, e['new']))
    elif e['op'] == 'after_para':
        j = s.find('\n\n', i + len(key))
        j = len(s.rstrip('\n')) if j == -1 else j
        spots.append((j, k, 'insert', 0, '\n\n' + e['new'].strip('\n')))
    else:
        errors.append(f"{e['id']}: no such op {e['op']}")
# no two replacements overlap
reps = sorted((p, p + l, k) for p, k, kind, l, _ in spots if kind == 'replace')
for a, b in zip(reps, reps[1:]):
    if b[0] < a[1]:
        errors.append(f'edits {E[a[2]]["id"]} and {E[b[2]]["id"]} overlap')
for p, k, kind, l, _ in spots:
    if kind == 'insert':
        for a0, a1, kk in reps:
            if a0 < p < a1:
                errors.append(f'{E[k]["id"]} lands inside the replacement {E[kk]["id"]}')
if errors:
    print('NOTHING WRITTEN, all or none:'); [print('  ', x) for x in errors]; sys.exit(1)
out, last = [], 0
for p, k, kind, l, text in sorted(spots, key=lambda t: (t[0], t[1])):
    out.append(s[last:p]); out.append(text); last = p + l
out.append(s[last:])
t = ''.join(out)
first = t.split('\n', 1)[0]
t = t.replace(first, re.sub(r'v\d+[A-Za-z]*$', version, first), 1)
open(next_p, 'w', encoding='utf-8').write(t)
print(f'{len(E)} edits written; {len(s.split())} words to {len(t.split())} words: {next_p}')
