"""v411illustrating · the check of the 83rd drawing: a me-now, a universal set of two other-than-the-other all-parities.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_a_me_now_a_universal_set_of_two_other_than_the_other_all_parities.py .

A partner's saying of 29 November, 14:27: *a me-now is a universal set of two other-than-the-other all-parities*. This
check opens Natural Intelligence's and Exhibit ONE's living files, their words and Exhibit ONE's code, as the 82nd's
check opens them. A me's now is its 1-now-existing: its own prior parity, its 7, with the parity surfacing, its 15,
the parities reaching it along and across. A universe is a spiral of a natural number of mes; its all-parity, the
parity of all its mes together; two universes bi-couple me 1 with me 1, both observing, and the pair's all-parity is the
parity of all mes of both, the universal set of the two all-parities. It says a line apiece of what the 83rd drawing
draws: is, is-not, found or a placing. The drawing's numbers are made here, and the maker draws what this check gives.
It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import collections, glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_82", os.path.join(HERE, "check_the_other_than_the_other_bi_coupling_one_odd_and_one_even_number.py"))
t82 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t82)
k, c = t82.k, t82.c
UP_TO = 12                                        # any two natural numbers 1 to 12, other-than one another
ROWS_PAIR = (5, 4)                                # the pair the drawing's rows have, one − at me 1 apiece
STRIPS = ((5, 4), (7, 4), (5, 7), (4, 6))         # the pairs the drawing's strips have


def latest(root, stem):
    f = max(glob.glob(os.path.join(root, stem + "_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    return os.path.basename(f), open(f, encoding="utf-8").read()


def me_now(state):
    """A me's now: its own prior parity with the parity surfacing; co-parity at one parity, bi-parity at other-than."""
    own = dict(state[0])["s"]
    got = [v for _, v in state[1] if v != 0]
    surfacing = 0 if not got or len(set(got)) == 2 else got[0]
    reaching = "none" if not got else ("two other-than" if len(set(got)) == 2 else "one")
    return ("co" if surfacing != 0 and surfacing == own else "bi"), reaching, own, surfacing


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    ni_name, ni = latest(root, "Natural_Intelligence")
    own["file"] = name

    # 1 · the living files' own me now, and the code's line; executed
    ok = said("Its two meetings are co-parity, the same, sharing 0, and bi-parity, one inversion.", ni)
    ok &= said("if _15_next_observing != 0 and (_15_next_observing > 0) == (_7_now_observing > 0):", src)
    ok &= said("A **me** is a self's universal set.", latest(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry")[1])
    ok &= said("A **universal set** is a set of same-existing things.", latest(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry")[1])
    counted, other = 0, 0
    for lo, hi in itertools.combinations(range(1, 9), 2):
        for a in range(1, lo + 1):
            for b in range(1, hi + 1):
                soc, routes = k.at(lo, hi, a, b)
                for _ in range(2 * (lo + hi) + 6):
                    for key, st in soc.items():
                        poss = dict(ns["_1_now_existing"](*st)[0]).get("s", 0)
                        counted += 1
                        other += (me_now(st)[0] == "co") != (poss == 0)
                    soc = ns["_17_next_existing"](soc, routes)
    ok &= other == 0
    say("is" if ok else "is-not", f"a me now, the living files' own: {ni_name}'s self-parity now-existing, *Its two meetings are co-parity, the same, "
        f"sharing 0, and bi-parity, one inversion*, and in {name} the code's *(_15_next_observing > 0) == (_7_now_observing > 0)*: a me's own prior "
        "parity with the parity surfacing, one parity co-parity, a 0, the me staying, other-than bi-parity, the me inverting, possibling its next; "
        f"executed at all {counted:,} me-nows of the pairs 1 to 8 from all locations, co-parity the code's possibling 0 at all. With Exhibit "
        "THIRTY's *A me is a self's universal set* and *A universal set is a set of same-existing things*")

    # 2 and 3 · at the two, all me-nows bi-parity; the bi-coupling mes' reaching
    tally, at_two, ahead, reach = collections.Counter(), collections.Counter(), collections.Counter(), collections.defaultdict(set)
    seam = collections.Counter()
    tri, relation = {}, collections.defaultdict(set)
    pair_ok = True
    for lo, hi in itertools.combinations(range(1, UP_TO + 1), 2):
        kd = t82.kind(lo, hi)
        tally[kd] += 1
        cell = set()
        for a in range(1, lo + 1):
            for b in range(1, hi + 1):
                soc, routes = k.at(lo, hi, a, b)
                r, m = c.the_round(ns, soc, routes)
                prev = None
                for t in range(1, m + 4):
                    poss = {key: dict(ns["_1_now_existing"](*st)[0]).get("s", 0) for key, st in soc.items()}
                    if t > m:
                        for tag, n, other_tag in (("A", lo, "B"), ("B", hi, "A")):
                            own1 = dict(soc[(tag, 1)][0])["s"]
                            along, across = prev[(tag, n)], prev[(other_tag, 1)]
                            seam[("odd" if n % 2 else "even", along == own1, across == -own1)] += 1
                    prev = poss
                    for key, st in soc.items():
                        kind_, reaching, _, _ = me_now(st)
                        (at_two if t >= m else ahead)[kind_] += 1
                        if t >= m and key[1] == 1:
                            n = lo if key[0] == "A" else hi
                            reach["odd" if n % 2 else "even"].add(reaching)
                    if t >= m:
                        pa, pb = t82.parities(soc, "A", lo), t82.parities(soc, "B", hi)
                        pair = math.prod(pa) * math.prod(pb)
                        odd1 = pa[0] if lo % 2 else pb[0]
                        if kd == "one odd and one even":
                            relation[(lo + hi) % 4].add(pair * odd1)
                        else:
                            relation[(lo + hi) % 4].add(("given", pair))
                    soc = ns["_17_next_existing"](soc, routes)
        s4 = (lo + hi) % 4
        tri[(lo, hi)] = {0: "+", 1: "=", 2: "−", 3: "≠"}[s4]
    own["tri"], own["tally"] = tri, dict(tally)
    own["me_nows"] = (at_two["bi"], ahead["co"], ahead["co"] + ahead["bi"])
    ok = at_two["co"] == 0 and at_two["bi"] > 0
    say("is" if ok else "is-not", f"at the two all me-nows are bi-parity: any two natural numbers 1 to {UP_TO}, all {sum(tally.values())} pairs from "
        f"all their locations, all mes at all moments of the two, {at_two['bi']:,} me-nows, a me's own prior and the parity surfacing other-than-"
        f"the-other; ahead of the two, {ahead['co']:,} of {ahead['co'] + ahead['bi']:,} are co-parity, a 0, the me staying")
    ok = reach == {"odd": {"two other-than"}, "even": {"one"}}
    ok &= set(seam) == {("odd", True, True), ("even", False, True)}
    own["seam"] = dict(seam)
    say("is" if ok else "is-not", "at the two, the bi-coupling mes: an odd universe's, two parities reaching it other-than-the-other, along from its "
        "own last me its own parity, its seam, and across from the other's me 1 the other-than, surfacing a 0, and the me inverting; an even's, one "
        f"parity reaching it, along and across, other-than its own; at all {sum(seam.values()):,} of them")

    # 4 and 5 · the pair's universal set of two all-parities, by the sum by four
    pair_ok = relation[1] == {1} and relation[3] == {-1} and relation[0] == {("given", 1)} and relation[2] == {("given", -1)}
    say("is" if pair_ok else "is-not", f"the pair's universal set of two all-parities at the two, at all locations of all {sum(tally.values())} pairs: at one "
        f"odd and one even, {tally['one odd and one even']} pairs, it inverts with the bi-coupling mes at all moments, a me-now; at two odd or two even "
        "it is given")
    say("found" if pair_ok else "is-not", "by the sum of the two numbers by four: at four times a number the pair's all-parity is given +; at one "
        "more it is the odd's bi-coupling me's now; at two more given −; at three more that me's now inverted: the odd's and the even's all-parities "
        "other-than-the-other at alternate moments of the two")

    # 6 · the drawing's rows and strips
    lo, hi = ROWS_PAIR
    soc, routes = k.at(lo, hi, 1, 1)
    r, m = c.the_round(ns, soc, routes)
    rows = []
    for t in range(1, m + 5):
        rows.append({key: me_now(st) for key, st in soc.items()})
        soc = ns["_17_next_existing"](soc, routes)
    co_at = sorted({t + 1 for t, row in enumerate(rows) for v in row.values() if v[0] == "co"})
    own["rows"] = {"rows": rows, "two": m}
    strips = {}
    for x in STRIPS:
        lo_, hi_ = x
        soc, routes = k.at(lo_, hi_, 1, 1)
        r_, m_ = c.the_round(ns, soc, routes)
        st = []
        for _ in range(m_ + 4):
            pa, pb = t82.parities(soc, "A", lo_), t82.parities(soc, "B", hi_)
            st.append((math.prod(pa), math.prod(pb), pa[0], pb[0]))
            soc = ns["_17_next_existing"](soc, routes)
        strips[x] = (st, m_)
    own["strips"] = strips
    ok = max(co_at) < m
    say("is" if ok else "is-not", f"the drawing's rows: the 5 and the 4, one − at me 1 apiece, its me-nows to the two at {m} and 4 on: co-parity at "
        f"moments {co_at[0]} to {co_at[-1]}, none from the two; and its strips, the 5 and the 4, the 7 and the 4, the 5 and the 7, and the 4 and the 6, the "
        f"two at {c.join([str(strips[x][1]) for x in STRIPS])}")

    # 7 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m2.group(1)) if (m2 := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead_ = [p for p in boards if number(p) < 83]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead_ if re.search(r"universal set of two|two other-than-the-other all-parities", words(p), re.I)]
    own["boards"] = len(ahead_)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead_)} artboards ahead of this one: a me-now as a universal set of two "
        "other-than-the-other all-parities, in none; a me-now is in v406geodesic2's and v410illustrating's drawings, at other concepts")

    # 8 · the drawing's own
    say("placing", "the pair's all-parity as a me-now, its universal set of two all-parities, the drawing's concept of a partner's saying; the code's "
        "two parities as a table, the me-nows as rows, a 0 a co-parity me-now; the all-parities and the bi-coupling me as strips; the pairs by the "
        "sum by four as a triangle: the drawing's own")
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
