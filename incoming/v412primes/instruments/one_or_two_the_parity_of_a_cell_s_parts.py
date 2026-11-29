"""v412primes · one or two: the parity of a cell's parts, the hardest place of the two zeros' surface.

Usage, from the repository's root, a few seconds:
  python3 -I incoming/v412primes/instruments/one_or_two_the_parity_of_a_cell_s_parts.py .

Its names: a zero, a number a cell is some selves from; a cell newborn from a zero, its selves from the zero a newborn.
A cell's newborn parts, with me agains: 49 is two parts, 7 by 7. One or two: a newborn, or two newborns multiplied.
The parity of a cell's parts: an odd number of newborn parts, or an even number.
Two spirals of mes observing one another by Exhibit ONE's living code, as the 76th drawing's check builds them.
Python's own modules, and Exhibit ONE's code. It writes no file.
"""
import glob, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
N = 1_000_001
low = list(range(N))                       # a cell's lowest newborn part
for i in range(2, int(N ** 0.5) + 1):
    if low[i] == i:
        for m in range(i * i, N, i):
            if low[m] == m:
                low[m] = i
parts = bytearray(N)                       # a cell's newborn parts, with me agains
for n in range(2, N):
    parts[n] = parts[n // low[n]] + 1
nb = lambda n: 2 <= n < N and low[n] == n
said = []
def say(word, line):
    said.append(word); print(f"{word:7} {line}")

# 1 · the priors' lines to the between's cube root let through, at the other zero, ones and twos both
def cube_root(d):
    r = round(d ** (1 / 3))
    while r ** 3 > d: r -= 1
    while (r + 1) ** 3 <= d: r += 1
    return r
newborns = [p for p in range(2, 20_001) if nb(p)]
def let_through(d):
    pr = [p for p in newborns if p <= cube_root(d)]
    got = [parts[d - x] for x in newborns if x < d - 1 and all((d - x) % p for p in pr)]
    return got.count(1), got.count(2), len(got) - got.count(1) - got.count(2)
lt = {d: let_through(d) for d in range(4, 10_001, 2)}
no_two = [d for d, (o, t, more) in lt.items() if t == 0]
say("is" if all(o and t and not more for d, (o, t, more) in lt.items() if d >= 52) and max(no_two) == 50 else "is-not",
    f"at all even betweens 52 to 10,000: a cell newborn from the one zero, on no line of the priors to the between's cube root from the other, "
    f"is a one at some cells and a two at others, and never three parts or more; the last even between with no two let through is {max(no_two)}; "
    f"at the between 1,000, {lt[1000][0]} ones and {lt[1000][1]} twos")

# 2 · on a prior's line, the cells of an odd number of parts and of an even number: as many of the one as of the other
lines = (1, 2, 3, 5, 6, 7, 11, 30, 210)
odd = {d: sum(parts[m] & 1 for m in range(d, N, d)) / len(range(d, N, d)) for d in lines}
say("is" if all(round(v, 2) == 0.5 for v in odd.values()) else "is-not",
    "to 1,000,000, on the lines of 1, 2, 3, 5, 6, 7, 11, 30 and 210: the cells of an odd number of newborn parts are "
    + ", ".join(f"{v:.3f}" for v in odd.values()) + " of a line's cells, as many as the cells of an even number, to two places: "
    "the lines alone do not part an odd number of parts from an even number")

# 3 · in the between, one or two from the other zero: a cell newborn from the one zero and one or two from the other, at all even betweens gone through
small = [p for p in newborns if p < 1000]
fold12 = all(any(parts[d - p] <= 2 for p in small if p < d - 1) for d in range(4, 200_001, 2))
say("is" if fold12 else "is-not",
    "at all even betweens 4 to 200,000: a cell newborn from the one zero and one or two from the other, in the between")

# 4 · Exhibit ONE's moment of two spirals observing one another, at the zeros 0 and 60: ones and twos at one moment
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
ones = [x for x in range(2, 59) if parts[x] == 1 and parts[60 - x] == 1]
onetwo = [x for x in range(2, 59) if parts[x] == 1 and parts[60 - x] == 2]
got = {x: moment_of_the_two(*observing(x, 60 - x)) for x in ones + onetwo}
say("is" if all(v == (2, 119) for v in got.values()) else "is-not",
    f"by Exhibit ONE's code, at the zeros 0 and 60: the cells of one and one, {', '.join(str(x) for x in ones)}, and the cells of one and two, "
    f"{', '.join(f'{x} and {60 - x}' for x in onetwo)}, all come to their two from the moment 119: the moment names the other zero, and does not part one from two")

print(f"\n{said.count('is')} are is; {said.count('is-not')} are is-not")
