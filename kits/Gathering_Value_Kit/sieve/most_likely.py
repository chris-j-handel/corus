#!/usr/bin/env python3
"""The sieve sieving: one most-likely aiming parity at the end of each droplet of a gathering file.

    python3 -I kits/Gathering_Value_Kit/sieve/most_likely.py [--dry] [<gathering file> ...]

With no file named, every gathering file. With --dry, nothing is written; the reading is printed.
A droplet's ending is `· most likely: <aim>` and, once re-aimed, `· most likely: <now> · prior: <the one before>`;
only one prior is carried. The aim is found by exactness, the first that fits:
  0 its own file's sentence: a quoted sentence in its own living file, or an opening *With <its own file>*,
    is its own file's at that sentence's section   -> <own file>, at <section>, its own sentence
    (a now passed back to its own file is given its section the same, the passing kept)
  1 the prime project's own words               -> The Prime and Other-than Numbers, at <words>
  2 a science's own words, two distinct        -> Natural Chemistry | Physics | Biology | Medicine, at <words>
  3 its own living file's section, by the section's words (only for droplets at no section)
  4 a living file named by its title, outside code spans and the closing citation -> <file>, its title named
  5 a twin at high word-likeness in its file    -> one with the droplet at line N
  6 every sentence process talk by its words    -> artifact, process talk by its words
  7 a quoted living sentence no longer there    -> prior, the quoted sentence not in the living file now
  8 faint, by words shared with a living file's bold names
A droplet already ending with a most-likely is re-aimed only if a more exact aim is found; its old aim becomes the prior.
Two hands, one form: each hand writes its own now at a droplet's end and the now there before becomes the prior; replacing is
fearless, the prior staying readable, and the other hand accepts or rejects by what it writes next. Affirming is writing the same
now again, now and prior reading the same: two in a row the same is the item bothbothed, and an expert answers a bothbothed item
first. Nothing older than the one prior is carried. Each hand pulls before it writes; where two hands wrote one ending at once,
the later writer keeps its own as now and the other's as prior.
"""
import re,sys,glob,collections,os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)
DRY='--dry' in sys.argv; FILES=[a for a in sys.argv[1:] if not a.startswith('--')] or sorted(glob.glob('gathering-value/*.md'))
END=re.compile(r' · most likely: (?P<now>.+?)(?: · prior: (?P<prior>.+?))?\s*$')
OLD=re.compile(r' · (?:a possibling for|the quoted sentence|artifact possibly|alike with)[^\n]*?(?= · most likely:| · a possibling for| · the quoted sentence| · artifact possibly| · alike with|$)')
GENERIC=set('living file files sentence sentences self selves thing things now prior next existing parity parities other others universe universal set sets same-existing possibling observing discovering changing moment opening ending naming explaining improving resolving method value values droplet gathering living-file section part registry exhibit is-or-is-not binary nothing all none between scale form forms name names word words'.split())
def living_of(g):
    name=g.split('/')[-1][:-3]
    c=[p for p in glob.glob('*_v402mgr.md') if p.endswith('_'+name+'_v402mgr.md') or p==name+'_v402mgr.md']
    return c[0] if c else None
TITLES=[re.sub(r'^Exhibit_[A-Z-]+_','',p)[:-len('_v402mgr.md')].replace('_',' ') for p in glob.glob('*_v402mgr.md')]
TITLE_PATS=[(t,re.compile(r'\b'+re.escape(t)+r'\b')) for t in TITLES if t!='Me']+[('The Prime and Other-than Numbers',re.compile(r'Prime and Other-than Numbers'))]
PRIME=re.compile(r'\b(prime|primes|composite|composites|other-than numbers?|round of six|the fives|the device|box of now|factors of|prime gaps?|twin primes|conjectur\w+|coprime|p × q|goldbach|riemann|mersenne|prime pairs?|prime numbers?|the primes)\b',re.I)
SCI={'Natural Physics':r'\b(photon|photons|electron|electrons|quark|quarks|gravity|gravitational|mass|momentum|wavelength|frequency|vacuum|magnet\w*|electric\w*|entropy|thermodynamic\w*|relativity|quantum|planck|boson|fermion|neutrino|spacetime|velocity|acceleration|kinetic)\b',
 'Natural Chemistry':r'\b(atom|atoms|molecule|molecules|benzene|carbon|hydrogen|oxygen|nitrogen|electron shell|valence|covalent|ionic|isotope|chemical|reaction|reactions|catalys\w*|enzyme|acid|alkali|polymer|crystal|lattice)\b',
 'Natural Biology':r'\b(cell|cells|organism|organisms|species|protein|proteins|dna|rna|gene|genes|genome|neuron|neurons|mitochondri\w*|membrane|evolution|metabolism|glucose|bacteria|virus|colony|queen|mammal|photosynthesis|ribosome)\b',
 'Natural Medicine':r'\b(patient|patients|disease|diseases|symptom\w*|diagnos\w*|therapy|therapies|clinical|immune|immunity|infection|inflammation|tumou?r|cancer|dose|dosing|placebo|healing|wound|fever)\b'}
SCI_PATS={k:(2 if k in ('Natural Physics','Natural Chemistry') else 3,re.compile(v,re.I)) for k,v in SCI.items()}
PROC=re.compile(r"\*Read|\bsection \d|\bsentence \d|\bsentences? [0-9a-z]{1,3}\b|the asking|candidate|current understanding|executed|\bitem\b|this cell|this droplet|the table|the row\b|the page\b|the managing|the captain|the partner|the session|v4\d\d|the window|the exchange|\bsaid\b|says|according|the reading|the maker|open, one binary|is-or-is-not\?|tracked|the record|the offer|the draft|the plan\b|the kit|the check\b|a note|the note|the standard|\bwe \b|\bI \b|\byou\b",re.I)
VOCAB={}
for p in glob.glob('*_v402mgr.md'):
    name=re.sub(r'^Exhibit_[A-Z-]+_','',p)[:-len('_v402mgr.md')].replace('_',' ')
    ws=set(b.strip().lower().rstrip('.') for b in re.findall(r'\*\*([^*\n]{3,40})\*\*',open(p,encoding='utf-8').read()))
    VOCAB[name]={w for w in ws if len(w)>=6 and w not in GENERIC and not w.startswith('number:') and ' · ' not in w}
DF=collections.Counter(w for ws in VOCAB.values() for w in ws)
FAINT={n:[(w,re.compile(r'\b'+re.escape(w)+r'\b')) for w in ws if DF[w]<=2] for n,ws in VOCAB.items()}
RANK={'prime':1,'science':2,'section':3,'named':4,'twin':5,'artifact':6,'prior':7,'faint':8}
def rank_of(aim):
    if aim is None: return 99
    if 'its own sentence' in aim or 'its own' in aim or 'passed' in aim or 'taken' in aim: return 0   # an expert's answer: the instrument leaves it
    if aim.startswith('The Prime and Other-than Numbers, at'): return 1
    if re.match(r'Natural (Chemistry|Physics|Biology|Medicine), at [a-z]',aim): return 2
    if 'its title named' in aim: return 4
    if aim.startswith('one with'): return 5
    if aim.startswith('artifact'): return 6
    if aim.startswith('prior,'): return 7
    if 'faint' in aim: return 8
    if ', ' in aim: return 3   # a section, or a concept a hand named: as exact as a section
    return 50
def section_model(lf):
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
    except ImportError: return None
    secs=[];cur=None
    for l in open(lf,encoding='utf-8').read().split('\n'):
        m=re.match(r'^## (\d+(?:\.\d+)?)\s+(.+)',l) or re.match(r'^# ([A-Z-]+) · (.+)',l)
        if m: cur=[(m.group(1)+' '+m.group(2).strip()) if l.startswith('## ') else (m.group(1)+' · '+m.group(2).strip()),[]]; secs.append(cur); continue
        if cur is not None and l.strip() and not l.startswith('#'): cur[1].append(l)
    if not secs: return None
    vec=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True,stop_words='english'); S=vec.fit_transform([n+' '+' '.join(t) for n,t in secs])
    return vec,S,[n for n,t in secs]
def run(g):
    own=g.split('/')[-1][:-3].replace('_',' '); lf=living_of(g)
    lines=open(g,encoding='utf-8').read().split('\n'); sec=None
    idx=[];secs={}
    for i,l in enumerate(lines):
        if l.startswith('## '): sec=l[3:].strip(); continue
        if l.startswith('- ') and not l.startswith('- ~~') and 'a suggesting improved freely' not in l: idx.append(i); secs[i]=sec
    lt=re.sub(r'\s+',' ',re.sub(r'\*\*|\*','',open(lf,encoding='utf-8').read())) if lf else ''
    # the living file's sections with their text, for a quoted sentence's own section
    lsecs=[]
    if lf:
        cur='Opening'; buf=[]
        for l in open(lf,encoding='utf-8').read().split('\n'):
            m=re.match(r'^## (\d+(?:\.\d+)?)\s+(.+)',l) or re.match(r'^# ([A-Z-]+) · (.+)',l)
            if m: lsecs.append((cur,re.sub(r'\s+',' ',re.sub(r'\*\*|\*','',' '.join(buf))))); cur=(m.group(1)+' '+m.group(2).strip()) if l.startswith('## ') else (m.group(1)+', '+m.group(2).strip()); buf=[]; continue
            buf.append(l)
        lsecs.append((cur,re.sub(r'\s+',' ',re.sub(r'\*\*|\*','',' '.join(buf)))))
    OWNRX=re.compile(r'^- (?:\*\*[^*]+\*\* · )?(?:With |For |By |At )?(?:'+re.escape(own)+r"(?:'s (?:gathering file|opening|contents|title|subtitle))?|This file|this file)\b")
    model=section_model(lf) if lf else None
    # twins
    twins={}
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.neighbors import NearestNeighbors
        bodies=[END.sub('',lines[i]) for i in idx]
        if len(bodies)>=5:
            X=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True).fit_transform(bodies)
            d,nb=NearestNeighbors(metric='cosine',radius=0.2).fit(X).radius_neighbors(X)
            for a,js in enumerate(nb):
                o=[idx[b]+1 for b in js if b!=a]
                if o: twins[idx[a]]=sorted(o)[:3]
    except ImportError: pass
    counts=collections.Counter(); changed=0
    for k,i in enumerate(idx):
        l=lines[i]; m=END.search(l); old=m.group('now').strip() if m else None; body=OLD.sub('',END.sub('',l)).rstrip()
        if old is not None and END.sub('',l).rstrip()!=body: pass
        low=body.lower(); aim=None
        clean=re.sub(r'`[^`]*`','',body); clean=re.sub(r' — at "[^"]*"\s*$','',clean)
        if lsecs:
            q=re.search(r'· "([^"]{15,})"',body) or re.search(r'(?:With |its |the )\*([^*]{20,})\*',body)
            qq=re.sub(r'\s+',' ',re.sub(r'\*\*|\*','',q.group(1)).strip())[:70] if q else None
            hit=next((n for n,txt in lsecs if qq and qq in txt),None)
            if hit: aim=f"{own}, at {hit}, its own sentence"
            elif OWNRX.search(body) and model:
                vec,S,names=model; x=vec.transform([body]); s=(x@S.T).toarray()[0]; j=s.argmax()
                aim=f"{own}, at {names[j].replace(' · ', ', ')}, its own sentence"
        if aim is None and own!='The Prime and Other-than Numbers':
            w=sorted(set(h.lower() for h in PRIME.findall(body)))
            if len(w)>=2 or any(' ' in x or '-' in x for x in w): aim=f"The Prime and Other-than Numbers, at {', '.join(w[:3])}"
        if aim is None:
            for kname,(n,rx) in SCI_PATS.items():
                if kname==own: continue
                w=sorted(set(h.lower() for h in rx.findall(body)))
                if len(w)>=n: aim=f"{kname}, at {', '.join(w[:3])}"; break
        if aim is None and model and secs[i] in ('Droplets','Is-not',None):
            vec,S,names=model; x=vec.transform([body]); s=(x@S.T).toarray()[0]; j=s.argmax()
            if s[j]>=0.05: aim=f"{own}, at {names[j].replace(' · ', ', ')}"
        if aim is None:
            hits=[t for t,rx in TITLE_PATS if t!=own and rx.search(clean)]
            if hits: aim=f"{hits[0]}, its title named"
        if aim is None and i in twins: aim="one with the droplet at line "+", ".join(map(str,twins[i]))
        if aim is None:
            ss=[x for x in re.split(r'(?<=[.;!?])\s+',body[2:]) if len(x)>=25]
            if ss and all(PROC.search(x) for x in ss): aim="artifact, process talk by its words"
        if aim is None and lt and (body.startswith('- **Possible incohering** · "') or body.startswith('- **Possible exploring** · "')):
            q=re.search(r'· "([^"]{15,})"',body)
            if q and re.sub(r'\s+',' ',re.sub(r'\*\*|\*','',q.group(1)).strip())[:80] not in lt: aim="prior, the quoted sentence not in the living file now"
        if aim is None:
            sc={}
            for n,pl in FAINT.items():
                if n==own: continue
                w={x for x,rx in pl if rx.search(low)}
                if w: sc[n]=(len(w),sorted(w)[:2])
            if sc: n,h=max(sc.items(),key=lambda x:x[1][0]); aim=f"{n}, faint, by words shared: {', '.join(h[1])}"
        if aim is None: counts['none']+=1; continue
        counts[list(RANK)[rank_of(aim)-1] if rank_of(aim)<=8 else 'other']+=1
        prior=m.group('prior').strip() if (m and m.group('prior')) else None
        pb=re.match(r'^'+re.escape(own)+r', its own, (passed(?: back)? by .+)$',old) if old else None
        if old is None:
            lines[i]=body+' · most likely: '+aim; changed+=1
        elif pb and 'its own sentence' in aim:
            lines[i]=body+' · most likely: '+aim.replace(', its own sentence',', its own, '+pb.group(1))+(' · prior: '+prior if prior else ''); changed+=1
        elif rank_of(aim)<rank_of(old) and aim!=old:
            lines[i]=body+' · most likely: '+aim+' · prior: '+old; changed+=1
        elif rank_of(old)!=0 and (OLD.search(l) or ' · ' in old):
            lines[i]=body+' · most likely: '+old.replace(' · ', ', ')+(' · prior: '+prior if prior else ''); changed+=1
    if changed and not DRY: open(g,'w',encoding='utf-8').write('\n'.join(lines))
    print(f"{g.split('/')[-1]}: {len(idx)} droplets; {'would change' if DRY else 'changed'} {changed}; "+', '.join(f"{k} {v}" for k,v in counts.most_common()))
for g in FILES: run(g)
