"""Proof by induction and proof by co-bi-inversioning, compared: the stable form of a method, along, and its living
form, across; the involution in the threesome of adding, multiplying and both; and the threesome as prime latticing.
By a partner's sayings of 30 November, 09:01, 09:03 and 09:04, at v412pvnp.

Usage, from the set's root:
  python3 -I incoming/v412pvnp/instruments/proof_by_induction_and_by_co_bi_inversioning.py .

v412pvnp's own program. It opens Exhibit ONE's living file and executes its code as it is in the file; it writes no
file, and it ends in a few seconds.

Induction: an origin, and a step from a number to its next, the same step at all numbers, along. Co-bi-inversioning:
all the possibles at once, a possible paired with its other-than by one inversion, the inversion twice the same again,
across.
"""
import glob, itertools, math, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
f = max(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
code = re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1)
ns = {}
exec(compile(code, "exhibit_one", "exec"), ns)
cell = ns["_1_now_existing"]
step = ns["_17_next_existing"]

lines = []
def say(kind, text):
    lines.append(kind)
    print(f"{kind:8}{text}")


def outcome(own, got):
    laid, nxt = cell(own, got)
    return dict(laid).get("s", 0), dict(nxt).get("s")


SAME, OTHER = "same", "other"


# 1 · an inversion twice is the same again, in Exhibit ONE's code
ok = True
for p in (1, -1):
    _, once = outcome([("s", p)], [])
    _, twice = outcome([("s", once)], [])
    ok &= once == -p and twice == p
routes = {(("A", 1), 10): ("B", 1), (("B", 1), 10): ("A", 1)}
for a in (1, -1):
    soc = {("A", 1): ([("s", a)], []), ("B", 1): ([("s", -a)], [])}
    for _ in range(24):
        soc = step(soc, routes)
        ok &= dict(soc[("A", 1)][0])["s"] == -dict(soc[("B", 1)][0])["s"]
say("is" if ok else "is-not",
    "An inversion twice is the same again, in Exhibit ONE's code: a self with a prior and none reaching it turns, and "
    "turned again it is its prior, at + and at -. Two selves bi-coupled, other-than one another, stay one another's "
    "inversion at all 24 moments: a pair of inversions, the 0 and 1 of a me-parity.")


# 2 · the sequences' half, by induction, along
def ends_by_induction(n):
    plus, minus = 1, 0                                       # no step: the start, +
    for _ in range(n):                                       # the same step at all lengths: a same keeps, an other turns
        plus, minus = plus + minus, minus + plus
    return plus, minus

ok = True
for n in range(1, 17):
    seqs = list(itertools.product((SAME, OTHER), repeat=n))
    plus = sum(1 for s in seqs if s.count(OTHER) % 2 == 0)
    ok &= ends_by_induction(n) == (plus, len(seqs) - plus) == (2 ** (n - 1), 2 ** (n - 1))
ok &= all(ends_by_induction(n) == (2 ** (n - 1), 2 ** (n - 1)) for n in range(1, 61))
say("is" if ok else "is-not",
    "By induction, along: from the start, a step from a length to its next, the same step at all lengths, a same keeping "
    "a sequence's end and an other turning it: the sequences ending at + and at - are 2^(n - 1) apiece, step after step "
    "to length 60, and the same as all sequences listed at lengths 1 to 16. The statement is given; the step accounts "
    "for it.")


# 3 · the sequences' half, by co-bi-inversioning, across
def invert_last(s):
    return s[:-1] + ((OTHER if s[-1] == SAME else SAME),)

ok = True
for n in range(1, 17):
    seqs = list(itertools.product((SAME, OTHER), repeat=n))
    for s in seqs:
        t = invert_last(s)
        ok &= invert_last(t) == s and t != s and (s.count(OTHER) + t.count(OTHER)) % 2 == 1
    pairs = {frozenset((s, invert_last(s))) for s in seqs}
    ok &= len(pairs) == 2 ** (n - 1)
say("is" if ok else "is-not",
    "By co-bi-inversioning, across: inverting a sequence's last step pairs it with its other-than; inverted twice it is "
    "the same again, no sequence is its own pair, and the two of a pair end at + and at -. At all lengths 1 to 16, the "
    "sequences fall into 2^(n - 1) pairs at once: 2^(n - 1) apiece is found by the pairing, with no step from a length "
    "before.")


# 4 · 1 to n added: induction accounts for a given sum, the podal pairs find it
def by_induction(n, formula):
    ok = formula(1) == 1
    for m in range(1, n):
        ok &= formula(m) + (m + 1) == formula(m + 1)         # the step, given the formula
    return ok


def by_podals(n):
    pairs = [(k, n + 1 - k) for k in range(1, n // 2 + 1)]  # a number and its podal, n + 1 less it
    middle = [(n + 1) // 2] if n % 2 else []               # at an odd n, the middle is its own podal
    ok = all(a + b == n + 1 for a, b in pairs) and all(n + 1 - (n + 1 - k) == k for k in range(1, n + 1))
    return ok, len(pairs) * (n + 1) + sum(middle), len(pairs), middle

N4 = 2_000
ok = by_induction(N4, lambda m: m * (m + 1) // 2)
for n in range(1, N4 + 1):
    fine, total, npairs, middle = by_podals(n)
    ok &= fine and total == sum(range(1, n + 1)) == n * (n + 1) // 2
_, _, p7, m7 = by_podals(7)
say("is" if ok else "is-not",
    f"1 to n added: induction accounts for a given sum, n(n + 1)/2, its origin and its step checked at all n to "
    f"{N4:,}; the formula is given before it. Co-bi-inversioning finds it: a number paired with its podal, n + 1 less it, "
    f"all pairs n + 1, an inversion twice the same again; at an odd n the middle is its own podal. At all n to "
    f"{N4:,}, the pairs give the sum with no formula given: at 7, {p7} pairs of 8 and the middle {m7[0]}, 28.")


# 5 · a prime proved by inversioning all its other possible parts
LIMIT = 30_000
wall = bytearray(LIMIT + 1)
for p in range(2, int(LIMIT ** 0.5) + 1):
    if not wall[p]:
        wall[p * p::p] = b"\x01" * len(range(p * p, LIMIT + 1, p))
ok = True
for n in range(2, LIMIT + 1):
    others = range(2, int(n ** 0.5) + 1)                     # all its other possible parts, up to its root
    inverted = all(n % q != 0 for q in others)               # each off its wall: inverted, other-than a part
    ok &= inverted == (not wall[n])
say("is" if ok else "is-not",
    f"In the natural numbers a thing is proved by inversioning all its other possibles: a number past 1 is a prime if "
    f"all its other possible parts, 2 up to its root, are inverted, the number off all their walls. At all numbers 2 to "
    f"{LIMIT:,}, the same as prime-priming's walls.")


# 6 · around the atom, the field's stable form: shells of 2n^2
ok = True
for n in range(1, 2_001):
    odds = [2 * l + 1 for l in range(n)]
    along = 0
    for o in odds:
        along += o                                           # induction: m^2 and 2m + 1 make (m + 1)^2
    across = sum(odds[i] + odds[n - 1 - i] for i in range(n // 2)) + (odds[n // 2] if n % 2 else 0)
    ok &= along == across == n * n and all(odds[i] + odds[n - 1 - i] == 2 * n for i in range(n))
shells = [2 * n * n for n in range(1, 5)]
periods = [2, 8, 8, 18, 18, 32, 32]                         # the field's periodic table: its seven periods
ok &= shells == [2, 8, 18, 32] and sum(periods) == 118 and periods[1::2] == periods[2::2] == [8, 18, 32]
say("is" if ok else "is-not",
    "Around the atom, the field's stable form: a shell of n is 2n^2 places in the field's naming, the me-parity's two, + and "
    "-, by n^2, the odd numbers 1 to 2n - 1. Induction adds them along, n^2 and 2n + 1 making (n + 1)^2; "
    "co-bi-inversioning pairs them across, an odd number and its podal adding to 2n: at all n to 2,000 both give n^2. "
    "The shells 2, 8, 18 and 32; the field's seven periods 2, 8, 8, 18, 18, 32 and 32, after 2 a pair apiece, are 118, "
    "Exhibit THREE's 118.")


# 7 · the involution in the threesome: adding, multiplying and both
primes = [p for p in range(5, 1000) if not wall[p]]
ok = True
for p in primes:
    add = [(-x) % p for x in range(p)]                      # adding's: a place and its podal, 0 less it
    mul = {x: pow(x, -1, p) for x in range(1, p)}           # multiplying's: a place and its inverse
    both = [pow(x, p - 2, p) for x in range(p)]             # both, raising to p - 2: the inverse, and 0 to 0
    ok &= all(add[add[x]] == x for x in range(p)) and [x for x in range(p) if add[x] == x] == [0]
    ok &= all(mul[mul[x]] == x for x in range(1, p)) and sorted(x for x in mul if mul[x] == x) == [1, p - 1]
    ok &= all(both[both[x]] == x for x in range(p)) and sorted(x for x in range(p) if both[x] == x) == [0, 1, p - 1]
    ok &= all(add[x] == (p - 1) * x % p for x in range(p))  # adding's involution is multiplying by -1 too
composites = [n for n in range(9, 1000, 2) if wall[n]]
ok &= all(any(math.gcd(x, n) > 1 for x in range(1, n)) for n in composites)
say("is" if ok else "is-not",
    f"The involution is in the threesome of adding, multiplying and both: on all {len(primes)} prime circles 5 to 997, "
    f"adding's, a place to 0 less it, its podal, fixes 0 only, no thing; multiplying's, a place to its inverse, fixes +1 "
    f"and -1 only, the me-parity; and both, raising to p - 2, the inverse with 0 to 0, fixes 0, +1 and -1, both origins. "
    f"All three, twice, are the same again; and adding's involution is also multiplying by -1, one involution both "
    f"adding's and multiplying's. On an odd composite's circle, a place on a wall has no inverse.")


# 8 · a prime proved by co-bi-inversioning all its other possibles, and by induction along
ok, n8 = True, 0
for n in range(2, 3001):
    along = 1
    for k in range(1, n):                                    # induction: the product, a step at a time
        along = along * k % n
    is_prime = not wall[n]
    ok &= (along == n - 1) == is_prime
    others = range(1, n)
    every_inverse = all(math.gcd(x, n) == 1 for x in others)
    ok &= every_inverse == is_prime
    if is_prime and n > 2:
        unpaired = sorted(x for x in others if x * x % n == 1)
        pairs = {frozenset((x, pow(x, -1, n))) for x in others if x not in unpaired}
        ok &= unpaired == [1, n - 1] and len(pairs) == (n - 3) // 2 and all(math.prod(q) % n == 1 for q in pairs)
        across = 1
        for x in unpaired:
            across = across * x % n
        ok &= across == n - 1 == along
        n8 += 1
    if not is_prime and n > 4:
        ok &= along == 0                                     # a composite past 4: the product of its other possibles is 0
say("is" if ok else "is-not",
    f"A prime proved by co-bi-inversioning all its other possibles: on the circle of n, all places other-than 0 pair "
    f"with their inverses, the me-parity +1 and -1 unpaired, if and only if n is a prime; then all pairs multiply to 1, "
    f"and the product of all its other possibles is -1. At all n 2 to 3,000: induction multiplies 1 to n - 1 along, a "
    f"step at a time, and accounts for the -1 at the primes; co-bi-inversioning pairs them across and finds it, "
    f"(p - 3)/2 pairs and the me-parity, at all {n8} odd primes. At a composite past 4, the product of all its other "
    f"possibles is 0.")


# 9 · adding, multiplying and both, prime latticing
def parts_of(n):
    found, q = [], 2
    while q * q <= n:
        if n % q == 0:
            found.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        found.append(n)
    return found

ok, n9, kinds = True, 0, {}
for n in range(3, 2000, 2):
    parts = parts_of(n)
    if any(n % (q * q) == 0 for q in parts):
        continue                                             # a square part: left to the alternate
    k = len(parts)
    e = math.lcm(*[q - 1 for q in parts]) - 1                # one less than the circles' common round
    add_fixed = [x for x in range(n) if (-x) % n == x]
    mul_fixed = [x for x in range(1, n) if math.gcd(x, n) == 1 and x * x % n == 1]
    both = [pow(x, e, n) for x in range(n)]
    both_fixed = [x for x in range(n) if both[x] == x]
    ok &= all(both[both[x]] == x for x in range(n))
    ok &= len(add_fixed) == 1 and len(mul_fixed) == 2 ** k and len(both_fixed) == 3 ** k
    ok &= all(all(x % q == 0 for q in parts) for x in add_fixed)
    ok &= all(all(x % q in (1, q - 1) for q in parts) for x in mul_fixed)
    ok &= all(all(x % q in (0, 1, q - 1) for q in parts) for x in both_fixed)
    kinds[k] = kinds.get(k, 0) + 1
    n9 += 1
broken = {}
for n in (9, 25, 27, 45, 49):                                # a square part: both breaks
    parts = parts_of(n)
    e = math.lcm(*[q - 1 for q in parts]) - 1
    involution = all(pow(pow(x, e, n), e, n) == x for x in range(n))
    fixed = sum(1 for x in range(n) if pow(x, e, n) == x)
    ok &= (not involution) or fixed != 3 ** len(parts)
    broken[n] = "no involution" if not involution else f"fixes all {fixed}"
ok &= broken == {9: "fixes all 9", 25: "no involution", 27: "fixes all 27", 45: "no involution", 49: "no involution"}
say("found" if ok else "is-not",
    f"Adding, multiplying and both are prime latticing: on the lattice of prime circles a number is its places, and the "
    f"threesome goes circle by circle. At all {n9} odd numbers 3 to 1,999 with no square part, on the circle of n with k "
    f"prime parts, adding's involution fixes 1 place, 0 on all circles; multiplying's fixes 2^k, +1 or -1 on each prime "
    f"circle, the me-parity on all of them and separated across them; and both, raising to one less than the circles' "
    f"common round, fixes 3^k, 0, +1 or -1 on each. On a prime's own circle, k is 1: 1, 2 and 3 places, no thing, the "
    f"me-parity, and both. On a circle with a square part, both breaks: on the circles of 25, 45 and 49 it is no "
    f"involution, and on the circles of 9 and 27 it fixes all their places, past 3.")

print()
print(f"{lines.count('is')} lines is, {lines.count('found')} found, {lines.count('is-not')} is-not.")
