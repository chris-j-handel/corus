"""v412primes · two numbers, a zero apiece: the bi-coupling surface of the two, a partner's saying of 29 November executed.

Usage, from the repository's root, a few seconds:
  python3 -I incoming/v412primes/instruments/two_numbers_a_zero_apiece_the_bi-coupling_surface.py .

Its names: a zero, a number a cell is some selves from; a cell newborn from a zero, its selves from the zero a newborn;
the between of two zeros, the one less the other; in the between, the cells from the one zero to the other; past both,
the cells past both zeros. A zero's spiral at a now k, at the cells k selves from it.
Two spirals of mes observing one another by Exhibit ONE's living code, as the 76th drawing's check builds them.
Python's own modules, and Exhibit ONE's code. It writes no file.
"""
import glob, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
N = 2_000_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]:
        s[i * i::i] = bytearray(len(range(i * i, N, i)))
nb = lambda n: 0 <= n < N and bool(s[n])
said = []
def say(word, line):
    said.append(word); print(f"{word:7} {line}")

# 1 · two zeros, 0 and 60: three sets
from0 = [x for x in range(1, 60) if nb(x)]
from60 = [x for x in range(1, 60) if nb(60 - x)]
both = [x for x in range(1, 60) if nb(x) and nb(60 - x)]
nows = [k for k in range(1, 30) if nb(k) and nb(60 - k)]
say("is" if len(from0) == 17 and len(from60) == 17 and both == [7, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53] and nows == [7, 13, 17, 19, 23, 29] else "is-not",
    f"two zeros, 0 and 60, the cells 1 to 59: newborns from 0, {len(from0)}; from 60, {len(from60)}; from both, {len(both)}: the six bi-couplings "
    "7 and 53, 13 and 47, 17 and 43, 19 and 41, 23 and 37, 29 and 31, the spirals of the two zeros at the nows 7, 13, 17, 19, 23 and 29")

# 2 · any two zeros: the surface is the between's own; in the between, the fold of the between; past both zeros, the step of the between
def in_the_between(a, b):
    return [x - a for x in range(a + 1, b) if nb(x - a) and nb(b - x)]
def past_both(a, b, reach=400):
    return [x - b for x in range(b + 1, b + reach) if nb(x - b) and nb(x - a)]
ok = in_the_between(7, 37) == in_the_between(100, 130) == in_the_between(0, 30) == [7, 11, 13, 17, 19, 23] and past_both(7, 37) == past_both(0, 30)
say("is" if ok else "is-not", "any two zeros: the cells newborn from both are the between's own. In the between, the fold of the between, a cell and the between less it: "
    "zeros 7 and 37, 100 and 130, 0 and 30, at 7, 11, 13, 17, 19 and 23 selves from the one zero. Past both zeros, the step of the between: newborns the between apart")
say("is" if all(all(min(x, (b - a) - x) == 2 for x in in_the_between(a, b)) for a, b in ((0, 9), (4, 25), (10, 41), (0, 15))) else "is-not",
    "an odd between: in it, a cell newborn from both zeros is 2 selves from one of them, and at no other cell; one of its two selves is even")

# 3 · the cone kept living from both zeros: never none, and more at zeros on one line
def living(d, primes=(2, 3, 5)):
    L = 1
    for p in primes:
        L *= (p - 1) if d % p == 0 else (p - 2) if p > 2 else (1 if d % 2 == 0 else 0)
    return L
rows = {d: sum(1 for r in range(30) if all(r % p and (d - r) % p for p in (2, 3, 5))) for d in range(2, 62, 2)}
say("is" if all(rows[d] == living(d) >= 1 for d in rows) and rows[30] == 8 and rows[2] == 3 else "is-not",
    "the cone living from both zeros, an even between: the priors 2, 3 and 5, their multiple 30, the cells on no line of them from both are 3, 4, 6 or 8, never none: "
    "a prior's line through both zeros crossing the same cells from both, more cells living; 8 at a between of 30, 3 at a between of 2")

# 4 · the interests of a two, matched on the surface
gold = all(any(nb(p) and nb(d - p) for p in range(2, d // 2 + 1)) for d in range(4, N, 2))
say("is" if gold else "is-not", "in the between: at all even betweens 4 to 2,000,000 a cell newborn from both zeros, the fold of the between; mathematics' own asking, open")
step = all(any(nb(p) and nb(p + d) for p in range(3, 200_000)) for d in range(2, 1002, 2))
say("is" if step else "is-not", "past both zeros: at all even betweens 2 to 1,000 a cell newborn from both zeros, the step of the between, under 200,000; at the between 2, a two 2 apart")

# 5 · three zeros, three sets: a cell newborn from all three
tri = lambda z: [x for x in range(max(z) + 1, 1_000_000) if all(nb(x - c) for c in z)]
t024 = tri((0, 2, 4)); t026 = tri((0, 2, 6))
say("is" if t024 == [7] and len(t026) > 100 else "is-not",
    f"three zeros, 0, 2 and 4: the cell newborn from all three is 7 alone, at 7, 5 and 3 selves, the one three, 3's line crossing one of a cell's three at all cells; "
    f"zeros 0, 2 and 6: {len(t026)} cells under 1,000,000, from {t026[0]} on, at {t026[0]}, {t026[0] - 2} and {t026[0] - 6} selves, a society of three with no line crossing all")

# 6 · a cell newborn from both, as two spirals of mes observing one another: the moment names the between
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}
exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "exhibit_one_living", "exec"), ns)
def spiral(n, tag):
    o = [-1] + [1] * (n - 1)
    return ({(tag, i): ([("s", o[i - 1])], []) for i in range(1, n + 1)}, {((tag, i), 9): (tag, i % n + 1) for i in range(1, n + 1)})
def observing(a, b):
    sa, ra = spiral(a, "A"); sb, rb = spiral(b, "B"); r = {**ra, **rb}
    r[(("A", 1), 10)] = ("B", 1); r[(("B", 1), 10)] = ("A", 1)
    return {**sa, **sb}, r
def key(soc):
    return tuple((k, tuple(sorted(a)), tuple(sorted(b))) for k, (a, b) in sorted(soc.items()))
def moment_of_the_two(soc, routes):
    seen, m = {}, 0
    while m < 5000:
        k = key(soc)
        if k in seen:
            return m - seen[k], seen[k] + 1
        seen[k] = m; soc = ns["_17_next_existing"](soc, routes); m += 1
got = {p: moment_of_the_two(*observing(p, 60 - p)) for p in nows}
say("is" if all(v == (2, 119) for v in got.values()) else "is-not",
    "the six bi-couplings of the zeros 0 and 60 as two spirals of mes observing one another, by Exhibit ONE's code: all at their two from the moment 119, "
    "twice the between less 1: the moment names the other zero")
print(f"\n{said.count('is')} are is; {said.count('is-not')} are is-not")
