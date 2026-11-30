"""An origin with nothing given, ahead of the opening's 39 lines, executed.

  python3 -I incoming/v408chain/instruments/an_origin_with_nothing_given.py .
  python3 -I incoming/v408chain/instruments/an_origin_with_nothing_given.py . --line "A **name** is ..." [--line "..."]

With --line, a session's own next lines go after the origin's five, a line at a time, its new names
in bold; each is said whole or open with nothing given, and the opening's lines are said again with
them ahead.

Nothing is given: existing, moment, set and name, given until 30 November, are words of no line
until a line names them. The origin's lines go ahead of the opening's 39 lines of both, in the
window's order. A line's words are its own names, a name of a line ahead of it, or a plain joining
word; any other word is open. An origin's line may name more than one thing at once: things none of
which is before the others are named together, as math, logic and a set are at a right spiral step.

Says: the opening's lines leaning on the four words no longer given; the origin's lines, each whole
or not; and the opening's lines whole with the origin ahead of them, and the words still open.
"""
import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('svc', HERE / 'a_sentence_co-chained_by_the_opening_s_lines.py')
svc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(svc)

ORIGIN = [
    'A **now** is from a **prior** to a **next**.',
    'A prior is **ending** as its next is **beginning**.',
    'An **other-than** is a next from its prior.',
    'A **moment** is a now with its prior and its next.',
    '**Existing** is in a now.',
]
FORMER = {'existing', 'moment', 'set', 'name'}
PLAIN = svc.PLAIN | {'this', 'that', 'it'}


def names_of(sentence):
    return [re.sub(r'\s+', ' ', b.strip().lower()).strip(' .,') for b in re.findall(r'\*\*([^*]+)\*\*', sentence)]


def words(sentence):
    return re.findall(r"[a-z0-9][a-z0-9'-]*", re.sub(r'\*', '', sentence).lower())


def forms(name):
    f = {name, name + 's', name + 'es', name.rstrip('s')}
    if name.endswith('y'):
        f.add(name[:-1] + 'ies')
    if name.endswith('f'):
        f.add(name[:-1] + 'ves')
    return f


def known_at(chain, i):
    k = {}
    for j in range(i):
        for nm in chain[j][2]:
            for f in forms(nm):
                k.setdefault(f, chain[j][0])
    return k


def covered(w, ok):
    """A word, joined or not, covered by names and plain words, the longest name ahead of its parts."""
    w = w[:-2] if w.endswith("'s") else w
    parts = [x for x in w.split('-') if x]
    i = 0
    while i < len(parts):
        for n in range(len(parts) - i, 0, -1):
            if ok('-'.join(parts[i:i + n])):
                i += n
                break
        else:
            return False
    return True


def judge(chain, i):
    label, sentence, own = chain[i]
    k = known_at(chain, i)
    owns = {f for nm in own for f in forms(nm)}
    ok = lambda x: x in PLAIN or x in owns or x in k or x.replace('-', ' ') in owns or x.replace('-', ' ') in k
    ws = words(sentence)
    opens, j = [], 0
    while j < len(ws):
        two = ws[j] + ' ' + ws[j + 1] if j + 1 < len(ws) else ''
        if two and (two in owns or two in k):
            j += 2
            continue
        if not covered(ws[j], ok):
            opens.append(ws[j])
        j += 1
    return list(dict.fromkeys(opens))


def main():
    args = sys.argv[1:]
    given_lines = [args[i + 1] for i, a in enumerate(args) if a == '--line' and i + 1 < len(args)]
    rest = [a for i, a in enumerate(args) if a != '--line' and (i == 0 or args[i - 1] != '--line')]
    root = rest[0] if rest else '.'
    lines = svc.the_lines(root)
    origin = ORIGIN + given_lines

    def own_names(n, s):
        b = names_of(s)
        if not b:
            return []
        j = ' '.join(b)
        if j in ('universal set', 'living me-parity'):
            return [j]
        return [j.split(' ')[0].replace('co-', 'co')]

    print('1. The opening\'s lines leaning on a word no longer given')
    lean = []
    for n, s in lines:
        w = set(words(s))
        hit = sorted(f for f in FORMER if w & forms(f) or any(x.startswith(f) for x in w if x in ('named', 'naming', 'names', 'moments', 'sets')))
        if hit:
            lean.append(n)
    print(f'   {len(lean)} of {len(lines)}: lines ' + ', '.join(map(str, lean)))

    chain = [(f'O{i + 1}', s, names_of(s)) for i, s in enumerate(origin)] + [(str(n), s, own_names(n, s)) for n, s in lines]
    print('\n2. The origin, nothing given' + (f', with {len(given_lines)} line(s) given after its five' if given_lines else ''))
    for i in range(len(origin)):
        o = judge(chain, i)
        print(f'   {chain[i][0]}: {"whole" if not o else "open: " + ", ".join(o)}   {re.sub(r"[*]", "", chain[i][1])}')

    print('\n3. The opening\'s lines with the origin ahead of them, nothing given')
    whole, still = [], {}
    for i in range(len(origin), len(chain)):
        o = judge(chain, i)
        if o:
            still[chain[i][0]] = o
        else:
            whole.append(chain[i][0])
    print(f'   whole: {len(whole)} of {len(lines)}: lines ' + ', '.join(whole))
    words_open = {}
    for n, o in still.items():
        for w in o:
            words_open.setdefault(w, []).append(n)
    print('   the words still open, with their lines:')
    for w, ns in sorted(words_open.items(), key=lambda x: (-len(x[1]), x[0])):
        print(f'      {w}: {", ".join(ns)}')


if __name__ == '__main__':
    main()
