"""The odd and even origins of math and logic, co-chained: a partner's sentences of 30 November executed at a code or a
number executing them.

Usage, from the set's root:
  python3 -I incoming/v412pvnp/instruments/the_odd_and_even_origins_of_math_and_logic_co_chained.py .

v412pvnp's own program. It opens Exhibit ONE's living file and executes its code as it is in the file; it writes no file.
A parity + or -, and a bit 0 or 1 its other naming, + as 0 and - as 1. It ends at once.
"""
import cmath, glob, itertools, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
f = max(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
code = re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1)
ns = {}
exec(compile(code, "exhibit_one", "exec"), ns)
cell = ns["_1_now_existing"]

lines = []
def say(kind, text):
    lines.append(kind)
    print(f"{kind:8}{text}")


def outcome(own, got):
    laid, nxt = cell(own, got)
    return dict(laid).get("s", 0), dict(nxt).get("s")


# 1 · the two origins, two cases of one cell
math_origin = outcome([], []) == (0, None) and all(outcome([], [("s", p)]) == (p, p) for p in (1, -1))
logic_origin = all(outcome([("s", p)], []) == (-p, -p) for p in (1, -1))
say("is" if math_origin and logic_origin else "is-not",
    "The two origins are two cases of one cell. Math's: a self with no prior, no thing, stays no thing with no parity "
    "reaching it, and a parity reaching it is that parity next, other-than no thing. Logic's: a self with a prior, a named "
    "thing, with no parity reaching it is its prior's other-than next, by itself.")

# 2 · the code's comparing: 7-now-observing beside 15-next-observing, and no other name
comparing = [l for l in code.splitlines() if re.search(r"==|!=|<|>", l)]
names_compared = {n for l in comparing for n in re.findall(r"_(\d+)_[a-z_]+", l)}
say("is" if comparing and names_compared == {"7", "15"} else "is-not",
    f"The code's comparing, all {len(comparing)} of its lines: 7-now-observing beside 15-next-observing, and no other name "
    "is compared. Its one loop sets an observing beside an other observing, *of each other*; its other, a self's prior "
    "beside what reached it.")

# 3 · both observings jittering: a + and a - together surface a 0, and a self passes over it
jitter_no_prior = outcome([], [("s", 1), ("s", -1)]) == (0, None)
jitter_prior = all(outcome([("s", p)], [("s", 1), ("s", -1)]) == (-p, -p) for p in (1, -1))
say("is" if jitter_no_prior and jitter_prior else "is-not",
    "Both observings jittering: a + and a - reaching together surface a 0 at 14-next-possibling, a 0 indifferencing. A "
    "self with no prior stays no thing at it; a self with a prior passes over it, its prior's other-than next.")

# 4 · the connector in math's own words: adding a repeated next, multiplying a repeated adding, raising a repeated multiplying
def add(a, b):
    for _ in range(b):
        a = a + 1                     # a next
    return a
def mul(a, b):
    whole = 0
    for _ in range(b):
        whole = add(whole, a)         # an adding
    return whole
def power(a, b):
    whole = 1
    for _ in range(b):
        whole = mul(whole, a)         # a multiplying
    return whole
ladder = all(add(a, b) == a + b and mul(a, b) == a * b and power(a, b) == a ** b for a in range(7) for b in range(6))
say("is" if ladder else "is-not",
    "The connector in math's own words, Peano's: adding is a next repeated, multiplying an adding repeated, and raising "
    "to a power a multiplying repeated, at all numbers 0 to 6 by 0 to 5.")

# 5 · the connector in logic's own words: other-than, the exclusive or, is adding by 2; both, the and, is multiplying by 2
xor_add = all((a != b) == bool((a + b) % 2) for a in (0, 1) for b in (0, 1))
and_mul = all((a and b) == bool(a * b % 2) for a in (0, 1) for b in (0, 1))
tables = set()
for c in itertools.product((0, 1), repeat=4):
    tables.add(tuple((c[0] + c[1] * x + c[2] * y + c[3] * x * y) % 2 for x in (0, 1) for y in (0, 1)))
say("is" if xor_add and and_mul and len(tables) == 16 else "is-not",
    "The connector in logic's own words, Zhegalkin's: the other-than of two, their exclusive or, is adding by 2, and "
    "their both, the and, is multiplying by 2. All 16 ways two statements make one are 16 sums by 2, one apiece.")

# 6 · other-than as adding is multiplying parities, and the all-parity a raising: (-1) to the number of other-thans
pm = {0: 1, 1: -1}
across = all(pm[(a + b) % 2] == pm[a] * pm[b] for a in (0, 1) for b in (0, 1))
raising = True
for n in range(1, 11):
    for bits in itertools.product((0, 1), repeat=n):
        whole = 1
        for b in bits:
            whole *= pm[b]
        raising &= whole == (-1) ** sum(bits) and abs(cmath.exp(1j * cmath.pi * sum(bits)) - whole) < 1e-9
say("found" if across and raising else "is-not",
    "Other-than as adding is multiplying as parities: two bits added by 2 are their two parities multiplied. The "
    "all-parity of all mes, a multiplying of all, is -1 raised to its number of other-thans, e^(iπn), at all 2,046 "
    "openings of 1 to 10 mes. Euler's formula turns the adding of other-thans into the multiplying of parities.")

# 7 · considered for 7 and 11: 7-now-observing carried into 11-next-co-observing, and across a bi-coupling of each other
carry = [l.strip() for l in code.splitlines()[:40] if "_11_next_co_observing" in l and "=" in l]
gate = any("if _7_now_observing != 0:" in l for l in code.splitlines()[28:31])
step = ns["_17_next_existing"]
A, B = ("A", 1), ("B", 1)
routes = {(A, 10): B, (B, 10): A}
other_than, same = [0, 0], [0, 0, 0, 0]
for a, b in itertools.product((1, -1), repeat=2):
    states = [{A: ([("s", a)], []), B: ([("s", b)], [])}]
    for _ in range(20):
        states.append(step(states[-1], routes))
    prior = lambda t, k: dict(states[t][k][0])["s"]
    laid = lambda t, k: dict(cell(*states[t][k])[0]).get("s", 0)
    for t in range(18):
        for me, you in ((A, B), (B, A)):
            if a != b:
                other_than[0] += laid(t, me) != 0
                other_than[1] += laid(t, me) != 0 and prior(t + 2, you) == laid(t, me)
            elif laid(t, me) != 0:
                same[0] += 1; same[1] += prior(t + 2, you) == laid(t, me)
            else:
                same[2] += 1; same[3] += prior(t + 2, you) == -prior(t + 1, you)
ok = (len(carry) == 2 and gate and other_than[0] == other_than[1] == 72 and same[0] == same[1] and same[2] == same[3] and
      same[0] == same[2] == 36)
say("is" if ok else "is-not",
    "Considered for 7 and 11: 11-next-co-observing is a self's prior, 3, staying, and its now, 7, written into it if other-than "
    "0. Across a bi-coupling of two selves, what one lays now, other-than 0, is the other's next two moments on, *of each "
    f"other*. Two selves other-than one another: {other_than[1]} of {other_than[0]}, at all moments. Two the same: "
    f"{same[1]} of {same[0]}, at alternate moments, and at the others a 0 laid, the other turning by itself, {same[3]} of "
    f"{same[2]}. 7 and 11 are primes, 7 + 11 = 18, the method's fold at 9.")

# 8 · the jitter before the geodesic snap: a new me between two bi-coupled selves, and the aiming 5, 3 and 2
M, L, N, X = ("M", 1), ("L", 1), ("N", 1), ("X", 1)
def new_me(m, l, n_prior, reach):
    soc = {M: ([("s", m)], []), L: ([("s", l)], []), N: ([("s", n_prior)] if n_prior else [], [])}
    routes = {(M, 10): L, (L, 10): M, (M, 6): N, (L, 6): N}
    if reach:
        soc[X] = ([], [])
        routes[(N, 9)] = X
    seq = []
    for _ in range(12):
        seq.append((dict(soc[N][0]).get("s"), dict(soc[X][0]).get("s") if reach else None))
        soc = step(soc, routes)
    return seq
aimless = all(n is None for n, _ in new_me(1, -1, None, False)) and all(n is None for n, _ in new_me(-1, 1, None, False))
by_3 = new_me(1, -1, 1, False)
a_path = all(by_3[t][0] == (1 if t % 2 == 0 else -1) for t in range(12))
by_5 = new_me(1, -1, 1, True)
reached = by_5[1][1] is None and all(x is not None and x == -n for n, x in by_5[2:])
by_2 = new_me(1, 1, None, False)
snapped = by_2[0][0] is None and by_2[1][0] is None and all(n is not None for n, _ in by_2[2:])
say("is" if aimless and a_path and reached and snapped else "is-not",
    "The jitter before the geodesic snap: two selves other-than one another, a new me with no prior laid to by both, at all "
    "12 moments a + and a - reaching it together, and it stays no thing, aimless. The aiming 5, 3 and 2: with a prior, 3, "
    "the same jitter turns it at all moments, a path; with its 9, 5, to a me, that me is a thing at moment 3 and other-than "
    "it at all moments after; with one parity alone reaching it, 2, two selves the same, a new me with no prior is a thing "
    "at moment 3, the snap, and goes on with their beat.")

# 9 · the snap before both origins: from no thing, no thing; an opening laid from outside, and all are things
none_stays, all_from = True, {}
for p in (3, 5, 7):
    routes = {(("A", i), 9): ("A", i % p + 1) for i in range(1, p + 1)}
    soc = {("A", i): ([], []) for i in range(1, p + 1)}
    for _ in range(20):
        none_stays &= not any(soc[k][0] for k in soc)
        soc = step(soc, routes)
    soc = {("A", i): ([("s", 1)] if i == 1 else [], []) for i in range(1, p + 1)}
    for t in range(1, 41):
        if all(soc[k][0] for k in soc):
            all_from[p] = t
            break
        soc = step(soc, routes)
say("is" if none_stays and all_from == {3: 4, 5: 6, 7: 8} else "is-not",
    "The snap before both origins: spirals of 3, 5 and 7 mes, no prior and no parity laid, are no thing at all 20 moments; "
    "from no thing, no thing. With one me given a parity, an opening laid from outside before the code executes, all are "
    "things from moment 4, 6 and 8, one me a moment. The code's origin, its opening, is after the snap.")

# 10 · non-living math and logic stable-forming the method of living: the code's executing, the same twice, its mes changing
def history(opening):
    p = len(opening)
    routes = {(("A", i), 9): ("A", i % p + 1) for i in range(1, p + 1)}
    soc = {("A", i): ([("s", opening[i - 1])], []) for i in range(1, p + 1)}
    rows = []
    for _ in range(4 * p):
        rows.append(tuple(dict(soc[("A", i)][0])["s"] for i in range(1, p + 1)))
        soc = step(soc, routes)
    return rows
same_twice = changing = True
for p in (3, 5, 7):
    for opening in itertools.product((1, -1), repeat=p):
        one, two = history(opening), history(opening)
        same_twice &= one == two
        changing &= all(len({row[i] for row in one}) == 2 for i in range(p))
say("is" if same_twice and changing else "is-not",
    "Non-living math and logic stable-forming the method of living: the code executed twice from one opening is the same "
    "history at all 4p moments, at all openings of spirals of 3, 5 and 7, a procedure repeating with the same outcome, its "
    "stable form; and in it all mes turn, at both parities, their priors beside their nexts, living.")

# 11 · same-named: a prior beside what reaches it under its own name alone
keys = sorted(set(re.findall(r"_\d+_now_co_same_existing", code)))
same_name = outcome([("s", 1)], [("s", -1)]) == (-1, -1) and outcome([("s", 1)], [("s", 1)]) == (0, 1)
other_name = True
for v in (1, -1):
    laid, nxt = cell([("s", 1)], [("t", v)])
    other_name &= dict(nxt)["s"] == -1 and dict(nxt)["t"] == v and dict(laid)["s"] == -1
say("is" if keys == ["_4_now_co_same_existing"] and same_name and other_name else "is-not",
    "Same-named: a parity is under a name, 4-now-co-same-existing in the code, and a prior is set beside what reaches it "
    "under its own name alone. An s reaching an s: the same, it stays; other, it turns. A t reaching an s passes it by: the s "
    "turns by itself, no parity of its name reaching it, and the t is a thing next. A universe's all-parity is of its "
    "same-named parities.")

print()
print(f"{lines.count('is')} lines is, {lines.count('found')} found, {lines.count('is-not')} is-not.")
