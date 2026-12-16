#!/usr/bin/env python3
"""The knots: the things most resistant to cohering, read from the unanswered droplets of the gathering files.
    python3 -I kits/Gathering_Value_Kit/sieve/knots.py                 the living sentences most quoted by unanswered droplets,
                                                                        with how many files quote each and how many name two sides
    python3 -I kits/Gathering_Value_Kit/sieve/knots.py <word> [<word> ...]   the unanswered droplets carrying each given word, by file
A knot is one concept said at several files' sentences, the unanswered droplets gathering at it; the largest knot is the most
resistant thing, for the partner's side first. Nothing is written."""
import re,glob,sys,os,collections
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
END=re.compile(r' · most likely: (?P<now>.+?)(?: · prior: (?P<prior>.+?))?\s*$')
norm=lambda s: re.sub(r'\s+',' ',re.sub(r'\*\*|\*','',s)).strip()
words=[w.lower() for w in sys.argv[1:]]
q=collections.Counter(); files=collections.defaultdict(set); both=collections.Counter(); byfile=collections.Counter(); tot=0
for g in sorted(glob.glob('gathering-value/*.md')):
    own=g.split('/')[-1][:-3].replace('_',' ')
    for l in open(g,encoding='utf-8').read().split('\n'):
        if not l.startswith('- ') or l.startswith('- ~~') or 'a suggesting improved freely' in l: continue
        m=END.search(l)
        if not m or 'taken' in m.group('now'): continue
        low=l.lower()
        if words:
            if all(re.search(r'(?<![\w-])'+re.escape(w)+r'(?![\w-])',low) for w in words): byfile[own]+=1; tot+=1
            continue
        mq=re.search(r'· "([^"]{15,})"',l)
        if mq:
            k=norm(mq.group(1))[:100]; q[k]+=1; files[k].add(own)
            if 'both sides open' in low or 'two sayings part' in low or 'two sides' in low: both[k]+=1
if words:
    print(f"unanswered droplets carrying {', '.join(words)}: {tot}");
    for f,n in byfile.most_common(): print(f"  {n:4}  {f}")
else:
    print("living sentences most quoted by unanswered droplets (droplets, files, two-sided):")
    for k,v in q.most_common(20): print(f"  {v:3} {len(files[k]):2} {both[k]:2}  {k}")
