"""The gathering file as it would be with the next living version: each note entered leaves, all or none.

Usage: python3 gathering_next.py GATHERING.md NOTES.json MOTION.json OUT.md
A note entered is one a motion's edit names as its source; it leaves whole. A note waiting whose quoted living
sentence is re-said by the motion has its quote renewed to the sentence as it is next (the motion's own re-saying).
Each line taken away stands once, or nothing is written. It decides nothing.
"""
import json, sys
g, notes, motion, out = sys.argv[1:5]
L = open(g, encoding='utf-8').read().split('\n')
I = {i['ref']: i for i in json.load(open(notes, encoding='utf-8'))}
E = json.load(open(motion, encoding='utf-8'))
entered = {r for e in E for r in e['refs'] if r in I}
gone = [I[r]['text'] for r in entered]
for t in gone:
    if L.count(t) != 1:
        sys.exit('NOTHING WRITTEN: a note stands %d times: %s' % (L.count(t), t[:80]))
L = [l for l in L if l not in set(gone)]
for e in E:                                   # a waiting note's quote renewed with a re-said sentence's opening
    if e['op'] != 'replace':
        continue
    for k, l in enumerate(L):
        if l.startswith('- ') and e['old'] in l and ('— at "' in l or '" →' in l):
            L[k] = l.replace(e['old'], e['new'])
open(out, 'w', encoding='utf-8').write('\n'.join(L))
print(f'{len(gone)} notes entered and taken away; written {out}')
