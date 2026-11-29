"""v411illustrating · the check of the 79th drawing: three zeros emanating prime universes, bi-coupling in a round.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_three_zeros_emanating_prime_universes_bi_coupling_in_a_round.py .

A partner's is of 29 November, 11:05, at this session's statement: the 5 and the 7 are two zeros emanating prime
universes, their nows between their priors and nexts co-sequencing a quarter of a round a moment both alone, and two
quarters a moment both bi-coupling by their me-parities. Its next, at is: the 3, the 5 and the 7. This check executes
Exhibit ONE's code from its living file, as the 76th's to the 78th's checks open it. Three prime universes are three
spirals of a newborn number of mes. Alone, side by side, no me across. Bi-coupling in a round, me 1 of a universe
reaches the next universe's me 1 across by its 10 and the prior universe's by its 6, Exhibit ONE's two names across: all
three pairs bi-couple. A universe's now is its all-parity, the parity of all its mes together. A location is the mes of
the three other-than mes, one − apiece at the opening, and a spacing the moves along from an other-than me to me 1. It
says a line apiece of what the 79th drawing draws: is, is-not, found or a placing. The drawing's numbers are made here,
and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, counted from 1, the opening.
"""
import glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_77", os.path.join(HERE, "check_podaling_primes_bi_coupling_from_all_locations_of_a_torusing_surface.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
c = k.c
THREE = (3, 5, 7)
ODD = [3, 5, 7, 11, 13, 17, 19]


def a_round(nums, locs=None, across=True):
    """Spirals of the numbers' mes, one − at the me of locs apiece; in a round, me 1 across by 10 to the next and by 6 to the prior."""
    soc, routes = {}, {}
    tags = [(f"U{i}", n) for i, n in enumerate(nums)]
    locs = locs or [1] * len(nums)
    for (t, n), a in zip(tags, locs):
        s_, r_ = c.spiral(n, t)
        for i in range(1, n + 1):
            s_[(t, i)] = ([("s", -1 if i == a else 1)], [])
        soc.update(s_); routes.update(r_)
    if across:
        for (t, _), (u, _) in zip(tags, tags[1:] + tags[:1]):
            routes[((t, 1), 10)] = (u, 1)
        for (t, _), (u, _) in zip(tags, tags[-1:] + tags[:-1]):
            routes[((t, 1), 6)] = (u, 1)
    return soc, routes, tags


def nows(ns, soc, routes, tags, count):
    rows = []
    for _ in range(count):
        rows.append(tuple(math.prod(dict(soc[(t, i)][0])["s"] for i in range(1, n + 1)) for t, n in tags))
        soc = ns["_17_next_existing"](soc, routes)
    return rows


def said_moment(nums, sp):
    """The spacing sayings of a round of three: at one spacing for all, the line; off it, the least spacing and the largest."""
    p, r = min(nums), max(nums)
    s_r = sp[nums.index(r)]
    others = [s for n, s in zip(nums, sp) if n != r]
    if len(set(sp)) == 1:
        return 2 * (p + r) - 1 + 2 * sp[0]
    least = min(others)
    if s_r <= least:
        return 2 * r - 2 + 2 * s_r
    if least == 0 and s_r == r - 1:
        return 2 * r - 4
    return 2 * r + 2 * least


def checks(root):
    lines, own = [], {}
    say = lambda kind, text: lines.append((kind, text))
    name, src, ns = c.the_code(root)
    own["file"] = name

    # 1 · alone: three nows in phase, one me's
    soc, routes, tags = a_round(THREE, across=False)
    r0, m0 = c.the_round(ns, soc, routes)
    alone = nows(ns, *a_round(THREE, across=False), r0 + m0)
    one = [-1, 1, 1, -1]
    ok = all(row == (one[t % 4],) * 3 for t, row in enumerate(alone))
    own["alone"] = alone[:28]
    say("is" if ok else "is-not", f"alone, side by side, the 3, the 5 and the 7, one − at me 1 apiece, by Exhibit ONE's code from {name}: their "
        f"three nows are one me's at all {r0 + m0} moments to their round of {r0}, in phase, a quarter of a round a moment all three")

    # 2 · bi-coupling in a round: from all 105 locations, the two
    grid, other_two, podal = {}, 0, True
    for locs in itertools.product(*[range(1, n + 1) for n in THREE]):
        r, m = c.the_round(ns, *a_round(THREE, list(locs))[:2])
        sp = tuple(k.spacing(n, a) for n, a in zip(THREE, locs))
        grid[sp] = m
        other_two += r != 2
        late = nows(ns, *a_round(THREE, list(locs)), m + 5)[m - 1:]
        podal &= all(late[t + 1] == tuple(-x for x in late[t]) for t in range(len(late) - 1))
    own["grid"] = grid
    m1 = grid[(0, 0, 0)]
    own["round"] = nows(ns, *a_round(THREE), 28)
    own["from"] = m1
    say("is" if other_two == 0 and podal else "is-not", f"bi-coupling in a round, me 1 of the three across by 10 to the next and by 6 to the "
        f"prior: from all {len(grid)} locations of the 3's, the 5's and the 7's other-than mes, the two, a round of 2; from it the three nows "
        "invert at all moments, two quarters of a round a moment, podal")

    # 3 · the moment by the spacings between, at seven threes
    threes = [(3, 5, 7), (3, 5, 11), (3, 7, 11), (5, 7, 11), (3, 5, 13), (5, 7, 13), (7, 11, 13)]
    count, other_said, odd_line, even_off = 0, 0, True, True
    for tri in threes:
        for locs in itertools.product(*[range(1, n + 1) for n in tri]):
            r, m = c.the_round(ns, *a_round(tri, list(locs))[:2])
            sp = [k.spacing(n, a) for n, a in zip(tri, locs)]
            count += 1
            other_said += r != 2 or m != said_moment(list(tri), sp)
            if len(set(sp)) == 1:
                odd_line &= m % 2 == 1
            else:
                even_off &= m % 2 == 0
    own["count"], own["threes"] = count, len(threes)
    line3 = [grid[(s, s, s)] for s in range(3)]
    own["line"] = line3
    say("is" if other_said == 0 and odd_line and even_off else "is-not", f"the moment of the two is the spacings' between, at all {count:,} "
        f"locations of {len(threes)} threes: at one spacing for all three, twice the smallest and the largest, less 1, and twice the spacing, odd "
        f"and the latest, the line of the 3, the 5 and the 7 at {c.join(line3)}; off it even, by the least spacing and the largest")

    # 4 · all 35 threes of odd newborns 3 to 19, one − at me 1 apiece
    table, ok = {}, True
    for tri in itertools.combinations(ODD, 3):
        r, m = c.the_round(ns, *a_round(tri)[:2])
        at = nows(ns, *a_round(tri), m)[m - 1]
        p = tri[0]
        phase = all((at[0] == at[j]) == ((p + tri[j]) % 4 == 0) for j in (1, 2))
        ok &= r == 2 and m == 2 * (min(tri) + max(tri)) - 1 and phase
        table[tri] = (m, at)
    own["table"] = table
    say("is" if ok else "is-not", f"at all {len(table)} threes of odd newborns {ODD[0]} to {ODD[-1]} in a round, one − at me 1 apiece: the two from "
        "twice the smallest and the largest, less 1, the middle universe between them; the smallest's now in phase with an other's at their sum "
        "of four times a number, podal at a sum two more")

    # 5 · rounds of more: the smallest and the largest, together or with others between them in the round
    rounds = {(3, 5, 7, 11): True, (3, 5, 7, 11, 13): True, (5, 7, 11, 13): True, (3, 5, 7, 11, 13, 17, 19): True,
              (3, 5, 13, 7, 11): False, (5, 3, 7, 13, 11): False, (3, 7, 19, 5, 13, 11, 17): False}
    more, ok = {}, True
    for nums, together in rounds.items():
        r, m = c.the_round(ns, *a_round(nums)[:2], cap=200000)
        base = 2 * (min(nums) + max(nums)) - 1
        more[nums] = (m, together)
        ok &= r == 2 and m == (base if together else base + 2)
    own["more"] = more
    say("found" if ok else "is-not", f"rounds of four, five and seven newborns, one − at me 1 apiece, at {len(rounds)} rounds: the two at all; at twice "
        "the smallest and the largest less 1 with the two bi-coupled in the round, and two moments on with others between them")

    # 6 · Exhibit ONE's two names across
    said = lambda text, words: text in words
    ok = said("across with 6-now-co-possibling and 10-next-co-possibling", src)
    say("is" if ok else "is-not", "Exhibit ONE says a parity to a self of 5-now-co-existing's bi-couplings across with 6-now-co-possibling and "
        "10-next-co-possibling: me 1 across by 10 to the next universe in the round, and by 6 to the prior")

    # 7 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 79]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"bi-coupling in a round|in a round of three", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: three prime universes bi-coupling "
        "in a round, in none")

    say("placing", "the between surface of the 3's, the 5's and the 7's mes as five panels of three by seven; the three nows a moment a cell; three "
        "circles of mes in a round; a table of threes: the drawing's own")
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind, t in lines:
        print(f"{kind:8}{t}")
    tally = {}
    for kind, _ in lines:
        tally[kind] = tally.get(kind, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {kind}" for kind, v in tally.items()))
    sys.exit(1 if tally.get("is-not") else 0)
