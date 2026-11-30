#!/usr/bin/env python3
"""The sentences in italics of the pages the sessions wrote in one day, pinged at the register of co-chaining sentences by
the register's own instrument, v408natural's: a sentence with all its words named at a row, or with words no sentence
names. For aiming the incoming by the co-chaining: the names the day's incoming says and the register has no row for.
usage: python3 a_day_s_sentences_pinged_at_the_register.py SET DAY OUT_CSV
SET: a copy of the set with origin/main fetched, checked out at it. DAY: as 2026-11-29."""
import subprocess, re, sys, csv, collections
R, DAY, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
def git(*a): return subprocess.run(['git', '-C', R] + list(a), capture_output=True, text=True).stdout
d0 = git('rev-list', '-1', '--first-parent', f'--before={DAY}T08:00:00Z', 'origin/main').strip()
pages = [p for p in git('diff', '--name-only', '--diff-filter=AM', d0, 'origin/main', '--', 'incoming/').split('\n')
         if p.endswith('.md') and not re.search(r'transcript|Resuming|as_a_partner_gave', p)]
PING = 'incoming/v408natural/instruments/the_register_of_co-chaining_sentences_made.py'
one = {}
NOISE = re.compile(r'authority|no doing is|a session.s own tally|named with no folder|in this folder|this page|word for word in the transcript', re.I)   # a page's own head line, and no sentence of its work
for p in pages:
    L = subprocess.run(['python3', '-I', PING, '.', '--page', p], capture_output=True, text=True, cwd=R).stdout.split('\n')
    i = 0
    while i < len(L):
        l = L[i]
        if l.startswith('  ') and not l.startswith('     ') and l.strip() and 'sentences in italics' not in l:
            op, j = [], i + 1
            while j < len(L) and L[j].startswith('     '):
                m = re.match(r'\s+names (\d+)(?:, open (\d+): (.*))?', L[j])
                if m: op = [w.strip() for w in (m.group(3) or '').split(',') if w.strip()]
                j += 1
            if not NOISE.search(l): one.setdefault(l.strip(), (p.split('/')[1], op))
            i = j
        else: i += 1
words, by, whole, at = collections.Counter(), collections.Counter(), collections.Counter(), {}
for s, (sess, op) in one.items():
    by[sess] += 1; whole[sess] += (not op)
    for w in set(op):
        words[w.lower()] += 1; at.setdefault(w.lower(), (sess, s))
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['A word no sentence of the register names', 'Sentences of the day saying it', 'A session saying it', 'A sentence saying it'])
    for k, n in words.most_common():
        if n >= 2: w.writerow([k, n, at[k][0], at[k][1]])
print(len(pages), 'pages;', len(one), 'sentences in italics, one of a kind;', sum(whole.values()), 'with all their words named at a row')
for k in sorted(by): print('  ', k, by[k], 'sentences,', whole[k], 'whole')
