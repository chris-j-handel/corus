#!/usr/bin/env python3
"""usage: a_partner_s_askings_of_a_reply_s_form_gathered.py SET [said]

A partner's sayings, as the pared transcripts of the set have them, gathered a session a list,
and the ones speaking of a reply's form sorted a concept a row.
No saying is written in this page: a saying is where its session's pared page has it.
With the word  said  after SET, the opening of a saying is printed beside its concept, from that page.

A page's own marking of a partner's turn is the rule here. A page with no marking is gone through
by a partner's own hand: a paragraph opening with a small letter.
A saying's number is its place in this gathering's order of its page, and no name in that page.
"""
import sys, re, os

SET = sys.argv[1]
SAID = len(sys.argv) > 2 and sys.argv[2] == 'said'

def rd(p):
    return open(os.path.join(SET, p), encoding='utf-8').read()

def paras(t):
    return [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip()]

def small(p):
    q = p.lstrip('*>_ "“')
    return bool(q) and q[0].islower() and not q.startswith('http')

S = {}

def add(s, items, page):
    S.setdefault(s, []).extend({'page': page, 'n': i + 1, 'text': re.sub(r'\s+', ' ', x).strip()}
                               for i, x in enumerate(items) if x.strip())

I = 'incoming/'
# a numbered saying in italics
for s, p in (('v406geodesic2', I + 'v406geodesic2/The_transcripts_of_v406geodesic2_pared.md'),
             ('v408illustrating', I + 'v408illustrating/The_transcript_of_v408illustrating_pared.md'),
             ('v408primes', I + 'v408primes/The_transcript_of_v408primes_pared.md'),
             ('v407primes', I + 'v407primes/The_transcript_of_v407primes_pared.md'),
             ('v410primes', I + 'v410primes/The_transcript_of_v410primes_pared.md')):
    add(s, [m.group(1) for m in re.finditer(r'^\d+\. (?:\d+ November: )?\*(.+?)\*\s*$', rd(p), re.M)], p)
# a saying in italics at a list's mark
for s, p in (('v410illustrating', I + 'v410illustrating/The_transcript_of_v410illustrating_pared.md'),
             ('v411illustrating', I + 'v411illustrating/The_transcript_of_v411illustrating_pared.md')):
    t = rd(p)
    t = t[t.find("A partner's sayings"):]
    add(s, [m.group(1) for m in re.finditer(r'^- \*(.+?)\*(?: · saying \d+)?\s*$', t, re.M)], p)
# a saying set apart
p = I + 'v410euler/The_transcript_of_v410euler_pared.md'
add('v410euler', [m.group(1) for m in re.finditer(r'^> \*(.+?)\*\s*$', rd(p), re.M)], p)
p = I + 'v404mgr/This_sessions_transcript_whole_and_pared.md'
t = rd(p)
a = t.find("## 1. A partner's sayings")
b = t.find('\n## 2', a)
add('v404mgr', [m.group(1) for m in re.finditer(r'^- "(.+?)"?\s*$', t[a:b], re.M)], p)
# a turn named a partner's
p = I + 'v406me/The_transcript_of_v406me_pared.md'
add('v406me', [m.group(1) for m in re.finditer(r'^A partner, turn \d+:\n(.+?)(?=\n\nThe session:|\nThe session:)', rd(p), re.M | re.S)], p)
p = I + 'v406other2/The_transcript_of_v406other2_pared.md'
add('v406other2', [m.group(1) for m in re.finditer(r'^A partner,[^\n]*:\n(.+?)(?=\n\nThe session:|\nThe session:)', rd(p), re.M | re.S)], p)
p = I + 'v408mgr/The_transcript_of_v408mgr_pared.md'
add('v408mgr', [m.group(1).strip().strip('*') for m in re.finditer(r'^\*\*A partner:\*\*\n(.+?)(?=\n\*\*v408mgr:\*\*)', rd(p), re.M | re.S)], p)
p = I + 'v406aiming/The_transcript_of_v406aiming_pared.md'
add('v406aiming', [m.group(0) for m in re.finditer(r"^\*\*A partner[^\n]*", rd(p), re.M)], p)
# no marking: a partner's own hand
for s, p in (('v406all2', I + 'v406all2/The_transcript_of_v406all2_pared.md'),
             ('v406all2-2', I + 'v406all2-2/The_transcript_of_v406all2-2_pared.md'),
             ('v407nanding', I + 'v407nanding/The_transcript_of_v406networking_and_v407nanding_pared.md'),
             ('v406all', I + 'v406all2/The_transcript_given_to_v406all2_pared.md'),
             ('v406other', I + 'v406other2/The_transcript_given_to_v406other2_pared.md'),
             ('v406Reiman', I + 'v406Reiman/The_transcript_given_to_v406Reiman_pared.md')):
    t = rd(p)
    t = t[t.find('\n# ') + 1:]
    add(s, [x for x in paras(t.replace('```text', '').replace('```', ''))
            if small(x) and len(x) > 25 and not x.startswith(('- ', '* '))], p)

# a concept of a reply's form, and the words a saying of it has
C = [
 ('The conclusion leads, and the progress leads',
  r"conclusions? first|start with the progress|ending as a surprise|said plainly and it needs|no clear statement|only after the large concepts"),
 ('Plain ordinary naming: no machinery words, no file names, no numbers of things, no slang',
  r"speak in code|can not speak code|branch and pull|mechanical speak|file names and counting|slang|can not speak this language|ordinary (explaining|obvious)|weird (language|descri)|plain words|speak clearly|fuzzy speaking|fuzzying speaking|not at all sensemaking|live inside row numbers|not in this code|many words i can not understand"),
 ('One thing at a time, the hardest leading',
  r"one at a time|one per reply|most difficult thing|hardest (one|first)|always a hardest|largest one incohering|each time something concerning"),
 ('An asking is of a thing the session cannot resolve, with its whole explaining, and is no approval',
  r"you already (know|can answer)|idle questions|only one will cohere|asking me is|already known to your posing|waste a turn|has nothing to do with resolving|questions are not helpful|why are you asking me|question i want|not approving|what you need from me|fake asking"),
 ('Nothing waits on a partner, and a partner tracks nothing',
  r"never wait|waiting for me|waits for your word|is waiting is unhelpful|i do not track|what is waiting and why|unaware of any waiting|what are waiting offers|sit and wait|waiting about this sentence"),
 ('No word has authority, and none is quoted as a source',
  r"authority|do not quote|word quoting|who said what|my is\b|by my word|execute my words"),
 ('A partner sees the progress and the place of the value',
  r"i can not (yet )?see|how will i be able to see|visibility|snapshot|i want the visual|not clear enough to me|show that and|no way to trust|what is value are we discovering|is or is not discovering of value"),
 ('The interest is the cohering and incohering of sentences and the co-chaining: no graphs and no numbers of things',
  r"graphs and counts|incohering and cohering of the sentences|clutter|statistics of resolving|all this counting|no decimals"),
 ('Working, stalling, breaking and restoring, the goods and the bads said to one another',
  r"working and stalling and breaking and restoring|goods and bads"),
 ('One concept in a sentence',
  r"too many concepts|compound sentences|names are too many|compounding things|binary concepts inside"),
 ('Simpler and shorter, with nothing said twice',
  r"do not repeat|simpler|five ways|complex and burying|keep the wonderful list|bulleting of things with headers|not be able to read paragraphs|dense explaining|dropping all explaining"),
 ('Going on past the hard thing',
  r"better than this pace|quit too soon|keep going past|simply keep going|why are we drilling"),
 ("A session's transcript in this method is value, plain to a newcomer",
  r"session transcripts? to be valuable|value in our transcript|readable by anyone|unfamiliar new user|in this session transcr"),
 ("Sessions learn from one another's replies",
  r"learning and teaching each other|leader and teacher|read and share and help|co competence the replies|similar understanding|share to and from|stay connected to the work|methods of others|learnings arriving from"),
 ('No story, and no owners of parts',
  r"owners of parts|carry no story|story about our|no you and me|stories about anyone|story telling"),
 ('A rule that stalls is mended before the work, and a table is no gate',
  r"rules we have|rule seems|rules that were invented|not a gate|no gatings|stop constructing a method|dumb game"),
 ('One form at all sessions: prior to now to next, and the concerns',
  r"where we were are and are going|see the progress and find the next|drop in well informed|drop in and see"),
]
# a saying the words match and the concept is not of: gone through by hand, a session and its place
NOT = {
 2: {('v406Reiman', 65), ('v406me', 73)},
 3: {('v406other2', 52)},
 5: {('v406geodesic2', 17)},
 6: {('v404mgr', 47), ('v407primes', 48), ('v404mgr', 28)},
 10: {('v404mgr', 49)},
}

print(f"a partner's sayings gathered: {sum(len(v) for v in S.values())}, of {len(S)} sessions' pared pages")
seen = set()
for i, (name, pat) in enumerate(C):
    R = re.compile(pat, re.I)
    hits = [(s, x) for s in sorted(S) for x in S[s] if R.search(x['text']) and (s, x['n']) not in NOT.get(i, ())]
    seen |= {(s, x['n']) for s, x in hits}
    print(f"\n{i + 1}. {name}\n   said at: {', '.join(sorted({s for s, _ in hits}))}")
    if SAID:
        for s, x in hits:
            m = R.search(x['text'])
            a = max(0, m.start() - 60)
            print(f"     {s} {x['n']}: …{x['text'][a:a + 170]}")
print(f"\nsayings speaking of a reply's form: {len(seen)}")
ok = all(len(v) > 0 for v in S.values()) and len(seen) > 0
print('a page of the set with no saying found, is-or-is-not:', 'is-not' if ok else 'is')
sys.exit(0 if ok else 1)
