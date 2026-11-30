"""v412primes · across the sessions, at a partner's check-in of 30 November, 10:44: the spiral of one at one me and at n mes, and
the turn 1, 4, 2 at the circles of 2 and 3, v410euler's asking. Executed in Exhibit ONE's code by the 76th drawing's own check of
v411illustrating, its functions as they are. All or none at all, at the numbers gone through.

Usage, from the repository's root, about twenty seconds:
  python3 -I incoming/v412primes/instruments/across_the_sessions_the_spiral_of_one_at_n_mes_and_the_turn_1_4_2_at_the_circles_of_2_and_3.py .

Its names, as in the other instruments of this folder. A lone spiral: a universe of n mes, a me's possibling reaching the next me
along by its 9, the last me's reaching me 1; at one me, the me reaching itself along. Its state: its mes' own parities and the parity
or 0 reaching each. One me along: me i's state at me i+1. Inverted: all its parities the other way. The spiral of one, as
v411illustrating's page across the sessions gathers it: v408chain's right spiral step's parity, v413lean's tiny sequence, v412pvnp's
me-parity's four steps and v411illustrating's logic's 1 alone, +, -, -, +, +, -, -, +. Bi-coupled, settled, balancing again and a
prime universe's place: as in the instruments of prime 2 and of the bi-tunneling method. Python's own modules. It writes no file.
"""
import importlib.util, itertools, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
step = ns["_17_next_existing"]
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


# 1 to 4 · a lone spiral of 1 to 6 mes from all its states
def lone(st):
    n = len(st)
    soc = {("A", i + 1): ([("s", o)], [("s", v) for v in inbox]) for i, (o, inbox) in enumerate(st)}
    routes = {(("A", i), 9): ("A", i % n + 1) for i in range(1, n + 1)}
    return soc, routes


def states(soc, n):
    return [(dict(soc[("A", i)][0])["s"], tuple(sorted(v for _, v in soc[("A", i)][1]))) for i in range(1, n + 1)]


along = lambda st: st[-1:] + st[:-1]
inverted = lambda st: [(-o, tuple(sorted(-v for v in inbox))) for o, inbox in st]
SY = {1: "+", -1: "-"}
per = [(o, (v,)) for o in (1, -1) for v in (-1, 0, 1)]
one_me, seq, spirals, product, prime_2 = True, {}, True, True, True
for n in range(1, 7):
    for st in itertools.product(per, repeat=n):
        soc, routes = lone(list(st))
        h = []
        for _ in range(2 * n + 6):
            h.append(states(soc, n))
            soc = step(soc, routes)
        spirals &= all(h[t + 2] == inverted(along(h[t])) for t in range(3, len(h) - 2))
        prod = [1] * len(h)
        for t in range(len(h)):
            for o, _ in h[t]:
                prod[t] *= o
        product &= all(prod[t + 2] == (-1) ** n * prod[t] for t in range(3, len(h) - 2))
        prime_2 &= all(h[t + 2 * n] == (h[t] if n % 2 == 0 else inverted(h[t])) for t in range(3, len(h) - 2 * n))
        if n == 1:
            one_me &= all(h[t + 2] == inverted(h[t]) for t in range(3, len(h) - 2))
            seq[st[0]] = ", ".join(SY[s[0][0]] for s in h[:8])
one_me &= seq[(1, (0,))] == seq[(1, (-1,))] == "+, -, -, +, +, -, -, +"
say("is" if one_me else "is-not",
    "the spiral of one: a me reaching itself along, from all its six states, from three nows on, is two nows on its own state "
    f"inverted, a stay and an inverting by turns; from the opening + with a 0 or a - reaching, its parities {seq[(1, (0,))]}, the "
    "sessions' sequence")
say("is" if spirals else "is-not",
    "the spiral of one carried to n mes: a lone spiral of 1 to 6 mes, from all its states, from three nows on, is two nows on its state "
    "one me along, inverted; at one me, one me along is the me itself; at all numbers by the chain's co-chaining, its page's 3")
say("is" if product else "is-not",
    "v410euler's naming, the product of a spiral's parities two moments on is (-1)^n times itself: at all states of 1 to 6 mes, "
    "from three nows on")
say("is" if prime_2 else "is-not",
    "the walk with prime 2 at the spiral: two nows times its number on, a lone spiral's state is its own at an even number of mes "
    "and its own inverted at an odd number, from three nows on, at all states of 1 to 6 mes; at one me, inverted two nows on, its own "
    "four nows on")


# 5 · the turn 1, 4, 2 at the circles of 2 and 3
def build(a, b):
    soc = {(t, i): ([("s", o)], []) for t, n, o in (("A", a, 1), ("B", b, -1)) for i in range(1, n + 1)}
    routes = {((t, i), 9): (t, i % n + 1) for t, n in (("A", a), ("B", b)) for i in range(1, n + 1)}
    routes[(("A", 1), 10)] = ("B", 1)
    routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes


own = lambda soc, me: dict(soc[me][0])["s"]
reaching = lambda soc, me: come_to(v for _, v in soc[me][1])


def balances_again(a, b):
    """Bi-coupled with an other-than universe of b mes, settled, the 0 at its bi-coupling me at all nows."""
    soc, routes = build(a, b)
    h = []
    for _ in range(2 * max(a, b) + 4):
        h.append(soc)
        soc = step(soc, routes)
    return [reaching(h[t], ("A", 1)) == 0 for t in range(2 * max(a, b) - 1, len(h))]


def places(p, nows):
    """A universe of p mes bi-tunneled two nows with an other-than universe and parted: its place at the even nows."""
    soc, routes = build(p, 3 if p != 3 else 4)
    walk = {}
    for t in range(nows):
        if t == 2:
            routes = {k: v for k, v in routes.items() if k[1] != 10}
        if t >= 3 and t % 2 == 0:
            inv = [own(soc, ("A", i)) != own(before, ("A", i)) for i in range(1, p + 1)]
            nxt = [i + 1 for i in range(p) if inv[i - 1] and not inv[i]]
            walk[t] = nxt[0] if len(nxt) == 1 else None
        before, soc = soc, step(soc, routes)
    return walk


again = {a: all(all(balances_again(a, b)) for b in range(1, 13)) for a in (1, 2, 4)}
never = {a: all(not any(balances_again(a, b)) for b in range(1, 13)) for a in (1, 2, 4)}
say("is" if again[1] and never[2] and never[4] else "is-not",
    "the turn 1, 4, 2 at the circle of 2: bi-coupled with an other-than universe of 1 to 12 mes, settled, a universe of 1 me balances "
    "again at all nows, the bi-coupling 0+1, and universes of 4 and of 2 mes have no 0 at their bi-coupling me at any now, prime 2's "
    "other-thans; 3 times 1 and 1 goes from the 0+1 to an other-than, and halving twice walks on to the 0+1, at a next")
odd = range(1, 16, 2)
ok = all(all(all(balances_again(n, b)) for b in (1, 2, 3)) and not any(any(balances_again(3 * n + 1, b)) for b in (1, 2, 3)) for n in odd)
say("is" if ok else "is-not",
    "at all odd numbers to 15, balancing again, their 3n+1 has no 0 at its bi-coupling me at any now, bi-coupled with other-than "
    "universes of 1, 2 and 3 mes, settled: the step goes from a number balancing again to an other-than of the 0+1")
walk = places(3, 2 * (3 * 99 + 1) + 4)
ok = all(walk[2 * (3 * n + 1)] == 2 for n in range(1, 100, 2)) and all(walk[2 * n] == n % 3 + 1 for n in range(2, 3 * 99 + 2))
say("is" if ok else "is-not",
    "at the circle of 3: bi-tunneled and parted, prime 3's universe's place at the now of 3n+1 is me 2, one me along from its "
    "bi-coupling me, at all odd numbers to 99: the step never goes onto prime 3's line; its places gone through in the code")
turns = [(n, k) for n in range(1, 10 ** 6, 2) for k in range(1, 64) if 3 * n + 1 == n << k]
say("is" if turns == [(1, 2)] else "is-not",
    "known mathematics, restated: one 3n+1 step and its halvings are at a next at the number they began at only at 1, 3n+1 the "
    "number times 2 twice; at odd numbers to 1,000,000 and halvings to 63, in Python's integers. That all starts come to 1 is open")

print()
print(f"{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
