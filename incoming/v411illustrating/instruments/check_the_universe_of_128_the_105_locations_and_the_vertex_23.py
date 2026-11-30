"""v411illustrating · the check of the 80th drawing: the universe of 128, the 105 locations and the vertex 23.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_universe_of_128_the_105_locations_and_the_vertex_23.py .

A partner's saying of 29 November, 11:59: 128 is all-parity, as 64, 32, 16, 8, 4, 2 and 0; the universe of 128 with 0 as
its aiming interest, the method up the numbers from 0, and up them the other way from 128; the second other-than
bouncing the podalings to their living sources, bi-folding them, prior, now and next, in all-parity now; and 128 less
the 105 locations is 23, the vertex of bi-inversioning co-recursioning. This check executes Exhibit ONE's code from its
living file, as the 79th's check opens it: the 3, the 5 and the 7 bi-coupling in a round, from all 105 locations of
their other-than mes. The vertex is the latest moment of the two. The other way is the round with its along turned,
me i reaching me i less 1 by its 9. It says a line apiece of what the 80th drawing draws: is, is-not, found or a
placing. The drawing's numbers are made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, counted from 1, the opening.
"""
import collections, glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_79", os.path.join(HERE, "check_three_zeros_emanating_prime_universes_bi_coupling_in_a_round.py"))
t79 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t79)
k, c = t79.k, t79.c
THREE = (3, 5, 7)
ALL = 128


def the_other_way(nums, locs):
    soc, routes, tags = t79.a_round(nums, locs)
    for tg, n in tags:
        for i in range(1, n + 1):
            routes[((tg, i), 9)] = (tg, (i - 2) % n + 1)
    return soc, routes


def checks(root):
    lines, own = [], {}
    say = lambda kind, text: lines.append((kind, text))
    name, src, ns = c.the_code(root)
    own["file"] = name

    # 1 · up from 0, the 105 locations; the vertex, the latest moment of the two
    grid, by_loc = {}, {}
    for locs in itertools.product(*[range(1, n + 1) for n in THREE]):
        r, m = c.the_round(ns, *t79.a_round(THREE, list(locs))[:2])
        sp = tuple(k.spacing(n, a) for n, a in zip(THREE, locs))
        grid[sp], by_loc[locs] = (r, m), m
    counts = dict(sorted(collections.Counter(m for _, m in grid.values()).items()))
    vertex = max(m for _, m in grid.values())
    at = [sp for sp, (_, m) in grid.items() if m == vertex]
    mes = [(n - s) % n + 1 for n, s in zip(THREE, at[0])] if len(at) == 1 else []
    ok = all(r == 2 for r, _ in grid.values()) and len(at) == 1 and len(set(at[0])) == 1 and len(grid) + vertex == ALL
    own.update(counts=counts, vertex=vertex, at=at[0], mes=mes, locations=len(grid), grid={sp: m for sp, (_, m) in grid.items()})
    say("is" if ok else "is-not", f"the 3, the 5 and the 7 bi-coupling in a round, by Exhibit ONE's code from {name}: from all {len(grid)} locations "
        f"the two, at the moments {c.join([f'{m} at {n}' for m, n in counts.items()])}; the latest, {vertex}, at one location, the line's spacings "
        f"{c.join([str(s) for s in at[0]])}, the other-than mes at the 3's me {mes[0]}, the 5's me {mes[1]} and the 7's me {mes[2]}: the vertex. "
        f"{len(grid)} and {vertex} are {len(grid) + vertex}")

    # 2 · the other way: the round's along turned
    other_way, same = {}, True
    for locs in itertools.product(*[range(1, n + 1) for n in THREE]):
        r, m = c.the_round(ns, *the_other_way(THREE, list(locs)))
        other_way[locs] = m
        same &= r == 2 and m == grid[tuple((a - 1) % n for n, a in zip(THREE, locs))][1]
    vertex_other = [locs for locs, m in other_way.items() if m == vertex]
    own["other_way"] = {"vertex_mes": list(vertex_other[0]) if len(vertex_other) == 1 else []}
    say("is" if same and len(vertex_other) == 1 else "is-not", f"the other way, me i reaching me i less 1 by its 9: from all {len(other_way)} locations "
        "the two, at all of them the moment of its spacings the other way, the mes along from me 1 to the other-than me; the vertex, "
        f"{vertex}, at the 3's, the 5's and the 7's me {c.join([str(a) for a in vertex_other[0]])}")

    # 3 · bi-folding in the universe of 128: 64 up and 128 less, alternating; and Exhibit ONE's at 16
    cycle = [vertex]
    for j in range(4):
        x = cycle[-1]
        cycle.append(x + ALL // 2 if j % 2 == 0 else ALL - x)
    said = lambda text, words: text in words
    ok = cycle[-1] == vertex and len(set(cycle[:4])) == 4 and len(grid) in cycle
    ok &= said("*Bi-folding*: 1-9-8-16, going 8 up first from 1-now-existing", src) and said("Cycles of moves of four steps are bi-foldings.", src)
    own["cycle"] = cycle
    say("is" if ok else "is-not", f"in the universe of 128, two folds alternating, 64 up and 128 less: {c.join([str(x) for x in cycle])}, a cycle of four "
        f"to the vertex again, the {len(grid)} locations one of its four; as Exhibit ONE's *1-9-8-16, going 8 up first from 1-now-existing* at 16, "
        "8 up and 17 less")

    # 4 · all-parity: spirals of 2 to 128 mes have their opening's all-parity
    ok, rounds = True, {}
    for n in (2, 4, 8, 16, 32, 64, 128):
        soc, routes = c.spiral(n, "A")
        r, m = c.the_round(ns, soc, routes, cap=100000)
        soc, routes = c.spiral(n, "A")
        parities = set()
        for _ in range(m + r):
            parities.add(math.prod(dict(soc[("A", i)][0])["s"] for i in range(1, n + 1)))
            soc = ns["_17_next_existing"](soc, routes)
        rounds[n] = r
        ok &= parities == {-1} and r == (2 if n == 2 else 2 * n)
    own["rounds"] = rounds
    say("is" if ok else "is-not", f"all-parity: spirals of {c.join([str(n) for n in rounds])} mes, one − at me 1, have their opening's all-parity at "
        f"all moments of their rounds, {c.join([str(r) for r in rounds.values()])}: a spiral of 64 mes a round of 128, and of 128 mes a round of "
        "256, as at all even numbers of mes")

    # 5 · other threes: the next all-parity less the locations, and their vertex
    others = {}
    for tri in ((3, 5, 11), (3, 7, 11), (5, 7, 11), (7, 13, 17)):
        latest = max(c.the_round(ns, *t79.a_round(tri, list(locs))[:2])[1] for locs in itertools.product(*[range(1, n + 1) for n in tri]))
        L = math.prod(tri)
        nxt = 1 << L.bit_length()
        others[tri] = (L, latest, nxt, nxt - L)
    own["others"] = others
    say("found" if all(v[1] != v[3] for v in others.values()) else "is-not", "at other threes the next all-parity less the locations is "
        f"other-than the vertex: {'; '.join(f'the {a}, the {b} and the {d}, {L} locations, its vertex {lt}, {nx} less {L} {g}' for (a, b, d), (L, lt, nx, g) in others.items())}")

    # 6 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 80]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"universe of 128|vertex 23|vertex of bi-inversioning", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: the universe of 128 and the vertex of "
        "the 3, the 5 and the 7, in none")

    say("placing", "the universe of 128 as a line, up from 0 and up from 128 the other way; the moments' counts as bars; the vertex's panel; its "
        "bi-folding as four names; all-parity spirals as a table: the drawing's own")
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
