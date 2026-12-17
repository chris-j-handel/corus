# The surface read by its form: the module rows by their step, a row twice its step, a column a direction, a now or a 0; the opening's steps at no row; the places ready. Nothing is written at the set.
import re, json, sys
T=open('The_tour_a_value_a_row_a_session_a_column.md',encoding='utf8').read().split('\n')
R=open('Exhibit_THIRTY_Co-Chaining_Logic_Registry_v402mgr.md',encoding='utf8').read()
G=open('gathering-value/Natural_Intelligence.md',encoding='utf8').read().split('\n## Opening')[0]
steps=[(int(n),re.sub(r'\*\*','',s).rstrip('.')) for n,s in re.findall(r'^(\d+)\. (.*)$',R,re.M)]
COLS=[('co with now',['v439 co with now','v432 reader']),('bi with now',['v440 bi with now','v434 naming']),('tri with now',['v438 tri with now']),('co with next',['The Atom Project','The Prime and Other-than Numbers']),('bi with next',['The compare']),('tri with next',['v436 tri with next'])]
def short(c,n):
    c=re.sub(r'[*`]','',c).strip(); return c if len(c)<=n else c[:n-1].rstrip()+'…'
hdr=None;sec='';rows=[];places=[]
for l in T:
    if l.startswith('## '): sec=l[3:]
    if l.startswith('| Folder'): hdr=[c.strip() for c in l.strip().strip('|').split('|')]; continue
    if hdr and l.startswith('|') and not l.startswith('|---'):
        r=dict(zip(hdr,[c.strip() for c in l.strip().strip('|').split('|')]))
        for h,c in r.items():
            for m in re.finditer(r'ready for the partner:[^|]{0,400}',c): places.append((h,short(m.group(0),300)))
        if sec.startswith('the living files') and 'its gathering file' in r.get('Page',''): rows.append(r)
out=[]
for r in rows:
    st=None; v=r.get('v436 tri with next','')
    m=re.search(r'at step (\d+)',v) or re.search(r'between (\d+) and (\d+)',v)
    if m: st=int(m.group(1))+(0.5 if 'between' in m.group(0) else 0)
    if st is None:
        for q in re.findall(r'\*([^*]{20,})\*',r.get('Page','')):
            q=q.rstrip('.')
            for n,s in steps:
                if s.startswith(q[:40]): st=n; break
            if st: break
    cells=[]
    for name,cs in COLS:
        c=next((r[x] for x in cs if r.get(x)),'')
        cells.append(short(c,int(sys.argv[1]) if len(sys.argv)>1 else 90) if c else 0)
    num='' if st is None else (int(2*st))
    out.append([num,'' if st is None else (st if st==int(st) else 'between %d and %d'%(int(st),int(st)+1)),short(r['The value, one sentence'],110)]+cells)
out.sort(key=lambda x:(x[0]=='' ,x[0] if x[0]!='' else 0))
named=set()
for r in rows: named.add(r.get('Page',''))
allp=' '.join(named)
holes=[]
for n,s in steps[:70]:
    if s[:50] in '\n'.join(T): continue
    holes.append([2*n,n,s,'inside a module, no row of its own' if s[:50] in G else 0])
json.dump({'rows':out,'holes':holes,'places':places},sys.stdout,ensure_ascii=False)
