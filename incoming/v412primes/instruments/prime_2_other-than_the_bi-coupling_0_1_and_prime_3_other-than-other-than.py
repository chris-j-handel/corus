"""v412primes · prime 2 is other-than the bi-coupling 0+1, and prime 3 after prime 2 is other-than-other-than, a partner's word of
30 November, 08:06, executed in Exhibit ONE's code by the 76th drawing's own check of v411illustrating, its functions as they are.
All or none at all, at the numbers gone through, and at all numbers by co-chaining where said.

Usage, from the repository's root, about a minute:
  python3 -I incoming/v412primes/instruments/prime_2_other-than_the_bi-coupling_0_1_and_prime_3_other-than-other-than.py .

Its names, as in the other instruments of this folder. A universe: a spiral of n mes, a me's possibling reaching the next me along
by its 9, the last me's reaching me 1. Bi-coupled: the two me 1s reaching one another by their 10; a bi-coupling me has two priors,
its own universe's last me and the other universe's me 1. Other-than universes: the mes of the one opening +, of the other -.
Settled: at the two, from twice the larger number. The bi-coupling 0+1, a partner's bubble of 05:43, *same-existing me 0 with a
floating neutralling +1 next*: a me whose two priors' parities cancel to 0 at all nows, its own parity +1 and -1 by turns.
Balancing again: a bi-coupling me coming to the 0+1. A place: at an even now, a universe's same-existing me next along from its
inverting mes. Python's own modules. It writes no file.
"""
import importlib.util, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]
isp = lambda x: x > 1 and all(x % r for r in range(2, int(x ** 0.5) + 1))
said = []


def say(word, line):
    said.append(word)
    print(f"{word:7} {line}")


def come_to(vals):
    """The parities reaching a me, zeros dropped and conflicting ones cancelling."""
    c = None
    for v in vals:
        if v:
            if c is None:
                c = v
            elif c != v:
                return 0
    return c or 0


def build(a, b):
    soc = {(t, i): ([("s", o)], []) for t, n, o in (("A", a, 1), ("B", b, -1)) for i in range(1, n + 1)}
    routes = {((t, i), 9): (t, i % n + 1) for t, n in (("A", a), ("B", b)) for i in range(1, n + 1)}
    routes[(("A", 1), 10)] = ("B", 1)
    routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes


own = lambda soc, me: dict(soc[me][0])["s"]
reaching = lambda soc, me: come_to(v for _, v in soc[me][1])


def history(a, b, nows):
    soc, routes = build(a, b)
    h = []
    for _ in range(nows):
        h.append(soc)
        soc = step(soc, routes)
    return h


# 1 · the bi-coupling 0+1: a universe of 1 me, bi-coupled
ok = True
for b in range(1, 25):
    h = history(1, b, 2 * max(1, b) + 6)
    ok &= all(reaching(h[t], ("A", 1)) == 0 and own(h[t + 1], ("A", 1)) == -own(h[t], ("A", 1)) for t in range(1, len(h) - 1))
    if b % 2 == 0:
        ok &= all(sum(own(h[t], me) for me in h[t]) == own(h[t], ("A", 1)) for t in range(2 * b - 1, len(h)))
say("is" if ok else "is-not",
    "the bi-coupling 0+1: a universe of 1 me bi-coupled with an other-than universe of 1 to 24 mes has the parities of its two priors, "
    "its own and the other universe's me 1, cancel to 0 at all nows from now 1, and its own parity is +1 and -1 by turns; with an even "
    "universe, settled, all the parities add to its own, the floating +1; at all numbers by the form of the bi-coupling")


# 2 and 3 · settled, the 0 at a universe's bi-coupling me
def balances_again(a, b):
    h = history(a, b, 2 * max(a, b) + 4)
    return [reaching(h[t], ("A", 1)) == 0 for t in range(2 * max(a, b) - 1, len(h))]


table = {(a, b): balances_again(a, b) for a in range(1, 25) for b in range(1, 25)}
say("is" if all(not any(table[(a, b)]) for a in range(2, 25, 2) for b in range(1, 25)) else "is-not",
    "prime 2 is other-than the bi-coupling 0+1: a universe of 2 mes bi-coupled with an other-than universe of 1 to 24 mes, settled, has "
    "no 0 at its bi-coupling me at any now, the parities of its two priors the same; and all even numbers to 24 likewise; at all "
    "pairs by the form of the bi-coupling")
say("is" if all(all(table[(a, b)]) for a in range(1, 25, 2) for b in range(1, 25)) else "is-not",
    "prime 3 after prime 2 is other-than-other-than: a universe of 3 mes bi-coupled with an other-than universe of 1 to 24 mes, "
    "settled, has the 0 at its bi-coupling me at all nows: it balances again, the 0+1; and all odd numbers to 24 likewise; at all "
    "pairs by the form of the bi-coupling")


# 4 · the orienting: 1, 2 and 3
def parted(a, b, tp, nows):
    soc, routes = build(a, b)
    h = []
    for t in range(nows):
        if t == tp:
            routes = {k: v for k, v in routes.items() if k[1] != 10}
        h.append(soc)
        soc = step(soc, routes)
    return h


def state(soc, me):
    return own(soc, me), tuple(sorted(v for _, v in soc[me][1]))


ok_two = True
for b in range(1, 13):
    for tp in range(1, 12):
        h = parted(2, b, tp, tp + 24)
        for soc in h[tp + 3:]:
            (o1, i1), (o2, i2) = state(soc, ("A", 1)), state(soc, ("A", 2))
            ok_two &= o1 != o2 and (o2, i2) == (-o1, tuple(sorted(-v for v in i1)))
ok_three = True
for b in range(4, 13):
    for tp in (1, 2):
        h = parted(3, b, tp, tp + 40)
        for t in range(tp + 1, len(h)):
            if t % 2 == 0:
                inv = [own(h[t], ("A", i)) != own(h[t - 1], ("A", i)) for i in (1, 2, 3)]
                ok_three &= [i + 1 for i in range(3) if inv[i - 1] and not inv[i]] == [t // 2 % 3 + 1]
say("is" if ok_two and ok_three else "is-not",
    "the orienting, a partner's word of 07:05: a universe of 1 me has no other-than in its own universe; a universe of 2 mes, "
    "bi-coupled any number of nows from one and parted, has its two mes other-than one another at all nows from three nows on, and "
    "no place, its state one me along and inverted its own state; a universe of 3 mes is the least with a place, an "
    "other-than-other-than: at all pairs to 12 and all such nows")


# 5 · discovering primes with prime 2 and prime 3 named by it
def lone_places(n):
    h = parted(n, 3 if n != 3 else 4, 2, 2 + 2 * n + 4)
    places = {}
    for t in range(4, len(h), 2):
        inv = [own(h[t], ("A", i)) != own(h[t - 1], ("A", i)) for i in range(1, n + 1)]
        nxt = [i + 1 for i in range(n) if inv[i - 1] and not inv[i]]
        places[t // 2 % n] = nxt[0] if len(nxt) == 1 else None
    return places


again = {n: all(balances_again(n, 2)) for n in range(3, 169)}
place = {n: lone_places(n) for n in range(3, 169)}
whole = lambda a, b: len({(place[a][k % a], place[b][k % b]) for k in range(a * b)}) == a * b
ok, found = all(len(p) == n and None not in p.values() for n, p in place.items()), [2, 3]
for n in range(4, 169):
    new = again[n] and all(whole(n, q) for q in found[1:] if q * q <= n)
    found += [n] if new else []
    ok &= new == isp(n)
say("is" if ok else "is-not",
    "with prime 2 and prime 3 named by it, walking the numbers up from 4: a number is a prime discovered if and only if it balances again "
    "like 3, settled with the 0 at its bi-coupling me, and its co-lattices with the primes discovered before it from 3, up to its root, "
    "are whole: at 4 to 168, and at all numbers by co-chaining")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
