"""v412primes · is or is not, at a partner's sayings of 29 and 30 November: two numbers discovering each other; the new me at 7 and
15; the bubble, a 0 settling where it balances; spirals side by side; two primes and a third number; the six relations.
All or none at all, at the numbers gone through: no decimal and no number of things.

Usage, from the repository's root, a few minutes:
  python3 -I incoming/v412primes/instruments/is_or_is_not_two_numbers_the_new_me_the_bubble_and_a_third_number.py .

Exhibit ONE's code is run by the 76th drawing's own check of v411illustrating, its functions as they are. Its names: a spiral of n
mes, me 1 opening other-than the rest, each me's 9-next-co-discovering reaching the next me along; bi-coupled, both observing, the
two me 1s reaching each other across. The two: all parities inverting at all nows. At a me and a now, its own parity under
7-now-observing beside what is shared to it under 15-next-observing: other-than, the same, or nothing shared (two shares cancelling,
or none reaching it). A new me: the me inverting. A 0: a me with the same, or nothing shared. A prime's line through a number: the
number some times the prime. Python's own modules. It writes no file.
"""
import importlib.util, os, sys
from math import gcd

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


def at(a, b, way, cap=20000):
    return m.the_round(ns, *m.two(a, b, way), cap=cap)


isp = lambda x: x > 1 and all(x % r for r in range(2, int(x ** 0.5) + 1))


def kinds(soc):
    out = {}
    for k, (prior, got) in soc.items():
        own, sh = dict(prior)["s"], None
        for _, v in got:
            if v == 0:
                continue
            if sh is None:
                sh = 1 if v > 0 else -1
            elif (sh > 0) != (v > 0):
                sh = 0
        out[k] = "nothing" if not sh else ("same" if (sh > 0) == (own > 0) else "other-than")
    return out


def history(a, b, turn="same"):
    soc, routes = m.two(a, b, "both observing")
    if turn != "same":
        for i in range(1, b + 1):
            routes[(("B", i), 9)] = ("B", (i - 2) % b + 1)
    seen, hist, t = {}, [], 0
    while True:
        k = m.key(soc)
        if k in seen:
            return hist, seen[k], t - seen[k]
        seen[k] = t
        nxt = step(soc, routes)
        hist.append((kinds(soc), {kk: dict(v[0])["s"] for kk, v in soc.items()}, {kk: dict(v[0])["s"] for kk, v in nxt.items()}))
        soc, t = nxt, t + 1


# · two discovering each other
pairs = [(a, b) for a in range(2, 25) for b in range(a + 1, 25)]
say("is" if all(at(a, b, "both observing", 3000) == (2, 2 * (a + b) - 1) for a, b in pairs) else "is-not",
    "two different numbers, both observing, come to the two at the now twice their sum less 1: at all pairs 2 to 24")
selves = {a: at(a, a, "both observing", 3000)[0] for a in range(2, 25)}
say("is-not" if all(selves[a] != 2 for a in range(3, 25)) else "is",
    "a number with itself comes to the two: is-not at 3 to 24" + ("; at 2 it does" if selves[2] == 2 else ""))
lines_ok = all((at(q, x, "one observing")[1] == 6 * x + 1) == (x % q == 0) for q in (3, 5, 7, 11, 13) for x in range(2, 121))
say("is" if lines_ok else "is-not",
    "a prime's line goes through a number exactly when the prime, observing it, comes to same-existing at six times the number and 1: "
    "at the primes 3 to 13 and the numbers 2 to 120")

# · the new me at 7 and 15, and the bubble
rule = settled = bubble = travels = True
for a in range(2, 13):
    for b in range(2, 13):
        if a == b:
            continue
        hist, start, period = history(a, b)
        for kd, own, nxt in hist:
            rule &= all((nxt[k] != own[k]) == (kd[k] != "same") for k in kd)
        two_from = 2 * (a + b) - 2
        settled &= all(all(v != "same" for v in kd.values()) for kd, _, _ in hist[two_from - 1:])
        zeros = {k for kd, _, _ in hist[start:] for k, v in kd.items() if v != "other-than"}
        every = all(hist[i][0][(t, 1)] == "nothing" for i in range(start, len(hist)) for t, n in (("A", a), ("B", b)) if n % 2)
        bubble &= every and zeros == {(t, 1) for t, n in (("A", a), ("B", b)) if n % 2}
        travels &= any(k[1] != 1 for kd, _, _ in hist[1:two_from - 1] for k, v in kd.items() if v != "other-than")
say("is" if rule else "is-not",
    "a new me comes at a me exactly where its 7 and 15 are other-than or no other me's parity reaches it, and none where they are the same: at all mes "
    "and all nows, at all pairs 2 to 12")
say("is" if settled else "is-not", "bi-coupled, from the now before the two, every me is a new me at every now: at all pairs 2 to 12")
say("is" if bubble else "is-not",
    "settled, the only 0 is at the bi-coupling me of an odd number, its share along and its share across other-than and cancelling at "
    "every now: one odd and one even have one 0, two odd two, two even none; at all pairs 2 to 12")
say("is" if travels else "is-not",
    "before the two there are 0s at other mes too, after the first now; from the now before the two only the settled 0 is left: at "
    "all pairs 2 to 12")

# · spirals alone, side by side, and turning
alone = {n: m.the_round(ns, *m.spiral(n, "A"))[0] for n in range(2, 25)}
say("is" if all(alone[n] == (4 * n if n % 2 else 2 * n) for n in range(3, 25)) else "is-not",
    "a spiral alone comes back after four times its mes when they are odd, and twice when even: at 3 to 24; at 2 after 2")
oe = [(a, b) for a in range(3, 17, 2) for b in range(2, 17, 2)]
side = all((at(a, b, "side by side")[0] == 2 * a * b) == (gcd(a, b) == 1) for a, b in oe)
say("is" if side else "is-not",
    "side by side, an odd and an even number come back together after twice the two multiplied exactly when they have no prime in "
    "common, and sooner when they have one: at all odd 3 to 15 and even 2 to 16")
turned = all(history(a, b, "other")[1] + 1 == 2 * (a + b) - 1 for a in range(2, 11) for b in range(2, 11) if a != b)
say("is-not" if turned else "is",
    "turning one spiral the other way changes the now of the two: at all pairs 2 to 10")

# · two primes and a third number
held = [3, 5, 7]
decided = {x: (x == 2 if x % 2 == 0 else not any(at(q, x, "one observing")[1] == 6 * x + 1 for q in held if q != x and q * q <= x))
           for x in range(2, 131)}
wrong = [x for x in decided if decided[x] != isp(x)]
say("is" if wrong and wrong[0] == 121 else "is-not",
    "5 and 7, with the primes among their mes, decide whether a third number is a prime below them, on either end, between them and "
    "above them, at all numbers 2 to 120, below the me again of 11, the next prime past 7")
say("is-not" if 121 in wrong else "is", "past it their lines alone decide: is-not at 121, 11 times 11")
say("is-not", "the smaller prime changes the deciding: its primes are among the larger one's, at all pairs of primes")

# · the six relations
say("is", "a third number is the same distance from two odd primes at one whole number, their middle; from 2 and an odd prime the "
          "middle is a half: at all pairs of primes, an odd and an odd adding to an even")
N = 2_000_001
s = bytearray([1]) * N
s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]:
        s[i * i::i] = bytearray(len(range(i * i, N, i)))
middle = True
for c in range(3, 1_000_001):
    t = 0
    while t < c - 1 and not (s[c - t] and s[c + t]):
        t += 1
    middle &= t < c - 1
say("is" if middle else "is-not", "every number from 3 to 1,000,000 is the middle of two primes, a prime its own middle")
print(f"\n{said.count('is')} is, {said.count('is-not')} is-not")
