"""The next living version of Natural Biology beside its live version, a place at a time, as a page.

Usage: python3 snapshot_page.py LIVE.md MOTION.json NOTES.json > PAGE.md
Reads the live file, the edits of the motion and the notes; writes a markdown page to standard output.
A place: its section, the living sentence as it is live, and as it is next, with the notes it is from by name.
"""
import json, re, sys

live = open(sys.argv[1], encoding='utf-8').read()
E = json.load(open(sys.argv[2], encoding='utf-8'))
I = {i['ref']: i for i in json.load(open(sys.argv[3], encoding='utf-8'))}
heads = [(m.start(), m.group(1)) for m in re.finditer(r'^#{2,3} (.*)$', live, re.M)]

def section(pos):
    s = None
    for p, h in heads:
        if p <= pos: s = h
    return s

def sentence_at(pos):
    """The living sentence ending at or holding pos."""
    a = max(live.rfind('. ', 0, pos - 1), live.rfind('\n', 0, pos - 1))
    return live[a + 1:pos].strip()

places = []
for e in E:
    key = e.get('old') or e.get('anchor')
    p = live.find(key)
    if e['op'] == 'replace':                    # a re-said place shown as its whole sentence, live and next
        a = max(live.rfind('. ', 0, p), live.rfind('\n', 0, p))
        a = 0 if a < 0 else (a + 2 if live[a] == '.' else a + 1)
        z = p + len(key)
        b1, b2 = live.find('. ', z), live.find('\n', z)
        b = min(x for x in (b1 + 1 if b1 >= 0 else len(live), b2 if b2 >= 0 else len(live)))
        if key.rstrip().endswith(('.', ':')) and live[z:z + 1] in ('\n', ' ') and b1 != z - 1:
            b = z if key.rstrip().endswith('.') else b
        places.append((p, e, 'replace', live[a:b].strip(), (live[a:p] + e['new'] + live[z:b]).strip()))
    elif e['op'] == 'after_text':
        places.append((p + len(key), e, 'after', sentence_at(p + len(key)), e['new'].strip()))
    else:
        end = live.find('\n\n', p + len(key))
        places.append((end, e, 'after', sentence_at(end), e['new'].strip()))
places.sort(key=lambda t: (t[0], E.index(t[1])))

out = []
w = out.append
w('Incoming · v410opusbio · 27 November 2026\n')
w('# The next living version of Natural Biology, a place as it is live and as it is next\n')
w('*Exhibit SEVENTEEN Natural Biology · Stable-Forming Social Organisms, live at v402mgr, its next living version v410opusbio. '
  'A place: its section, the living sentence as it is live, and the sentence as it is next, with the notes of the gathering file it is from, by name. '
  'A sentence new in the next version is laid beside the living sentence it follows. No word here is an authority over the living files; '
  'a place enters a living file by a partner\'s word and a going through with nothing found, both. '
  'A sentence here is a quotation, of the live file or of its next version, its marks of bold and italic passed over.*\n')
cur = None
for k, (p, e, kind, a, b) in enumerate(places, 1):
    s = section(p)
    if s != cur:
        w(f'\n## At *{s}*\n'); cur = s
    names = []
    for r in e['refs']:
        if r in I:
            names.append('Natural Biology ' + I[r]['name'])
        else:
            names.append('from v408primes\' page for other living homes, its sentence ' + r.split()[-1] + ', an is of both')
    w(f'**{k}.** From: {"; ".join(names)}.\n')
    if kind == 'replace':
        w(f'- As it is live: *{a.replace("*", "")}*')
        w(f'- As it is next: *{b.replace("*", "")}*\n')
    else:
        w(f'- Beside it, as it is live: *{a.replace("*", "")}*')
        w(f'- New in the next version: *{b.replace("*", "")}*\n')
sys.stdout.write('\n'.join(out) + '\n')
