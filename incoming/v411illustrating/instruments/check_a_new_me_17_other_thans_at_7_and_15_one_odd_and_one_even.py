"""v411illustrating · the check of the 86th drawing: a new me 17, other-thans at 7 and at 15, one odd and one even.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_a_new_me_17_other_thans_at_7_and_15_one_odd_and_one_even.py .

A partner's saying of 29 November, 17:35: a bi-coupling's interest co-possibling a new co-me-now-next, the odd and the
even with other-thans at prime 7 and 15 for a new me 17, rigor or slop, and value in improving it. This check opens
Exhibit ONE's living file, its words and its code, as the 85th's check opens it. At a me's now the code has two places
of other-thans: at 7, the parities reaching it parting, a + and a −, its 14 a 0; and at 15, one surfacing parity
other-than its prior's 7. At either the me inverts, its next by 17-next-existing new; at its
prior's parity surfacing it stays. Two universes bi-couple me 1 with me 1, both observing; the pair's me-now is its
all-parity. It says a line apiece of what the 86th drawing draws: is, is-not, found or a placing. The drawing's numbers
are made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_82", os.path.join(HERE, "check_the_other_than_the_other_bi_coupling_one_odd_and_one_even_number.py"))
t82 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t82)
k, c = t82.k, t82.c
UP_TO = 12
THREE = (((5, 4), "one odd and one even"), ((5, 7), "two odd"), ((4, 6), "two even"))


def other_thans(state):
    """A me's now at the code's two places of other-thans: '7', the parities reaching it parting; '15', one surfacing parity other-than its
    prior; 'stay', its prior's parity surfacing; 'none', nothing reaching it."""
    own = dict(state[0])["s"]
    got = [v for _, v in state[1] if v != 0]
    if len(set(got)) == 2:
        return "7"
    if got and got[0] != own:
        return "15"
    return "none" if not got else "stay"


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name

    # 1 · Exhibit ONE's own lines at 7 and at 15, and its names
    ok = said("elif (_15_next_observing > 0) != (_7_now_observing > 0):", src)
    ok &= said("if _15_next_observing != 0 and (_15_next_observing > 0) == (_7_now_observing > 0):", src)
    ok &= said("| `(_15 > 0) != (_7 > 0)`, over 2 |", src) and said("| `_15 != 0 and (_15 > 0) == (_7 > 0)`, over 3 |", src)
    ok &= said("| 7 | **7-now-observing** | observing | 0110 | one | tri-bi-co |", src) and said("| 15 | **15-next-observing** | observing | 1110 | one | tri-bi-co |", src)
    ok &= said("| 17 | **17-next-existing** | existing, a next 1 | 0000 again | one | co-bi-tri |", src)
    say("is" if ok else "is-not", f"Exhibit ONE's own, in {name}: at a me's now its code has the parities reaching it at 7, *(_15_next_observing > 0) "
        "!= (_7_now_observing > 0)*, a + and a − parting to a 0; and its prior at 15, *_15_next_observing != 0 and (_15_next_observing > 0) == "
        "(_7_now_observing > 0)*, its prior staying or one inversion; 7-now-observing and 15-next-observing its two tri names, all-parity observing, and "
        "17-next-existing *existing, a next 1*")

    # 2 · executed: the other-thans are the code's own possibling
    counted, other = 0, 0
    for lo, hi in itertools.combinations(range(1, 9), 2):
        for a in range(1, lo + 1):
            for b in range(1, hi + 1):
                soc, routes = k.at(lo, hi, a, b)
                for _ in range(2 * (lo + hi) + 6):
                    for key, st in soc.items():
                        poss = dict(ns["_1_now_existing"](*st)[0]).get("s", 0)
                        counted += 1
                        other += (other_thans(st) == "stay") != (poss == 0)
                    soc = ns["_17_next_existing"](soc, routes)
    say("is" if other == 0 else "is-not", f"executed at all {counted:,} me-nows of the pairs 1 to 8 from all locations: a me with other-thans at 7 or at 15, "
        "or with nothing reaching it, inverts, its next new; at its prior's parity surfacing it stays, the code's possibling 0")

    # 3 and 4 · at the two: the bi-coupling mes' other-thans, and the new me
    by_pair, others, new = {}, set(), {}
    pair_ok = True
    for lo, hi in itertools.combinations(range(1, UP_TO + 1), 2):
        kd = t82.kind(lo, hi)
        cells = set()
        for a in range(1, lo + 1):
            for b in range(1, hi + 1):
                soc, routes = k.at(lo, hi, a, b)
                r, m = c.the_round(ns, soc, routes)
                for _ in range(m - 1):
                    soc = ns["_17_next_existing"](soc, routes)
                rows = []
                for _ in range(4):
                    ma, mb = other_thans(soc[("A", 1)]), other_thans(soc[("B", 1)])
                    cells.add(tuple(sorted(((("odd " if lo % 2 else "even ") + ma), (("odd " if hi % 2 else "even ") + mb)))))
                    others.update(other_thans(st) for key, st in soc.items() if key[1] != 1)
                    rows.append(math.prod(t82.parities(soc, "A", lo)) * math.prod(t82.parities(soc, "B", hi)))
                    soc = ns["_17_next_existing"](soc, routes)
                inverting = all(rows[t] != rows[t + 1] for t in range(3))
                pair_ok &= inverting if kd == "one odd and one even" else len(set(rows)) == 1
        by_pair[(lo, hi)] = cells
    want = {"one odd and one even": {("even 15", "odd 7")}, "two odd": {("odd 7", "odd 7")}, "two even": {("even 15", "even 15")}}
    ok = all(by_pair[p] == want[t82.kind(*p)] for p in by_pair) and others == {"15"}
    own["by_pair"] = {p: sorted(v)[0] for p, v in by_pair.items()}
    say("is" if ok else "is-not", f"at the two, from all locations of all {len(by_pair)} pairs of 1 to {UP_TO}: at one odd and one even the odd's "
        "bi-coupling me has other-thans at 7 and the even's at 15, at all moments; at two odd both at 7; at two even both at 15; all other mes at 15")
    say("is" if pair_ok else "is-not", "the new me 17: at one odd and one even, one at 7 and one at 15, the pair's all-parity inverts at all moments of "
        "the two, a new me-now a moment; at two odd, both at 7, and at two even, both at 15, the pair's all-parity given, no new me")

    # 5 · the drawing's three pairs, a moment of the two
    pairs = {}
    for (lo, hi), kd in THREE:
        soc, routes = k.at(lo, hi, 1, 1)
        r, m = c.the_round(ns, soc, routes)
        strip = []
        for t in range(1, m + 5):
            if t == m:
                at_two = {"A": (t82.parities(soc, "A", lo), other_thans(soc[("A", 1)]), [v for _, v in soc[("A", 1)][1] if v != 0]),
                          "B": (t82.parities(soc, "B", hi), other_thans(soc[("B", 1)]), [v for _, v in soc[("B", 1)][1] if v != 0])}
            strip.append(math.prod(t82.parities(soc, "A", lo)) * math.prod(t82.parities(soc, "B", hi)))
            soc = ns["_17_next_existing"](soc, routes)
        pairs[(lo, hi)] = (at_two, strip, m)
    own["pairs"] = pairs
    say("is", f"the drawing's pairs, one − at me 1 apiece: the 5 and the 4, the 5 and the 7, and the 4 and the 6, their bi-coupling mes at the two, "
        f"at {c.join([str(pairs[p][2]) for p, _ in THREE])}, and the pair's me-now a moment")

    # 6 · 7 and 15
    say("found", "7 is a prime and 15 is 3 times 5: the two are Exhibit ONE's tri names, all-parity observing, and its code's 7 and 15, a me's two "
        "places of other-thans; a partner's *prime 7 and 15* is said here as the tri names 7 and 15")

    # 7 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 86]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"other-thans at 7|a new me 17", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: other-thans at 7 and at 15, a new me 17, in none")

    # 8 · the drawing's own
    say("placing", "a me's two places of other-thans named by the code's 7 and 15, at 7 the parities reaching it parting and at 15 one surfacing parity other-than "
        "its prior; the two as small figures, the pairs as figures and strips, the pairs of 1 to 12 as a triangle: the drawing's own")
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
