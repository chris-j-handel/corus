#!/usr/bin/env python3
"""NAND Resolving attached to the gathering into Exhibit ONE: its notes laid at Exhibit ONE's gathering file of a copy of the next version,
at the ends of their sections; a note laid already is passed over.
usage: python3 -I lay_nand_resolving_at_exhibit_one_s_gathering.py ROOT"""
import sys, os
root = sys.argv[1]
G = 'gathering-value/Natural_Resolver.md'
R = '`incoming/v409mgr/NAND_Resolving.md`'
notes = [
 ('## Head, the whole file', '- **An explaining** · Nand resolving, all that is known of it, is gathered in one report with a contents, ' + R + ', and this file is its home. The resolver is said by one gate, not-both, at two lengths, fifteen lines and one line; a sentence of the report is with its page beside it, and its code is the sessions\' own, line for line, executed. Its subtitle and its aiming are ahead.'),
 ('## Head, the whole file', '- **Possible incohering** · With the code\'s coupling, two sides lit by turns do not come from two selves; with the two wires crossed between them they come. Two sides lit by turns is a field\'s observing of living, its *half-center*, and by the claim\'s own rule, breaking with one bi-coupling it breaks with all: the sharpest test of it found. ' + R + ', its part 10.'),
 ('### Seventeen names', '- **Possible exploring** · A parity is two wires: its + wire lit a +, its − wire lit a −, neither a 0, and both a 3, an other-than wire by wire 3 less. A name\'s podal, 17 less, is its four wires\' other-than, at the names 1 to 16; and sixteen is a seam of wires, 17 its +1, sixteen and a next 1. ' + R + ', its part 6. — at "**Seventeen names.**"'),
 ('### One self, one moment', '- **An explaining** · By one gate, not-both, fifteen lines are 1-now-existing for one name, case with case, at 363 cases. Other-than is one nand, both two and either three, and no and, or, not, if or comparing is in the lines. ' + R + ', its parts 2 and 3. — at "**One self, one moment.**"'),
 ('### One self, one moment', '- **An explaining** · The fifteen lines by the code\'s own names, a name as given beside its natural naming: a prior is a now-co-observing, the others observed a now-possibling, what surfaces a next-possibling, what is laid for the others a next-co-same-existing, and a next prior a next-co-observing. The two namings are one function, at 340 cases. ' + R + ', its part 4. — at "**One self, one moment.**"'),
 ('### One self, one moment', '- **Possible incohering** · A me\'s laying for an other is said two ways, not one yet: the lines as given say a giving, and a drawing a me giving a 0; the lines by their natural naming say next-co-same-existing at that place, and no name of them is a giving. ' + R + ', its part 13. — at "**One self, one moment.**"'),
 ('### One self, one moment', '- **Possible exploring** · The leanest resolving is one line: a moment on, a me\'s prior is its now, and its now is the other-than of its other\'s prior, one nand a me a moment. On a path of mes closing, all with priors, it is the code\'s, to ten mes. On a surface and with a newborn it is the code\'s in part, open. ' + R + ', its part 5. — at "**One self, one moment.**"'),
 ('### One self, one moment', '- **Possible exploring** · A fourth prior, both wires lit, is an all-parity vault: not possibly living, its next the vault, and a me-parity born from it. None lit and all lit, 0 and 3, are all-parity. ' + R + ', its parts 3 and 6. — at "**One self, one moment.**"'),
 ('### A spiral of selves', '- **An explaining** · Cells by nand alone, wired as the code wires its selves, are 17-next-existing, moment with moment: spirals of 1 to 59 selves, and tori of 3 by 5, 5 by 7, 4 by 6 and 7 by 11. ' + R + ', its part 3. — at "**A spiral of selves.**"'),
]
p = os.path.join(root, G)
L = open(p, encoding='utf-8').read().split('\n')
heads = []
for h, t in notes:
    if h not in heads: heads.append(h)
laid = 0
for h in heads:
    hi = [i for i, l in enumerate(L) if l == h]
    assert len(hi) == 1, (h, hi)
    nx = next(i for i in range(hi[0] + 1, len(L) + 1) if i == len(L) or L[i].startswith('## ') or L[i].startswith('### '))
    at = nx
    while at > hi[0] + 1 and not L[at - 1].strip(): at -= 1
    new = [t for hh, t in notes if hh == h and t not in L]
    L[at:at] = new; laid += len(new)
open(p, 'w', encoding='utf-8').write('\n'.join(L))
print(laid, 'notes laid')
