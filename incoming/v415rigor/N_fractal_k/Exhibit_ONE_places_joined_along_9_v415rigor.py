"""v415 rigor: the places joined along 9, v415 rigor's making (v415 fresh's wiring 2 is asked for, not this).

A numbering's string over thirteen places; the places are selves of Exhibit ONE, under one key; place k's 9
routed into place k + 1 (up the places) or k - 1 (down), as a chain, or as a spiral with the top place
routed round to the lowest. One living society, opened once, the next society being 17's outcome.
Two questions, as the session has asked them:
  (1) p into 1 and q into 2, place by place: does p x q form at 17 or 9, and does it lock in?
  (2) N into 1 and the all-parity alternating into 2, place by place: do 17 and 9 have p and q?
Feeding at all moments of a pair (laid and arriving) or spoken once (at a pair's opening moment,
then 0s); a 0 as - or as nothing. Seen at 17 (the places' 8s as a string) and at 9 (the places' routed
10s as a string), with + as 1, - as 1 or other-than as 1, and their inversions too, in both orders.
The next pair's N (or p and q), seen the same ways, is the measure of chance.

python3 -I places_joined_along_9.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import itertools, re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e17 = ex1["_17_next_existing"]
W = 13
MASK = (1 << W) - 1
REV = [int(format(x, f"0{W}b")[::-1], 2) for x in range(1 << W)]
MOMENTS = 13


def two_primes(n):
    fs, m, d = [], n, 2
    while d * d <= m:
        while m % d == 0:
            fs.append(d)
            m //= d
        d += 1
    if m > 1:
        fs.append(m)
    return fs


PAIRS = [tuple(two_primes(n)) for n in range(9, 4096, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]
ALTERNATING = sum(1 << k for k in range(0, W, 2))      # ...0101, the all-parity alternating


def routes_of(spiral, up):
    r = {}
    for k in range(W):
        j = k + 1 if up else k - 1
        if 0 <= j < W:
            r[(k, 9)] = j
        elif spiral:
            r[(k, 9)] = j % W
    return r


def strings(society):
    """The places' 8s and the places' routed 10s (the 14s they bring to the next place), as masks."""
    s8 = [dict(society[k][0]).get(0, 0) for k in range(W)]
    s14 = [sum(v for _, v in society[k][1]) for k in range(W)]
    out = []
    for vals in (s8, s14):
        plus = sum(1 << k for k, v in enumerate(vals) if v > 0)
        minus = sum(1 << k for k, v in enumerate(vals) if v < 0)
        out.append((plus, minus, plus | minus))
    return out


def numbers(masks):
    seen = set()
    for m in masks:
        for x in m:
            for y in (x, MASK ^ x):
                seen.add(y)
                seen.add(REV[y])
    return seen


def speak(question, spiral, up, all_moments, nothing_for_0):
    routes = routes_of(spiral, up)
    society = {k: ([], []) for k in range(W)}               # opened once, and never again
    formed = locked = formed_chance = 0
    for i, (p, q) in enumerate(PAIRS):
        n = p * q
        nxt = PAIRS[(i + 1) % len(PAIRS)]
        a, b = (p, q) if question == 1 else (n, ALTERNATING)
        seen_per_moment = []
        for m in range(MOMENTS):
            lay, arrive = (a, b) if (all_moments or m == 0) else (0, 0)
            now = {}
            for k in range(W):
                prior = dict(society[k][0])
                d1, d2 = (lay >> k) & 1, (arrive >> k) & 1
                if d1 or not nothing_for_0:
                    prior[0] = 1 if d1 else -1
                arr = list(society[k][1])
                if d2 or not nothing_for_0:
                    arr.append((0, 1 if d2 else -1))
                now[k] = (list(prior.items()), arr)
            society = e17(now, routes)
            seen_per_moment.append(numbers(strings(society)))
        if question == 1:
            hit = [n in s for s in seen_per_moment]
            formed += any(hit)
            locked += any(all(hit[m:]) for m in range(MOMENTS - 3))
            formed_chance += any(nxt[0] * nxt[1] in s for s in seen_per_moment)
        else:
            hit = [p in s and q in s for s in seen_per_moment]
            formed += any(hit)
            locked += any(all(hit[m:]) for m in range(MOMENTS - 3))
            formed_chance += any(nxt[0] in s and nxt[1] in s for s in seen_per_moment)
    return formed, locked, formed_chance


print(f"{len(PAIRS)} pairs of two primes apart, N odd and below 4,096; thirteen places; {MOMENTS} moments a pair")
for question in (1, 2):
    print("\n(1) p into 1, q into 2: p x q at 17 or 9" if question == 1 else
          "\n(2) N into 1, the all-parity alternating into 2: p and q together at 17 or 9")
    for spiral, up, all_moments, nothing_for_0 in itertools.product((False, True), (True, False), (True, False), (False, True)):
        formed, locked, chance = speak(question, spiral, up, all_moments, nothing_for_0)
        print(f"   {'spiral' if spiral else 'chain '} | 9 {'up  ' if up else 'down'} | {'all moments' if all_moments else 'once       '} | "
              f"0 as {'nothing' if nothing_for_0 else '-      '} | seen at {formed} pairs, locked in at {locked}; "
              f"the next pair's, seen at {chance}")
