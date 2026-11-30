"""The namings of the six, by structure alone: no word is a check here. Names are same-existing names, with no
authority over the all or none at all rigorizing; a naming is weighed by what the cell and the numbers do.

    python3 -I incoming/v413bothbothing/instruments/the_namings_of_the_six_by_structure_alone.py

Along the numbers, whether 2 arrives and whether 3 arrives gives a number one of four pairs, and the pairs come
round in sixes (proved at ThePrimesAreTheBetweens.lean). A naming puts the four ways of a moment at Exhibit ONE's
cell, nothing, math alone, logic alone and both, at the four pairs. All 24 namings are weighed by three doings
of the structure, and nothing else:
  a round   walked 0 to 5 from the origin, the two selves come to the origin's parities again;
  a pleat   walked 0 1 2 3 5 4 from the origin, the same;
  to 5      with the numbers as moments, from all six places, math turning, logic turning and their relation
            turning again and again, with betweens.
Then two more doings, each a structure's own: the cell's two selves are alike under their names swapped, at
all forms and all ways; and the six walked from a still 0, nothing turning at 0, is weighed apart.
"""
from itertools import permutations

plus, minus = True, False
origin = (plus, plus, None, None)


def a_self_entering(its_prior, the_other_last_passed):          # Exhibit ONE's cell at one parity
    if the_other_last_passed is not None and the_other_last_passed == its_prior:
        return its_prior, None
    return (not its_prior), (not its_prior)


def a_moment(form, way):
    math, logic, math_passed, logic_passed = form
    next_math, math_passes = a_self_entering(math, logic_passed)
    next_logic, logic_passes = a_self_entering(logic, math_passed)
    if way == "nothing":
        return form
    if way == "math":
        return (next_math, logic, math_passes, logic_passed)
    if way == "logic":
        return (math, next_logic, math_passed, logic_passes)
    return (next_math, next_logic, math_passes, logic_passes)


def waits(form, who):
    math, logic, math_passed, logic_passed = form
    if who == "math":
        return logic_passed is not None and logic_passed == math
    return math_passed is not None and math_passed == logic


def pair(n):                                                    # (2 arrives, 3 arrives)
    return (n % 2 == 0, n % 3 == 0)


def walk(thing, places):
    form = origin
    for k in places:
        form = a_moment(form, thing(k))
    return form


def the_numbers_as_moments(thing, start):
    form, n, seen, went = origin, start, {}, []
    while (form, n % 6) not in seen:
        seen[(form, n % 6)] = len(went)
        way = thing(n)
        g = a_moment(form, way)
        went.append((g[0] != form[0], g[1] != form[1], (g[0] == g[1]) != (form[0] == form[1]),
                     bool((way in ("math", "both") and waits(form, "math")) or
                          (way in ("logic", "both") and waits(form, "logic")))))
        form, n = g, n + 1
    return went[seen[(form, n % 6)]:]


def coheres(thing):
    a_round = walk(thing, range(6))[:2] == origin[:2]
    a_pleat = walk(thing, (0, 1, 2, 3, 5, 4))[:2] == origin[:2]
    to_5 = all(any(e[0] for e in r) and any(e[1] for e in r) and any(e[2] for e in r) and any(e[3] for e in r)
               for r in (the_numbers_as_moments(thing, s) for s in range(6)))
    return a_round, a_pleat, to_5


pairs = [(True, True), (False, False), (True, False), (False, True)]
cohering = []
print("All 24 namings of the four pairs as the four ways, by structure alone:")
for names in permutations(["nothing", "logic", "math", "both"]):
    naming = dict(zip(pairs, names))
    thing = lambda n, naming=naming: naming[pair(n)]
    six = [thing(n) for n in range(6)]
    a_round, a_pleat, to_5 = coheres(thing)
    whole = a_round and a_pleat and to_5
    print(f"  {', '.join(six):45s} round {'is    ' if a_round else 'is-not'} pleat {'is    ' if a_pleat else 'is-not'}"
          f" to 5 {'is    ' if to_5 else 'is-not'}{'  coheres' if whole else ''}")
    if whole:
        cohering.append(six)
print(f"  cohering by structure alone: {len(cohering)} of 24")

swap_name = {"nothing": "nothing", "math": "logic", "logic": "math", "both": "both"}
swap_form = lambda f: (f[1], f[0], f[3], f[2])
every_form = [(m, l, mp, lp) for m in (plus, minus) for l in (plus, minus)
              for mp in (None, plus, minus) for lp in (None, plus, minus)]
alike = all(a_moment(swap_form(f), swap_name[w]) == swap_form(a_moment(f, w))
            for f in every_form for w in ("nothing", "math", "logic", "both"))
print(f"The cell's two selves alike under their names swapped, at all 36 forms and all four ways: "
      f"{'is' if alike else 'is-not'}")
mirrored = all([swap_name[t] for t in six] in cohering for six in cohering)
print(f"The cohering namings come in pairs, math and logic swapped: {'is' if mirrored else 'is-not'}")

from_a_still_0 = [six for six in cohering if six[0] == "nothing"]
print("Walked from a still 0, nothing turning at 0, the cohering namings:")
for six in from_a_still_0:
    print("  " + ", ".join(f"{k} {t}" for k, t in enumerate(six)))
two_alike = (len(from_a_still_0) == 2 and [swap_name[t] for t in from_a_still_0[0]] == from_a_still_0[1]
             and all(six[3] == "both" for six in from_a_still_0))
print(f"  two, 3 both and the two selves at 1 and 5 and at 2 and 4, their names swapped: "
      f"{'is' if two_alike else 'is-not'}")
print("Which self is named logic is a name: the structure is the same either way.")

all_is = len(cohering) == 10 and alike and mirrored and two_alike
print("is" if all_is else "is-not")
raise SystemExit(0 if all_is else 1)
