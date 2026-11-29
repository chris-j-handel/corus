#!/usr/bin/env python3
"""The value of v409pvnp's wrap, gathered: notes placed at three gathering files of a copy of the next version,
at the ends of their sections; a note there already is passed over.
usage: python3 -I v409pvnp_s_value_placed_at_three_gathering_files.py ROOT ADDED_OUT"""
import sys, os
root, added_out = sys.argv[1], sys.argv[2]
T22 = 'gathering-value/Resolving_the_Hard_Problem_Registry.md'
T21 = 'gathering-value/Hard_Problem_Registry.md'
ONE = 'gathering-value/Natural_Resolver.md'
notes = [
 (T22, '### 2.2 P versus NP', '- **An explaining** · A problem\'s statement is five conditions prior with one term fixed. The field\'s own statement of P versus NP has three terms, a given, a helper row and a checking relation: the relation is fixed, and the question is of the other two. It is this file\'s own sentence of all hard problems, a coupling a frame has at two of its three terms, in one field\'s own text. — at "Finding and checking are two moves of one relation, an opening and a running-across of one advancing, sounding from its two ends"'),
 (T22, '### 2.2 P versus NP', '- **An explaining** · The question is made by one concept, discovery as search: all discovering said as a candidate in a listed space, with a fixed rule checking it, and finding and checking parted in two classes. With no parting in two classes no question is. — at "Fixing as two classes with one reducing to an other, an opening becomes a location within a space of algorithms a frame lists"'),
 (T22, '### 2.2 P versus NP', '- **Possible exploring** · A stopping machine is competent with two conditions prior: a procedure answering as it did at all its executings, and nothing prior entering. In a same-existing universe all nows\' priors enter, and the two conditions are not. A stopping machine is competent in a pocket no prior enters, the pocket\'s wall upheld by the existing universe round it. The pocket\'s frame carried onto the living does not reach, and the gap is the hard problem. In its pocket the question is well posed and open; of living discovering it is no question. — at "Finding opens an axis and checking goes across an axis already open: one advance with two directions, along and across"'),
 (T22, '### 2.2 P versus NP', '- **Possible exploring** · Hard-probleming adds no competency past natural resolving: the methods found in the study of the question are societies of nand cells, and nand alone is all methods. A stopping machine\'s use is in its pocket: a use, and no competency of living. Not shown: a frame fixed making resolving less at all places. — at "a reduction that composes is a listing"'),
 (T21, '### 9 P versus NP', '- **An explaining** · The field\'s own statement has the five conditions prior, a condition a line. A term has a definition, and the answer is one at all alphabets. Machine, step, length and polynomial time have determinate reference. The classes coincide or do not, fixed while worked on. A machine on a given answers as it did at all its executings. All executings open with the given alone. Its sixth, a problem\'s own: the machine answers the question\'s yes and no and no other, over all givens of all lengths, with one bound. — at "Whether every decision problem whose solutions can be verified in polynomial time can also be solved in polynomial time"'),
 (T21, '### 9 P versus NP', '- **Possible exploring** · A sentence of a field has its standing said one of four ways: proved can\'t; proved can\'t on a condition, the condition named; not settled yet, a record and no proof; and not proved. At this entry: an argument working with any helper given to a machine, proved can\'t; an argument by a simple property of most questions, proved can\'t on a condition; no argument settling it, not settled yet; mathematics as a whole not settling it, not proved. — at "A fact of the matter about the classes\' relation, expressible in the framework."'),
 (ONE, '### One self, one moment', '- **Possible incohering** · The field\'s words of P versus NP and the resolver\'s words are apart. A symbol set and a parity, a machine and the resolver, a step and the one line match in part: a machine is one and stopping, and the resolver many and never stopping. No word the question is made of, a given, a length, quick, a helper row, has a counterpart in the resolver\'s words. For nand resolving to bear on the question two counterparts are open: the place of a given at a surface, and the me, at its now, the answer is. — at "**One self, one moment.**"'),
]
added = []
for path in sorted(set(n[0] for n in notes)):
    p = os.path.join(root, path)
    L = open(p, encoding='utf-8').read().split('\n')
    heads = []
    for f, h, t in notes:
        if f == path and h not in heads: heads.append(h)
    for h in heads:
        hi = [i for i, l in enumerate(L) if l.startswith(h)]
        assert len(hi) == 1, (path, h, hi)
        nx = next(i for i in range(hi[0] + 1, len(L) + 1) if i == len(L) or L[i].startswith('## ') or L[i].startswith('### '))
        at = nx
        while at > hi[0] + 1 and not L[at - 1].strip(): at -= 1
        new = [t for f, hh, t in notes if f == path and hh == h and t not in L]
        if at == hi[0] + 1 and new: new = [''] + new
        L[at:at] = new
        added += [x for x in new if x]
    open(p, 'w', encoding='utf-8').write('\n'.join(L))
open(added_out, 'w', encoding='utf-8').write('\n\n'.join(added) + '\n')
print(len(added), 'notes placed')
