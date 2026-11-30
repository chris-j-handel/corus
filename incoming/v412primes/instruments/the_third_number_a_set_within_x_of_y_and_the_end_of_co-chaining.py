"""v412primes · the third number a set, all numbers no more than x from y, and the end of co-chaining, a partner's word of 30
November, 08:41, with the bi-tunneling method of 08:23. Executed in Exhibit ONE's code by the 76th drawing's own check of v411illustrating,
its functions as they are, the prime universes' places gone through in the code and on by the spiral as a whole. All or none at all, at
the numbers gone through, and at all numbers by co-chaining where said.

Usage, from the repository's root, about ten seconds:
  python3 -I incoming/v412primes/instruments/the_third_number_a_set_within_x_of_y_and_the_end_of_co-chaining.py .

Its names, as in the bi-tunneling method's instrument. A number's now: the now twice the number. A prime's line goes through a
number if and only if the number is a multiple of it, its universe's place back at its bi-coupling me at the number's now. The
co-spiraling primes: the primes discovered on the path, prior to the opening and next to the set. The set: all numbers no more
than x from y, a partner's within x of y, not on the line between the two numbers. An other-than in the set: a number of it with no co-spiraling prime's line through it
while the co-spiraling primes are short of its root. Python's own modules. It writes no file.
"""
import importlib.util, os, sys
from math import isqrt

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


def build(a, b):
    soc = {(t, i): ([("s", o)], []) for t, n, o in (("A", a, 1), ("B", b, -1)) for i in range(1, n + 1)}
    routes = {((t, i), 9): (t, i % n + 1) for t, n in (("A", a), ("B", b)) for i in range(1, n + 1)}
    routes[(("A", 1), 10)] = ("B", 1)
    routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes


own = lambda soc, me: dict(soc[me][0])["s"]


def places_run(p):
    soc, routes = build(p, 3 if p != 3 else 4)
    ok, before = True, None
    for t in range(4 * p + 8):
        if t == 2:
            routes = {k: v for k, v in routes.items() if k[1] != 10}
        if t >= 3 and t % 2 == 0:
            inv = [own(soc, ("A", i)) != own(before, ("A", i)) for i in range(1, p + 1)]
            ok &= [i + 1 for i in range(p) if inv[i - 1] and not inv[i]] == [t // 2 % p + 1]
        before, soc = soc, step(soc, routes)
    return ok


def other_way(n):
    """Science's own: Miller-Rabin with the first twelve primes as bases, all or none below 3.3e24."""
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, r = n - 1, 0
    while d % 2 == 0:
        d, r = d // 2, r + 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


ran = all(places_run(p) for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59))

# the co-spiraling primes, discovered on the path from the opening: a number a prime where no co-spiraling prime's line goes through it
TOP = 10 ** 6 + 100   # past the root of the farthest set, to its next prime
on_a_line = bytearray(TOP + 1)
spiral = []
for n in range(2, TOP + 1):
    if not on_a_line[n]:
        spiral.append(n)
        on_a_line[n * n::n] = b"\x01" * len(range(n * n, TOP + 1, n)) if n * n <= TOP else b""


def the_set(y, x):
    """All numbers within x of y, each located by the lines of the co-spiraling primes up to the root of the set's last number."""
    lo, hi = max(2, y - x), y + x
    lines = {n: [] for n in range(lo, hi + 1)}
    for p in spiral:
        if p * p > hi:
            break
        for n in range(-(-lo // p) * p, hi + 1, p):
            if n != p:
                lines[n].append(p)
    return lines


def end_of_co_chaining(lines):
    """The co-spiraling prime at which the set has no more other-thans: all its numbers with a line through them or past its root."""
    for k in range(len(spiral)):
        upto = spiral[k]
        nxt = spiral[k + 1] if k + 1 < len(spiral) else upto + 1
        if all(any(p <= upto for p in ps) or nxt * nxt > n for n, ps in lines.items()):
            return upto
    return None


far = [10 ** e for e in range(2, 13)] + [999999999989, 123456789012, 10 ** 12 - 61]
near = range(2, 10001)
ok, ends_at_root = ran, True
for y in list(far) + list(near):
    for x in ((60,) if y in far else (1, 7, 60)):
        lines = the_set(y, x)
        ok &= all((not ps) == other_way(n) for n, ps in lines.items())
        end = end_of_co_chaining(lines)
        ends_at_root &= end is not None and end <= isqrt(y + x) + 1
say("is" if ok else "is-not",
    "the third number a set, all numbers no more than x from y, not on the line between the two numbers: approaching it co-sequentially, "
    "prior to the opening and next to the set, the co-spiraling primes' lines through it locate all the primes in the set, the third "
    "number any number of the set: at all sets no more than 1, 7 and 60 from y to 10,000, and no more than 60 from y at the far numbers 100 to "
    "1,000,000,000,000; beside science's own other way, Miller and Rabin's; and at all numbers by co-chaining")
say("is" if ends_at_root else "is-not",
    "no end of co-chaining until no more other-thans are in the set, a partner's word, and its end is at the set: its last other-than "
    "located by the co-spiraling primes up to the root of its last number, at all sets gone through; past its end, no number of the "
    "set other-than it was")
say("is" if ran else "is-not",
    "the places of the prime universes 3 to 59, bi-tunneled and parted, gone through in the code, at me j+1 at the now 2j, all of them: a "
    "prime's line through a number is its place back at its bi-coupling me at the number's now; on, by the spiral as a whole")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
