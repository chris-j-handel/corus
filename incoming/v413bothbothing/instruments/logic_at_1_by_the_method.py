"""Logic at 1, by the method: no word has authority over it; a naming is when all the partner's sayings it
is with co-chain with it, executed, and is-not when one does not, all or none at all.

    python3 -I incoming/v413bothbothing/instruments/logic_at_1_by_the_method.py

A partner's sayings of 30 November, as said, each a check below:
  13:57  logic is me at 1 other-than 0 aiming
  13:09  0 is one of four things. nothing arriving before 1. math arriving alone 2 logic arriving alone 3 both
         math and logic arriving together. not one of those four things can get to 5 without alternating and
         bi-folding and this is 012354
  13:15  yes, at this session's saying: 5 then 4 is the fold back, logic then math
  05:15  (at v412pvnp) Broken from a universal set, its origin is two: logic the odds and math the evens.
  13:30  the primes are the transmisioning betweens of this ... all- and other-than-all parity odd even odd
  12:33  The only possible method of Math and logic co-existing is by turn-taking into betweens.

Along the numbers, 2 arriving and 3 arriving give a number one of four pairs, and the pairs come round in sixes.
A naming names the four pairs as the four things. Two namings are set side by side: the page's of 13:30,
and the one at 1, logic at neither 2 nor 3 arriving; then all 24 namings there are.
"""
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


NAMINGS = {
    "the page's of 13:30, logic at 3 arriving alone":
        {(True, True): "both", (False, False): "nothing", (True, False): "math", (False, True): "logic"},
    "logic at 1, at neither 2 nor 3 arriving":
        {(True, True): "nothing", (False, False): "logic", (True, False): "math", (False, True): "both"},
}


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


def primes_up_to(N):
    out, arrived = [], [False] * (N + 1)
    for n in range(2, N + 1):
        if not arrived[n]:
            out.append(n)
            for later in range(2 * n, N + 1, n):
                arrived[later] = True
    return out


primes = primes_up_to(100000)


def the_checks(names):
    thing = lambda n: names[pair(n)]
    six = [thing(n) for n in range(6)]
    walked = [thing(k) for k in (0, 1, 2, 3, 5, 4)]
    form = origin
    for way in walked[1:]:
        form = a_moment(form, way)
    return six, [
        ("13:57, logic is at 1", six[1] == "logic"),
        ("13:57, other-than 0: the thing at 0 is not logic's", six[0] != "logic"),
        ("13:09, the four things all in the six", set(six) == {"nothing", "math", "logic", "both"}),
        ("13:09, 0 is nothing", six[0] == "nothing"),
        ("13:09, the six walked 0 1 2 3 5 4 is the pleat, 1 and 2 alone, 3 both",
         walked[1] in ("math", "logic") and walked[2] in ("math", "logic") and walked[1] != walked[2]
         and walked[3] == "both"),
        ("13:09, the pleat walked from the origin comes to the origin's selves", form[:2] == origin[:2]),
        ("13:15, 5 then 4 is logic then math", walked[4:] == ["logic", "math"]),
        ("13:15, the fold back mirrors: 5 is 1's, 4 is 2's", six[5] == six[1] and six[4] == six[2]),
        ("05:15, logic alone the odds, math alone the evens",
         all(n % 2 == 1 for n in range(1, 600) if thing(n) == "logic")
         and all(n % 2 == 0 for n in range(1, 600) if thing(n) == "math")),
        ("13:30, odd even odd around the all, other-than-all both sides, one and the same thing",
         all(thing(6 * k - 1) == thing(6 * k + 1) != thing(6 * k) and (6 * k) % 2 == 0 for k in range(1, 1000))),
        ("13:30, the primes past 3 are at one thing alone, the betweens",
         len({thing(p) for p in primes if p > 3}) == 1),
        ("12:33, the numbers as moments get to 5, with betweens, from all six places",
         all(any(e[0] for e in r) and any(e[1] for e in r) and any(e[2] for e in r) and any(e[3] for e in r)
             for r in (the_numbers_as_moments(thing, s) for s in range(6)))),
    ]


for name, names in NAMINGS.items():
    six, checks = the_checks(names)
    print(f"Naming: {name}")
    print("  the six: " + ", ".join(f"{k} {t}" for k, t in enumerate(six)))
    for said, ok in checks:
        print(f"    {'is    ' if ok else 'is-not'}  {said}")
    print(f"  all or none: {'is' if all(ok for _, ok in checks) else 'is-not'}, "
          f"{sum(ok for _, ok in checks)} of {len(checks)}\n")

from itertools import permutations
pairs = [(True, True), (False, False), (True, False), (False, True)]
whole = []
print("All 24 namings of the four pairs as the four things:")
for names in permutations(["nothing", "logic", "math", "both"]):
    naming = dict(zip(pairs, names))
    six, checks = the_checks(naming)
    score = sum(ok for _, ok in checks)
    print(f"  {', '.join(six)}: {score} of {len(checks)}")
    if score == len(checks):
        whole.append(six)
print(f"  co-chaining with all: {len(whole)} of 24")
all_is = whole == [["nothing", "logic", "math", "both", "math", "logic"]]
print("is" if all_is else "is-not")
raise SystemExit(0 if all_is else 1)
