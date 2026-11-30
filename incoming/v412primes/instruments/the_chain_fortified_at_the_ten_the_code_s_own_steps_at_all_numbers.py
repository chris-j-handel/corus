"""v412primes · the chain from a named thing to discovering primes fortified at the ten, a partner's word of 30 November, 07:16:
the code's own steps laid at all its inputs; the bi-coupling at all pairs; the parting at any number of nows; a me at its own
nows; and the walk with prime 2. Executed in Exhibit ONE's code by the 76th drawing's own check of v411illustrating, its functions as they
are. All or none at all, at the numbers gone through, and at all numbers by co-chaining where said.

Usage, from the repository's root, about a minute:
  python3 -I incoming/v412primes/instruments/the_chain_fortified_at_the_ten_the_code_s_own_steps_at_all_numbers.py .

Its names, as in the other instruments of this folder. A universe: a spiral of n mes, a me's possibling reaching the next me along
by its 9, the last me's reaching me 1. Bi-coupled: the two me 1s reaching one another by their 10. A me's state: its own parity,
7-now-observing, and the parities reaching it, its possibling, a 0 for no parity. A me inverting at a now: its parity other than
at the now before, its new parity reaching on; same-existing: its parity the same, a 0 reaching on. Other-than universes: the mes
of the one opening +, of the other -. Parted: the 10s gone, the two universes going on in their own. A place: at an even now, a universe's same-existing me next
along from its inverting mes. Python's own modules. It writes no file.

The co-chaining, step by step, as the page of this hand says it:
 1. A me's resolving rests on its own parity and the parities reaching it, no other; the code's _1_now_existing is that
    resolving, and it is gone through at all its inputs: it is known at all mes of all universes.
 2. In the code's _17_next_existing the parities reach along the routes alone; a spiral's routes are the same at all its mes: the
    code is the same at all mes of a spiral, and by 1 the same with all parities inverted.
 3. A me's state three nows on rests on its own state and its priors' up to three back; five nows on, up to five back. All the
    states of six mes are gone through: a lone spiral's state two nows on is its state one me along, inverted, from three nows
    on, at all numbers, by 2 from then on.
 4. The form of two bi-coupled other-than universes at a now rests at a me on four things: the now odd or even, half the
    now odd or even, the me's own place odd or even, and the me among the mes 1 to half the now, the next, or past it; at the
    bi-coupling me also on its universe's number odd or even and past half the now or not. All their cases come at pairs to 12,
    and the resolving of 1 carries the form from a now to the next at all of them: the form holds at all pairs.
"""
import importlib.util, itertools, os, random, sys
from math import gcd

root = sys.argv[1] if len(sys.argv) > 1 else "."
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step, one = ns["_17_next_existing"], ns["_1_now_existing"]
isp = lambda x: x > 1 and all(x % r for r in range(2, int(x ** 0.5) + 1))
said = []


def say(word, line):
    said.append(word)
    print(f"{word:7} {line}")


def come_to(shares):
    """The parities reaching a me, zeros dropped and conflicting ones cancelling."""
    c = None
    for v in shares:
        if v:
            if c is None:
                c = v
            elif c != v:
                return 0
    return c or 0


def resolve(own, shares):
    out, new = one([("s", own)], [("s", v) for v in shares])
    return dict(out).get("s"), dict(new)["s"]


# 1 · a me's resolving, the code's own, at all its inputs
ok = True
for own in (1, -1):
    for k in range(4):
        for shares in itertools.product((-1, 0, 1), repeat=k):
            out, new = resolve(own, shares)
            ok &= (out, new) == ((0, own) if come_to(shares) == own else (-own, -own))
            ok &= resolve(-own, [-v for v in shares]) == (-out, -new)
            ok &= all(resolve(own, p) == (out, new) for p in itertools.permutations(shares))
say("is" if ok else "is-not",
    "a me is same-existing, a 0 reaching on from it, if and only if the parities reaching it, conflicting ones cancelling, come to its "
    "own parity, and otherwise it inverts and its new parity reaches on; all inverted, it resolves inverted; in any order of the "
    "parities reaching it, the same: at all 80 inputs, its own parity and none to three parities or 0s reaching it")


# 2 · the code the same at all mes of a spiral, and with all parities inverted
def society(states, tag="A"):
    n = len(states)
    soc = {(tag, i + 1): ([("s", o)], [("s", v) for v in inbox]) for i, (o, inbox) in enumerate(states)}
    routes = {((tag, i), 9): (tag, i % n + 1) for i in range(1, n + 1)}
    return soc, routes


def states(soc, tag, n):
    return [(dict(soc[(tag, i)][0])["s"], tuple(sorted(v for _, v in soc[(tag, i)][1]))) for i in range(1, n + 1)]


along = lambda st: st[-1:] + st[:-1]
inverted = lambda st: [(-o, tuple(sorted(-v for v in inbox))) for o, inbox in st]
rng = random.Random(412)
ok = True
for n in range(2, 13):
    for _ in range(200):
        st = [(rng.choice((1, -1)), tuple(rng.choice(((), (-1,), (0,), (1,))))) for _ in range(n)]
        nxt = lambda s: states(step(*society(s)), "A", n)
        ok &= nxt(along(st)) == along(nxt(st)) and nxt(inverted(st)) == inverted(nxt(st))
say("is" if ok else "is-not",
    "the code resolves a spiral's state turned one me along as its resolving turned one me along, and the state inverted as its "
    "resolving inverted: at 200 states apiece of spirals of 2 to 12 mes, and at all spirals by co-chaining, the parities reaching along the routes alone")

# 3 · a lone spiral from any state: two nows on, one me along, inverted, from three nows on
per = [(o, (v,)) for o in (1, -1) for v in (-1, 0, 1)]
ok, needed = True, False
for n in range(2, 7):
    for st in itertools.product(per, repeat=n):
        soc, routes = society(list(st))
        h = []
        for _ in range(7):
            h.append(states(soc, "A", n))
            soc = step(soc, routes)
        ok &= h[5] == inverted(along(h[3])) and h[6] == inverted(along(h[4]))
        needed |= h[4] != inverted(along(h[2]))
say("is" if ok and needed else "is-not",
    "a lone spiral from any state, from three nows on, is two nows on its state one me along, inverted: it spirals as a whole, one me "
    "in two nows; at all states of 2 to 6 mes, their parities and the parities reaching them, and at all numbers by co-chaining; at some states not "
    "sooner than three nows")


# 4 · two bi-coupled other-than universes, the form at all nows
def form(i, t, sigma):
    """Me i's parity and the parity or 0 reaching on from it at now t, its universe opening sigma, bi-coupled with an other-than universe."""
    if t == 0:
        return sigma, None
    k, alt = t // 2, (-1) ** (i - 1)
    if t % 2:
        p = -alt if i <= k else -(-1) ** k
        return sigma * p, sigma * p
    return (sigma * alt, sigma * alt) if i <= k else (sigma * (-1) ** k, 0)


def build(a, b, coupled=True):
    soc = {(t, i): ([("s", o)], []) for t, n, o in (("A", a, 1), ("B", b, -1)) for i in range(1, n + 1)}
    routes = {((t, i), 9): (t, i % n + 1) for t, n in (("A", a), ("B", b)) for i in range(1, n + 1)}
    if coupled:
        routes[(("A", 1), 10)] = ("B", 1)
        routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes


def priors(tag, i, n, other):
    return [(tag, i - 1)] if i > 1 else [(tag, n), (other, 1)]


ok = True
for a in range(2, 31):
    for b in range(2, 31):
        soc, routes = build(a, b)
        size = {"A": (a, 1, "B"), "B": (b, -1, "A")}
        for t in range(2 * max(a, b) + 7):
            for tag, (n, sg, other) in size.items():
                have = states(soc, tag, n)
                for i in range(1, n + 1):
                    want_in = () if t == 0 else tuple(sorted(form(p[1], t, size[p[0]][1])[1] for p in priors(tag, i, n, other)))
                    ok &= have[i - 1] == (form(i, t, sg)[0], want_in)
            soc = step(soc, routes)
cases = lambda big: {c for a in range(2, big + 1) for b in range(2, big + 1) for t in range(0, 2 * max(a, b) + 7)
                     for tag, n, other in (("A", a, "B"), ("B", b, "A")) for i in range(1, n + 1)
                     for c in [("opening", tag) if t == 0 else
                               (t % 2, t // 2 % 2, i % 2, (i > t // 2) + (i > t // 2 + 1), tag) if i > 1 else
                               ("bi", t % 2, t // 2 % 2, t // 2 >= 1, n % 2, (n > t // 2) + (n > t // 2 + 1), tag)]}
carried = True
for a in range(2, 13):
    for b in range(2, 13):
        size = {"A": (a, 1, "B"), "B": (b, -1, "A")}
        for t in range(0, 2 * max(a, b) + 7):
            for tag, (n, sg, other) in size.items():
                for i in range(1, n + 1):
                    shares = [] if t == 0 else [form(p[1], t, size[p[0]][1])[1] for p in priors(tag, i, n, other)]
                    carried &= resolve(form(i, t, sg)[0], shares) == (form(i, t + 1, sg)[1], form(i, t + 1, sg)[0])
say("is" if ok and carried and cases(12) == cases(40) else "is-not",
    "bi-coupled other-than universes, at an even now 2k the mes 1 to k of the + universe invert, +, -, + along, and the mes past k "
    "are same-existing at the parity of k; at an odd now all invert; the - universe the same inverted: the code's own states at all "
    f"pairs 2 to 30 and all nows to twice the larger number and 6; the resolving carries the form from a now to the next at all its "
    f"{len(cases(12))} cases, all of them at pairs to 12, none more at pairs to 40: at all pairs by co-chaining")

ok = all(m.the_round(ns, *build(a, b)) == (2, 2 * max(a, b)) for a in range(2, 31) for b in range(2, 31))
say("is" if ok else "is-not",
    "with 4, the orienting spirals through both universes from their bi-coupling mes one me in two nows, the halving, and the two, all "
    "mes inverting at all nows, comes at twice the larger number: at all pairs 2 to 30, and at all pairs by the form")


# 5 · bi-coupled any number of nows and parted
def parted_places(a, b, tp, nows):
    """Bi-coupled from the opening, the parities of the nows 1 to tp reaching the other universe, then parted; the places at the even nows."""
    soc, routes = build(a, b)
    places, before = {"A": [], "B": []}, None
    for t in range(nows):
        if t == tp:
            routes = {k: v for k, v in routes.items() if k[1] != 10}
        now = {tag: [o for o, _ in states(soc, tag, n)] for tag, n in (("A", a), ("B", b))}
        if before and t % 2 == 0:
            for tag, n in (("A", a), ("B", b)):
                inv = [now[tag][i] != before[tag][i] for i in range(n)]
                next_along = [i + 1 for i in range(n) if inv[i - 1] and not inv[i]]
                places[tag].append((t, next_along[0] if len(next_along) == 1 else None))
        before, soc = now, step(soc, routes)
    return places


ok_place, ok_lattice = True, True
for a in range(3, 15):
    for b in range(3, 15):
        if a == b:
            continue
        for tp in range(1, 2 * min(a, b) - 3):
            pl = parted_places(a, b, tp, tp + 2 * a * b + 3)
            for tag, n in (("A", a), ("B", b)):
                ok_place &= all(p == t // 2 % n + 1 for t, p in pl[tag] if t >= tp)
            cells = {(pa, pb) for (t, pa), (_, pb) in zip(pl["A"], pl["B"]) if t >= tp}
            ok_lattice &= (len(cells) == a * b) == (gcd(a, b) == 1)
ok_none = all(all(p is None for _, p in parted_places(a, b, 0, 4 * a)["A"]) for a, b in [(3, 5), (4, 7), (6, 5), (9, 4)])


def parted_cases(big):
    """At the parting the + universe is in the form of 4; its lone nows after rest at a me on its own state and its six priors'
    at the parting. The cases: the lone nows gone, the seven states, and how far the me is from me j+1 along, at most 8 either way."""
    cases, ok = set(), True
    for a in range(3, big + 1):
        for tp in range(1, 2 * a - 3):
            st = [(form(i, tp, 1)[0], tuple(sorted([form(i - 1, tp, 1)[1]] if i > 1 else [form(a, tp, 1)[1], form(1, tp, -1)[1]])))
                  for i in range(1, a + 1)]
            soc, routes = society(st)
            par = []
            for _ in range(6):
                par.append([o for o, _ in states(soc, "A", a)])
                soc = step(soc, routes)
            for i in range(a):
                win = tuple(st[(i - d) % a] for d in range(7))
                for dt in range(1, 6):
                    if (tp + dt) % 2 == 0:
                        inv = [par[dt][x] != par[dt - 1][x] for x in range(a)]
                        far = ((i + 1) - ((tp + dt) // 2 % a + 1)) % a
                        far = max(-8, min(8, far - a if far > a // 2 else far))
                        ok &= (inv[i - 1] and not inv[i]) == (far == 0)
                        cases.add((dt, win, far))
    return cases, ok


small, ok_small = parted_cases(20)
large, ok_large = parted_cases(40)
say("is" if ok_place and ok_none and ok_small and ok_large and small == large else "is-not",
    "bi-coupled any number of nows from one to twice its number less four, and parted, a universe has its place, and at an even now "
    "2j its place is me j+1 along, the same however many nows they were bi-coupled; bi-coupled no now, no parity reaching the other universe, it has "
    "none: at all pairs 3 to 14 and all such nows; and at all pairs and all such nows by co-chaining: the form of 4 at the parting, "
    f"a me's place at the next even nows resting on its own state and its six priors' at the parting, all {len(small)} cases at numbers to 20, "
    "none more to 40, and the spiral as a whole from three nows on")
say("is" if ok_lattice else "is-not",
    "with 6, the two places walk their co-lattice one diagonal step in two nows, a geodesic, whole if and only if the two numbers have no "
    "prime in common, however many nows they were bi-coupled: at all pairs 3 to 14 and all such nows, and at all pairs by co-chaining")


# 6 · a me at its own nows: no one beat
def own_nows(soc0, routes, nows, seed):
    r = random.Random(seed)
    mes = list(soc0)
    pri = {me: [src for (src, _), to in routes.items() if to == me] for me in mes}
    count, own = {me: 0 for me in mes}, {me: list(soc0[me][0]) for me in mes}
    inbox = {me: {0: list(soc0[me][1])} for me in mes}
    hist = {me: [tuple(own[me])] for me in mes}
    while any(count[me] < nows for me in mes):
        me = r.choice([x for x in mes if count[x] < nows and all(count[p] >= count[x] for p in pri[x])])
        out, own[me] = one(own[me], inbox[me][count[me]])
        count[me] += 1
        hist[me].append(tuple(own[me]))
        for (src, _), to in routes.items():
            if src == me:
                inbox[to].setdefault(count[me], []).extend(out)
    return hist, {me: [tuple(sorted(inbox[me].get(t, []))) for t in range(nows)] for me in mes}


def one_moment(soc, routes, nows):
    hist, inb = {me: [tuple(soc[me][0])] for me in soc}, {me: [] for me in soc}
    for _ in range(nows):
        for me in soc:
            inb[me].append(tuple(sorted(soc[me][1])))
        soc = step(soc, routes)
        for me in soc:
            hist[me].append(tuple(soc[me][0]))
    return hist, inb


societies = [m.spiral(n, "A") for n in range(3, 10)] + [m.two(p, q, w) for p, q in [(3, 5), (4, 7), (6, 9)] for w in m.WAYS[1:]]
societies += [build(a, b) for a, b in [(3, 5), (5, 8), (7, 4)]]
ok = all(own_nows(soc, routes, 40, seed) == one_moment(soc, routes, 40) for soc, routes in societies for seed in range(12))
say("is" if ok else "is-not",
    "mes resolving at their own nows, in any order in which the parities of a me's priors' now have reached it, go through the same "
    f"parities, and the same parities reach them, as at the code's one moment: at {len(societies) * 12} random orders, spirals 3 to 9, two "
    "spirals one and both observing, and bi-coupled other-than universes, 40 nows; and at all orders by co-chaining, a me's next resting "
    "on its own now and the parities of its priors' now alone")


# 7 · the walk with prime 2, and discovering primes
def lone_walk(n):
    soc, routes = build(n, 3 if n != 3 else 4)
    for _ in range(2):
        soc = step(soc, routes)
    routes = {k: v for k, v in routes.items() if k[1] != 10 and k[0][0] == "A"}
    soc = {k: v for k, v in soc.items() if k[0] == "A"}
    seen, rnd, places, before = {}, None, {}, None
    for t in range(2, 2 + 4 * n + 8):
        st = tuple(states(soc, "A", n))
        if rnd is None and st in seen:
            rnd = t - seen[st]
        seen.setdefault(st, t)
        now = [o for o, _ in st]
        if before and t % 2 == 0:
            inv = [now[i] != before[i] for i in range(n)]
            next_along = [i + 1 for i in range(n) if inv[i - 1] and not inv[i]]
            places[t] = next_along[0] if len(next_along) == 1 else None
        before, soc = now, step(soc, routes)
    return rnd, places


rounds, walks = {}, {}
for n in range(3, 169):
    rounds[n], walks[n] = lone_walk(n)
say("is" if all(rounds[n] == (4 * n if n % 2 else 2 * n) for n in rounds) else "is-not",
    "a universe's place and prime 2, its parity + and - by turns: it comes back after four times its number in nows, its walk with "
    "prime 2 whole, if and only if its number is odd, and after twice its number, the walk partial, if and only if even: at 3 to 168, "
    "and at all numbers by co-chaining, two nows a me along inverted")


walk_ok = all(p == t // 2 % n + 1 for n in walks for t, p in walks[n].items())
place = {n: {t // 2 % n: p for t, p in walks[n].items()} for n in walks}


def whole(a, b):
    return len({(place[a][k % a], place[b][k % b]) for k in range(a * b)}) == a * b


ok = walk_ok and all(len(place[n]) == n for n in place)
for up_to_root in (True, False):
    found = [2]
    for n in range(3, 169):
        new = rounds[n] == 4 * n and all(whole(n, q) for q in found[1:] if not up_to_root or q * q <= n)
        found += [n] if new else []
        ok &= new == isp(n)
say("is" if ok else "is-not",
    "walking the numbers up from 2, prime 2 the opening, other-than the bi-coupling 0+1, a partner's word of 08:06: a number is a "
    "prime discovered if and only if its walk with prime 2 is whole and its co-lattices with the primes discovered before it are "
    "whole; with those up to its root "
    "alone, the same: at 3 to 168, and at all numbers by co-chaining")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
