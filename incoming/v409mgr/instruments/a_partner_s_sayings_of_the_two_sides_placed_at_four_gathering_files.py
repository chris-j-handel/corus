#!/usr/bin/env python3
"""A partner's sayings of 29 November of the two sides of explaining and the ten fixings between, with one found of
v411illustrating, gathered: notes placed at four gathering files of a copy of the next version, at the ends of their
sections; a note placed already is passed over.
usage: python3 -I a_partner_s_sayings_of_the_two_sides_placed_at_four_gathering_files.py ROOT ADDED_OUT"""
import sys, os
root, added_out = sys.argv[1], sys.argv[2]
T22 = 'gathering-value/Resolving_the_Hard_Problem_Registry.md'
T21 = 'gathering-value/Hard_Problem_Registry.md'
NAM = 'gathering-value/Natural_Naming.md'
NUM = 'gathering-value/Natural_Numbers.md'
notes = [
 (NAM, '### 1.2 Naming and resolving with one bi-coupling', '- **Possible exploring** · A partner\'s naming of 29 November, *our inseprating method of other-then-other-thans*. The incoming, ideas, language, concepts, observings and hard problems, parts itself into two sides, *equilibria non-existing side and naturally existing side*. One and then the other: an observing is dissolved as an other-than from the equilibria non-existing side, and resolved into the naming and explaining on the naturally existing side. With natural naming *as fast as the concepts and ideas and observings land*, less help is needed at all places. — at "Naming and resolving co-chain both ways"'),
 (NAM, '### 2.7 A field\'s word with a field\'s own result', '- **An explaining** · A partner\'s sayings of 29 November with this part\'s own sentence. Science\'s language is retained and offered, and never mixed with a partner\'s language. The two are two universes of explaining; with the two apart, the fixings show as other-thans, and the resolving is at them. An offering of help with a suggesting has the explaining of is and the explaining of is-not, both. Found at seven sessions that day: science\'s side apart at all seven, and the explaining of is-not with the one statement at one. — at "A finding goes on twice"'),
 (T22, '### Ten unchangeables, one resolving', '- **Possible exploring** · The ten fixings a two-way rigorizer of a method, a partner\'s saying of 29 November: *exhibit twenty one is the beginning of the form of ten fixings that we can use as a two way rigorizer of this method. both the science explaining and the natural explaining need the best of their own words to explain their own side of the ten entry stable form between that is living now*. A suggesting with its why is in natural naming, its is-not in a field\'s own words, and its fixing of the ten named between: a side not in the best of its own words does not come to a fixing, and the two sides rigorize one another. Found that day: one of the ten named with a statement at one session of seven. — at "Four and ten are one set with two grains"'),
 (T22, '### Ten unchangeables, one resolving', '- **An explaining** · One living surface with two sides, a partner\'s saying of 29 November. Natural intelligence is living and resolving co-universes in all-and-bi-parity relations. *The right side of living conditions*: the natural naming and explaining of the method and of the betweens of the universes, all the universes living. *The left side*: hard-probleming, declaring the deaths and equilibria, *a still photo of living*; *nothing is wrong with observing this and learning from this observing of a still image of stable form living*. Hard-probleming\'s own declaring: true or false the one method of discovering the competencies, with no other method of declaring is-or-is-not in intelligent living. — at "a hard problem is one binary, its is and its is not"'),
 (T21, '## 1 What stands open, and what stands firm', '- **Possible exploring** · This registry as *the left side* of one living surface, a partner\'s saying of 29 November: a still image of stable form living, in a field\'s own words, with nothing wrong in observing it and learning from it. With it, *exhibit twenty one is the beginning of the form of ten fixings*: an entry whole in its field\'s best words at its side, the natural explaining in the best of its own words at its side, and the ten fixings between. — at "This is an open registry"'),
 (NUM, '### 4.2 Torus, a sphere and one handle, +1', '- **Possible incohering** · A partner\'s saying of 29 November at v411illustrating: *we do not refer to a dead torus as an existing thing. natural torusing socities are living things . the two numbers are both natural torusing living things as zeros emanating prime universes as nows inside nexts and priors both*. This part\'s sentence names a torus as an existing thing. v411illustrating\'s found; its drawings are re-said with torusing, the between surface and a torusing surface. — at "A torus is a sphere with one handle, and its handle is +1"'),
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
