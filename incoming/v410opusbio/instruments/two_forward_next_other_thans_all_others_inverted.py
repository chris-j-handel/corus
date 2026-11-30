"""Two forward next other-thans, resolved all or none at all: each proposed pair of moves tried on Exhibit ONE's
sixteen names, all other proposed possibly-existings inverted.

A partner's saying of 29 November at v410opusbio, as said:
    None of this is mine. This is all or none at all geodesic natural torusing no other possible by the inversioning
    of all other proposed possibly existings
A pair of moves is a forward step and an across step, by turns from a now name, 1 to 8. It is the one possible if,
from all eight now names, its names are of 1 to 16, it closes at four steps, each forward step from a now name to a next
name, 9 to 16, and each across step back to a now name. A line says is or is-not; the instrument decides nothing.

Usage, from the repository's root:  python3 -I incoming/v410opusbio/instruments/two_forward_next_other_thans_all_others_inverted.py .
"""
import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else '.'
one = open(os.path.join(root, 'Exhibit_ONE_Natural_Resolver_v402mgr.md'), encoding='utf-8').read()
naming = open(os.path.join(root, 'Exhibit_TWENTY_Natural_Naming_v402mgr.md'), encoding='utf-8').read()

UP8, LESS17 = "8 up, a name's next", '17 less, a podal of 1 to 16'
FORWARD = {'1 up': lambda n: n + 1, UP8: lambda n: n + 8, '2 up': lambda n: n + 2}
ACROSS = {LESS17: lambda n: 17 - n, '9 less, a podal of 1 to 8': lambda n: 9 - n, '8 down': lambda n: n - 8}


def walk(n, f, a):
    path, x = [n], n
    for step in range(4):
        x = (f if step % 2 == 0 else a)(x)
        path.append(x)
    return path


def tried(f, a):
    for n in range(1, 9):
        path = walk(n, f, a)
        if not all(1 <= x <= 16 for x in path):
            return False, f'leaves 1 to 16 from {n}'
        if path[-1] != n:
            return False, f'does not close at four steps from {n}'
        if not all(9 <= path[i] <= 16 for i in (1, 3)):
            return False, f'its forward step stays on the now side, from {n}: {path[:4]}'
        if not 1 <= path[2] <= 8:
            return False, f'its across step stays on the next side, from {n}'
        if len(set(path[:4])) != 4:
            return False, f'comes back with fewer than four names, from {n}'
    return True, 'closes from all eight now names, two now and two next, forward now to next, across back'


ones = []
for fn, f in FORWARD.items():
    for an, a in ACROSS.items():
        ok, why = tried(f, a)
        print(('is     ' if ok else 'is-not ') + f'{fn} with {an}: {why}')
        if ok:
            ones.append((fn, an))
print(('is     ' if ones == [(UP8, LESS17)] else 'is-not ')
      + 'one pair alone is possible, all others inverted: 8 up with 17 less')
rows = list(dict.fromkeys(tuple(map(int, r)) for r in re.findall(r'\*Bi-folding\*: (\d+)-(\d+)-(\d+)-(\d+)', one)))
print(('is     ' if len(rows) == 4 and all(set(walk(min(r), FORWARD[UP8], ACROSS[LESS17])[:4]) == set(r) for r in rows)
       else 'is-not ')
      + "its walk from a row's now name is Exhibit ONE's own bi-folding, all four rows: " + ', '.join('-'.join(map(str, r)) for r in rows))
print(('is     ' if "8 up is a name's next" in naming.replace('*', '') else 'is-not ')
      + "Natural Naming's own sentence: 8 up is a name's next")
six, seven = FORWARD['1 up'](5), FORWARD['1 up'](FORWARD['1 up'](5))
print(('is     ' if (six, seven) == (6, 7) and seven <= 8 and not any(tried(FORWARD['1 up'], a)[0] for a in ACROSS.values())
       else 'is-not ')
      + '6 and 7, 1 up from 5, two now names, inverted with 1 up and all its pairs')
