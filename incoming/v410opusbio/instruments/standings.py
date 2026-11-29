"""Each note of Natural Biology's gathering file with its standing at the next living version, v410opusbio.

Usage: python3 standings.py NOTES.json MOTION.json OUT.csv
  NOTES.json   the gathering file's notes, written by items.py
  MOTION.json  the motion, its edits each with the notes it is from
Writes a note's name (six letters, as the main list names a line), its place, its kind, its standing, its reason,
and the edit it entered by. A standing is one of two: entered, at the next living version; or waiting, in the
gathering, with what it waits on. It decides nothing: a standing is this session's, for a partner's word.
"""
import csv, json, re, sys

I = json.load(open(sys.argv[1], encoding='utf-8'))
E = json.load(open(sys.argv[2], encoding='utf-8'))
entered = {}
for e in E:
    for r in e['refs']:
        if '#' in r:
            entered.setdefault(r, []).append(e['id'])

R = {  # a reason of its own, where a note waits on a particular thing
 'S-word': "two re-sayings or two sayings parting: a partner's word chooses",
 'S-partner': "a partner's saying beside it, re-said and not yet an is of both",
 'S-source': "an anticipated observing: it waits on its source opened",
 'S-open': "its own words have its relation still-possibling",
 'S-cohering': "an observing with no cohering sentence beside it, a meeting with natural torusing not yet said",
 'S-place': "no section yet: a droplet or a head note, for the gathering's passes to place",
}
OWN = {
 'H#1': ('S-open', "a possible tri-cycling of three stable forms; the head's own explaining has its two counts of three two subjects until a relation couples them"),
 'H#11': ('S-word', "it ends with an asking, a codon a number of the surface's 1 to 65, is-or-is-not?"),
 'H#12': ('S-word', "its closing sentence, a genome an artifact of prior living, waits with the concern at 4.7's *Copying is autorecursioning*"),
 'H#13': ('S-open', "an explaining of the head's tri-cycling, which waits"),
 'H#14': ('S-word', "a form for the contents: which form, the set's files having three, is a partner's word"),
 'H#15': ('S-word', "a concern beside 5.1's third axis: *in no line of the code, + and − its only two*"),
 '1.3#2': ('S-word', "two re-sayings at a floor: an atom a floor of non-living stable form alone, or 1.3's no floor re-said"),
 '1.3#7': ('S-word', "it ends with an asking: is a bacterium's or an archaeon's society a nucleus?"),
 '1.4#1': ('S-word', "a re-framing of a genome with no living sentence named; it waits with 4.7's copying concern"),
 '1.4#4': ('S-word', "three notes say a nothing between three ways; a partner's word"),
 '1.4#5': ('S-word', "three notes say a nothing between three ways; a partner's word"),
 '1.4#8': ('S-parts', "the plasmodesma's one membrane lining the pore from cell to cell parts from 1.4's *not another cell's interior directly*: a concern for a partner"),
 '1.4#9': ('S-parts', "the plasmodesma's one membrane lining the pore from cell to cell parts from 1.4's *not another cell's interior directly*: a concern for a partner"),
 '3.1#1': ('S-parts', "a cardiolipin mostly omega-6 at its four chains parts from 3.1's ratio within a hair of 1/φ²: a concern for a partner"),
 '3.1#2': ('S-parts', "3.1's ratio within a hair of 1/φ² parts from Natural Chemistry's *no universal ancestral value*: a concern for a partner"),
 '3.2#1': ('S-word', "its words are not whole: *breaks natural- of one hand*"),
 '3.3#10': ('S-parts', "left-coiling snail kinds living whole beside right-coiling ones part from 3.3's *rare or non-viable*; it waits on its sources opened"),
 '3.3#11': ('S-parts', "rests on the left-coiling snail observings, which wait on their sources"),
 '3.3#16': ('S-parts', "an aiming that shades a leaf least reads as a *for*, beside 2.3's setting the *for* down"),
 '3.3#17': ('S-partner', "a partner's saying beside it; *adaptation* reads as a *for*, beside 2.3"),
 '4.1#2': ('S-word', "the seed and spore concern: 4.1's *as a spore or a seed is inert* beside Natural Intelligence's *A dormant self is living*, three re-sayings"),
 '4.1#9': ('S-word', "the seed and spore concern: a second re-saying of 4.1's *as a spore or a seed is inert*"),
 '4.1#19': ('S-word', "the seed and spore concern: a third saying of a dormant seed"),
 '4.1#30': ('S-word', "the seed and spore concern, with a partner's saying beside it"),
 '4.1#36': ('S-word', "the seed and spore concern: a seed's waiting its own scale's"),
 '4.1#3': ('S-parts', "a dry seed's inward societies living part from 4.1's *a seed is inert*: with the seed and spore concern"),
 '4.1#4': ('S-parts', "a dormant spore's changing at a dye parts from 4.1's *a spore is inert*: with the seed and spore concern"),
 '4.1#5': ('S-parts', "with the seed and spore concern"),
 '4.1#7': ('S-parts', "with the seed and spore concern"),
 '4.1#10': ('S-parts', "with the seed and spore concern"),
 '4.1#11': ('S-parts', "with the seed and spore concern"),
 '4.1#12': ('S-parts', "with the seed and spore concern"),
 '4.1#13': ('S-parts', "with the seed and spore concern"),
 '4.1#14': ('S-parts', "with the seed and spore concern"),
 '4.1#31': ('S-partner', "a partner's saying beside it, said with a *for*, beside 2.3"),
 '4.1#32': ('S-parts', "rests on the deep bacterium's observing, which waits on its source, and on the seed and spore concern"),
 '4.1#34': ('S-parts', "rests on the deep bacterium's observing, which waits on its source, and on the seed and spore concern"),
 '4.3#4': ('S-open', "a claim and a finite search, its scope unresolved by its own words"),
 '4.3#5': ('S-open', "the self-competency inquiry: its own words have no candidate whole"),
 '4.3#6': ('S-open', "the self-competency inquiry: its own words have no candidate whole"),
 '4.3#9': ('S-open', "the self-competency inquiry, said by negations"),
 '4.3#10': ('S-parts', "an engram observing parts from 4.3's *memory that is not a store*: a concern for a partner"),
 '4.3#11': ('S-parts', "an engram observing parts from 4.3's *memory that is not a store*: a concern for a partner"),
 '4.5#1': ('S-word', "the clock concern: a partner's saying that the source of parity changing is outward of a self"),
 '4.5#2': ('S-word', "the clock concern: *clock* at the file's own voice"),
 '4.5#3': ('S-word', "the clock concern, a partner's saying of a living rate and a geodesic changing rate"),
 '4.5#8': ('S-word', "the clock concern: a living clock self-sequencing beside a partner's internal consumption or external adapting"),
 '4.5#13': ('S-cohering', "detail of an observing a living sentence names already; nothing to re-say"),
 '4.7#1': ('S-parts', "the nucleosome's left-handed superhelix at a genome's core, beside 3.3's *left hand with core*: a concern for a partner"),
 '4.7#2': ('S-word', "with the copying concern and the carbon atoms' same-existing; long, its reading a partner's"),
 '4.7#5': ('S-word', "with the copying concern: a partner's proposal beside it"),
 '4.7#6': ('S-cohering', "it agrees with the living sentence; nothing to re-say"),
 '4.7#7': ('S-word', "with the copying concern: a partner's saying beside it"),
 '4.7#12': ('S-place', "a saying of nature whole: its home is Natural Intelligence's"),
 '4.7#13': ('S-word', "with the copying concern: *what a field calls copying*"),
 '4.7#19': ('S-cohering', "an observing with no cohering sentence beside it"),
 '4.7#20': ('S-word', "the copying concern: *Copying is autorecursioning* beside a partner's *nothing is copied*"),
 '4.7#30': ('S-word', "it ends with an asking: a break filled with nothing leaving, is or is not"),
 '4.7#33': ('S-parts', "names a sugar ring a self, beside 1.3's molecule the lowest self; *rings* a word of no natural naming"),
 '5.1#1': ('S-word', "its naming *germ-presenting genes* is no living name"),
 '5.1#3': ('S-partner', "a naming offered with a partner's saying beside it"),
 '5.1#4': ('S-word', "said by a negation, *one changing absent*: its positive not yet found"),
 '5.1#13': ('S-word', "two sides open, its own words say"),
 '5.1#18': ('S-parts', "its re-saying keeps one clause of a sentence of four: it would take a prior away"),
 '5.1#22': ('S-word', "its observing, which bacteria, is unnamed here"),
 '5.5#2': ('S-word', "a re-framing of 5.5's division of labour with no sentence laid"),
 '5.5#3': ('S-parts', "parts from 5.5's *Germline is self going on*: a concern"),
 '5.5#5': ('S-open', "a hedge, *or a similar concept*, in its own words"),
 '5.5#6': ('S-place', "no living sentence named; its home Natural Societies or Me, by its names"),
 '6.1#1': ('S-parts', "devils living with the tumour part from 6.1's *capture that lands*: the tumour concern"),
 '6.1#2': ('S-word', "one word, *ingressing*, at two senses"),
 '6.1#3': ('S-word', "the tumour concern: a capture turning toward a coupling, or kept as a capture"),
 '6.1#4': ('S-parts', "with the light concern at 7.6"),
 '6.5#1': ('S-parts', "*with nothing reset* parts from 6.5's *reset same-existing's hygiene*"),
 '6.5#2': ('S-parts', "an observing beside the reset concern"),
 '7.1#4': ('S-word', "a concern beside *living is the exchanging*, its own words say"),
 '7.2#2': ('S-word', "its key word, *ageing*, is a released word, and its naming waits on 7.2's concern"),
 '7.5#2': ('S-word', "a direction for a re-saying, and no sentence laid"),
 '7.6#7': ('S-cohering', "a genome's gain and loss beside 7.6's growing and shrinking: the step from transposable elements to ingesting not yet said"),
 '7.7#2': ('S-place', "an executing of spirals of selves with no living sentence named; its home Exhibit ONE's"),
 '8.1#3': ('S-parts', "its re-saying takes away the bias the field's own savings observing goes with: a partner's word"),
 '8.1#5': ('S-parts', "its re-saying takes away the bias the field's own savings observing goes with: a partner's word"),
 '8.1#8': ('S-parts', "an enzyme a self at eleven, beside the prime-scale seating still open at 3.6 and 10.1"),
 '8.1#9': ('S-cohering', "a field's RNA observing beside 8.8's history, with no cohering sentence; re-quoted to its sentence as it is next"),
 '9.5#1': ('S-parts', "a dividing cell's old pole parts from 9.5's *tunnels itself to two same-existing-societies*"),
 '9.5#2': ('S-parts', "a prior same-existing in one daughter or in none parts from 9.5's *tunnels itself to two*"),
 '9.5#3': ('S-source', "a detail of its observing, the donor's coat length, not opened at its source"),
 '9.5#4': ('S-word', "a concern between 5.2's cells each a living self and 9.5's standings of one self"),
 'D#37': ('S-word', "a do-no-harm reading for a public: sentences readable as guidance re-said as observings, an asking for a partner"),
}
OWN.update({'1.5#5': ('S-open', 'its own words: no correspondence yet with six directed recursionings'), '3.2#6': ('S-open', 'its own words: a spiral geometry and a sequence in time each ask their own observing'), '3.7#16': ('S-partner', "a partner's saying beside it, the towel's twisting, re-said and not yet an is of both"), '3.8#11': ('S-open', 'its own words: the natural explaining stays open'), '4.6#3': ('S-open', "its own words: whether a carbon atom's own six means more is for pattern-matching to meet"), '7.1#1': ('S-open', 'with the capsule and stalk observings, their relation still-possibling'), '7.4#3': ('S-word', 'a concern: a same-existing-society said as us, its mes each a me'), '7.6#4': ('S-open', 'a candidate alone, its own words say'), '7.7#1': ('S-partner', "a partner's saying beside it, a restoring and a cascading harm"), '7.7#7': ('S-word', "a concern: a stopped crossing beside Natural Health's harm within a going on")})
LIGHT = ['7.6#6', '7.6#10', '7.6#11', '7.6#12', '7.6#13', '7.6#14', '7.6#15', '7.6#16', '7.6#17']
for r in LIGHT:
    OWN.setdefault(r, ('S-parts', "the light concern: *plants alone resolve light* beside a sea slug's chloroplasts, skin's vitamin D, swimming algae and a gold-mine bacterium"))


def standing(i):
    r = i['ref']; t = i['text']
    if r in entered:
        return 'entered', 'entered whole at the next living version', ' '.join(entered[r])
    if r in OWN:
        k, why = OWN[r]
        return 'waiting', why, ''
    if r.startswith('D#'):
        return 'waiting', R['S-place'], ''
    if r.startswith('H#'):
        return 'waiting', R['S-place'], ''
    if re.search(r'[Aa]n anticipated observing', t):
        return 'waiting', R['S-source'], ''
    if re.search(r'Two re-sayings|two re-sayings|Two sayings part|two sayings part|is-or-is-not\?|Two sides open', t):
        return 'waiting', R['S-word'], ''
    if 'Beside it: *' in t or 'Beside it, *' in t or "Beside the naming, *" in t:
        return 'waiting', R['S-partner'], ''
    if re.search(r'still-possibling|at none|remains open|stand open|stands open|unresolved|still to meet|is open', t):
        return 'waiting', R['S-open'], ''
    if i['kind'].startswith('exploring'):
        return 'waiting', R['S-cohering'], ''
    return 'waiting', 'REASON NEEDED', ''


rows, need = [], []
for i in I:
    s, why, eds = standing(i)
    if why == 'REASON NEEDED':
        need.append(i['ref'])
    body = re.sub(r'^- (\*\*[^*]+\*\* · )?', '', i['text'])
    rows.append(['Natural Biology ' + i['name'], i['section'], i['ref'], i['kind'].rstrip('*'), s, why, eds, body[:160]])
if need:
    print('a reason is needed at:', need); sys.exit(1)
with open(sys.argv[3], 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(["a note's name", 'its section', 'its place in this listing', 'its kind', 'its standing', 'its reason', 'the edit it entered by', 'its opening words'])
    w.writerows(rows)
from collections import Counter
print(Counter(r[4] for r in rows))
print(Counter(r[5] for r in rows if r[4] == 'waiting').most_common(8))
