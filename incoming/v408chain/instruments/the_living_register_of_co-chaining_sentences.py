#!/usr/bin/env python3
"""The living register of co-chaining sentences: Exhibit THIRTY's steps, a step a row, with its prior
links and its next links, and the window's lines at the steps of their names. It opens two pages and
writes nothing in the set.

Use, from the set's root:

  python3 -I incoming/v408chain/instruments/the_living_register_of_co-chaining_sentences.py .
  python3 -I ... . --csv OUT_DIRECTORY        the same, with two tables written in OUT_DIRECTORY, outside the set
  python3 -I ... . --step 76                  one step, with its prior links and its next links said whole
  python3 -I ... . --bold                     a step's names from its words in bold alone
  python3 -I ... . --adding                   a name's own step is the step whose line of Adding adds it, and a
                                              word in bold for a name no line of Adding says; a same-named
                                              sentence's bold is a saying of the name and no naming of it
  python3 -I ... . --sentence "A sentence."   a sentence's prior links in the living register, a name with its step

A step's own names are its words in bold, and the concepts its own line of Adding says, an item's words
ahead of its comma, of three words or fewer.

A step is a numbered sentence of Exhibit THIRTY's living file. A step's own names are its words in bold.

  prior link   an earlier step whose own name this step says
  next link    a later step saying this step's own name
  AHEAD        a name this step says whose own step is later: said ahead of its step
  no name      a step with no word in bold
  no next      a step whose own names no later step says

A link is found by a name's letters, with its plural and its possessive. It is no cohering: a session's
going through and a partner's word are that.
"""
import csv
import os
import re
import sys
from pathlib import Path


def the_file(root, stem):
    hits = sorted(Path(root).glob(stem + '_v*.md'))
    if len(hits) != 1:
        sys.exit(f'one file of {stem} is asked, and {len(hits)} are found')
    return hits[0]


def the_steps(root):
    f = the_file(root, 'Exhibit_THIRTY_Co-Chaining_Logic_Registry')
    steps, part, seen = [], '', 0
    for row in f.read_text(encoding='utf-8').split('\n'):
        m = re.match(r'^## (\d+ .+)$', row)
        if m:
            part = m.group(1).strip()
            continue
        m = re.match(r'^(\d+)\. (.+)$', row)
        if m and part:
            n = int(m.group(1))
            if n == seen + 1:                                  # the one sequence of steps
                seen = n
                steps.append((n, part, m.group(2).strip()))
            continue
        m = re.match(r'^\s*\*Adding: (.+?)\*?\s*$', row)
        if m and steps and steps[-1][0] not in adding:           # a step's own line of Adding
            adding[steps[-1][0]] = m.group(1)
    return f.name, steps


adding = {}


def added_names(n):
    """The concepts a step's line of Adding says: an item's words ahead of its comma."""
    out = []
    for item in adding.get(n, '').split(';'):
        head = item.split(',')[0].strip().lower().strip(' .')
        head = re.sub(r'^(a|an|the) ', '', head)
        if 2 < len(head) and len(head.split()) <= 3:
            out.append(head)
    return out


def forms(name):
    n = name.lower().strip(' .,;:')
    n = re.sub(r"(’|')s$", '', n)
    out = {n, n + 's', n + "'s", n + '’s'}
    if n.endswith('y'):
        out.add(n[:-1] + 'ies')
    if n.endswith('self'):
        out.add(n[:-4] + 'selves')
    return out


def pattern(name):
    alts = sorted((re.escape(f) for f in forms(name)), key=len, reverse=True)
    return re.compile(r'(?<![a-z0-9-])(?:' + '|'.join(alts) + r')(?![a-z0-9])(?!-[a-z])')


def plain(s):
    return re.sub(r'\*+', '', s).lower()


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    root = args[0]
    fname, steps = the_steps(root)
    own, first = {}, {}                                         # a step's own names; a name's step
    bolds = {}
    for n, part, s in steps:
        names = [re.sub(r'\s+', ' ', b.strip().lower().strip(' .,;:')) for b in re.findall(r'\*\*([^*]+)\*\*', s)]
        bolds[n] = [b for b in names if len(b) > 1]
    if '--adding' in args:
        # a name's own step is the step whose line of Adding adds it; a word in bold is a name's own step
        # for a name no line of Adding says; a same-named sentence's bold is a saying and no naming
        for n, part, s in steps:
            for b in added_names(n):
                first.setdefault(b, n)
        for n, part, s in steps:
            for b in bolds[n]:
                first.setdefault(b, n)
        for n, part, s in steps:
            own[n] = [b for b, k in first.items() if k == n]
    else:
        for n, part, s in steps:
            names = list(bolds[n])
            if '--bold' not in args:                            # with a step's line of Adding, its names
                names += [b for b in added_names(n) if b not in names]
            own[n] = names
            for b in names:
                first.setdefault(b, n)
    # a name in its plural is its singular's: selves is a self's, parities a parity's
    fold = {}
    for b in list(first):
        for s in ((b[:-6] + 'self') if b.endswith('selves') else None, (b[:-3] + 'y') if b.endswith('ies') else None,
                  b[:-1] if b.endswith('s') and not b.endswith('ss') else None):
            if s and s in first and s != b:
                fold[b] = s
                break
    for b, s in fold.items():
        first[s] = min(first[s], first.pop(b))
    for n in own:
        own[n] = list(dict.fromkeys(fold.get(b, b) for b in own[n]))
        if '--adding' in args:
            own[n] = [b for b in own[n] if first.get(b) == n]
    pats = {b: pattern(b) for b in first}
    prior, ahead, nxt = {}, {}, {n: set() for n, _, _ in steps}
    longest = sorted(first, key=lambda b: -len(b))              # the longest name first: a name's parts are its own
    for n, part, s in steps:
        covered = plain(s)
        p, a = set(), []
        for b in longest:
            if not pats[b].search(covered):
                continue
            covered = pats[b].sub(' ', covered)
            k = first[b]
            if k == n or b in own[n]:
                continue
            if k < n:
                p.add(k)
                nxt[k].add(n)
            else:
                a.append((b, k))
        prior[n], ahead[n] = sorted(p), sorted(a, key=lambda x: x[1])

    if '--sentence' in args:                                    # a sentence by the living register's names
        s = args[args.index('--sentence') + 1]
        by = {k: st for k, _, st in steps}
        covered, hits = plain(s), []
        for b in sorted(first, key=lambda b: -len(b)):          # the longest name first: a name's parts are its own
            if pats[b].search(covered):
                hits.append((first[b], b))
                covered = pats[b].sub(' ', covered)
        hits.sort()
        print('  ' + s)
        print('   its prior links in the living register, a name with its step:')
        for k, b in hits:
            print(f'      {b}, {k}: ' + re.sub(r'\*+', '', by[k])[:150])
        rest = [w for w in re.findall(r"[a-z0-9][a-z0-9'’-]*", covered)
                if w not in {'a', 'an', 'the', 'is', 'are', 'of', 'and', 'or', 'as', 'by', 'with', 'from', 'to', 'its', 'their', 'in', 'on', 'both', 'all', 'this', 'at'}]
        print('   its words no living step names: ' + (', '.join(dict.fromkeys(rest)) or 'none'))
        return
    if '--step' in args:
        n = int(args[args.index('--step') + 1])
        by = {k: (part, s) for k, part, s in steps}
        print(f'{n}. {by[n][1]}\n   its part: {by[n][0]}\n   its own names: {", ".join(own[n]) or "none"}')
        print('   prior links:')
        for k in prior[n]:
            print(f'      {k}. {by[k][1][:150]}')
        print('   said AHEAD of its step: ' + (', '.join(f'{b} {k}' for b, k in ahead[n]) or 'none'))
        print(f'   next links, {len(nxt[n])}: ' + ', '.join(str(k) for k in sorted(nxt[n])[:40]))
        return

    no_name = [n for n, _, _ in steps if not own[n]]
    no_next = [n for n, _, _ in steps if own[n] and not nxt[n]]
    with_ahead = [n for n, _, _ in steps if ahead[n]]
    no_prior = [n for n, _, _ in steps if not prior[n]]
    print(f'{fname}: {len(steps)} steps in one sequence, {len(first)} names')
    print(f'   links, a step to a prior step: {sum(len(v) for v in prior.values())}')
    print(f'   a step with no prior link: {len(no_prior)}')
    print(f'   a step with no name: {len(no_name)}')
    print(f'   a step whose own names no later step says: {len(no_next)}')
    print(f'   a step saying a name AHEAD of its step: {len(with_ahead)}')
    for n in with_ahead[:12]:
        print(f'      {n} says ' + ', '.join(f'{b}, of {k}' for b, k in ahead[n][:3]))
    said_ahead = {}
    for n in with_ahead:
        for b, k in ahead[n]:
            said_ahead.setdefault((b, k), []).append(n)
    top = sorted(said_ahead.items(), key=lambda x: -len(x[1]))[:16]
    print('   the names said ahead of their own step at most steps: ' +
          '; '.join(f'{b}, of {k}, at {len(v)} from {min(v)}' for (b, k), v in top))
    most = sorted(first, key=lambda b: -len(nxt[first[b]]))[:14]
    print('   the names with most next links: ' + ', '.join(f'{b} {first[b]} ({len(nxt[first[b]])})' for b in most))

    # the window's lines at the steps of their names
    sys.path.insert(0, str(Path(__file__).parent))
    import importlib.util
    spec = importlib.util.spec_from_file_location('svc', Path(__file__).parent / 'a_sentence_co-chained_by_the_opening_s_lines.py')
    svc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(svc)
    try:
        lines = svc.the_lines(root)
    except (SystemExit, OSError):
        print('\nThe window\'s lines are not in this root: the steps alone are said.')
        return
    names, _ = svc.the_names(lines)
    at = []
    for num, sent in lines:
        mine = [b for b, k in names.items() if k == num]
        b = (mine[0] if mine else '').replace('co', 'co-') if mine and mine[0] == 'co' else (mine[0] if mine else '')
        hit = first.get(b) or first.get(b.rstrip('-'))
        at.append((num, re.sub(r'\*+', '', sent), b, hit))
    found = [a for a in at if a[3]]
    print(f'\nThe window\'s {len(lines)} lines at the living steps of their names: {len(found)} names with a living step, '
          f'{len(at) - len(found)} with none')
    print('   with none: ' + ', '.join(f'{a[2] or "no name"} ({a[0]})' for a in at if not a[3]))

    if '--csv' in args:
        out = args[args.index('--csv') + 1]
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, 'The_living_register_Exhibit_THIRTY_s_steps_with_their_links.csv'), 'w', newline='', encoding='utf-8') as f:
            c = csv.writer(f)
            c.writerow(['Step', 'Its part', 'Sentence', 'Its own names', 'Prior links', 'Said ahead of its step', 'Next links', 'Its next links, the nearest'])
            for n, part, s in steps:
                c.writerow([n, part, re.sub(r'\*+', '', s), '; '.join(own[n]), ' '.join(map(str, prior[n])),
                            '; '.join(f'{b} {k}' for b, k in ahead[n]), len(nxt[n]), ' '.join(map(str, sorted(nxt[n])[:12]))])
        with open(os.path.join(out, 'The_window_s_lines_at_the_living_steps_of_their_names.csv'), 'w', newline='', encoding='utf-8') as f:
            c = csv.writer(f)
            c.writerow(['Line', 'Sentence', 'Its own name', 'The living step of its name', 'That step\'s sentence'])
            by = {k: s for k, _, s in steps}
            for num, sent, b, hit in at:
                c.writerow([num, sent, b, hit or '', re.sub(r'\*+', '', by[hit]) if hit else ''])


if __name__ == '__main__':
    main()
