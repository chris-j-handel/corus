"""v412primes · at a partner's word of 30 November, 05:43, the bubble is me-now: a same-existing me 0 with a floating neutralling, +1
next. Executed in Exhibit ONE's code by the 76th drawing's own check of v411illustrating, its functions as they are: the floating one
at the bubble; the halving, the alternation along both spirals one me every two nows; and the odd and even lattice deciding primes.
All or none at all, at the numbers gone through: no decimal and no number of things.

Usage, from the repository's root, a few minutes:
  python3 -I incoming/v412primes/instruments/the_bubble_is_me-now_the_halving_and_the_odd_even_lattice_deciding_primes.py .

Its names: a spiral of n mes, me 1 opening other-than the rest, each me reaching the next me along; bi-coupled, both observing, the
two me 1s reaching each other across; side by side, no me across. The two: all parities inverting at all nows. The bubble: the
bi-coupling me of an odd number, its parity along and its parity across cancelling. A me joins the alternation at the earliest now
from which it inverts at all nows. Python's own modules. It writes no file.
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


def parities(a, b):
    soc, routes = m.two(a, b, "both observing")
    seen, own, t = {}, [], 0
    while True:
        k = m.key(soc)
        if k in seen:
            own.append({kk: dict(v[0])["s"] for kk, v in soc.items()})
            return own, seen[k]
        seen[k] = t
        own.append({kk: dict(v[0])["s"] for kk, v in soc.items()})
        soc, t = step(soc, routes), t + 1


floats = pace = after_last = True
for a in range(2, 25):
    for b in range(2, 25):
        if a == b:
            continue
        own, start = parities(a, b)
        bubbles = [(t, 1) for t, n in (("A", a), ("B", b)) if n % 2]
        floats &= all(sum(o.values()) == sum(o[k] for k in bubbles) for o in own[start:-1])
        T = len(own) - 1
        joined = {}
        for k in own[0]:
            first = T
            for i in range(T - 1, -1, -1):
                if own[i + 1][k] == -own[i][k]:
                    first = i
                else:
                    break
            joined[k] = first + 1
        for t, n in (("A", a), ("B", b)):
            seq = [joined[(t, i)] for i in range(1, n + 1)]
            if n >= 3:
                pace &= all(seq[i + 1] - seq[i] == 2 for i in range(n - 1))
        after_last &= start + 1 == max(joined.values()) + 1 == 2 * (a + b) - 1
say("is" if floats else "is-not",
    "the bubble is me-now: settled, all mes but the bubble neutral one another, their parities adding to 0 at all nows, and the whole's "
    "one over floats at the bubble, its own parity, +1 and −1 by turns; two odd numbers, the two bubbles; two even, 0: at all pairs 2 to 24")
say("is" if pace else "is-not",
    "the halving: the alternation goes along both spirals one me every two nows, from 3 mes: at all pairs 2 to 24")
say("is" if after_last else "is-not",
    "the two comes the now after the alternation reaches the last me, twice their sum less 1: at all pairs 2 to 24")

# · the halving, a spiral alone: two nows bring its whole state one me along, inverted
def alone_state(soc, n):
    own = [dict(soc[("A", i)][0])["s"] for i in range(1, n + 1)]
    got = [next((v for _, v in soc[("A", i)][1] if v != 0), 0) for i in range(1, n + 1)]
    return own, got


moved_ok = True
for n in range(3, 30):
    soc, routes = m.spiral(n, "A")
    sts = []
    for _ in range(4 * n + 4):
        sts.append(alone_state(soc, n))
        soc = step(soc, routes)
    for t in range(1, len(sts) - 2):
        own, got = sts[t]
        moved_ok &= sts[t + 2] == ([-own[(i - 1) % n] for i in range(n)], [-got[(i - 1) % n] for i in range(n)])
say("is" if moved_ok else "is-not",
    "a spiral alone: from the second now, two nows bring its whole state one me along, inverted; at 3 to 29, and at all numbers from 3 "
    "by co-chaining: the code is the same at all mes and the same with all parities inverted, so the bringing two nows on carries from a "
    "now to the next, and the opening reaches one me a now, so past 6 mes the second now's check is the same at all numbers")
# the second and third nows' forms, the same at all numbers from 3: one +1 among −1s, at me 1 and then at me 2
forms = True
for n in range(3, 30):
    soc, routes = m.spiral(n, "A")
    soc = step(soc, routes)
    A = alone_state(soc, n)
    B = alone_state(step(soc, routes), n)
    forms &= A == ([1] + [-1] * (n - 1), [-1, 1] + [-1] * (n - 2))
    forms &= B == ([-1, 1] + [-1] * (n - 2), [0, -1, 1] + [0] * (n - 3))
say("is" if moved_ok and forms else "is-not",
    "so a spiral alone of n mes from 3 comes back after 4n nows at an odd n and 2n at an even n, and no sooner: two nows bring it one "
    "me along inverted, its second now has one +1 among −1s and its third now is no turning of its second, so a sooner coming back "
    "would turn a lone +1 onto itself; at all numbers from 3, by co-chaining, and executed at 3 to 29")

lattice = all(
    all(m.the_round(ns, *m.two(n, e, "side by side"), cap=2 * n * e + 2)[0] == 2 * n * e for e in range(2, n, 2)) == isp(n)
    for n in range(3, 62, 2))
say("is" if lattice else "is-not",
    "the odd and even lattice decides primes: an odd number from 3 is a prime if and only if, side by side with all even numbers "
    "below it, they come back together after twice the two multiplied: at all odd numbers 3 to 61, and at all odd numbers by "
    "co-chaining: side by side, no me across, each spiral keeps its own; together they are back at the least common of 4n and 2m, "
    "2nm over their common part; an odd number with a prime part p has 2p below it in common")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
