#!/usr/bin/env python3
"""The sessions' hand-offs indexed by kind: the parts of a session's pages for a next session, for resuming, of value, at
a glance, across the sessions, of concerns for a partner, of a next direction or a next living version, and of second hands
at the offers, by their headings word for word, gathered under the kinds a partner named at the winding down
(the aim; the plans and next; opportunities; concerns; incoherings and what is open) and the kinds a next explorer reads
by (to enter by; the value; the method). A heading is under all the kinds its words have; a heading with none is under
the kinds its page's name has, with its page's name said, and else under Other parts. A heading is a session's own words, and its place is its file and line.
usage: python3 the_hand-offs_indexed_by_kind_made.py SET OUT_MD
SET: a copy of the set at origin/main. The sessions are the living ones of The_sessions_now_in_plain_words.csv, the
managing apart."""
import subprocess, re, sys, os, csv
R, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
def git(*a): return subprocess.run(['git', '-C', R] + list(a), capture_output=True, text=True).stdout
KINDS = [
 ('The aim, met or not', r'\baims?\b|aiming'),
 ('The plans and next', r'new plan|\bnext\b|continue|resum|goes on|ready to go|to execute'),
 ('Opportunities', r'opportunit'),
 ('Concerns, askings and needs', r'concern|asking|\bneeds?\b'),
 ('Incoherings and what is open', r'incoher|\bopen\b|not done|not met|to weigh|four ways'),
 ('To enter by, the current progress, and places', r'enter|begin from|places|land|arriving|in short|for a partner dropping in|progress|^now$|^prior|at a turn|last look|its prior to its break|twentieth turn'),
 ('The value', r'value|\bdone\b|\bfound|things of value|settled'),
 ('The method, its learning and a working set-up', r'method|learning|set-up|\bchecks\b|instruments|executing|workspace|the window'),
 ("Science's side, apart", r'science'),
 ('With the other sessions and the managing', r'other sessions|the sessions|managing|^offers$'),
]
PAGES = r'/(For_the_next|For_a_next|For_a_partner_|Resuming_|The_value_of_|A_glance_at_|Across_the_sessions|The_next_living_version_of_|for_the_next_direction|A_second_hand_at_the_sessions_open_offers)'   # widened at v412pvnp's found of 30 November, 11:03
plain = [r['session'] for r in csv.DictReader(open(os.path.join(HERE, '..', 'The_sessions_now_in_plain_words.csv'), encoding='utf-8'))
         if r['living or prior'] == 'living' and r['session'] != 'v409mgr' and not r['doing now in plain words'].startswith('Joined')]   # the sessions joined after the winding down have no hand-off
found = {k: [] for k, _ in KINDS}; other = []; pages = {}
for s in plain:
    fs = [f for f in git('ls-tree', '--name-only', 'origin/main', f'incoming/{s}/').split('\n') if re.search(PAGES, f)]
    pages[s] = fs
    for f in fs:
        for i, l in enumerate(git('show', f'origin/main:{f}').split('\n'), 1):
            m = re.match(r'^#{2,3} (.+)$', l)
            if not m: continue
            h = m.group(1).strip(); hit = False
            for k, pat in KINDS:
                if re.search(pat, h, re.I): found[k].append((s, h, f, i, '')); hit = True
            if not hit:   # a heading of no kind by its words: under its page's kinds by the page's name, its page's name said
                pk = [k for k, pat in KINDS if re.search(pat, os.path.basename(f)[:-3].replace('_', ' '), re.I)]
                for k in pk: found[k].append((s, h, f, i, ", by its page's name"))
                if not pk: other.append((s, h, f, i, ''))
L = ['Incoming · v409mgr · 30 November 2026 · the sessions\' hand-offs indexed by kind, made by an instrument', '',
     '# The sessions\' hand-offs, indexed by kind', '',
     '*Made by `instruments/the_hand-offs_indexed_by_kind_made.py` from the set. A heading is a session\'s own words, in italics, with its file and line; a heading is under all the kinds its words have. No word here has authority.*', '',
     '## The pages indexed', '']
for s in plain:
    L.append(f'- **{s}**: ' + ('; '.join(f'`{f}`' for f in pages[s]) if pages[s] else 'none yet'))
for k, _ in KINDS + [('Other parts', None)]:
    rows = found[k] if k != 'Other parts' else other
    L += ['', f'## {k}', '']
    for s, h, f, i, by in rows:
        L.append(f'- **{s}** · *{h}* · `{f}`, line {i}{by}')
    if not rows: L.append('- none')
open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(sum(len(v) for v in found.values()), 'places under the kinds,', len(other), 'other parts,', sum(len(v) for v in pages.values()), 'pages')
