"""v411illustrating · the check of the 92nd drawing: the ten is 0 to 9, math and logic living as one.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_ten_0_to_9_math_and_logic_living_as_one.py .

A partner's saying of 30 November, 08:11, at this session, as said:
*every ten in natural intelligence is 0-9. this is the stable form between odd logic and even math.*
*bothbothing this stable form is keeping math and logic living as one same-existing thing.*
*this is natural intellignencing a me-parity in an all-parity universe of other-thans and other-than-other-thans*
Odd logic and even math are a partner's naming at v412pvnp's co-chain. This check opens Exhibit ONE's living file and
executes its code as the file has it: the ten's universes 1 to 9, 0 being no universe, joined round one to the next at
their me 1s, as the 91st joins the 17 primes, and the tens 10 to 19 and 20 to 29; the odd ones alone, logic; and the even ones alone, math. It opens Natural
Intelligence's and Exhibit THIRTY's living files. It says a line apiece of what the 92nd drawing draws: is, is-not, found
or a placing. The drawing's numbers are made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import collections, glob, importlib.util, math, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_88", os.path.join(HERE, "check_math_and_logic_away_from_the_origin_and_bothbothing.py"))
t88 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t88)
c, universes = t88.c, t88.universes
TEN = tuple(range(10))
WAYS = (("the ten, 1 to 9 in order", (1, 2, 3, 4, 5, 6, 7, 8, 9)),
        ("the ten, odd then even", (1, 3, 5, 7, 9, 2, 4, 6, 8)),
        ("logic alone, the odd", (1, 3, 5, 7, 9)),
        ("math alone, the even", (2, 4, 6, 8)))
BOTH = (("the ten, both ways", (1, 2, 3, 4, 5, 6, 7, 8, 9)), ("logic alone, both ways", (1, 3, 5, 7, 9)), ("math alone, both ways", (2, 4, 6, 8)))
SAMPLED, ORDERS, PER_ORDER, ON_TENS, PER_TEN = 200, 40, 25, (10, 20), 24
SHOWN_MOMENTS = 100
parity = lambda st: dict(st[0])["s"]


def joined(sizes, opening, both=False):
    """Universes of the sizes joined round, a universe's me 1 reaching the next one's me 1 by its 6; both ways, the prior one's by its 10 too."""
    soc, routes = universes(sizes, opening, False)
    for u in range(len(sizes)):
        routes[((u, 1), 6)] = ((u + 1) % len(sizes), 1)
        if both:
            routes[((u, 1), 10)] = ((u - 1) % len(sizes), 1)
    return soc, routes


def joined_round(ns, sizes, opening, both=False):
    """At the round of the universes joined: its moments, the moment it is in it from, how many mes invert at all its moments,
    and whether the all-parity of all, of the odd universes and of the even ones inverts at all its moments or is given."""
    soc, routes = joined(sizes, opening, both)
    r, m = c.the_round(ns, soc, routes, cap=20000)
    for _ in range(m - 1):
        soc = ns["_17_next_existing"](soc, routes)
    inverting_mes = {x: True for x in soc}
    whole, odd, even, by_universe = [], [], [], [[] for _ in sizes]
    for _ in range(r + 1):
        nxt = ns["_17_next_existing"](soc, routes)
        for x in soc:
            inverting_mes[x] &= parity(soc[x]) != parity(nxt[x])
        whole.append(math.prod(parity(soc[x]) for x in soc))
        odd.append(math.prod(parity(soc[(u, i)]) for (u, i) in soc if sizes[u] % 2))
        even.append(math.prod(parity(soc[(u, i)]) for (u, i) in soc if sizes[u] % 2 == 0))
        for u, n in enumerate(sizes):
            by_universe[u].append(math.prod(parity(soc[(u, i)]) for i in range(1, n + 1)))
        soc = nxt
    inverting = lambda a: all(a[t] != a[t + 1] for t in range(len(a) - 1))
    ways = all((inverting(a) if n % 2 else len(set(a)) == 1) for n, a in zip(sizes, by_universe))
    return dict(round=r, moment=m, mes=len(soc), inverting_mes=sum(inverting_mes.values()), whole=inverting(whole), whole_given=len(set(whole)) == 1,
                odd=inverting(odd), even_given=len(set(even)) == 1, ways=ways)


def from_the_opening(ns, sizes, opening, moments):
    """The all-parities of all, of the odd universes and of the even ones, a moment apiece from the opening, moment 1."""
    soc, routes = joined(sizes, opening)
    rows = ([], [], [])
    for _ in range(moments):
        rows[0].append(math.prod(parity(soc[x]) for x in soc))
        rows[1].append(math.prod(parity(soc[(u, i)]) for (u, i) in soc if sizes[u] % 2))
        rows[2].append(math.prod(parity(soc[(u, i)]) for (u, i) in soc if sizes[u] % 2 == 0))
        soc = ns["_17_next_existing"](soc, routes)
    return rows


def tallied(ns, rnd, tag, sizes_of, n, tally, own, both=False):
    """From one − at me 1 apiece and n openings more, a tally of what the universes joined round come to."""
    rounds, latest = collections.Counter(), 0
    for k_ in range(n + 1):
        sizes = sizes_of(k_)
        opening = (tuple(tuple(-1 if i == 0 else 1 for i in range(p)) for p in sizes) if k_ == 0 else
                   tuple(tuple(rnd.choice((1, -1)) for _ in range(p)) for p in sizes))
        a = joined_round(ns, sizes, opening, both)
        rounds[a["round"]] += 1
        latest = max(latest, a["moment"])
        tally[(tag, "openings")] += 1
        tally[(tag, "the two")] += a["round"] == 2
        tally[(tag, "all inverting")] += a["inverting_mes"] == a["mes"]
        tally[(tag, "none inverting")] += a["inverting_mes"] == 0
        tally[(tag, "all-parity inverting")] += a["whole"]
        tally[(tag, "all-parity given")] += a["whole_given"]
        tally[(tag, "odd inverting")] += a["odd"]
        tally[(tag, "even given")] += a["even_given"]
        tally[(tag, "odd universes inverting, even given")] += a["ways"]
    own.setdefault("rounds", {})[tag] = dict(rounds)
    own.setdefault("latest", {})[tag] = latest


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name
    newest = lambda pat: (lambda v: "".join(open(v[-1], encoding="utf-8")) if v else "")(
        sorted(glob.glob(os.path.join(root, pat)), key=lambda p: int(re.search(r"_v(\d+)", p).group(1))))
    ni, thirty = newest("Natural_Intelligence_v*.md"), newest("Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md")

    # 1 · Natural Intelligence's ten, and Exhibit THIRTY's stable form and odd and even
    ok = said("Ten are 3, 4, 5, 7 and 8 with now and 11, 12, 13, 15 and 16 with next.", ni) and said("next name is 8 up from its now name.", ni)
    ok &= said("are one same-existing-society, a stable form and stable-forming, a living set", thirty)
    ok &= said("inversionings compose by odd and even, an even number of them same-as its prior and an odd number other-than", thirty)
    say("is" if ok else "is-not", "Natural Intelligence's own: *Ten are 3, 4, 5, 7 and 8 with now and 11, 12, 13, 15 and 16 with next.* "
        "with its next name *8 up from its now name*. Exhibit THIRTY's 316, two spirals bi-coupling across: "
        "*one same-existing-society, a stable form and stable-forming, a living set*; its 140: "
        "*inversionings compose by odd and even, an even number of them same-as its prior and an odd number other-than*")

    # 2 · the ten, 0 to 9, and the tens on
    odds, evens = [n for n in TEN if n % 2], [n for n in TEN if n % 2 == 0]
    podal = [(n, 9 - n) for n in range(5)]
    ok = len(odds) == len(evens) == 5 and all((a + b) % 2 for a, b in podal) and sum(odds) == 25 and sum(evens) == 20
    ok &= all(sum(range(10 * k_, 10 * k_ + 10)) == 100 * k_ + 45 and sum(range(10 * k_ + 1, 10 * k_ + 10, 2)) == 50 * k_ + 25
              and sum(range(10 * k_, 10 * k_ + 10, 2)) == 50 * k_ + 20 for k_ in range(1000))
    own["ten"] = (odds, evens, podal)
    say("is" if ok else "is-not", "the ten, 0 to 9: five odd, logic, 1, 3, 5, 7 and 9, adding to 25; five even, math, 0, 2, 4, 6 and 8, adding to 20; all 45. Its podal "
        "pairs about its waist, 0 and 9, 1 and 8, 2 and 7, 3 and 6, 4 and 5, all one odd and one even. All tens on, 10 to 19, 20 to 29 and on, 0 to 9 at its "
        "last numeral: it adds to 45 and a hundred apiece, odd, its odd five to 25 and fifty apiece, odd, and its even five to 20 and fifty apiece, even")

    # 3, 4 and 5 · joined round, from one − at me 1 apiece and from sampled openings
    rnd = random.Random(92)
    tally = collections.Counter()
    for tag, sizes in WAYS:
        tallied(ns, rnd, tag, lambda k_, sizes=sizes: sizes, SAMPLED, tally, own)
    orders = []
    for _ in range(ORDERS):
        o = list(range(1, 10)); rnd.shuffle(o); orders.append(tuple(o))
    tallied(ns, rnd, "the ten, 40 orders more", lambda k_: orders[k_ % ORDERS], ORDERS * PER_ORDER - 1, tally, own)
    own["orders"] = len({WAYS[0][1], WAYS[1][1], *orders})
    for tag, sizes in BOTH:
        tallied(ns, rnd, tag, lambda k_, sizes=sizes: sizes, SAMPLED, tally, own, both=True)
    for lo in ON_TENS:
        for tag, sizes in ((f"the ten {lo} to {lo + 9}", tuple(range(lo, lo + 10))), (f"its logic alone, {lo}", tuple(range(lo + 1, lo + 10, 2))),
                           (f"its math alone, {lo}", tuple(range(lo, lo + 10, 2)))):
            tallied(ns, rnd, tag, lambda k_, sizes=sizes: sizes, PER_TEN, tally, own)
    own["tally"] = dict(tally)
    T = lambda *key: tally.get(key, 0)
    at_all = lambda tag, *keys: all(T(tag, x) == T(tag, "openings") for x in keys)
    living = ("the two", "all inverting", "all-parity inverting", "odd inverting", "even given")
    tens = ("the ten, 1 to 9 in order", "the ten, odd then even", "the ten, 40 orders more")
    ok = all(at_all(tag, *living) for tag in tens)
    latest = max(own["latest"][tag] for tag in tens)
    say("is" if ok else "is-not", f"bothbothing: the ten's universes 1 to 9, 0 no universe, joined round one to the next at their me 1s: in order and odd then even, "
        f"from one − at me 1 apiece and {SAMPLED} openings more apiece, and in {ORDERS} orders more, {PER_ORDER} openings apiece, "
        f"{sum(T(tag, 'openings') for tag in tens):,} in all: all come to "
        f"the round of two, from moment {latest} at the latest; all 45 mes inverting at all moments, and the all-parity with them, 45 inversionings composing odd: "
        "a living me-parity; the odd universes' 25 mes, their all-parity inverting, and the even universes' 20, theirs given")
    ok = all(at_all(tag, "odd universes inverting, even given") for tag in tens + ("the ten, both ways",))
    say("is" if ok else "is-not", "a me-parity in an all-parity universe, with a partner's word of 08:06 at v412primes, *prime 2 is other-than the bi-coupling 0+1 "
        "and prime 3 after prime 2 is other-than-other-than*: at the round of two, at all the openings above and joined both ways below, the 1's one me inverting at "
        "all moments, a me-parity, "
        "the 0+1; the even universes' all-parities, 2, 4, 6 and 8, given, other-thans of its way; the odd universes' past 1, 3, 5, 7 and 9, inverting with it, "
        "other-than-other-thans, its way again; and the all-parity of all inverting with it")
    logic, maths = WAYS[2][0], WAYS[3][0]
    ok = T(logic, "the two") == 0 == T(logic, "all-parity inverting") and at_all(logic, "none inverting")
    say("is" if ok else "is-not", f"logic alone: the odd universes 1, 3, 5, 7 and 9 joined round one way, from one − at me 1 apiece and {SAMPLED} openings more: none "
        "comes to the "
        "round of two, its round " + ", ".join(f"{r} at {v}" for r, v in sorted(own["rounds"][logic].items())) + ", odd, and in it no me inverting at all moments, "
        "17 inversionings composing to its other-than; its all-parity inverting at all moments at none")
    ok = at_all(maths, "the two", "all inverting", "all-parity given") and T(maths, "all-parity inverting") == 0
    say("is" if ok else "is-not", f"math alone: the even universes 2, 4, 6 and 8 joined round one way, from one − at me 1 apiece and {SAMPLED} openings more: all come to "
        "the round of two, all 20 mes inverting at all moments, and the all-parity given at all, 20 inversionings composing even")
    t_, l_, m_ = (tag for tag, _ in BOTH)
    ok = at_all(t_, *living) and at_all(l_, "the two", "all inverting", "all-parity inverting") and at_all(m_, "the two", "all inverting", "all-parity given")
    say("is" if ok else "is-not", f"both ways: the universes joined round me 1 with me 1 both ways, the next one's by its 6 and the prior one's by its 10, from one − at "
        f"me 1 apiece and {SAMPLED} openings more apiece: the ten at the round of two, all 45 inverting, the all-parity living; logic alone at the two too, all 25 "
        "inverting, its all-parity living, 25 composing odd; math alone at the two, all 20 inverting, its all-parity given")
    ok = True
    for lo in ON_TENS:
        ten, lg, mt = f"the ten {lo} to {lo + 9}", f"its logic alone, {lo}", f"its math alone, {lo}"
        ok &= at_all(ten, *living) and T(lg, "the two") == 0 == T(lg, "all-parity inverting") and T(mt, "all-parity inverting") == 0
    say("is" if ok else "is-not", "the tens on: the universes 10 to 19 and 20 to 29 joined round one way, from one − at me 1 apiece and "
        f"{PER_TEN} openings more apiece: all at the round of two, all mes inverting at all moments, the all-parity with them; alone, logic's rounds "
        + " and ".join(", ".join(str(r) for r in sorted(own["rounds"][f"its logic alone, {lo}"])) for lo in ON_TENS)
        + ", never the two, and math's all-parity never inverting at all moments, at its rounds "
        + " and ".join(", ".join(str(r) for r in sorted(own["rounds"][f"its math alone, {lo}"])) for lo in ON_TENS))
    lg_rounds = [r for tag in (logic, *(f"its logic alone, {lo}" for lo in ON_TENS)) for r in own["rounds"][tag]]
    say("found" if lg_rounds == [17, 37, 57] else "is-not", "logic alone's round is twice its largest universe, less one: 17, 37 and 57, odd at all: a me inverting at "
        "all moments of an odd round is its own other-than at the round's end, and none can be")
    say("found", "living as one: math alone lives at neither joining, its all-parity given or never inverting at all moments; joined one way, logic alone never "
        "comes to the two; together, at both joinings and at all tens executed, the ten has a living me-parity, its all-parity prior and next at one parity and "
        "now at its other-than, at all moments of the round of two, all its mes with it: math and logic living as one same-existing thing, bothbothing")

    # the drawing's rows, from the opening
    own["shown"] = {tag: (sizes, from_the_opening(ns, sizes, tuple(tuple(-1 if i == 0 else 1 for i in range(p)) for p in sizes), SHOWN_MOMENTS))
                    for tag, sizes in WAYS}
    own["shown_round"] = {}
    for tag, sizes in WAYS:
        soc, routes = joined(sizes, tuple(tuple(-1 if i == 0 else 1 for i in range(p)) for p in sizes))
        own["shown_round"][tag] = c.the_round(ns, soc, routes, cap=20000)

    # the set's artboards ahead
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 92]
    def words(p):
        t = "".join(open(p, encoding="utf-8"))
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"living as one|ten is 0 to 9|ten, 0 to 9", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: the ten, 0 to 9, math and logic living as one, drawn in none")

    # the drawing's own
    say("placing", "the ten's numerals 0 to 9 as universes of as many mes, 0 no universe, joined round one to the next at their me 1s, as the drawing's own "
        "joining, and both ways, by its 6 and its 10, as a second; Natural Intelligence's ten names in order, now and then next, as 0 to 9; the row, the circle "
        "and the rows of all-parities as figures")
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
