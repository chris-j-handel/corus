#!/usr/bin/env python3
"""The spreading: how a resolving spreads into the surface, all-parity, after a visit.
    python3 -I kits/Gathering_Value_Kit/sieve/spreading.py "<phrase>" [<phrase> ...]
For each phrase, a resolving's own words: the gathering files and the modules carrying it now, the living files carrying it,
and the droplets answered with it, struck or taken, naming it. A resolving spread is at several files and at modules;
a resolving at one file only is not yet spread. Nothing is written."""
import re,glob,sys,os,collections
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
for ph in sys.argv[1:]:
    rx=re.compile(re.escape(ph),re.I)
    files=collections.Counter(); modules=collections.Counter(); struck=collections.Counter(); living=collections.Counter()
    for g in sorted(glob.glob('gathering-value/*.md')):
        own=g.split('/')[-1][:-3].replace('_',' ')
        for l in open(g,encoding='utf-8').read().split('\n'):
            if not rx.search(l): continue
            files[own]+=1
            if 'a suggesting improved freely' in l: modules[own]+=1
            if l.startswith('- ~~'): struck[own]+=1
    for p in sorted(glob.glob('*_v402mgr.md')):
        t=re.sub(r'^Exhibit_[A-Z-]+_','',p)[:-len('_v402mgr.md')].replace('_',' ')
        n=sum(1 for l in open(p,encoding='utf-8') if rx.search(l))
        if n: living[t]+=n
    print(f"{ph!r}: at {len(files)} gathering files, {sum(modules.values())} modules at {len(modules)} files, {sum(struck.values())} droplets struck with it, {len(living)} living files")
    print("  gathering:",', '.join(f"{f} {n}" for f,n in files.most_common(8)))
    if modules: print("  modules:",', '.join(f"{f} {n}" for f,n in modules.most_common(8)))
    if living: print("  living:",', '.join(f"{f} {n}" for f,n in living.most_common(6)))
