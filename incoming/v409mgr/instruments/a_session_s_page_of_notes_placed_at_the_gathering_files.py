#!/usr/bin/env python3
"""A session's page of notes for the gathering files, placed: a note of the page's own form,
`- **kind** · At *a living sentence*: the note`, is placed at a copy of the next version, its words as they are, at the end
of the gathering section of its living sentence, in the gathering kit's form, `- **kind** · the note — at "the sentence"`.
A note whose sentence is not word for word in the next version's living file is placed at Droplets, in the page's own form,
a droplet with its quote, the kit's own way. A note placed already is passed over. No word of a note is altered.
usage: python3 -I a_session_s_page_of_notes_placed_at_the_gathering_files.py ROOT PAGE ADDED_OUT
The page's parts are headed `## n For <a living file's title>'s gathering file`, the title as the gathering file's name."""
import sys, os, re, glob
root, page, added_out = sys.argv[1], sys.argv[2], sys.argv[3]
norm = lambda s: re.sub(r'\s+', ' ', s.replace('*', '').replace('’', "'").replace('‘', "'")).strip()
def ver(p):
    m = re.search(r'_v(\d+)[A-Za-z]*\.md$', p); return int(m.group(1)) if m else 0
def living(t):
    c = [p for p in glob.glob(os.path.join(root, '*.md')) if re.match(r'^(Exhibit_[A-Z-]+_)?' + re.escape(t) + r'_v\d+[A-Za-z]*\.md$', os.path.basename(p))]
    return max(c, key=ver)
titles = [os.path.basename(p)[:-3] for p in glob.glob(os.path.join(root, 'gathering-value', '*.md'))]
def title_of(head):
    h = re.sub(r"[’']s? gathering file.*$", '', re.sub(r'^\d+ For (the )?', '', head)).replace(' ', '_')
    if h in titles: return h
    c = [t for t in titles if h.startswith(t)]
    return max(c, key=len) if c else None
def section(t, S):
    """The gathering heading of the living sentence S: its numbered section, or the nearest lead in bold above it that the gathering file heads a part with, or Opening."""
    L = open(living(t), encoding='utf-8').read().split('\n')
    G = open(os.path.join(root, 'gathering-value', t + '.md'), encoding='utf-8').read().split('\n')
    gh = {re.sub(r'^#+ ', '', g).strip(): g for g in G if re.match(r'^#{2,4} ', g)}
    hits = [i for i, x in enumerate(L) if norm(S) in norm(x)]
    if not hits: return None
    best = None
    for hit in hits:
        for k in range(hit, -1, -1):
            if re.match(r'^#{1,4} ', L[k]):
                h = re.sub(r'^#+ ', '', L[k]).strip()
                if h in gh: return gh[h]
                break
            m = re.match(r'^\*\*([^*]+?)\.?\*\*', L[k])
            if m and m.group(1).strip() in gh and best is None: best = gh[m.group(1).strip()]
    return best or gh.get('Opening') or gh.get('Head, the whole file')
notes, t = [], None
for l in open(page, encoding='utf-8').read().split('\n'):
    if l.startswith('## '):
        t = title_of(l[3:]) if re.match(r'^\d+ For ', l[3:]) else None
    elif l.startswith('- **') and t:
        m = re.match(r'^- \*\*([^*]+)\*\* · At \*(.+?)\*: (.*)$', l)
        if not m: sys.exit('a note of an other form: ' + l[:80])
        kind, S, body = m.groups()
        g = section(t, S) if '"' not in S else None
        notes.append((t, g or '## Droplets', f'- **{kind}** · {body} — at "{S}"' if g else l, bool(g)))
added, at_sentence, at_droplets = [], 0, 0
for t in sorted(set(n[0] for n in notes)):
    p = os.path.join(root, 'gathering-value', t + '.md')
    L = open(p, encoding='utf-8').read().split('\n')
    heads = []
    for f, h, x, ok in notes:
        if f == t and h not in heads: heads.append(h)
    for h in heads:
        hi = [i for i, l in enumerate(L) if l.strip() == h.strip()]
        assert len(hi) == 1, (t, h, hi)
        nx = next(i for i in range(hi[0] + 1, len(L) + 1) if i == len(L) or re.match(r'^#{2,4} ', L[i]))
        at = nx
        while at > hi[0] + 1 and not L[at - 1].strip(): at -= 1
        new = [x for f, hh, x, ok in notes if f == t and hh == h and x not in L]
        if at == hi[0] + 1 and new: new = [''] + new
        L[at:at] = new
        added += [x for x in new if x]
    open(p, 'w', encoding='utf-8').write('\n'.join(L))
for f, h, x, ok in notes:
    if x in added: at_sentence += ok; at_droplets += (not ok)
open(added_out, 'w', encoding='utf-8').write('\n\n'.join(added) + '\n')
print(len(notes), 'notes of the page;', len(added), 'placed:', at_sentence, 'at a living sentence,', at_droplets, 'at Droplets')
for f, h, x, ok in notes: print('  ', f[:24].ljust(24), '|', h[:60])
