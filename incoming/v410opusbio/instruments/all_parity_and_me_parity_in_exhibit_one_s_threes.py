"""All-parity and me-parity in Exhibit ONE's threes, executed with the living file's own table.

A partner's saying of 29 November at v410opusbio, as said:
    all-parity is other-than-other-than all me-universes and all me-parities bothbothing
Exhibit ONE Natural Resolver's living sentence: each slot of a name's three is a parity with the root of its own
name, co me-parity, bi other-parity, tri all-parity. A line says is or is-not; the instrument decides nothing.

Usage, from the repository's root:  python3 -I incoming/v410opusbio/instruments/all_parity_and_me_parity_in_exhibit_one_s_threes.py .
"""
import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else '.'
text = open(os.path.join(root, 'Exhibit_ONE_Natural_Resolver_v402mgr.md'), encoding='utf-8').read()
rows = re.findall(r'^\| (\d+) \| \*\*([^*]+)\*\* \|.*\| ((?:co|bi|tri)-(?:co|bi|tri)-(?:co|bi|tri)) \|$', text, re.M)
threes = {int(n): (name, three.split('-')) for n, name, three in rows}


def say(ok, line):
    print(('is     ' if ok else 'is-not ') + line)
    return ok


oks = []
oks.append(say(sorted(threes) == list(range(1, 18)),
               'the table has the seventeen names, a three apiece'))
oks.append(say('co me-parity, bi other-parity, tri all-parity' in text,
               "the living sentence of a three's slots: co me-parity, bi other-parity, tri all-parity"))
adjacent = [n for n, (_, t) in threes.items() for a, b in zip(t, t[1:]) if {a, b} == {'co', 'tri'}]
oks.append(say(not adjacent,
               'in no three is tri next to co: all-parity is never next to a me-parity' + (f' (at {adjacent})' if adjacent else '')))
tri_with_bi = all(all(t[j] == 'bi' for j in (i - 1, i + 1) if 0 <= j < 3) for _, t in threes.values() for i, s in enumerate(t) if s == 'tri')
oks.append(say(tri_with_bi, 'at each three with tri, bi is next to it at each side it has: other-parity between'))
eight = 'co bi co bi co bi tri bi'.split()
oks.append(say('co bi co bi co bi tri bi' in text and all(eight[(i - 1) % 8] == 'bi' and eight[(i + 1) % 8] == 'bi' for i, s in enumerate(eight) if s == 'tri'),
               "the eight's first prefixes, co bi co bi co bi tri bi, round: tri with bi at both sides, never co"))
with_tri = sorted(n for n, (_, t) in threes.items() if 'tri' in t)
co_with_tri = sorted(n for n in with_tri if 'co' in threes[n][1])
oks.append(say(with_tri == [1, 7, 8, 9, 15, 16, 17] and co_with_tri == [1, 7, 9, 15, 17],
               'tri is in the threes of 1, 7, 8, 9, 15, 16 and 17, and co is in each of these but 8 and 16, bi between'))
print('is     all lines' if all(oks) else 'is-not a line above')
