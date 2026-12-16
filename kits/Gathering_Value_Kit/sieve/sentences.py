#!/usr/bin/env python3
"""Sentences by words: every sentence of the gathering files carrying all the words given, with its file, line and the droplet's aim.
    python3 -I kits/Gathering_Value_Kit/sieve/sentences.py <word> [<word> ...] [--file <title words>] [--show N] [--count]
A word matches whole, case ignored; a number matches as a number. Each word added narrows the set; what stays is the stable form.
Nothing is written."""
import re,sys,glob,os,collections
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
args=[a for a in sys.argv[1:]]; show=12; filt=None; count='--count' in args
if '--show' in args: show=int(args[args.index('--show')+1]); del args[args.index('--show'):args.index('--show')+2]
if '--file' in args: filt=args[args.index('--file')+1].lower(); del args[args.index('--file'):args.index('--file')+2]
words=[a for a in args if not a.startswith('--')]
pats=[re.compile(r'(?<![\w-])'+re.escape(w)+r'(?![\w-])',re.I) for w in words]
END=re.compile(r' · most likely: (?P<now>.+?)(?: · prior: (?P<prior>.+?))?\s*$')
hits=[];byfile=collections.Counter()
for g in sorted(glob.glob('gathering-value/*.md')):
    own=g.split('/')[-1][:-3].replace('_',' ')
    if filt and filt not in own.lower(): continue
    for n,l in enumerate(open(g,encoding='utf-8').read().split('\n'),1):
        if not l.startswith('- ') or l.startswith('- ~~'): continue
        m=END.search(l); aim=m.group('now').strip() if m else ''
        body=END.sub('',l)[2:]
        for s in re.split(r'(?<=[.;!?])\s+',body):
            if len(s)>=20 and all(p.search(s) for p in pats): hits.append((own,n,s.strip(),aim)); byfile[own]+=1
print(f"words {words}: {len(hits)} sentences in {len(byfile)} files; "+', '.join(f"{f} {c}" for f,c in byfile.most_common(8)))
if not count:
    for own,n,s,aim in hits[:show]: print(f"  [{own[:20]} {n}] {s[:220]}"+(f"  ⟶ {aim[:50]}" if aim else ''))
    if len(hits)>show: print(f"  … {len(hits)-show} more")
