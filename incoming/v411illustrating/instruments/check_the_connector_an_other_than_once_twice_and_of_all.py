"""v411illustrating · the check of the 90th drawing: the connector, an other-than once, twice and of all.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_connector_an_other_than_once_twice_and_of_all.py .

v412pvnp's co-chain, its 12th sentence, a partner's saying of 30 November at v412pvnp, its last words as v412pvnp
recorded them: *the connector is other-than is adding, other-than-other-than is mulitplication and other-than-other-than-all
is exponentiation*. v408natural found it the window's lines 32, 33 and 34, an other-than once, twice and of all, and
asked them drawn. This check opens Exhibit ONE's living file and executes its code as the file has it, and opens
Exhibit THIRTY's living file and the window's lines as v408chain's table has them. It says a line apiece of what the
90th drawing draws: is, is-not, found or a placing. The drawing's numbers are made here, and the maker draws what this
check gives. It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import cmath, collections, glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_88", os.path.join(HERE, "check_math_and_logic_away_from_the_origin_and_bothbothing.py"))
t88 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t88)
c, universes = t88.c, t88.universes
SHOWN = ((3, 4), ((1, -1, 1), (1, -1, 1, -1)))        # one odd and one even, the 88th's pair
SAME_KIND = ((3, 5), ((1, -1, 1), (1, -1, 1, -1, 1)))  # two odd
parity = lambda st: dict(st[0])["s"]


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name
    cell = ns["_1_now_existing"]
    outcome = lambda prior, got: (dict(cell(prior, got)[0]).get("s", 0), dict(cell(prior, got)[1]).get("s"))
    versions = sorted(glob.glob(os.path.join(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    thirty = open(versions[-1], encoding="utf-8").read() if versions else ""
    window = "".join(open(p, encoding="utf-8").read() for p in glob.glob(os.path.join(root, "incoming", "*", "The_window_s_lines_at_the_living_steps_of_their_names.csv")))

    # 1 · the window's lines 32, 33 and 34, and Exhibit THIRTY's own
    ok = said("32,Other-parity is other-than all-parity.", window) and said("33,Other-than-other-parity is same-existing.", window)
    ok &= said("34,A living me-parity is same-existing other-than-the-other's other-than all-parity.", window)
    ok &= said("inversionings compose by odd and even, an even number of them same-as its prior and an odd number other-than", thirty)
    ok &= said("A moment, step 50, is an opening and its completing, one odd and one even: two numberings.", thirty)
    say("is" if ok else "is-not", "the window's own, as v408chain's table has it: its 32, *Other-parity is other-than all-parity*; its 33, *Other-than-other-parity "
        "is same-existing*; its 34, *A living me-parity is same-existing other-than-the-other's other-than all-parity*. Exhibit THIRTY's 140, *inversionings "
        "compose by odd and even, an even number of them same-as its prior and an odd number other-than*, and its 354, *A moment, step 50, is an opening "
        "and its completing, one odd and one even: two numberings*")

    # 2 · once: an other-than, adding 1 by 2, a parity by −1
    once = all(outcome([("s", p)], [("s", -p)]) == (-p, -p) for p in (1, -1))
    stays = all(outcome([("s", p)], [("s", p)]) == (0, p) for p in (1, -1))
    passes = all(outcome([("s", p)], [("s", 1), ("s", -1)]) == (-p, -p) for p in (1, -1))
    ok = once and stays and passes and said("_12_next_co_same_existing[_4_now_co_same_existing] = 0", src)
    say("is" if ok else "is-not", "once, an other-than, at Exhibit ONE's cell: a prior with its other-than surfacing inverts, its other-than next, a parity by −1 and a "
        "bit added 1 by 2; with its own parity surfacing it is same-existing, possibling a 0, *_12_next_co_same_existing[_4_now_co_same_existing] = 0*; with a + "
        "and a − surfacing together, a 0 between them, it passes over to its other-than: a parity's two sides, same-existing and other-than, the 0 between")

    # 3 and 4 · twice and of all, executed at the 88th's universes from all openings
    tally = collections.Counter()
    for a in range(1, t88.PAIRED):
        for b in range(a, t88.PAIRED):
            if a + b > t88.PAIRED:
                continue
            for opening in itertools.product((1, -1), repeat=a + b):
                soc, routes = universes((a, b), (opening[:a], opening[a:]), True)
                r, m = c.the_round(ns, soc, routes, cap=100000)
                states = []
                for t_ in range(1, m + 3):
                    nxt = ns["_17_next_existing"](soc, routes)
                    flipped = sum(parity(soc[k]) != parity(nxt[k]) for k in soc)
                    before, after = math.prod(parity(soc[k]) for k in soc), math.prod(parity(nxt[k]) for k in soc)
                    minus = sum(parity(soc[k]) < 0 for k in soc)
                    tally["moments"] += 1
                    tally["of all: composing by odd and even"] += after == before * (-1) ** flipped
                    tally["of all: raising"] += before == (-1) ** minus and abs(cmath.exp(1j * cmath.pi * minus) - before) < 1e-9
                    if t_ >= m:
                        states.append(soc)
                    soc = nxt
                if r == 2:
                    s0, s1, s2 = states[0], states[1], states[2]
                    tally["twice: spirals at the round of two"] += 1
                    tally["twice: mes"] += len(s0)
                    tally["twice: prior and next one parity, now its other-than"] += sum(parity(s0[k]) == parity(s2[k]) != parity(s1[k]) for k in s0)
    own["tally"] = dict(tally)
    T = lambda key: tally.get(key, 0)
    ok = T("twice: prior and next one parity, now its other-than") == T("twice: mes") > 0
    say("is" if ok else "is-not", f"twice, an other-than of an other-than, same-existing: at the round of two, at all {T('twice: spirals at the round of two'):,} "
        f"spirals of two universes bi-coupled to {t88.PAIRED} mes, from all openings, all {T('twice: mes'):,} mes have prior and next at one parity and now "
        "its other-than: the round two moments, an opening and its completing, one odd and one even")
    ok = T("of all: composing by odd and even") == T("moments") == T("of all: raising")
    say("is" if ok else "is-not", f"of all, an other-than of all: at all {T('moments'):,} moments of them to the two and two moments on, the all-parity is −1 raised "
        "to its number of −, e^(iπn), and inverts with an odd number of mes inverting and is same-as its prior with an even number: inversionings compose "
        "by odd and even")

    # 5 · the living me-parity: one odd and one even, and two of a kind
    rows = {}
    for tag, (sizes, opening) in (("one odd and one even", SHOWN), ("two odd", SAME_KIND)):
        soc, routes = universes(sizes, opening, True)
        r, m = c.the_round(ns, soc, routes, cap=100000)
        for _ in range(m - 1):
            soc = ns["_17_next_existing"](soc, routes)
        seq, grid = [], []
        keys = [(u, i) for u, n in enumerate(sizes) for i in range(1, n + 1)]
        for _ in range(6):
            minus = sum(parity(soc[k]) < 0 for k in soc)
            seq.append((minus, (-1) ** minus))
            grid.append([parity(soc[k]) for k in keys])
            soc = ns["_17_next_existing"](soc, routes)
        rows[tag] = (sizes, opening, m, seq, grid)
    own["rows"] = rows
    living = rows["one odd and one even"][3]
    given = rows["two odd"][3]
    ok = all((living[t][0] + living[t + 1][0]) % 2 == 1 for t in range(5)) and len({v for _, v in given}) == 1
    say("found" if ok else "is-not", "a living me-parity: at the two of the 3 and the 4, all 7 mes inverting, the number of − odd and even in turn and the all-parity "
        "other-than a moment; at the two of the 3 and the 5, all 8 inverting, the number of − one of odd or even and the all-parity same-existing")

    # 6 · the ladder in math's and logic's own words, by 2 and as parities
    xor_add = all((a != b) == bool((a + b) % 2) for a in (0, 1) for b in (0, 1))
    and_mul = all((a and b) == bool(a * b % 2) for a in (0, 1) for b in (0, 1))
    pm = {0: 1, 1: -1}
    as_parities = all(pm[(a + b) % 2] == pm[a] * pm[b] for a in (0, 1) for b in (0, 1)) and pm[1] * pm[1] == pm[0]
    ladder = all(sum([a] * b) == a * b and math.prod([a] * b) == a ** b for a in range(7) for b in range(6))
    say("is" if xor_add and and_mul and as_parities and ladder else "is-not", "the ladder in math's and logic's own: multiplying is an adding repeated and raising a "
        "multiplying repeated, at 0 to 6 by 0 to 5; by 2, other-than is the exclusive or, an adding, and both is the and, a multiplying; as parities an other-than "
        "added by 2 is two parities multiplied, and an other-than of an other-than, −1 by −1, is +1, same-existing")

    # 7 · the set's artboards ahead
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 90]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"other-than once|once, twice and of all", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: the connector, an other-than once, twice and of all, drawn in none")

    # 8 · the drawing's own
    say("placing", "the connector's three named by the window's lines 32, 33 and 34, as v408natural found them; the cell, the grids and the table as figures: "
        "the drawing's own")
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
