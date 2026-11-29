"""Bi-folding in 1 to 17, and all possible rules on the sixteen names.

A rule: a marking of the names 1 to 16, a name is or is-not. All 65,536 rules are gone through, none drawn.
A move: a name to a name. A rule is the same under a move with all its marked names carried to marked names.
A rule is broken by a move with a marked name carried to a name not marked.

The three moves are the living files': 8 up, 17 less and 9 less, Exhibit THIRTY's 335 and v406geodesic2's sentence 6.
The folds inward are the same fold with a two, a four, an eight and the sixteen: 3 less, 5 less, 9 less and 17 less,
v406geodesic2's sentence 15 and Exhibit THIRTY's 463, inward.

A line ends is or is-not. It opens no file and writes none.

    python3 -I incoming/v409pvnp/instruments/bi_folding_in_1_to_17_and_all_rules.py .
"""
NOT_BOTH = {(False, False): True, (False, True): True, (True, False): True, (True, True): False}
def other_than(one): return NOT_BOTH[(one, one)]

NAMES = range(1, 17)
def places(n): return [bool((n - 1) >> k & 1) for k in (3, 2, 1, 0)]            # a name's four binaries, its top place ahead
def name(ps): return 1 + sum(int(p) << k for p, k in zip(ps, (3, 2, 1, 0)))

def eight_up(n): return n + 8 if n <= 8 else n - 8
def seventeen_less(n): return 17 - n
def nine_less(n): return 9 - n if n <= 8 else 25 - n
def fold(size):                                                                # the same fold with a two, a four, an eight, the sixteen
    def move(n):
        base = (n - 1) // size * size
        return base + (size + 1 - (n - base))
    return move

out = []
def say(text, ok): out.append((("is" if ok else "is-not") if isinstance(ok, bool) else ok, text))

# the moves by nand alone
by_nand = all(eight_up(n) == name([other_than(p) if i == 0 else p for i, p in enumerate(places(n))]) and
              seventeen_less(n) == name([other_than(p) for p in places(n)]) and
              nine_less(n) == name([p if i == 0 else other_than(p) for i, p in enumerate(places(n))]) for n in NAMES)
say("1 by nand alone a name's three moves are other-thans of its places: 8 up of its top place, 17 less of all four, 9 less of its three low places", by_nand)

def carried_together(moves):
    """The names a move carries to one another, all moves, gone through to their closing."""
    left, sets = set(NAMES), []
    while left:
        grow = {min(left)}
        while True:
            more = grow | {m(n) for n in grow for m in moves}
            if more == grow: break
            grow = more
        sets.append(sorted(grow)); left -= grow
    return sets

three = [eight_up, seventeen_less, nine_less]
four_foldings = carried_together(three)
say("2 by the three moves the sixteen names are four bi-foldings, 1-9-8-16, 3-11-6-14, 2-15-7-10 and 4-13-5-12",
    sorted(map(tuple, four_foldings)) == sorted(map(tuple, map(sorted, ([1, 9, 8, 16], [3, 11, 6, 14], [2, 15, 7, 10], [4, 13, 5, 12])))))

def rules_the_same(moves):
    same = []
    for rule in range(1 << 16):
        if all((rule >> (m(n) - 1)) & 1 for n in NAMES if (rule >> (n - 1)) & 1 for m in moves): same.append(rule)
    return same

same3 = rules_the_same(three)
whole = {sum(1 << (n - 1) for s in pick for n in s) for k in range(5) for pick in __import__("itertools").combinations(four_foldings, k)}
say("3 of all 65,536 rules, the ones the same under the three moves are the 16 made of whole bi-foldings, the all and the none among them", set(same3) == whole and len(same3) == 16)
say(f"   rules the same under the three moves: {len(same3):,} · rules broken by one of them: {65536 - len(same3):,}", "sized")

inward = [fold(2), fold(4), fold(8), fold(16)]
say("4 the folds inward are 3 less with a two, 5 less with a four, 9 less with an eight and 17 less with the sixteen",
    all(fold(16)(n) == seventeen_less(n) and fold(8)(n) == nine_less(n) for n in NAMES) and [fold(4)(n) for n in (1, 2, 3, 4)] == [4, 3, 2, 1] and [fold(2)(n) for n in (1, 2)] == [2, 1])
say("5 by the folds inward all sixteen names are carried to one another", len(carried_together(inward)) == 1)
same_in = rules_the_same(inward)
say("6 of all 65,536 rules, the ones the same under the folds inward are two: the all and the none", sorted(same_in) == [0, (1 << 16) - 1])
broken = sum(1 for rule in range(1, (1 << 16) - 1)
             if any((rule >> (n - 1)) & 1 and not (rule >> (m(n) - 1)) & 1 for m in inward for n in NAMES))
say("7 all other rules, 65,534, are broken by a fold inward: a marked name carried to a name not marked", broken == 65534)

for mark, text in out: print(f"{text}: {mark}" if mark != "sized" else text)
print()
print(sum(m == "is" for m, _ in out), "lines is,", sum(m == "is-not" for m, _ in out), "is-not,", sum(m == "sized" for m, _ in out), "sized")
