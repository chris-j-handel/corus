"""v411illustrating · the check of the 93rd drawing: the me-parity's journey, whole on a prime's circle, separated on 15's.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_me_parity_s_journey_whole_on_a_prime_s_circle_separated_on_15_s.py .

A partner's saying of 30 November, 07:55, at this session, as said:
*this 0+1 bi-coupling needs to survive the journey through the ten without separating and re attaching. this is same-existing.*
And a partner's saying of 08:16 at v412pvnp and v412primes, as said at them:
*with geodesic triangulation any two numbers with a difference between can locate all of the primes around each other and*
*around a third number not on the line between them no matter how large the third number is different from the other two*
*numbers difference by co-sequentially approaching the third number as one me-parity co-competencing the path to the third*
*number in prior now next same co-spiraling primes as the bi-tunneling method*
v412pvnp's found, #1524: on the circle of an odd number past 1, +1 and −1 alone multiplied by themselves are 1 if and only if
the number is a prime or a prime's power; on 15's, 1, 4, 11 and 14, a parity separated across the circles of 3 and 5.
v413lean's asking, #1527: at 15 raising 11, 11 a −1 on 3's circle and a +1 on 5's, and one raising on, 1.

This check opens Exhibit ONE's living file and executes its code as the file has it. A universe of n mes bi-tunneled with an
other-than universe and parted, as v412primes' instrument wires it, walks its place one me along at two nows: its place at the
now 2n is its circle's place n. Multiplying on a circle is walking: x times y places, the place at the now 2xy; raising is
multiplying again. The circles of 3 to 16 are executed by the walk in the code; past them, by the circle's own arithmetic, the
walk's place at the now 2n being n around. It says a line apiece of what the 93rd drawing draws: is, is-not, found or a placing.
The drawing's numbers are made here, and the maker draws what this check gives. It writes no file.

A journey by raising, on an odd number's circle at a base: the number less 1 is an odd part times 2, a number of times; the
base raised to the odd part, then multiplied by itself that number of times, the last at the number less 1. Whole: it is 1 from its
opening, or it comes to 1 through −1. Separated and re-attached: it comes to 1 through a place neither +1 nor −1. Lost: it
never comes to 1.
"""
import glob, importlib.util, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_76", os.path.join(HERE, "check_two_spirals_of_mes_observing_one_another.py"))
t76 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t76)
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
SMALL = range(3, 17)
FAR = 10 ** 100
ONE_BEYOND = (3317044064679887385961981, 1287836182261, 2575672364521)
own = lambda soc, me: dict(soc[me][0])["s"]


def walked(ns, n, nows):
    """A universe of n mes, opened +, bi-tunneled me 1 with me 1 by their 10 with an other-than universe opened −, and parted at
    the now 2: at its even nows from 4, its place, the me next along from its inverting mes. v412primes' wiring, a second hand."""
    q = 3 if n != 3 else 4
    soc = {(t, i): ([("s", o)], []) for t, m, o in (("A", n, 1), ("B", q, -1)) for i in range(1, m + 1)}
    routes = {((t, i), 9): (t, i % m + 1) for t, m in (("A", n), ("B", q)) for i in range(1, m + 1)}
    routes[(("A", 1), 10)] = ("B", 1)
    routes[(("B", 1), 10)] = ("A", 1)
    walk, before = {}, None
    for t in range(nows):
        if t == 2:
            routes = {k: v for k, v in routes.items() if k[1] != 10}
        if t >= 3 and t % 2 == 0:
            inv = [own(soc, ("A", i)) != own(before, ("A", i)) for i in range(1, n + 1)]
            nxt = [i + 1 for i in range(n) if inv[i - 1] and not inv[i]]
            walk[t] = nxt[0] if len(nxt) == 1 else None
        before, soc = soc, ns["_17_next_existing"](soc, routes)
    return walk


def strong(n, a, times=None):
    """The journey by raising on n's circle at the base a: its places, and whole, separated and re-attached, or lost."""
    times = times or (lambda x, y: x * y % n)
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    x, k = 1, a % n
    for bit in bin(d)[2:]:
        x = times(x, x)
        if bit == "1":
            x = times(x, k)
    path = [x]
    for _ in range(s):
        x = times(x, x)
        path.append(x)
    if path[0] == 1 or (n - 1) in path[:s]:
        return path, "whole"
    if path[s] == 1:
        return path, "separated and re-attached"
    return path, "lost"


def parity_on(n, x):
    return 1 if x % n == 1 else (-1 if x % n == n - 1 else 0)


def approach(a, d, c):
    """From a, spans of d doubled out, and a me-parity's 1 or 0 at all prior spans back, to x with x <= c < x + d."""
    q = (c - a) // d
    spans = [d]
    while spans[-1] * 2 <= q * d:
        spans.append(spans[-1] * 2)
    x, bits = a, []
    for s in reversed(spans):
        bits.append(1 if (x - a) + s <= q * d else 0)
        x += s * bits[-1]
    return x, spans, bits


def checks(root):
    lines, own_ = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    name, src, ns = t76.the_code(root)
    own_["file"] = name
    cell = ns["_1_now_existing"]

    # 1 · Exhibit ONE's +1 and its other-than, and the walk of a universe's place
    minus = cell([("s", 1)], [])[1][0][1]
    walks = {n: walked(ns, n, 2 * n * n + 2 * n + 6) for n in SMALL}
    ok = minus == -1 and all(v == t // 2 % n + 1 for n in SMALL for t, v in walks[n].items())
    place = lambda n, m: walks[n][2 * (m if m >= 2 else m + n)] - 1
    times = {n: (lambda x, y, n=n: place(n, x * y)) for n in SMALL}
    own_["walks"] = {n: len(walks[n]) for n in SMALL}
    say("is" if ok else "is-not", "Exhibit ONE's code: a me with its prior + and none reaching it is −, its other-than, +1 and −1. A universe of 3 to 16 mes, opened +, "
        "bi-tunneled me 1 with me 1 with an other-than universe and parted at the now 2, walks its place one me along at two nows: at the now 2n, the place n "
        "around its circle, at all nows to twice its square and more. v412primes' wiring, a second hand. Multiplying x by y on its circle is the place at the "
        "now 2xy, raising is multiplying again")

    # 2 · a prime's circle, 13: +1 and −1 alone
    sq13 = [x for x in range(1, 13) if times[13](x, x) == 1]
    ok = sq13 == [1, 12]
    own_["13"] = sq13
    say("is" if ok else "is-not", "a prime's circle, 13: multiplied by itself, a place is 1 at 1 and 12 alone, +1 and −1: the me-parity whole")

    # 3 · the circle of 15, the circles of 3 and 5 together
    pairs = [(place(3, m), place(5, m)) for m in range(15)]
    ok = len(set(pairs)) == 15 and all(pairs[m] == (place(3, place(15, m)), place(5, place(15, m))) for m in range(15))
    sq15 = [x for x in range(1, 15) if times[15](x, x) == 1]
    split = {x: (parity_on(3, place(3, x)), parity_on(5, place(5, x))) for x in sq15}
    ok &= sq15 == [1, 4, 11, 14] and split == {1: (1, 1), 4: (1, -1), 11: (-1, 1), 14: (-1, -1)}
    own_["15"] = (sq15, split, {m: (parity_on(3, m), parity_on(5, m)) for m in range(15)})
    say("is" if ok else "is-not", "the circle of 15 is the circles of 3 and 5 together: walked to one now, its 15 places are the 15 pairs of places of 3's and 5's, one "
        "apiece. Multiplied by itself, a place is 1 at 1, 4, 11 and 14: 1 is +1 on both circles and 14 −1 on both, whole; 4 is +1 on 3's and −1 on 5's, and 11 "
        "−1 on 3's and +1 on 5's: the me-parity separated across 3 and 5")

    # 4 · the journeys on the circles of 13 and 15, walked
    j13 = {a: strong(13, a, times[13]) for a in range(1, 13)}
    j15 = {a: strong(15, a, times[15]) for a in range(1, 15)}
    kinds = lambda j: {k: [a for a, (_, kk) in j.items() if kk == k] for k in ("whole", "separated and re-attached", "lost")}
    k13, k15 = kinds(j13), kinds(j15)
    ok = k13["whole"] == list(range(1, 13)) and all(j13[a] == strong(13, a) for a in j13) and all(j15[a] == strong(15, a) for a in j15)
    ok &= k15 == {"whole": [1, 14], "separated and re-attached": [4, 11], "lost": [2, 3, 5, 6, 7, 8, 9, 10, 12, 13]}
    ok &= j15[11][0] == [11, 1] and j13[2][0] == [8, 12, 1]
    own_["j13"], own_["j15"], own_["k15"] = j13, j15, k15
    say("is" if ok else "is-not", "the journey by raising, walked: on 13's circle at all 12 bases, whole, 1 from its opening or through −1: at 2, 8, then 12, −1, then 1. "
        "On 15's circle: whole at 1 and 14 alone; at 11, 11, −1 on 3's circle and +1 on 5's, then 1, and at 4 likewise, separated and re-attached; lost at the "
        "ten more, 2, 3, 5, 6, 7, 8, 9, 10, 12 and 13")

    # 5 · all odd numbers 3 to 2,001, by the circle's arithmetic
    parts = lambda n: {p for p in range(3, n + 1, 2) if n % p == 0 and all(p % r for r in range(3, int(p ** 0.5) + 1, 2))}
    tally = {"prime or a prime's power, two": 0, "more, 2 raised to its parts": 0, "other": 0}
    for n in range(3, 2002, 2):
        roots = sum(1 for x in range(1, n) if x * x % n == 1)
        k = len(parts(n))
        tally["prime or a prime's power, two" if k == 1 and roots == 2 else ("more, 2 raised to its parts" if k > 1 and roots == 2 ** k else "other")] += 1
    ok = tally["other"] == 0
    own_["roots"] = tally
    say("is" if ok else "is-not", f"by the circle's arithmetic, at all odd numbers 3 to 2,001: +1 and −1 alone are 1 multiplied by themselves at the primes and the primes' "
        f"powers, {tally['prime or a prime' + chr(39) + 's power, two']:,}; at the {tally['more, 2 raised to its parts']:,} with two or more prime parts, 2 raised to "
        "the number of its parts: the me-parity separated across its parts' circles")

    # 6 · whole at all bases at a prime alone
    isp = lambda n: n > 1 and all(n % r for r in range(2, int(n ** 0.5) + 1))
    kinds_at = {n: {strong(n, a)[1] for a in range(1, n)} for n in range(3, 402, 2)}
    ok = all(isp(n) == (kinds_at[n] == {"whole"}) for n in kinds_at)
    powers = [n for n in kinds_at if len(parts(n)) == 1 and not isp(n)]
    multi = [n for n in kinds_at if len(parts(n)) > 1]
    ok &= all("separated and re-attached" not in kinds_at[n] and "lost" in kinds_at[n] for n in powers)
    ok &= all({"separated and re-attached", "lost"} <= kinds_at[n] for n in multi)
    own_["sepr"] = (len(powers), len(multi))
    say("is" if ok else "is-not", "at all odd numbers 3 to 401 and all their bases: the journey whole at all bases at the primes alone; at the "
        f"{len(powers)} primes' powers never separated, and lost at a base; at all {len(multi)} with two or more prime parts, separated and re-attached at a base, "
        "and lost at a base")

    # 7 · the thirteen prime bases, to a million
    N = 10 ** 6
    sieve = bytearray([1]) * (N + 1); sieve[0] = sieve[1] = 0
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, N + 1, i)))
    ok = all(all(strong(n, a)[1] == "whole" for a in BASES if a % n) == bool(sieve[n]) for n in range(3, N + 1, 2))
    n_, p_, q_ = ONE_BEYOND
    beyond = [strong(n_, a)[1] for a in BASES + (43,)]
    ok &= p_ * q_ == n_ and beyond[:13] == ["whole"] * 13 and beyond[13] != "whole"
    say("is" if ok else "is-not", "at the thirteen prime bases 2 to 41, the journey whole at all bases at all odd numbers to 1,000,000 at the primes alone. A whole journey "
        "is no proof at all sizes: 3,317,044,064,679,887,385,961,981, 1,287,836,182,261 times 2,575,672,364,521, is whole at the thirteen and "
        f"{beyond[13]} at 43")

    # 8 · two numbers and a third: the approach
    ok, worst = True, 0
    for a in range(1, 21):
        for b in range(a + 1, 21):
            for c3 in range(b + 1, 201):
                x, spans, bits = approach(a, b - a, c3)
                xb, _, _ = approach(b, b - a, c3)
                ok &= x == xb and x <= c3 < x + (b - a) and int("".join(map(str, bits)), 2) == (c3 - a) // (b - a)
    x7, spans7, bits7 = approach(7, 8, 100)
    x15, spans15, bits15 = approach(15, 8, 100)
    ok &= (x7, spans7, bits7, x15, bits15) == (95, [8, 16, 32, 64], [1, 0, 1, 1], 95, [1, 0, 1, 0])
    own_["approach"] = (x7, spans7, bits7, x15, bits15)
    say("is" if ok else "is-not", "two numbers and a third, the approach: from a and b, their between the span, to a third c past both, out the span doubled, and back at "
        "all prior spans a me-parity's 1 or 0, prior, now, next: from a and from b one pair, x and x plus the span, c between, its 1s and 0s c less a over the span; "
        "at all a and b to 20 and c to 200. From 7 and 15 to 100: out 8, 16, 32 and 64; back 1, 0, 1 and 1 from 7, and 1, 0, 1 and 0 from 15: 95 and 103")

    # 9 · the primes around the third, and however far
    around = {n: ("on 2's wall" if n % 2 == 0 else ("whole" if all(strong(n, a)[1] == "whole" for a in BASES) else
              next(strong(n, a)[1] for a in BASES if strong(n, a)[1] != "whole"))) for n in range(95, 104)}
    ok = [n for n, v in around.items() if v == "whole"] == [97, 101, 103] == [n for n in range(95, 104) if isp(n)]
    lo = next(m for m in range(FAR - 1, FAR - 5000, -1) if m % 2 and all(strong(m, a)[1] == "whole" for a in BASES))
    hi = next(m for m in range(FAR + 1, FAR + 5000) if m % 2 and all(strong(m, a)[1] == "whole" for a in BASES))
    ok &= (FAR - lo, hi - FAR) == (797, 267)
    own_["around"], own_["far"] = around, (FAR - lo, hi - FAR, hi - lo - 1)
    say("is" if ok else "is-not", "the primes around the third: from 95 to 103, the journey whole at the thirteen bases at 97, 101 and 103 alone, the primes; 95 and 99 "
        f"broken, the evens on 2's wall. However far: around 10^100, whole at the thirteen at 10^100 − 797 and 10^100 + 267, and at all "
        f"{hi - lo - 1:,} between them broken: a pattern, no proof")

    # 10 · found
    say("found", "same-existing on a prime's circle alone: on it the me-parity's journey is whole at all bases, never separating and re-attaching; on 15's it separates "
        "across the circles of 3 and 5, at 4 and 11, and re-attaches at 1, and at a composite with two or more prime parts a base separates it or loses it: the "
        "0+1 surviving the journey without separating and re-attaching, a partner's saying of 07:55, is a prime's circle")
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 93]
    def words(p):
        t = "".join(open(p, encoding="utf-8"))
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"circle of 15|15's circle|on 15's", words(p), re.I)]
    own_["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: the me-parity's journey on 15's circle, drawn in none")
    say("placing", "a place on a circle as a dot, +1 white and −1 dark, neither grey; a place of 15's split, its parity on 3's circle and on 5's side by side; the "
        "approach as a line of numbers; the drawing's four parts")
    return lines, own_


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind_, t in lines:
        print(f"{kind_:8}{t}")
    tally = {}
    for kind_, _ in lines:
        tally[kind_] = tally.get(kind_, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {kind_}" for kind_, v in tally.items()))
    sys.exit(1 if tally.get("is-not") else 0)
