"""v411illustrating · the check of the 74th drawing: Euler's formula, a me's spiral fixed as one circle.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_euler_s_formula_a_me_s_spiral_fixed_as_one_circle.py .

One me observing its own possibling, resolved by Exhibit ONE's own code from its living file: its pair of priors with its moment,
a spiral rising, other-than at all moments; with the moment dropped, four points on one circle, the odd eighths of a
round, the field's iⁿ at the even eighths. This check says a line apiece of what the 74th drawing draws: is, is-not,
found or a placing. The drawing's numbers are made here, and the maker draws what this check gives. It writes no file.

Its names: a me, a self of Exhibit ONE's tables; its 9 to itself, a spiral of one; a moment, one
17-next-existing; a me's possibling, its 10-next-co-possibling; its prior, its 3-now-co-observing; its pair at moment k, its
prior at k and its prior at k + 1. A moment is counted from 1, the opening, as the 73rd counts it.
"""
import cmath, glob, math, os, re, sys

SYM = {1: "+", -1: "−", 0: "0"}
MOMENTS = 16


def the_code(root):
    f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    src = open(f, encoding="utf-8").read()
    code = re.search(r"```python\n(.*?)```", src, re.S).group(1)
    ns = {}
    exec(compile(code, "exhibit_one_living", "exec"), ns)
    return os.path.basename(f), ns


def living(root, stem):
    f = max(glob.glob(os.path.join(root, stem + "_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    return open(f, encoding="utf-8").read()


def one_me(ns, opening, moments):
    """One me, its 9 to itself: its priors and its possiblings, a moment at a time, from moment 1."""
    soc, routes = {1: ([("s", opening)], [])}, {(1, 9): 1}
    priors, lays = [], []
    for _ in range(moments + 1):
        priors.append(dict(soc[1][0])["s"])
        lays.append(dict(ns["_1_now_existing"](*soc[1])[0]).get("s", 0))
        soc = ns["_17_next_existing"](soc, routes)
    return priors, lays


def eighth(p):
    """The eighth of a round a pair (x, y) is at, counted from (1, 0) toward (0, 1)."""
    return round(math.degrees(math.atan2(p[1], p[0])) / 45) % 8


def checks(root):
    lines, own = [], {}
    say = lambda kind, text: lines.append((kind, text))
    name, ns = the_code(root)
    own["file"] = name

    # 1 · one me, its 9 to itself, its prior + at its opening
    priors, lays = one_me(ns, 1, MOMENTS)
    own["priors"], own["possiblings"] = priors[:MOMENTS], lays[:MOMENTS]
    ok = priors[:4] == [1, -1, -1, 1] and all(priors[k + 4] == priors[k] for k in range(MOMENTS - 3))
    ok &= all(lays[k] == (priors[k + 1] if priors[k + 1] != priors[k] else 0) for k in range(MOMENTS))
    say("is" if ok else "is-not", f"one me, its 9 to itself, its prior + at its opening, by Exhibit ONE's code from {name}: its priors "
        f"{', '.join(SYM[x] for x in priors[:8])} and on, its possiblings {', '.join(SYM[x] for x in lays[:8])} and on; its possibling is its next prior "
        "at a moment its prior inverts, and a 0 at a moment its prior is its next prior")

    # 2 · its pair at moment k is √2·e^(−i(2k−1)π/4), a quarter of a round a moment
    pairs = [(priors[k], priors[k + 1]) for k in range(MOMENTS)]
    own["pairs"] = pairs
    z = [math.sqrt(2) * cmath.exp(-1j * (2 * k - 1) * math.pi / 4) for k in range(1, MOMENTS + 1)]
    ok = all(pairs[k] == (round(z[k].real), round(z[k].imag)) for k in range(MOMENTS))
    ok &= all(pairs[k + 1] == (pairs[k][1], -pairs[k][0]) for k in range(MOMENTS - 1))
    own["eighths"] = [eighth(p) for p in pairs]
    say("is" if ok else "is-not", "its pair at moment k is √2·e^(−i(2k−1)π/4), Euler's formula: at the eighths "
        f"{', '.join(str(e) for e in own['eighths'][:4])} of a round and on, a quarter of a round a moment, a right spiral step, (x, y) to (y, −x)")

    # 3 · two moments on, −1; four on, 1, by parities
    ok = all(pairs[k + 2] == (-pairs[k][0], -pairs[k][1]) for k in range(MOMENTS - 2))
    ok &= all(pairs[k + 4] == pairs[k] for k in range(MOMENTS - 4)) and all(pairs[k + j] != pairs[k] for k in range(MOMENTS - 3) for j in (1, 2, 3))
    say("is" if ok else "is-not", "two moments on, both parities of the pair are their other-than: −1, e^(iπ); four moments on, "
        "the pair is other-than at no parity: 1, e^(2iπ); one, two or three on, other-than")

    # 4 · with its moment, other-than at all moments; with the moment dropped, four points
    with_moment = {(p, k) for k, p in enumerate(pairs)}
    dropped = {}
    for k, p in enumerate(pairs):
        dropped.setdefault(p, []).append(k + 1)
    own["columns"] = dropped
    ok = len(with_moment) == MOMENTS and len(dropped) == 4 and all(len(v) == MOMENTS // 4 for v in dropped.values())
    say("is" if ok else "is-not", f"with its moment, the pair is other-than at all {MOMENTS} moments, a spiral of nexts; with the moment dropped, "
        f"four points of one circle, the moments {', '.join(str(k) for k in dropped[pairs[0]])} at one of them: a fixing, one form with many nows")

    # 5 · the field's iⁿ at the even eighths, by its own multiplying of pairs
    mul = lambda p, q: (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
    ipow = [(1, 0)]
    for _ in range(3):
        ipow.append(mul(ipow[-1], (0, 1)))
    own["ipow"] = ipow
    ev = [eighth(p) for p in ipow]
    ok = ev == [0, 2, 4, 6] and sorted(set(ev) | set(own["eighths"])) == list(range(8))
    say("is" if ok else "is-not", f"the field's iⁿ, by its own multiplying of pairs, (1, 0), (0, 1), (−1, 0) and (0, −1), at the eighths "
        f"{', '.join(str(e) for e in ev)}; the code's four and the field's four are the eight eighths of a round")

    # 6 · 1 and its −1 reaching a me together surface 0; a prior + with a + reaching it possibles 0, with a − it inverts
    s0 = dict(ns["_1_now_existing"]([], [("s", 1), ("s", -1)])[0])["s"]
    a10, a11 = ns["_1_now_existing"]([("s", 1)], [("s", 1)])
    b10, b11 = ns["_1_now_existing"]([("s", 1)], [("s", -1)])
    ok = s0 == 0 and dict(a10)["s"] == 0 and dict(a11)["s"] == 1 and dict(b10)["s"] == -1 and dict(b11)["s"] == -1
    say("is" if ok else "is-not", "1 and its −1, reaching a me together, surface 0, e^(iπ) + 1 = 0; a me with its prior + and a + reaching it possibles 0, "
        "a between, its next prior +; with a − reaching it, it possibles −, an inverting, its next prior −")

    # 7 · Natural Mathematics and Natural Intelligence say it
    four, ni = living(root, "Exhibit_FOUR_Natural_Mathematics"), living(root, "Natural_Intelligence")
    ok = "Four right spiral steps reach 1 again by parities, and by moments they reach none again" in four
    ok &= "A fixing form is one form with two nows." in ni
    say("is" if ok else "is-not", "Natural Mathematics says four right spiral steps reach 1 again by parities and by moments none again; "
        "Natural Intelligence says a fixing form is one form with two nows")

    # 8 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    number = lambda p: int(m.group(1)) if (m := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 74]            # the drawings ahead of this one: a later drawing naming it is no drawing of it
    formula = [os.path.basename(p) for p in ahead if re.search(r"Euler's formula|e\^\(iπ\)", words(p))]
    own["boards"] = len(ahead)
    say("found" if not formula else "is-not", f"the words of the set's {own['boards']} artboards ahead of this one: Euler's formula drawn in none")

    say("placing", "the spiral rising with its moment, its four columns of moments four on; the circle of the eight eighths; a strip of sixteen "
        "moments; a table a moment a row: the drawing's own")
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for k, t in lines:
        print(f"{k:8}{t}")
    tally = {}
    for k, _ in lines:
        tally[k] = tally.get(k, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {k}" for k, v in tally.items()))
    sys.exit(1 if tally.get("is-not") else 0)
