#!/usr/bin/env python3
"""A file-level now to a section-level one: each droplet whose now is `<file>, its title named` gets `<file>, at <section>` by that
living file's sections' words, the prior kept; and each now `<file>, its own, passed (back) by <hand>` gets its section the same,
`<file>, at <section>, its own, passed (back) by <hand>`, the passing and the prior kept. python3 -I kits/Gathering_Value_Kit/sieve/to_section.py [--dry]"""
import re,sys,glob,os,collections
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
DRY='--dry' in sys.argv
END=re.compile(r' · most likely: (?P<now>.+?)(?: · prior: (?P<prior>.+?))?\s*$')
from sklearn.feature_extraction.text import TfidfVectorizer
def model(lf):
    secs=[];cur=None
    for l in open(lf,encoding='utf-8').read().split('\n'):
        m=re.match(r'^## (\d+(?:\.\d+)?)\s+(.+)',l) or re.match(r'^# ([A-Z-]+) · (.+)',l)
        if m: cur=[(m.group(1)+' '+m.group(2).strip()) if l.startswith('## ') else (m.group(1)+', '+m.group(2).strip()),[]]; secs.append(cur); continue
        if cur is not None and l.strip() and not l.startswith('#'): cur[1].append(l)
    if not secs: return None
    vec=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True,stop_words='english'); S=vec.fit_transform([n+' '+' '.join(t) for n,t in secs]); return vec,S,[n for n,t in secs]
living={re.sub(r'^Exhibit_[A-Z-]+_','',p)[:-len('_v402mgr.md')].replace('_',' '):p for p in glob.glob('*_v402mgr.md')}
models={}; c=collections.Counter(); changed=0
for g in sorted(glob.glob('gathering-value/*.md')):
    lines=open(g,encoding='utf-8').read().split('\n'); ch=0
    for i,l in enumerate(lines):
        if not l.startswith('- ') or l.startswith('- ~~'): continue
        m=END.search(l)
        if not m: continue
        now=m.group('now').strip()
        mm=re.match(r'^(.+?), its title named$',now) or re.match(r'^(.+?), its own, (passed(?: back)? by .+)$',now)
        if not mm: continue
        f=mm.group(1); tail=mm.group(2) if mm.lastindex==2 else None
        if f not in living: continue
        if f not in models: models[f]=model(living[f])
        if not models[f]: continue
        vec,S,names=models[f]; body=END.sub('',l); x=vec.transform([body]); s=(x@S.T).toarray()[0]; j=s.argmax()
        if s[j]<0.05: continue
        if tail: lines[i]=body.rstrip()+f' · most likely: {f}, at {names[j]}, its own, {tail}'+(f" · prior: {m.group('prior').strip()}" if m.group('prior') else ''); ch+=1; c[f]+=1
        else: lines[i]=body.rstrip()+f' · most likely: {f}, at {names[j]} · prior: {now}'; ch+=1; c[f]+=1
    if ch and not DRY: open(g,'w',encoding='utf-8').write('\n'.join(lines))
    changed+=ch
print(('would change' if DRY else 'changed'),changed,'file-level nows to section-level, prior kept;',', '.join(f'{f} {n}' for f,n in c.most_common(8)))
