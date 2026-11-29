"""v411illustrating · the check of the 77th drawing: podaling primes, bi-coupling from all locations of a torusing surface.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_podaling_primes_bi_coupling_from_all_locations_of_a_torusing_surface.py .

A partner's sayings of 29 November: the all-parity of a universe is from its next scale up universe, and in it a
given living condition; and bi-folding and podaling as transmissioning between bi-coupling universes in different
locations on a natural torusing surface, prime spiralling universes spiralling through one another, with no fixed place
to measure from. This check executes Exhibit ONE's code from its living file, as the 76th's check opens it. Two prime
universes are two spirals of a newborn number of mes, bi-coupling me 1 with me 1 across by 10, both observing. A
location is the two other-than mes' mes, one − apiece at the opening: a cell of the between surface of their mes. A spacing is
the moves along from an other-than me to me 1, the bi-coupling me. A universe's all-parity is the parity of all its
mes together, − at an odd number of − mes: its dot. It says a line apiece of what the 77th drawing draws: is, is-not,
found or a placing. The drawing's numbers are made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, counted from 1, the opening.
"""
import glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_76", os.path.join(HERE, "check_two_spirals_of_mes_observing_one_another.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
P, Q = 5, 7                                       # the two the drawing has, v412primes' 35 mes
ODD = [3, 5, 7, 11, 13, 17, 19]


def all_parity(soc, tag, n):
    return math.prod(dict(soc[(tag, i)][0])["s"] for i in range(1, n + 1))


def at(p, q, a, b):
    """Two spirals both observing, me 1 with me 1 across, the − of the one at its me a and of the other at its me b."""
    soc, routes = c.two(p, q, "both observing")
    for i in range(1, p + 1):
        soc[("A", i)] = ([("s", -1 if i == a else 1)], [])
    for j in range(1, q + 1):
        soc[("B", j)] = ([("s", -1 if j == b else 1)], [])
    return soc, routes


spacing = lambda n, a: (n - a + 1) % n


def said_moment(p, q, s, t):
    """The spacing sayings: the moment of the two, by the spacings s of the smaller's and t of the larger's other-than me."""
    if s == t:
        return 2 * (p + q) - 1 + 2 * s
    if s == 0 and t == q - 1:
        return 2 * q - 4
    return 2 * q + 2 * s if s < t else 2 * q - 2 + 2 * t


def run(ns, soc, routes, count, tags):
    rows = []
    for _ in range(count):
        rows.append(tuple(all_parity(soc, t, n) for t, n in tags) + (dict(soc[("A", 1)][0])["s"], dict(soc[("B", 1)][0])["s"]))
        soc = ns["_17_next_existing"](soc, routes)
    return rows


def checks(root):
    lines, own = [], {}
    say = lambda kind, text: lines.append((kind, text))
    name, src, ns = c.the_code(root)
    own["file"] = name

    # 1, 2 and 3 · from all locations, the two; the moment by the spacings; podaling and inverting at the two
    pairs = list(itertools.combinations(ODD, 2))
    count, other_two, other_said, other_podal, odd_line, even_off = 0, 0, 0, 0, True, True
    grids = {}
    for p, q in pairs:
        grid = {}
        for a in range(1, p + 1):
            for b in range(1, q + 1):
                r, m = c.the_round(ns, *at(p, q, a, b))
                count += 1
                s, t = spacing(p, a), spacing(q, b)
                grid[(s, t)] = m
                other_two += r != 2
                other_said += m != said_moment(p, q, s, t)
                if s == t:
                    odd_line &= m % 2 == 1
                else:
                    even_off &= m % 2 == 0
                rows = run(ns, *at(p, q, a, b), m + 5, [("A", p), ("B", q)])[m - 1:]
                other_podal += not all(rows[k + 1][0] == -rows[k][0] and rows[k + 1][1] == -rows[k][1] and rows[k][2] == -rows[k][3]
                                       for k in range(len(rows) - 1))
        grids[(p, q)] = grid
    own["grid"], own["grid35"] = grids[(P, Q)], grids[(3, 5)]
    own["pairs"] = {pq: (len(g), [g[(s, s)] for s in range(pq[0])], (min(m for (s, t), m in g.items() if s != t), max(m for (s, t), m in g.items() if s != t)))
                    for pq, g in grids.items()}
    own["count"] = count
    say("is" if other_two == 0 else "is-not", f"from all locations: at all {count:,} locations of {len(pairs)} pairs of odd newborns {ODD[0]} to {ODD[-1]}, "
        f"by Exhibit ONE's code from {name}, two prime universes bi-coupling me 1 with me 1, both observing, come to the two, a round of 2")
    say("is" if other_said == 0 and odd_line and even_off else "is-not", "the moment of the two is the spacings' between, at all of them: at one "
        "spacing for both, twice the sum, less 1, and twice the spacing, an odd moment, the latest, the locations a line on the between surface of their mes; "
        "off it an even moment, twice the larger number and twice the smaller spacing, less 2 at the larger's, and at the one location of the "
        "smaller's at me 1 and the larger's at its me 2, twice the larger, less 4")
    say("is" if other_podal == 0 else "is-not", f"podaling and inverting, at all {count:,}: from the moment of the two both universes' all-parities "
        "invert at all moments, the podal at all moments, and me 1 with me 1 across are inverse at all moments")

    # 4 · in a universe, its all-parity given: odd, one me's; even, its opening's
    one = {}
    for x in (1, -1):
        soc, routes = c.spiral(1, "A")
        soc = {("A", 1): ([("s", x)], [])}
        one[x] = [r[0] for r in run_one(ns, soc, routes, 4)]
    one_me = lambda x, k: one[x][k % 4]
    odd_ok = even_ok = True
    openings = {}
    for n in range(1, 12):
        for op in itertools.product((1, -1), repeat=n):
            _, routes = c.spiral(n, "A")
            soc = {("A", i): ([("s", op[i - 1])], []) for i in range(1, n + 1)}
            r, m = c.the_round(ns, soc, routes)
            seq = [x[0] for x in run_one(ns, soc, routes, m + r)]
            a = math.prod(op)
            if n % 2:
                odd_ok &= all(seq[k] == one_me(a, k) for k in range(len(seq)))
            else:
                even_ok &= all(x == a for x in seq)
        openings[n] = 2 ** n
    own["openings"] = openings
    own["rows"] = {n: [x[0] for x in run_one(ns, *c.spiral(n, "A"), 24)] for n in range(1, 9)}
    odd_n, even_n = [n for n in openings if n % 2], [n for n in openings if not n % 2]
    say("is" if odd_ok and even_ok else "is-not", f"in a universe its all-parity is given: at all {sum(openings[n] for n in odd_n):,} openings of "
        f"spirals of {c.join(odd_n)} mes, to the round, it is one me's at all moments, the 74th's me opened at the opening's; at all "
        f"{sum(openings[n] for n in even_n):,} openings of {c.join(even_n)} mes, the opening's at all moments")

    # 5 · the dot: alone, bi-folding, a fold a moment; at the two, the podal, two folds a moment
    seq = one[-1] * 2
    alone = [(seq[k], seq[k + 1]) for k in range(4)]
    folds = [sum(u != v for u, v in zip(alone[k], alone[(k + 1) % 4])) for k in range(4)]
    m57 = grids[(P, Q)][(0, 0)]
    rows = run(ns, *at(P, Q, 1, 1), m57 + 5, [("A", P), ("B", Q)])
    own["dot"] = {"alone": alone, "rows": rows, "from": m57}
    late = [(rows[k][0], rows[k + 1][0]) for k in range(m57 - 1, m57 + 3)]
    ok = len(set(alone)) == 4 and folds == [1, 1, 1, 1] and len(set(late)) == 2 and all(u == -v for u, v in late)
    say("is" if ok else "is-not", f"the dot: alone, a universe's all-parity and its prior are four points of the 74th's circle, one of the two "
        f"inverting a moment, two folds in turn; at the two, from moment {m57} for the {P} and the {Q}, two points, both inverting a moment, the "
        "podal, the two points on one line through the centre")

    # 6 · Exhibit ONE says bi-folding, the podal and across
    said = lambda text, words: text in words
    ok = (said("Cycles of moves of four steps are bi-foldings.", src) and said("Each goes two folds in turn", src)
          and said("Its 9 less is a name across its bi-folding from it.", src) and said("*9 less*: podal within 1 to 8", src)
          and said("*17 less*: podal within 1 to 16", src) and said("across with 6-now-co-possibling and 10-next-co-possibling", src))
    say("is" if ok else "is-not", f"Exhibit ONE, from {name}: *Cycles of moves of four steps are bi-foldings. Each goes two folds in turn*; "
        "*Its 9 less is a name across its bi-folding from it.*, *9 less*, podal within 1 to 8, and *17 less*, podal within 1 to 16; and across with "
        "10-next-co-possibling, the bi-coupling")

    # 7 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m.group(1)) if (m := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 77]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    pattern = r"one spacing for both|spacings' between|from all (?:\d+ )?locations"
    named = [os.path.basename(p) for p in ahead if re.search(pattern, words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: two universes bi-coupling from all "
        "locations, the moment of the two by the spacings between, in none")

    say("placing", "the between surface of the 5's and the 7's mes in spacings, a cell the moment of the two, its edges folded twice; the dot as points "
        "of the 74th's circle; a table of pairs; the all-parity of spirals a number a row: the drawing's own")
    return lines, own


def run_one(ns, soc, routes, count):
    rows = []
    n = len(soc)
    for _ in range(count):
        rows.append((all_parity(soc, "A", n),))
        soc = ns["_17_next_existing"](soc, routes)
    return rows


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
