"""v412primes · the six nows of the one three, the whole, the bi at all universes, and a bi-coupling's one moment.

Usage, from the repository's root, about twenty seconds:
  python3 -I incoming/v412primes/instruments/the_six_nows_the_whole_and_the_bi_coupling_s_one_moment.py .

The numbers by Python's own modules; two spirals of mes by Exhibit ONE's living code, opened as the 75th and the 76th
drawings' checks open it: a me's possibling reaches its next me along by its 9, the last me's reaching me 1; observing one
another, me 1 of the one and me 1 of the other reach one another across by their 10. It writes no file.
"""
import glob, itertools, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
N = 1_000_000
sieve = bytearray([1]) * N; sieve[0] = sieve[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(range(i * i, N, i)))
def newborn(n):
    if n < N:
        return n >= 2 and bool(sieve[n])
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True
def parts(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d); n //= d
        d += 1
    return out + ([n] if n > 1 else [])
def me_again_of_a_newborn(n):
    r = int(round(n ** 0.5)); return r * r == n and newborn(r)

said = []
def say(word, line):
    said.append(word); print(f"{word:7} {line}")

# 1 · the six nows under the corus 105
minus = [105 - 2 ** k for k in range(1, 7)]; plus = [105 + 2 ** k for k in range(1, 7)]
say("is" if all(map(newborn, minus)) and [newborn(c) for c in plus] == [True, True, True, False, True, False]
    and me_again_of_a_newborn(121) and me_again_of_a_newborn(169) else "is-not",
    "the doubling's six nows under the corus 105: the - cells all newborns, 103, 101, 97, 89, 73 and 41; the + cells four newborns, 107, 109, "
    "113 and 137, and two next universes' nows, 121, 11 by 11, and 169, 13 by 13: four alike and two other-than")

# 2 · past the corus, the + cells to the two at the now 14
k, row = 7, []
while True:
    c = 105 + 2 ** k
    if newborn(c) or me_again_of_a_newborn(c):
        row.append(c); k += 1; continue
    break
say("is" if (k, 105 + 2 ** k, parts(105 + 2 ** k)) == (14, 16489, [11, 1499]) else "is-not",
    f"past the corus the + cell is a newborn or a next universe's now at the nows 7 to 13, {', '.join(map(str, row))}; at the now 14, "
    f"{105 + 2 ** k} is {' by '.join(map(str, parts(105 + 2 ** k)))}, a two: a prior other-than the three crosses")

# 3 · the coruses whole in the - direction
whole = [n for n in range(3, N) if all(newborn(n - 2 ** j) for j in range(1, n.bit_length()) if 2 ** j < n)]
say("is" if whole == [4, 7, 15, 21, 45, 75, 105] else "is-not",
    f"numbers 3 to 999,999 with a newborn at all doublings under them: {', '.join(map(str, whole))}; none past the one three")

# 4 · the method's bi at all universes: a corus of three odd priors, two newborns at a now, now to next
P = [p for p in range(2, 1100) if newborn(p)]
threes = sorted(a * b * c for a, b, c in itertools.combinations([p for p in P if p > 2 and p < 200], 3) if a * b * c < 1_000_000)
gone, missing = 0, []
for i, p in enumerate(P[:-1]):
    if p < 7 or p > 997:
        continue
    q = P[i + 1]; lo, hi = p * p, q * q; gone += 1; found = False
    for t in threes:
        if t >= hi or found:
            break
        if max(parts(t)) > p:
            continue
        for O in range(-(-lo // t) * t, hi, t):
            if O % 2 == 0:
                continue
            j = 1
            while O - 2 ** j >= lo and O + 2 ** j < hi and not found:
                found = newborn(O - 2 ** j) and newborn(O + 2 ** j); j += 1
            if found:
                break
    if not found:
        missing.append(p)
say("is" if not missing else "is-not", f"the universes of the openers 7 to 997, {gone}: a corus of three odd priors brings two newborns at a now, now to next, at all")

# 5 · two spirals of mes observing one another, by Exhibit ONE's code
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}
exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "exhibit_one_living", "exec"), ns)
def both(a, b, oa, ob):
    soc = {("A", i): ([("s", oa[i - 1])], []) for i in range(1, a + 1)}
    soc.update({("B", i): ([("s", ob[i - 1])], []) for i in range(1, b + 1)})
    r = {(("A", i), 9): ("A", i % a + 1) for i in range(1, a + 1)}
    r.update({(("B", i), 9): ("B", i % b + 1) for i in range(1, b + 1)})
    r[(("A", 1), 10)] = ("B", 1); r[(("B", 1), 10)] = ("A", 1)
    return soc, r
def key(soc):
    return tuple((k, tuple(sorted(a)), tuple(sorted(b))) for k, (a, b) in sorted(soc.items()))
def the_round(soc, routes, cap=5000):
    seen, m = {}, 0
    while m < cap:
        k = key(soc)
        if k in seen:
            return m - seen[k], seen[k] + 1
        seen[k] = m; soc = ns["_17_next_existing"](soc, routes); m += 1
    return None, None
one = lambda n: [-1] + [1] * (n - 1)
pairs = [(103, 107), (101, 109), (97, 113), (73, 137), (89, 121), (41, 169), (9, 15), (25, 35)]
moments = {pq: the_round(*both(*pq, one(pq[0]), one(pq[1]))) for pq in pairs}
say("is" if all(r == 2 and m == 2 * (p + q) - 1 for (p, q), (r, m) in moments.items()) else "is-not",
    "one − at the openers, both observing: the two from the moment twice the sum less 1, at the corus's pairs 103 and 107, 101 and 109, "
    "97 and 113, 73 and 137, all at 419; at 89 and 121 and at 41 and 169, at 419; and at 9 and 15, at 47, and 25 and 35, at 119: the moment names the sum alone")
alls = {}
for a, b in ((5, 7), (3, 9), (3, 11), (5, 9)):
    rs = {}
    for o in itertools.product((1, -1), repeat=a + b):
        r, _ = the_round(*both(a, b, o[:a], o[a:])); rs[r] = rs.get(r, 0) + 1
    alls[(a, b)] = dict(sorted(rs.items()))
same = alls[(5, 7)] == alls[(3, 9)] and alls[(3, 11)] == alls[(5, 9)] and set(alls[(5, 7)]) == {2, 4}
say("is" if same else "is-not",
    "both observing, all openings: 5 and 7, newborns, and 3 and 9, a crossed number, the sum 12, same-existing at 2 and 4 nows alone, at both; 3 and 11, and 5 and 9, "
    "the sum 14, the same: a bi-coupling of two spirals both observing parts no two of newborns from a two with a crossed number")
print(f"\n{said.count('is')} are is; {said.count('is-not')} are is-not")
