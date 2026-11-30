"""v411illustrating · the check of the 88th drawing: math and logic, away from the origin and bothbothing.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_math_and_logic_away_from_the_origin_and_bothbothing.py .

A partner's saying of 30 November, 05:36, at this session, its last two sentences as said: *math can show away from
origin logic is non existing and same for logic showing non-existing math. bothbothing all-parity is the only method of
same-existing prior now next*; and its asking, to illustrate the logic and math and their co-origins by the co-chaining
sentences of v412pvnp, for more sessions. v412pvnp's co-chain of a partner's sayings has math the
evens and logic the odds, their origins one cell's two cases. This check opens Exhibit ONE's living file and executes
its code as the file has it: its cell alone, universes alone, and two universes bi-coupled me 1 with me 1, both
observing, from all openings, any parity at any me. It says a line apiece of what the 88th drawing draws: is, is-not,
found or a placing. The drawing's numbers are made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import collections, glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_84", os.path.join(HERE, "check_a_spiral_of_me_nows_a_me_one_odd_and_one_even_universe_squeezed_inward.py"))
t84 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t84)
c = t84.c
ALONE = range(1, 13)                      # universes alone, 1 to 12 mes
PAIRED = 10                               # two universes bi-coupled, up to 10 mes together
SHOWN = (((4,), ((1, -1, 1, -1),), False), ((5,), ((1, -1, 1, -1, 1),), False), ((3, 4), ((1, -1, 1), (1, -1, 1, -1)), True))
MOMENTS = 16
parity = lambda st: dict(st[0])["s"]


def universes(sizes, opening, across):
    """Universes of the sizes, a spiral apiece, me i giving along to me i + 1, the last to me 1; with across, their me 1s bi-coupled."""
    soc, routes = {}, {}
    for u, (n, ps) in enumerate(zip(sizes, opening)):
        for i in range(1, n + 1):
            soc[(u, i)] = ([("s", ps[i - 1])], [])
            routes[((u, i), 9)] = (u, i % n + 1)
    if across:
        routes[((0, 1), 10)] = (1, 1)
        routes[((1, 1), 10)] = (0, 1)
    return soc, routes


def at_round(ns, sizes, opening, across):
    """To its round: whether all mes invert, and whether the all-parity inverts, at all moments of the round."""
    soc, routes = universes(sizes, opening, across)
    r, m = c.the_round(ns, soc, routes, cap=100000)
    for _ in range(m - 1):
        soc = ns["_17_next_existing"](soc, routes)
    all_mes, all_parity = True, True
    for _ in range(r):
        nxt = ns["_17_next_existing"](soc, routes)
        all_mes &= all(parity(soc[k]) != parity(nxt[k]) for k in soc)
        all_parity &= math.prod(parity(soc[k]) for k in soc) != math.prod(parity(nxt[k]) for k in soc)
        soc = nxt
    return r, all_mes, all_parity


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name
    cell = ns["_1_now_existing"]
    outcome = lambda prior, got: (dict(cell(prior, got)[0]).get("s", 0), dict(cell(prior, got)[1]).get("s"))

    # 1 · Exhibit ONE's own words
    ok = said("With an odd number the last and the first are alike.", src) and said("Its selves' parities invert one to the next along and across.", src)
    say("is" if ok else "is-not", f"Exhibit ONE's own, in {name}: *Its selves' parities invert one to the next along and across. With an odd number "
        "the last and the first are alike.*")

    # 2 · the origin, one cell's two cases
    logic = all(outcome([("s", p)], []) == (-p, -p) for p in (1, -1))
    maths = outcome([], []) == (0, None) and all(outcome([], [("s", p)]) == (p, p) for p in (1, -1))
    say("is" if logic and maths else "is-not", "the origin, one cell's two cases, executed at Exhibit ONE's cell alone as v412pvnp's co-chain has it: "
        "logic's, a self with a prior and no parity reaching it, its prior's other-than next; math's, a self with no prior, no thing, staying no "
        "thing, and a parity reaching it that parity next, other-than no thing")

    # 3 · away from the origin, alone
    tally = collections.Counter()
    for n in ALONE:
        kind = "an odd alone" if n % 2 else "an even alone"
        for opening in itertools.product((1, -1), repeat=n):
            r, all_mes, all_parity = at_round(ns, (n,), (opening,), False)
            tally[(kind, "openings")] += 1
            tally[(kind, "all mes")] += all_mes
            tally[(kind, "all-parity")] += all_parity
            tally[(kind, "all mes, the openings inverting along")] += all_mes and all(opening[i] != opening[(i + 1) % n] for i in range(n))
    T = lambda *key: tally.get(key, 0)
    odds = ", ".join(str(n) for n in ALONE if n % 2)
    ok = T("an even alone", "all-parity") == 0 == T("an odd alone", "all-parity") == T("an odd alone", "all mes")
    ok &= T("an even alone", "all mes") == T("an even alone", "all mes, the openings inverting along") == len([n for n in ALONE if n % 2 == 0]) * 2
    say("is" if ok else "is-not", f"away from the origin, alone, all openings: an even universe of 2 to {max(ALONE)} mes inverts all its mes at all "
        f"moments of its round at {T('an even alone', 'all mes')} of {T('an even alone', 'openings'):,}, those opening with their parities inverting "
        f"one to the next along, and its all-parity at none; an odd universe of {odds} mes, at none of {T('an odd alone', 'openings'):,} and none")

    # 4 · two universes bi-coupled, all openings
    for a in range(1, PAIRED):
        for b in range(a, PAIRED):
            if a + b > PAIRED:
                continue
            kind = "one odd and one even" if (a + b) % 2 else ("two odd" if a % 2 else "two even")
            for opening in itertools.product((1, -1), repeat=a + b):
                r, all_mes, all_parity = at_round(ns, (a, b), (opening[:a], opening[a:]), True)
                one = len(set(opening)) == 1
                tally[(kind, "openings")] += 1
                tally[(kind, "all mes")] += all_mes
                tally[(kind, "all-parity")] += all_parity
                tally[(kind, "one parity")] += one
                tally[(kind, "both, but one parity")] += all_mes and all_parity and not one
    ok = T("two odd", "all-parity") == 0 == T("two even", "all-parity")
    ok &= T("one odd and one even", "all-parity") == T("one odd and one even", "both, but one parity") == T("one odd and one even", "openings") - T("one odd and one even", "one parity")
    say("is" if ok else "is-not", f"two universes bi-coupled me 1 with me 1, up to {PAIRED} mes, all openings: two even invert all their mes at all moments "
        f"of their round at {T('two even', 'all mes'):,} of {T('two even', 'openings'):,}, two odd at {T('two odd', 'all mes'):,} of {T('two odd', 'openings'):,}, "
        f"and the all-parity at none of either; one odd and one even invert all their mes and their all-parity at all moments at "
        f"{T('one odd and one even', 'all-parity'):,} of {T('one odd and one even', 'openings'):,}, all but the {T('one odd and one even', 'one parity')} openings of one parity")
    own["tally"] = dict(tally)

    # 5 · the one method
    kinds = ("an even alone", "an odd alone", "two even", "two odd", "one odd and one even")
    with_it = [k for k in kinds if T(k, "all-parity")]
    say("found" if with_it == ["one odd and one even"] else "is-not", "the only method: of universes alone and two bi-coupled, executed from all "
        "openings, the all-parity is prior and next at one parity, now its other-than, at all moments, at one odd and one even bi-coupled alone, "
        "bothbothing; away from the origin, math alone shows no all-parity inverting, logic alone no mes all inverting")

    # 6 · the drawing's figures, and the number of other-thans at the two
    figs, other_ok = [], True
    for sizes, opening, across in SHOWN:
        soc, routes = universes(sizes, opening, across)
        r, m = c.the_round(ns, soc, routes, cap=100000)
        grid, stays, ap, minus = [], [], [], []
        for t_ in range(1, MOMENTS + 1):
            nxt = ns["_17_next_existing"](soc, routes)
            grid.append([[parity(soc[(u, i)]) for i in range(1, n + 1)] for u, n in enumerate(sizes)])
            stays.append([[parity(soc[(u, i)]) == parity(nxt[(u, i)]) for i in range(1, n + 1)] for u, n in enumerate(sizes)])
            ap.append(math.prod(parity(soc[k]) for k in soc))
            minus.append(sum(parity(soc[k]) < 0 for k in soc))
            other_ok &= ap[-1] == (-1) ** minus[-1]
            soc = nxt
        figs.append((sizes, opening, across, r, m, grid, stays, ap, minus))
    own["figs"] = figs
    pair = figs[2]
    at_two = pair[8][pair[4] - 1:]
    other_ok &= all((at_two[t] + at_two[t + 1]) % 2 == 1 for t in range(len(at_two) - 1))
    say("found" if other_ok else "is-not", f"drawn: the 4 alone, its all-parity given; the 5 alone, a like pair staying on, its all-parity inverting at one "
        f"moment of two; the 3 and the 4 bi-coupled, from {pair[4]} all mes inverting. The all-parity is −1 raised to the number of −, its other-thans, "
        "e^(iπn): at the two of the 3 and the 4 that number is odd and even at moments in turn, the all-parity inverting")

    # 7 · the set's artboards ahead
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 88]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"math and logic|logic and math", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: math and logic, in none")

    # 8 · the drawing's own
    say("placing", "math the evens and logic the odds, a partner's naming at v412pvnp, put on even and odd universes of Exhibit ONE's code; the "
        "grids, the cells and the table as figures: the drawing's own")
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
