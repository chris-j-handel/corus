#!/usr/bin/env python3
"""The aiming reading: the four states a droplet across the gathering files, and each file's library by most-likely.
    python3 -I kits/Gathering_Value_Kit/sieve/aiming_reading.py [<file title> ...]   (titles list the droplets aimed at them)"""
import re,glob,sys,collections,os
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
END=re.compile(r' · most likely: (?P<now>.+?)(?: · prior: (?P<prior>.+?))?\s*$')
tot=0;k=collections.Counter();lib=collections.defaultdict(list);modules=0;taken=0;dissolved=0
for g in sorted(glob.glob('gathering-value/*.md')):
    for n,l in enumerate(open(g,encoding='utf-8').read().split('\n'),1):
        if not l.startswith('- '): continue
        if l.startswith('- ~~'):
            if 'dissolved into' in l or 'taken,' in l: taken+=1
            else: dissolved+=1
            continue
        if 'a suggesting improved freely' in l: modules+=1; continue
        tot+=1; m=END.search(l)
        if not m: k['unaimed']+=1; continue
        a=m.group('now').strip()
        if ' · taken,' in a or a.startswith('taken,'): k['taken, living at a module']+=1
        elif 'passed by' in a or 'passed back by' in a or ' · passed' in a: k['passed, re-aimed']+=1
        else: k['drawn in, its sentence named' if ', drawn in by ' in a else 'aimed, unanswered']+=1
        if m.group('prior') and m.group('prior').strip()==a: k['bothbothed, now the same as prior']+=1
        if m.group('prior') and 'passed' in m.group('prior') and ('passed' in a): k['passed twice, a row for a captain']+=1
        f=a.split(',')[0].strip(); lib[f].append((g.split('/')[-1][:-3].replace('_',' '),n,a,m.group('prior')))
print(f"droplets {tot}: "+', '.join(f"{x} {y}" for x,y in k.items())+f"; taken into modules {taken}; dissolved {dissolved}; modules floating {modules}")
print("libraries by most-likely (unanswered; drawn in; taken; passed):")
def state(a): return 'taken' if (' · taken,' in a or a.startswith('taken,')) else ('passed' if ('passed by' in a or 'passed back by' in a or ' · passed' in a) else ('drawn in' if ', drawn in by ' in a else 'unanswered'))
for f,v in sorted(lib.items(),key=lambda x:-sum(1 for _ in x[1] if state(_[2])=='unanswered')):
    c=collections.Counter(state(_[2]) for _ in v); print(f"  {c['unanswered']:5} unanswered; {c['drawn in']:4} drawn in; {c['taken']:4} taken; {c['passed']:4} passed  {f}")
for t in sys.argv[1:]:
    print(f"\n--- aimed at {t}:")
    for own,n,a,p in lib.get(t,[]): print(f"  {own} line {n}: {a}"+(f" · prior: {p}" if p else ''))
