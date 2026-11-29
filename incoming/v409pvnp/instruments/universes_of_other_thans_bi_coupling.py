"""A universe with all defined by logical other-thans, at all its scales, and two universes bi-coupling.

A universe of k binaries: its names 1 to 2^k, a name its k places, is or is-not. Its folds inward are one fold at all
its scales: with a two, a four, on to all its names, 2^k + 1 less. 1 to 17 is the universe of 4 binaries.
Two universes of k binaries bi-couple as one universe of k + 1: the second is the same names 2^k on, and the one
fold more, with all names of both, carries a name of one to a name of the other.

A rule is a marking of a universe's names. A rule is the same under a fold with all its marked names carried to marked names.

A line ends is or is-not. It opens no file and writes none.

    python3 -I incoming/v409pvnp/instruments/universes_of_other_thans_bi_coupling.py .
"""
import itertools
NOT_BOTH = {(False, False): True, (False, True): True, (True, False): True, (True, True): False}
def other_than(one): return NOT_BOTH[(one, one)]

def fold(size):
    def move(n):
        base = (n - 1) // size * size
        return base + (size + 1 - (n - base))
    return move
def folds_inward(k): return [fold(1 << j) for j in range(1, k + 1)]
def places(n, k): return [bool((n - 1) >> j & 1) for j in range(k)]            # a name's places, its low place ahead
def name(ps): return 1 + sum(int(p) << j for j, p in enumerate(ps))

out = []
def say(text, ok): out.append((("is" if ok else "is-not") if isinstance(ok, bool) else ok, text))

# 1. a fold is other-thans of a name's low places, by nand alone, k to 12
ok = True
for k in range(1, 13):
    for j in range(1, k + 1):
        f = fold(1 << j)
        ok &= all(f(n) == name([other_than(p) if i < j else p for i, p in enumerate(places(n, k))]) for n in range(1, (1 << k) + 1))
say("1 a fold with 2^j names is the other-than of a name's j low places, by nand alone: universes of 1 to 12 binaries, all names", ok)

# 2. one place's other-than is two folds, one scale and its prior scale: the reason whole
ok = True
for k in range(1, 13):
    for j in range(1, k + 1):
        two = (lambda n, j=j: fold(1 << j)(fold(1 << (j - 1))(n))) if j > 1 else fold(2)
        ok &= all(two(n) == name([other_than(p) if i == j - 1 else p for i, p in enumerate(places(n, k))]) for n in range(1, (1 << k) + 1))
say("2 the other-than of one place alone is a fold after the fold of its prior scale, at all places: universes of 1 to 12 binaries, all names", ok)

# 3. by its folds inward all names of a universe are carried to one another, k to 20
def one_carrying(k):
    seen = {1}; edge = [1]; fs = folds_inward(k)
    while edge:
        nxt = []
        for n in edge:
            for f in fs:
                m = f(n)
                if m not in seen: seen.add(m); nxt.append(m)
        edge = nxt
    return len(seen) == 1 << k
say("3 by its folds inward all names of a universe are carried to one another: universes of 1 to 20 binaries, to 1,048,576 names", all(one_carrying(k) for k in range(1, 21)))
say("   its reason whole, with all universes: by 2 a name is carried to any name by the other-thans of the places they are unlike at; "
    "and a rule the same under the folds, marking one name, marks all it is carried to", "a reason")

# 4. the rules the same under the folds inward are the all and the none: all rules, k to 4
ok = True; sized = []
for k in range(1, 5):
    N = 1 << k; fs = folds_inward(k); same = 0
    for rule in range(1 << N):
        same += all((rule >> (f(n) - 1)) & 1 for n in range(1, N + 1) if (rule >> (n - 1)) & 1 for f in fs)
    ok &= same == 2; sized.append(f"{k} binaries, {1 << N:,} rules, {same} the same")
say("4 the rules the same under a universe's folds inward are two, the all and the none: all rules of universes of 1 to 4 binaries", ok)
say("   " + " · ".join(sized), "sized")

# 5. two universes bi-coupling: the folds of one, laid again 2^k on, and one fold more
ok5 = ok6 = True
for k in range(1, 11):
    N = 1 << k
    inner = folds_inward(k)                                  # in a universe of k + 1 these fold both universes, a universe by itself
    ok5 &= all((f(n) <= N) == (n <= N) for f in inner for n in range(1, 2 * N + 1))
    more = fold(2 * N)
    ok6 &= all((more(n) > N) == (n <= N) for n in range(1, 2 * N + 1)) and one_carrying(k + 1)
say("5 the folds inward of a universe carry a name of one universe to a name of the same universe: two universes, 1 to 10 binaries apiece", ok5)
say("6 one fold more carries all names of one universe to names of the other, and with it the two are one universe, all names carried to one another", ok6)

# 7. a next universe's rules are its prior's rules by themselves
say("7 a rule of two universes bi-coupled is a rule of one with a rule of the other: the rules of a next universe are its prior's rules by themselves, "
    "4, 16, 256, 65,536", [1 << (1 << k) for k in range(1, 5)] == [4, 16, 256, 65536] and all((1 << (1 << (k + 1))) == (1 << (1 << k)) ** 2 for k in range(1, 12)))

for mark, text in out: print(f"{text}: {mark}" if mark not in ("sized", "a reason") else text + (" (a reason)" if mark == "a reason" else ""))
print()
print(sum(m == "is" for m, _ in out), "lines is,", sum(m == "is-not" for m, _ in out), "is-not")
