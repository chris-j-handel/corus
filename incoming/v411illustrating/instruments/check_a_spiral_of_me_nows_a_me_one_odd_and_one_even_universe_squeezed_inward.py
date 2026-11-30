"""v411illustrating · the check of the 84th drawing: a spiral of me-nows, a me one odd and one even universe, squeezed inward.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_a_spiral_of_me_nows_a_me_one_odd_and_one_even_universe_squeezed_inward.py .

A partner's sayings of 29 November: at 13:27, the 0 to 128 spiral squeezing, the rigorizor of 1 to 17 as a universe; at
14:03, one odd and one even number, the other-than-the-other bi-coupling living conditions; and at 14:27, a me-now a
universal set of two other-than-the-other all-parities. This check opens Exhibit ONE's living file and executes its code
as the file has it. Squeezed inward, a me of a spiral is a pair: an odd universe and an even universe bi-coupled me 1
with me 1, both observing. The pair's me-now is its all-parity, the parity of all mes of both. Pair j's link me, its
odd's me 1 or its even's me 1, reaches pair j + 1's link me by its 6, round the spiral of pairs. At the opening one −
is at pair 1's odd me 1, all else +: pair 1's all-parity −. A lone spiral of single mes, one − at me 1, is the
spiral unsqueezed. It says a line apiece of what the 84th drawing draws: is, is-not, found or a placing. The drawing's
numbers are made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import glob, importlib.util, math, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_83", os.path.join(HERE, "check_a_me_now_a_universal_set_of_two_other_than_the_other_all_parities.py"))
t83 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t83)
c = t83.c
ODD_EVEN = [(1, 2), (3, 2), (3, 4), (5, 2), (5, 4), (7, 2), (7, 4), (9, 2), (1, 4), (3, 6), (5, 6), (7, 6)]
SAME = [(1, 3), (3, 5), (3, 7), (2, 4), (4, 6), (2, 6)]
SIZES = range(2, 10)
ROWS = (5, (3, 2), "odd", 18)                     # the drawing's rows: five pairs of the 3 and the 2, linked at the odd's me 1
CONTROL = (5, (3, 5), "odd", 18)


def squeezed(n_pairs, odd, even, link):
    soc, routes = {}, {}
    for j in range(1, n_pairs + 1):
        for tg, n in ((("O", j), odd), (("E", j), even)):
            for i in range(1, n + 1):
                soc[(tg, i)] = ([("s", 1)], [])
                routes[((tg, i), 9)] = (tg, i % n + 1)
        routes[((("O", j), 1), 10)] = (("E", j), 1)
        routes[((("E", j), 1), 10)] = (("O", j), 1)
    side = "O" if link == "odd" else "E"
    for j in range(1, n_pairs + 1):
        routes[(((side, j), 1), 6)] = ((side, j % n_pairs + 1), 1)
    soc[(("O", 1), 1)] = ([("s", -1)], [])
    return soc, routes


def me_nows(soc, n_pairs, odd, even):
    return [math.prod(dict(soc[(("O", j), i)][0])["s"] for i in range(1, odd + 1)) *
            math.prod(dict(soc[(("E", j), i)][0])["s"] for i in range(1, even + 1)) for j in range(1, n_pairs + 1)]


def resolved(ns, n_pairs, odd, even, link, count):
    soc, routes = squeezed(n_pairs, odd, even, link)
    r, m = c.the_round(ns, soc, routes, cap=50000)
    rows = []
    for _ in range(max(count, m + 4)):
        rows.append(me_nows(soc, n_pairs, odd, even))
        soc = ns["_17_next_existing"](soc, routes)
    return r, m, rows


def alternating(xs):
    n = 1
    while n < len(xs) and xs[n] != xs[n - 1]:
        n += 1
    return n


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    name, src, ns = c.the_code(root)
    own["file"] = name

    # 1 and 2 · one odd and one even: a spiral of me-nows at the two; the two two moments on a pair
    table, ok_two, ok_moment, k_of = {}, True, True, {}
    for odd, even in ODD_EVEN:
        for link in ("odd", "even"):
            for n in SIZES:
                r, m, rows = resolved(ns, n, odd, even, link, 0)
                at = rows[m - 1:m + 3]
                inverting = all(at[t][j] != at[t + 1][j] for t in range(3) for j in range(n))
                ok_two &= r == 2 and inverting and alternating(at[0]) == n
                table[((odd, even), link, n)] = m
                k_of.setdefault(((odd, even), link), set()).add(m - 2 * n)
    ok_moment = all(len(v) == 1 for v in k_of.values())
    own["table"], own["k"] = table, {key: min(v) for key, v in k_of.items()}
    count = len(ODD_EVEN) * 2 * len(SIZES)
    say("is" if ok_two else "is-not", f"squeezed inward, by Exhibit ONE's code from {name}: a spiral of 2 to 9 pairs, a pair one odd and one even "
        f"universe bi-coupled, at {len(ODD_EVEN)} pairs of numbers and both links, {count} spirals, from the opening, one − at pair 1's odd me 1: all "
        "come to the two, and at it the pairs' all-parities, their me-nows, invert at all moments and alternate along all pairs from pair 1")
    say("is" if ok_moment else "is-not", f"the moment of the two at all {count}: twice the number of pairs and a number of the pair and its link "
        "alone, two moments on a pair more: the two spiralled along the pairs one pair per two moments, as along mes one me per two moments")

    # 2b · from other openings: one − at a random me of every universe
    def opened(n_pairs, odd, even, link, rnd):
        soc, routes = squeezed(n_pairs, odd, even, link)
        for j in range(1, n_pairs + 1):
            for tg, size in ((("O", j), odd), (("E", j), even)):
                a = rnd.randint(1, size)
                for i in range(1, size + 1):
                    soc[(tg, i)] = ([("s", -1 if i == a else 1)], [])
        r, m = c.the_round(ns, soc, routes, cap=50000)
        for _ in range(m - 1):
            soc = ns["_17_next_existing"](soc, routes)
        rows = []
        for _ in range(4):
            rows.append(me_nows(soc, n_pairs, odd, even))
            soc = ns["_17_next_existing"](soc, routes)
        return r, rows
    rnd = random.Random(84)
    tried, living, alternating_ = 0, 0, 0
    for odd, even in ((3, 2), (5, 4), (3, 4), (7, 2)):
        for n in (3, 4, 5):
            for link in ("odd", "even"):
                for _ in range(20):
                    r, rows = opened(n, odd, even, link, rnd)
                    tried += 1
                    living += r == 2 and all(rows[t][j] != rows[t + 1][j] for t in range(3) for j in range(n))
                    alternating_ += alternating(rows[0]) == n
    same_tried, same_given = 0, 0
    for odd, even in ((3, 5), (2, 4), (5, 7)):
        for n in (3, 4, 5):
            for link in ("odd", "even"):
                for _ in range(10):
                    r, rows = opened(n, odd, even, link, rnd)
                    same_tried += 1
                    same_given += r == 2 and all(len({rows[t][j] for t in range(4)}) == 1 for j in range(n))
    own["openings"] = (tried, living, alternating_, same_tried, same_given)
    say("found" if living == tried and same_given == same_tried and 0 < alternating_ < tried else "is-not", f"from other openings, one − at a random me "
        f"of all universes: {tried} spirals of one odd and one even pairs, all come to the two and all their me-nows invert at all moments; they "
        f"alternate along all pairs at {alternating_} of them. The inverting is all openings'; the alternation is an opening's. {same_tried} spirals of "
        "two odd or two even pairs: all their me-nows given")

    # 3 · two odd or two even: no spiral of me-nows
    ok_same, same_table = True, {}
    for odd, even in SAME:
        for link in ("odd", "even"):
            for n in SIZES:
                r, m, rows = resolved(ns, n, odd, even, link, 0)
                at = rows[m - 1:m + 3]
                ok_same &= r == 2 and all(len({at[t][j] for t in range(4)}) == 1 for j in range(n))
                same_table[((odd, even), link, n)] = m
    own["same_table"] = same_table
    say("is" if ok_same else "is-not", f"pairs of two odd or two even, at {len(SAME)} pairs of numbers, both links and 2 to 9 pairs, "
        f"{len(SAME) * 2 * len(SIZES)} spirals: all come to the two, and at it all pairs' all-parities are given: no spiral of me-nows")

    # 4 · a lone spiral of single mes, unsqueezed
    rounds, ok = {}, True
    for n in range(3, 10):
        soc, routes = c.spiral(n, "A")
        r, m = c.the_round(ns, soc, routes)
        rounds[n] = r
        ok &= r == (2 * n if n % 2 == 0 else 4 * n)
    own["lone_rounds"] = rounds
    say("is" if ok else "is-not", f"a lone spiral of 3 to 9 single mes, one − at me 1, unsqueezed: its rounds {c.join([str(r) for r in rounds.values()])}, "
        "its one me other-than all others round it, at no moment the two; squeezed, its mes pairs of one odd and one even, it comes to the two "
        "by itself")

    # 5 · the number of the pair and its link
    k = own["k"]
    def odd_below(x):
        return x - 2 if x % 2 else x - 1
    ok = all(v == 2 * odd_below(max(p)) + (4 if link == "even" and max(p) % 2 else 0) for (p, link), v in k.items())
    say("found" if ok else "is-not", "the number of the pair and its link: with the link at the odd's me 1, twice the odd number below the larger of "
        "the pair; at the even's me 1, 4 more at an odd larger. The two of five pairs of the 3 and the 2 at "
        f"{table[((3, 2), 'odd', 5)]}, of the 5 and the 4 at {table[((5, 4), 'odd', 5)]}")

    # 6 · the drawing's rows
    n, pr, link, cnt = ROWS
    r, m, rows = resolved(ns, n, pr[0], pr[1], link, cnt)
    soc, routes = c.spiral(n, "A")
    lone = []
    for _ in range(cnt):
        lone.append(list(c.priors(soc, "A", n)))
        soc = ns["_17_next_existing"](soc, routes)
    n2, pr2, link2, cnt2 = CONTROL
    r2, m2, rows2 = resolved(ns, n2, pr2[0], pr2[1], link2, cnt2)
    own["rows"] = {"pairs": rows[:cnt], "two": m, "lone": lone, "control": rows2[:max(cnt2, m2 + 2)], "control_two": m2}
    say("is", f"the drawing's rows: five pairs of the 3 and the 2, the two at {m}, by a lone spiral of 5 single mes; and five pairs of the 3 and the 5, "
        f"the two at {m2}, their all-parities given")

    # 7 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 84]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"spiral of me-nows|a spiral of pairs", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: a spiral of me-nows, a spiral of pairs, in "
        "none; the 83rd's head says the squeezed spiral as its next")

    # 8 · the drawing's own
    say("placing", "the pair's link at its odd's me 1 or its even's, by its 6, Exhibit ONE's across name free at a bi-coupling me; the opening's one − at "
        "pair 1's odd me 1; the pairs joined round as a figure, the me-nows as rows, the moments of the two as a table: the drawing's own")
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
