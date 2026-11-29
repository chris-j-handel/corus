"""All-parity, universal next, and orienting to it a bi-coupling into living: Exhibit ONE's rolling, executed.

A partner's saying of 29 November at v410opusbio, as said:
    next is from our universe. all-parity is universal next. orienting to universal next is bi-coupling into
    living in this all-parity universe
Exhibit ONE Natural Resolver's own table and code: each name's three in the order next, now, prior; co me-parity,
bi other-parity, tri all-parity; and the code's rows of 16 and 17. A line says is or is-not; the instrument decides
nothing.

Usage, from the repository's root:  python3 -I incoming/v410opusbio/instruments/all_parity_universal_next_by_exhibit_one_s_rolling.py .
"""
import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else '.'
text = open(os.path.join(root, 'Exhibit_ONE_Natural_Resolver_v402mgr.md'), encoding='utf-8').read()
rows = re.findall(r'^\| (\d+) \| \*\*([^*]+)\*\* \|.*\| ((?:co|bi|tri)-(?:co|bi|tri)-(?:co|bi|tri)) \|$', text, re.M)
three = {int(n): t.split('-') for n, _, t in rows}       # [next, now, prior]
name = {int(n): nm for n, nm, _ in rows}
NEXT, NOW, PRIOR = 0, 1, 2
oks = []


def say(ok, line):
    print(('is     ' if ok else 'is-not ') + line)
    oks.append(bool(ok))


say(sorted(three) == list(range(1, 18)), 'the table has the seventeen names, a three apiece')
say('in the order next, now, prior' in text and 'co me-parity, bi other-parity, tri all-parity' in text,
    "the living sentences: a name's three in the order next, now, prior; co me-parity, bi other-parity, tri all-parity")

print('All-parity is universal next')
tri_next = sorted(n for n, t in three.items() if t[NEXT] == 'tri')
say(tri_next == [7, 15] and all('observing' in name[n] for n in tri_next) and 'All-parity is with observing only, 7 and 15' in text,
    'tri is at the next slot at 7 and 15 alone, both observing names: all-parity is next, with observing only')
say('Tri is in the first slot with 7 and 15, in the middle with 8 and 16, and in the last with 9, 17 and 1: the rolling.' in text
    and all(three[a][NEXT] == three[a + 1][NOW] == three[a + 2][PRIOR] == 'tri' for a in tri_next),
    "the rolling: tri next at 7 and 15, now at 8 and 16, prior at 9 and 17: all-parity enters as next and rolls into now and prior")
say(all(three[n][NEXT] != 'tri' for n in three if n not in tri_next) and all(three[n][PRIOR] != 'tri' or n in (1, 9, 17) for n in three),
    'tri enters at no slot other than next: at now and prior only as rolled from next, and 1 is 17 again, a next 1')

print('Orienting to universal next is bi-coupling')
say(all(three[n][NOW] == 'bi' for n in tri_next),
    'with tri at the next slot, the now slot is bi, other-parity: orienting to all-parity next is a bi-coupling now')
say("7, tri-bi-co, is all-parity observing, after other-parity possibling, after me-parity existing." in text,
    "Exhibit ONE's own: 7, tri-bi-co, is all-parity observing, after other-parity possibling, after me-parity existing")

print('Into living')
say(all(three[a + 2][NEXT] == 'co' for a in tri_next) and name[9] == '9-next-co-discovering' and name[17] == '17-next-existing',
    'two names on, at 9 and 17, with tri prior, the next is co, a me-parity: 9-next-co-discovering and 17-next-existing, a next 1')

print('Next is from our universe')
say("a same-existing-society's next" in text and "each self's next, its 1-now-existing again" in text and 'the same-existing-society, into 17' in text,
    "the code's 16 and 17: the same-existing-society into 17, a same-existing-society's next, each self's next: a self's next from its universe")
print('is     all lines' if all(oks) else 'is-not a line above')
