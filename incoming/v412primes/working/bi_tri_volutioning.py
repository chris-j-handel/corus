# A partner's saying of 29 November, laid as a suggesting and executed in small numbers:
# bi-tri-volutioning, the method of prime universing me-parities; six bi-coupling universes.
# Exhibit ONE's code is opened from its living file as the 75th drawing's check opens it. Writes no file.
import glob, itertools, os, re, sys
from sympy import isprime, primerange, factorint, prevprime, nextprime
root = sys.argv[1]
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}
exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "exhibit_one_living", "exec"), ns)
S = {1: "+", -1: "−", 0: "0", None: "0"}
# 1 · Exhibit ONE's two selves bi-coupling both ways, three moments, five parities: the forms
forms, fifth_first, fifth_opens = set(), True, True
for o in itertools.product((1, -1), repeat=2):
    soc = {1: ([("s", o[0])], []), 2: ([("s", o[1])], [])}; routes = {(1, 9): 2, (2, 9): 1}
    hist = []
    for t in range(200):
        pri = {i: dict(soc[i][0]).get("s") for i in soc}
        sha = {i: dict(ns["_1_now_existing"](*soc[i])[0]).get("s", 0) for i in soc}
        soc = ns["_17_next_existing"](soc, routes)
        nxt = {i: dict(soc[i][0]).get("s") for i in soc}
        hist.append((pri, sha, nxt))
    for t in range(1, 198):
        pri, sha, nxt = hist[t]
        five = (pri[2], sha[2], pri[1], sha[1], nxt[1])          # other's prior, other's sharing, self's prior, self's sharing, self's next prior
        forms.add(five); fifth_first &= (five[4] == -five[0])
        p2, s2, n2 = hist[t + 2]
        fifth_opens &= (p2[2] == five[4] or p2[1] == five[4])    # the fifth at a five two moments on, self and other exchanged
print("1 ·", "is" if len(forms) == 6 and fifth_first else "is-not", f"Exhibit ONE's two selves bi-coupling both ways, all 4 openings, moments 2 to 198: {len(forms)} forms;",
      "the fifth is the first inverting at all;", "the fifth opens a five two moments on" if fifth_opens else "the fifth opens no five two moments on")
for fm in sorted(forms, key=lambda x: (-x[0], x)): print("     ", " ".join(S[v] for v in fm))
# 2 · the doubling from the one three, 105, at its nows
O = 105; print("2 · the doubling's nows from 105, the corus of 3, 5 and 7, in the universe of 7, 49 to 120:")
for k in range(1, 11):
    d = 2 ** k; row = []
    for c in (O - d, O + d):
        if c < 2: row.append("·"); continue
        r = int(round(c ** 0.5))
        kind = "newborn" if isprime(c) else (f"{r} by {r}, a me again of a newborn" if r * r == c and isprime(r) else " by ".join(str(p) for p, e in sorted(factorint(c).items()) for _ in range(e)))
        row.append(f"{c} {kind}")
    print(f"   now {k}, {d}: " + "; ".join(row))
# 3 · the me agains the doubling reaches from an opening: the opening's bi-couplings with a doubling between
def reached(O, K=40): return [(j, int(round((O + 4 ** j) ** 0.5))) for j in range(1, K) if int(round((O + 4 ** j) ** 0.5)) ** 2 == O + 4 ** j]
pairs = lambda O: [(a, O // a) for a in range(1, int(O ** 0.5) + 1) if O % a == 0]
ok = all(sorted(q for j, q in reached(O)) == sorted((a + b) // 2 for a, b in pairs(O) if (b - a) > 0 and ((b - a) // 2) & ((b - a) // 2 - 1) == 0 and (b - a) % 2 == 0 and (b - a) // 2 >= 2) for O in range(3, 20000, 2))
print("3 ·", "is" if ok else "is-not", "odd openings 3 to 19,999: a me again reached by the doubling's + direction at a now is the centre of a bi-coupling of the opening's parts, the two a doubling apart from the centre;",
      "at 105:", ", ".join(f"now {2*j}, {(O + 4**j)} is {q} by {q}" for j, q in reached(105)),
      "; the bi-couplings 7 by 15, 5 by 21, 3 by 35")
# 4 · openings of three odd me-parities in the opening's own universe, now to next, and their nows of two newborns
print("4 · openings a by b by p, three odd me-parities, p the universe's opener, in p's own universe:")
rows = []
for p in primerange(7, 200):
    q = nextprime(p)
    for a, b in itertools.combinations([x for x in primerange(3, p)], 2):
        O = a * b * p
        if p * p <= O < q * q:
            two_nows, k = [], 1
            while O + 2 ** k < q * q and O - 2 ** k >= p * p:
                if isprime(O - 2 ** k) and isprime(O + 2 ** k): two_nows.append(2 ** k)
                k += 1
            allpri = sorted([a, b, p]) == list(primerange(3, p + 1))
            rows.append((p, (a, b, p), O, two_nows, k - 1, allpri))
for p, three, O, tn, nk, allpri in rows[:14]:
    print(f"   {O} = {three[0]} by {three[1]} by {three[2]}, universe of {p}: nows within it {nk}, nows of two newborns {tn}" + ("  — its three are all the odd priors" if allpri else ""))
print(f"   openings found to the opener 199: {len(rows)}; with its three all the odd priors: {[r[2] for r in rows if r[5]]}; with two newborns at all its nows within the universe: {[r[2] for r in rows if r[3] and len(r[3]) == r[4]]}")
