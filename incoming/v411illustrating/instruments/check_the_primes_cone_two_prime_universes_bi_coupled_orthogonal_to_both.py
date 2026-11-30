"""v411illustrating · the check of the 89th drawing: the primes' cone, 0 to 60, two prime universes bi-coupled into a new one, orthogonal to both.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_primes_cone_two_prime_universes_bi_coupled_orthogonal_to_both.py .

A partner's saying of 30 November, 06:30, at this session: *the primes are the stable forming right spiralling
betweening 0-60 aiming cone that is a universal set with a me-parity. the right spiraling primes and the between moment
numberings are the surface of the cone and the co-priming of 2 3 5 7 11 13 into three way two way bi-co-possibling is the
bi-coupling of two of there prime universes into one new prime universe orthogonal to both on the surface between*. This
check opens Exhibit ONE's living file and executes its code as the file has it, at prime universes: a spiral of mes
apiece, side by side or bi-coupled me 1 with me 1, both observing. It says a line apiece of what the 89th drawing draws:
is, is-not, found or a placing. The drawing's numbers are made here, and the maker draws what this check gives. It
writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import collections, glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_88", os.path.join(HERE, "check_math_and_logic_away_from_the_origin_and_bothbothing.py"))
t88 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t88)
c, universes = t88.c, t88.universes
SIX = (2, 3, 5, 7, 11, 13)
TO = 60
parity = lambda st: dict(st[0])["s"]
one_minus = lambda n: tuple(-1 if i == 0 else 1 for i in range(n))


def all_parities(ns, sizes, opening, across, moments):
    """The all-parity a moment, from the moment the round is come to."""
    soc, routes = universes(sizes, opening, across)
    r, m = c.the_round(ns, soc, routes, cap=200000)
    for _ in range(m - 1):
        soc = ns["_17_next_existing"](soc, routes)
    out = []
    for _ in range(moments):
        out.append(math.prod(parity(soc[k]) for k in soc))
        soc = ns["_17_next_existing"](soc, routes)
    return r, m, out


def pattern(a):
    inv = [a[t] != a[t + 1] for t in range(len(a) - 1)]
    if not any(inv):
        return "given"
    if all(inv):
        return "at all moments"
    if all(inv[t] != inv[t + 1] for t in range(len(inv) - 1)):
        return "at one moment of two"
    return "other"


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name
    versions = sorted(glob.glob(os.path.join(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    thirty = open(versions[-1], encoding="utf-8").read() if versions else ""

    # 1 · Exhibit ONE's and Exhibit THIRTY's own
    ok = said("the least number both spirals' moments divide: four times both for odd coprime numbers", src)
    ok &= said("with an odd number of selves, four times its number; with an even number, 2", src) and said("its step going (x, y) to (y, −x)", thirty)
    say("is" if ok else "is-not", f"Exhibit ONE's own, in {name}: a spiral alone again *with an odd number of selves, four times its number; with an even "
        "number, 2*, and two side by side again at *the least number both spirals' moments divide: four times both for odd coprime numbers*; and "
        "Exhibit THIRTY's right spiral step, *its step going (x, y) to (y, −x)*")

    # 2 · the 2, the 3 and the 5 side by side, again together at 60
    rounds, ok = {}, True
    for k_ in range(2, len(SIX) + 1):
        ps = SIX[:k_]
        soc, routes = universes(ps, tuple(one_minus(p) for p in ps), False)
        r, m = c.the_round(ns, soc, routes, cap=100000)
        rounds[ps] = r
        ok &= r == math.lcm(*[2 if p == 2 else 4 * p for p in ps])
    own["rounds"] = rounds
    ok &= rounds[SIX[:3]] == TO
    say("is" if ok else "is-not", "the primes side by side, from one − at me 1 apiece, again together: " + "; ".join(
        f"{', '.join(str(p) for p in ps)} at {r:,}" for ps, r in rounds.items()) + f". The 2, the 3 and the 5 at {TO}, four times 3 times 5: the moments 0 to {TO}")

    # 3 · the cone's numbers, 0 to 60
    primes = [n for n in range(TO) if is_prime(n)]
    between = all(p % 6 in (1, 5) for p in primes if p > 3)
    own["primes"] = primes
    say("is" if between and len(primes) == 17 else "is-not", f"the primes below {TO}: {len(primes)}; past 3, all at 6k − 1 or 6k + 1, between the "
        "multiples of 6, the 2 and the 3 co-primed")

    # 4 · alone, from all openings: the 2's all-parity given, an odd prime's inverting at one moment of two
    alone = collections.Counter()
    for p in SIX[:5]:
        for opening in itertools.product((1, -1), repeat=p):
            r, m, a = all_parities(ns, (p,), (opening,), False, 4 * p + 2)
            alone[(p, pattern(a))] += 1
    own["alone"] = dict(alone)
    ok = alone[(2, "given")] == 4 and all(alone[(p, "at one moment of two")] == 2 ** p for p in SIX[1:5])
    say("is" if ok else "is-not", "alone, from all openings: the 2's all-parity given at all moments of its round, all 4; an odd prime's inverting at one "
        "moment of two, the 3, 5, 7 and 11, " + ", ".join(f"{2 ** p:,}" for p in SIX[1:5]) + " openings, all")

    # 5 · two prime universes bi-coupled, from all locations of one − apiece
    pairs, ok = {}, True
    for lo, hi in itertools.combinations(SIX, 2):
        kinds = collections.Counter()
        for a in range(1, lo + 1):
            for b in range(1, hi + 1):
                opening = (tuple(-1 if i == a else 1 for i in range(1, lo + 1)), tuple(-1 if i == b else 1 for i in range(1, hi + 1)))
                r, m, ap = all_parities(ns, (lo, hi), opening, True, 6)
                kinds[pattern(ap)] += 1
        pairs[(lo, hi)] = dict(kinds)
        want = "at all moments" if lo == 2 else "given"
        ok &= kinds[want] == lo * hi
    own["pairs"] = pairs
    say("is" if ok else "is-not", f"two of the six prime universes bi-coupled me 1 with me 1, from all locations of one − apiece: a new me, the all-parity "
        f"inverting at all moments at the two, at the {len(SIX) - 1} pairs with the 2, and at none of the {len(pairs) - len(SIX) + 1} pairs of two odd primes")
    new = {p: 2 + p for p in SIX[1:]}
    own["new"] = new
    prime_new = [p for p, q in new.items() if is_prime(q)]
    say("found" if prime_new == [3, 5, 11] and all(new[p] in SIX for p in prime_new) else "is-not", "the new universe's number, 2 and an odd prime: "
        + ", ".join(f"{new[p]}" for p in SIX[1:]) + f"; a prime at {', '.join(str(p) for p in prime_new)}: "
        + ", ".join(str(new[p]) for p in prime_new) + ", all in the six, one new prime universe; at 7 and 13, 9 and 15, a new me and no prime")

    # 6 · orthogonal to both: over four moments in a row, their products summing to 0
    orth, ok = {}, True
    _, _, two = all_parities(ns, (2,), (one_minus(2),), False, 8)
    for p in SIX[1:]:
        _, _, odd = all_parities(ns, (p,), (one_minus(p),), False, 8)
        _, _, both = all_parities(ns, (2, p), (one_minus(2), one_minus(p)), True, 8)
        for s1 in range(4):
            for s2 in range(4):
                w0, wh, wa = two[0:4], odd[s1:s1 + 4], both[s2:s2 + 4]
                ok &= sum(x * y for x, y in zip(w0, wh)) == 0 == sum(x * y for x, y in zip(w0, wa)) == sum(x * y for x, y in zip(wh, wa))
        orth[p] = (two[:8], odd[:8], both[:8])
    own["orth"] = orth
    say("found" if ok else "is-not", "orthogonal to both: over any four moments in a row, from any moment of their rounds, the 2's all-parity alone, given, "
        "an odd prime's alone, inverting at one moment of two, and the two bi-coupled at the two, inverting at all moments: their products sum to 0, "
        "at the 3, 5, 7, 11 and 13 with the 2")

    # 7 · the set's artboards ahead
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 89]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"orthogonal to both|primes' cone", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: the primes' cone, orthogonal to both, in none")

    # 8 · the drawing's own
    say("placing", "a partner's cone drawn as a right spiral, six numbers to a turn, 0 at its apex and 60 at its rim; the triangle, the rows of "
        "all-parities and the figures: the drawing's own")
    return lines, own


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
