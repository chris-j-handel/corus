"""Natural Biology's gathering file, its health read droplet by droplet, all or none at all: nothing written.

A partner's word of 30 November at v410opusbio, as said:
    yes do no harm improving to all the value droplets in the natural biology gathering file is valuable aiming now for us
The managing's way of a healthy gathering file, v402mgr's page of 15 November: each value once, in natural naming, at the
living sentence it is of, and each concern by its two sides; a repetition dissolves into the droplet having its value.
This instrument has the gathering file and the living file of Natural Biology before it and says, droplet by droplet:
its part, its kind, whether a possible incohering's quoted sentence is in the living file now, whether its words are whole
in a longer droplet, and whether two droplets quote one same sentence. A line says is or is-not; it decides nothing.

Usage, from the repository's root:
    python3 -I incoming/v410opusbio/instruments/natural_biology_gathering_file_health.py . [csv-path]
"""
import csv
import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else '.'
out = sys.argv[2] if len(sys.argv) > 2 else None
gather = open(os.path.join(root, 'gathering-value', 'Natural_Biology.md'), encoding='utf-8').read().split('\n')
living = open(os.path.join(root, 'Exhibit_SEVENTEEN_Natural_Biology_v402mgr.md'), encoding='utf-8').read()


def flat(s):
    s = s.replace('*', '').replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip().lower()


living_flat = flat(living)
drops, part = [], ''
for i, line in enumerate(gather, 1):
    if line.startswith('#'):
        part = line.lstrip('#').strip()
        continue
    if not line.startswith('- '):
        continue
    m = re.match(r'- \*\*(Possible incohering|Possible exploring|An explaining)\*\* · (.*)', line)
    if m:
        kind, body = m.group(1), m.group(2)
    else:
        tag = re.search(r'\*\((possible exploring|possible incohering|an explaining)[^)]*\)\*\s*$', line)
        kind, body = (tag.group(1).capitalize() if tag else 'Head or droplet, untagged'), line[2:]
    quoted = ''
    if kind == 'Possible incohering':
        q = re.match(r'"(.+?)" →', body)
        quoted = q.group(1) if q else ''
    drops.append({'line': i, 'part': part.split(' — ')[0][:60], 'kind': kind, 'body': body, 'quoted': quoted})

for d in drops:
    d['quote_in_living'] = ('' if not d['quoted'] else ('is' if flat(d['quoted']) in living_flat else 'is-not'))
    fb = flat(re.sub(r'\*\((possible|an) [^)]*\)\*\s*$', '', d['body']))
    d['flat'] = fb
for d in drops:
    longer = [e['line'] for e in drops if e is not d and len(e['flat']) > len(d['flat']) and d['flat'] and d['flat'] in e['flat']]
    d['whole_in_longer'] = ' '.join(map(str, longer))
by_quote = {}
for d in drops:
    if d['quoted']:
        by_quote.setdefault(flat(d['quoted']), []).append(d['line'])
for d in drops:
    same = by_quote.get(flat(d['quoted']), []) if d['quoted'] else []
    d['same_quote'] = ' '.join(str(x) for x in same if x != d['line'])

kinds = {}
for d in drops:
    kinds[d['kind']] = kinds.get(d['kind'], 0) + 1
print(f"is     {len(drops)} droplets read, in {len(set(d['part'] for d in drops))} parts: " + ', '.join(f'{v} {k.lower()}' for k, v in sorted(kinds.items())))
inc = [d for d in drops if d['kind'] == 'Possible incohering' and d['quoted']]
gone = [d for d in inc if d['quote_in_living'] == 'is-not']
print(f"is     {len(inc)} possible incoherings quote a sentence; {len(inc) - len(gone)} of the sentences are in the living file now, {len(gone)} are not, word for word")
whole = [d for d in drops if d['whole_in_longer']]
print(f"is     {len(whole)} droplets whole in a longer droplet: " + ', '.join(f"{d['line']} in {d['whole_in_longer']}" for d in whole))
twins = sorted({tuple(sorted([d['line']] + [int(x) for x in d['same_quote'].split()])) for d in drops if d['same_quote']})
print(f"is     {len(twins)} sentences quoted by two droplets or more: " + ', '.join('-'.join(map(str, t)) for t in twins))
if out:
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['line', 'part', 'kind', 'quote_in_living', 'whole_in_longer', 'same_quote', 'opening_words'])
        for d in drops:
            w.writerow([d['line'], d['part'], d['kind'], d['quote_in_living'], d['whole_in_longer'], d['same_quote'], d['body'][:120]])
