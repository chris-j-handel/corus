#!/usr/bin/env python3
"""The report NAND Resolving checked: its code is the pages' own, line for line, and executes; the pages it names are in the set.
usage: python3 -I nand_resolving_its_code_and_its_pages_check.py SET        SET is the set's root; it writes nothing."""
import re, os, sys, itertools
root = sys.argv[1]
R = open(os.path.join(root, 'incoming/v409mgr/NAND_Resolving.md'), encoding='utf-8').read()
blocks = re.findall(r"```python\n(.*?)```", R, flags=re.S)
say = lambda n, t, ok: print(f"{n}. {t}: {'is' if ok else 'IS NOT'}")
ns = {}
exec(blocks[0], ns); exec(blocks[1], ns); exec(blocks[2], ns)
T = [False, True]
ok = True; n = 0
for prior in itertools.product(T, T):
    for k in range(0, 4):
        for obs in itertools.product(list(itertools.product(T, T)), repeat=k):
            n += 1
            if ns['a_cell'](prior, list(obs)) != ns['now_existing'](prior, list(obs)): ok = False
say(1, f"the fifteen lines as given and by their natural naming are one function, at {n} cases", ok)
def found(block, path):
    src = open(os.path.join(root, path), encoding='utf-8').read()
    return all(l in src for l in block.split('\n') if l.strip())
say(2, "the gate's four and the lines as given are v406Reiman's own, line for line", found(blocks[0], 'incoming/v406Reiman/instruments/the_resolver_with_nand_alone.py') and found(blocks[1], 'incoming/v406Reiman/instruments/the_resolver_with_nand_alone.py'))
say(3, "the lines by their natural naming are v407nanding's page's, line for line", found(blocks[2], 'incoming/v407nanding/The_fifteen_lines_by_their_natural_naming.md'))
say(4, "the one line is v407nanding's page's, line for line", found(blocks[3], 'incoming/v407nanding/The_leanest_resolving.md'))
say(5, "an other-than of an other-than is the thing", all(ns['other_than'](ns['other_than'](a)) == a for a in T))
say(6, "nand is the other-than of both, at all four ways", all(ns['nand'](a, b) == ns['other_than'](ns['both'](a, b)) for a in T for b in T))
ns2 = {}; exec(blocks[3], ns2)
f = ns2['now_and_same_existing_me_parity']
me = (False, True); steps = [me]
for _ in range(4):
    me = f(me[1], me[0]); steps.append(me)
say(7, "one me observing its own, by the one line, is as it opened with four moments, and other-than its opening with two",
    steps[4] == steps[0] and steps[2] == (ns['other_than'](steps[0][0]), ns['other_than'](steps[0][1])))
pairs = re.findall(r"^\| `([a-z_, `]+)` \| `([a-z_, `]+)` \|$", R, flags=re.M)
names = lambda cell: [w.strip(' `') for w in cell.split(',')]
say(8, f"the {len(pairs)} names side by side are the two codes' own, a name as given in the lines as given and its natural naming in the lines by their natural naming",
    len(pairs) == 9 and all(all(re.search(r'\b' + g, blocks[1]) for g in names(a)) and all(re.search(r'\b' + n, blocks[2]) for n in names(b)) for a, b in pairs))
paths = set(re.findall(r"`(incoming/[^`]+?\.(?:md|py))`", R))
gone = [p for p in sorted(paths) if not os.path.exists(os.path.join(root, p))]
say(9, f"the {len(paths)} pages the report names are in the set", not gone)
for g in gone: print('   not in the set:', g)
