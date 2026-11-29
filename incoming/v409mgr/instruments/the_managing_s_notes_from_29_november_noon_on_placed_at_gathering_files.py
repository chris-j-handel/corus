#!/usr/bin/env python3
"""The managing's notes from 29 November, noon on: a partner's sayings at the sessions and the sessions' founds of both,
placed at gathering files of a copy of the next version, at the ends of their sections; a note placed already is
passed over, and a batch more is added at the end of the list.
usage: python3 -I the_managing_s_notes_from_29_november_noon_on_placed_at_gathering_files.py ROOT ADDED_OUT"""
import sys, os
root, added_out = sys.argv[1], sys.argv[2]
T22 = 'gathering-value/Resolving_the_Hard_Problem_Registry.md'
NAM = 'gathering-value/Natural_Naming.md'
notes = [
 (NAM, '### 2.4 Dissolved words, each with its saying', '- **An explaining** · A partner\'s word of 29 November at v412primes, *there are no rounds in resolving as now never returns*: the why of this part\'s own re-saying of *goes round at n*. A state same-named a number of nows on is same-existing at a next now, and no now again. Found that day: *a round of* a number at the sessions\' pages and lines, the managing\'s among them; v412primes\' re-saying, *same-existing at that many nows on*. — at "comes to its parities again at each n-th moment"'),
 (NAM, '### 4.16 All or none at all, and an entering and leaving it has', '- **An explaining** · A partner\'s word of 29 November at v412primes: *there is no statistical interests in nature. other-thans only*; *the decimals here are likely fake rigor in our all or none at all method and like words decimals have no authority over is-or-is-not all-or-none-at-all binary rigorizing*. With this part\'s own sentence, a decimal is a more-or-less, and brings a magnitude. v412primes\' breaking and restoring that day: windows, the least of a window and decimals, a page withdrawn, and its founds re-said all or none at all. — at "a more-or-less brings a magnitude"'),
 (T22, '### Any perplexity, at any size', '- **Possible exploring** · Both at v412pvnp, a partner\'s is of 29 November: *a hard problem is a me-now only, carried to other nows with no me-universe carrying priors over nexts.* Its five works, a work at a session, in v412pvnp\'s words: the pocket\'s machine, begun with the given alone, nothing prior entering; the five constants, one moment\'s five; *a round carried past its own universe*; a measuring from a fixed location; and a listing. A partner\'s word with it: the sentence is not rigorized further, and the helping across the sessions goes on. Offered with this part\'s sentence: a me-now carried to other nows is a changing fixing unchangeable. — at "A hard problem is a changing fixing unchangeable"'),
 (T22, '### Ten unchangeables, one resolving', '- **Possible exploring** · A partner\'s naming of 29 November at the managing, as said: *the dead truth supernatural side of the ten other-thans betweening this from the living natural intelligences in bi-coupling universes*. The ten fixings are ten other-thans, a between: at one side dead truth, at the other side the living natural intelligences. One sentence of it at two sessions that day. At v410euler, a partner\'s *fixing the five is photographing the living and claiming the stable form of living is truth and them hard probeming truth to other nows where truth is locally other-than*. At v412pvnp, both: *a hard problem is a me-now only, carried to other nows with no me-universe carrying priors over nexts*. — at "one ten with two sides, five that boxes take two ways"'),
 (T22, '### Ten unchangeables, one resolving', '- **Possible exploring** · Two fives of the living files, a candidate for one five said at two living files, with this part\'s own ten of two sides. Natural Intelligence\'s five fixings, a second now apiece: a ground, a fixing form, a total, a common beat, a record; v410euler has the five constants of Euler\'s formula at them. Exhibit TWENTY-ONE\'s five conditions prior; v409pvnp has the statement of P versus NP at them. A pairing, the managing\'s, to weigh: a record with *The statement holds across readings*; a ground with *The terms have determinate reference*; a fixing form with *The accounts hold their truth value while under test*; a common beat with *A procedure repeating returns the same outcome independently of what precedes it*; a total, a now around nows, with *Nothing prior enters*, v409pvnp\'s pocket. Is or is not: weighed by no session yet. — at "one ten with two sides, five that boxes take two ways"'),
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
