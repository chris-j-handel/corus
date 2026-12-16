#!/usr/bin/env python3
"""Twins at the one table: two rows of one value laid apart, read for their migrating into one.
    python3 -I kits/Gathering_Value_Kit/sieve/twins_at_the_table.py [threshold]
Each pair of rows whose value sentences are the same or nearly the same (cosine at or above the threshold, 0.9) is listed
with the lines they are at, the columns both have a now at, and of those the columns where the two nows are the same:
the distance between two rows is not their lines but their nows, and two rows with the same nows at the same columns are
one row, the later dissolving into the earlier by the twin's form, `one with the row at line N`. Nothing is written."""
import re,sys,os,collections,math
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
th=float(sys.argv[1]) if len(sys.argv)>1 else 0.9
rows=[]; cols=None
for n,l in enumerate(open('The_tour_a_value_a_row_a_session_a_column.md',encoding='utf-8').read().split('\n'),1):
    if l.startswith('| Folder'): cols=[c.strip() for c in l.strip('|').split('|')]; continue
    if cols and l.startswith('|') and not l.startswith('|--'):
        cs=[c.strip() for c in l.strip('|').split('|')]
        d=dict(zip(cols,cs)); d['_line']=n; rows.append(d)
def vec(t):
    w=re.findall(r"[a-z][a-z'-]+",t.lower()); c=collections.Counter(w); s=math.sqrt(sum(v*v for v in c.values())) or 1; return {k:v/s for k,v in c.items()}
V=[vec(r.get('The value, one sentence','')) for r in rows]
out=0
for a in range(len(rows)):
    for b in range(a+1,len(rows)):
        s=sum(V[a][k]*V[b].get(k,0) for k in V[a])
        if s<th: continue
        ra,rb=rows[a],rows[b]
        skip={'Folder','Page','The value, one sentence','Kind','_line'}
        both=[c for c in ra if c in rb and c not in skip and ra[c] and rb[c] and ra[c] not in ('—','-') and rb[c] not in ('—','-')]
        same=[c for c in both if ra[c]==rb[c]]
        out+=1
        print(f"lines {ra['_line']} and {rb['_line']}, apart {rb['_line']-ra['_line']}, the same {s:.2f}: {ra.get('The value, one sentence','')[:80]}")
        print(f"   columns both have a now at: {len(both)} {both}; the same now: {len(same)} {same}")
print(f"{out} twin pairs at the table")
