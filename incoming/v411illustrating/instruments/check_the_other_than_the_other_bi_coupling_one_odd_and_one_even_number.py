"""v411illustrating · the check of the 82nd drawing: the other-than-the-other bi-coupling, one odd and one even number.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_other_than_the_other_bi_coupling_one_odd_and_one_even_number.py .

A partner's saying of 29 November, 14:03: *is*, at the 81st's statement, and the one me is all-parity, a bi-coupling of
one male number and one female number, odd and even, not both odd or both even: the other-than-the-other bi-coupling
living conditions. This check opens Exhibit ONE's living file, its words and its code, as the 81st's check opens it. A
universe is a spiral of a natural number of mes; its one me, the me other-than all its others; its all-parity, the
parity of all its mes together, its dot, a point of the 74th's circle by its prior and its now, as the 78th has it.
Alone, two universes are side by side; bi-coupled, me 1 with me 1, both observing. The pair's all-parity is the parity of
all mes of both. It says a line apiece of what the 82nd drawing draws: is, is-not, found or a placing. The drawing's
numbers are made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import collections, glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_81", os.path.join(HERE, "check_the_0_to_128_spiral_squeezing_any_two_natural_numbers_the_betweens_spiralled.py"))
t81 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t81)
spec = importlib.util.spec_from_file_location("the_check_78", os.path.join(HERE, "check_the_universal_all_parity_a_torusing_surface_of_prime_universes_co_sequencing.py"))
t78 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t78)
k, c = t81.k, t81.c
UP_TO = 12                                        # any two natural numbers 1 to 12, other-than one another
ALONE = (5, 4)                                    # the two universes the drawing has alone, a moment a row
THREE_WAYS = (((5, 4), "one odd and one even"), ((5, 7), "two odd"), ((4, 6), "two even"))
ROWS = 12


def parities(soc, tg, n):
    return [dict(soc[(tg, i)][0])["s"] for i in range(1, n + 1)]


def the_one_me(ps):
    """The me other-than all its others, and its parity; none at no such me."""
    if len(ps) == 1:
        return 1, ps[0]
    counted = collections.Counter(ps)
    few = [x for x, n in counted.items() if n == 1]
    if len(counted) == 2 and len(few) == 1:
        return ps.index(few[0]) + 1, few[0]
    return None, None


def kind(lo, hi):
    return "one odd and one even" if (lo + hi) % 2 else ("two odd" if lo % 2 else "two even")


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name

    # 1 · the one me is all-parity, alone
    odd_ok, even_ok, four = True, True, set()
    for n in [1] + list(range(3, 17)):
        for a in range(1, n + 1):
            soc, routes = c.spiral(n, "A")
            for i in range(1, n + 1):
                soc[("A", i)] = ([("s", -1 if i == a else 1)], [])
            seq, same = [], 0
            for t in range(4 * n + 4):
                ps = parities(soc, "A", n)
                at, one = the_one_me(ps)
                whole = math.prod(ps)
                seq.append(whole)
                if n % 2:
                    odd_ok &= at is not None and one == whole
                else:
                    even_ok &= at is not None and whole == -1
                    same += one == whole
                soc = ns["_17_next_existing"](soc, routes)
            if n % 2:
                four.add(tuple(seq[:4]))
            else:
                even_ok &= 2 * same == len(seq)
    two_ok = True
    soc, routes = c.spiral(2, "A")
    for _ in range(8):
        ps = parities(soc, "A", 2)
        two_ok &= ps[0] != ps[1]
        soc = ns["_17_next_existing"](soc, routes)
    ok = odd_ok and even_ok and two_ok and four == {(-1, 1, 1, -1)}
    say("is" if ok else "is-not", f"the one me is all-parity, alone, by Exhibit ONE's code from {name}: spirals of 1 to 16 mes, one − at all their "
        "mes, to four times their number of moments: at an odd number one me other-than all its others at all moments, its parity the "
        "universe's all-parity, one me's four, −, +, + and −; at an even number the all-parity given, the opening's −, and its one me's parity "
        "other-than it at two moments of four. The 2's two mes are other-than one another at all moments")

    # 2 · Exhibit ONE's own bi-coupling of an odd name and an even
    ok = said("- **Names: 1-now-existing · 2-now-possibling**\n  - *Naming*: bi-momentarying\n  - *Resolving*: a self's entry, odd, and others' "
              "parities, even, one moment with each side", src) and said("a bi-coupling with 2-now-possibling", src)
    say("is" if ok else "is-not", f"Exhibit ONE's own, in {name}: *1-now-existing · 2-now-possibling*, bi-momentarying, *a self's entry, odd, and "
        "others' parities, even, one moment with each side*; and a self *a bi-coupling with 2-now-possibling*: an odd name and an even bi-coupling")

    # 3 · bi-coupled, at the two: the all-parities by odd and even
    tally, locs, opposite, by_kind, even_given, odd_sum = collections.Counter(), collections.Counter(), True, True, collections.defaultdict(set), {}
    tri = {}
    for lo, hi in itertools.combinations(range(1, UP_TO + 1), 2):
        kd = kind(lo, hi)
        tally[kd] += 1
        pair_at = set()
        for a in range(1, lo + 1):
            for b in range(1, hi + 1):
                soc, routes = k.at(lo, hi, a, b)
                r, m = c.the_round(ns, soc, routes)
                for _ in range(m - 1):
                    soc = ns["_17_next_existing"](soc, routes)
                rows = []
                for _ in range(4):
                    pa, pb = parities(soc, "A", lo), parities(soc, "B", hi)
                    rows.append((pa[0], pb[0], math.prod(pa), math.prod(pb)))
                    soc = ns["_17_next_existing"](soc, routes)
                locs[kd] += 1
                opposite &= r == 2 and all(x[0] != x[1] for x in rows)
                inv = lambda j: all(rows[t][j] != rows[t + 1][j] for t in range(3))
                given = lambda j: len({x[j] for x in rows}) == 1
                pair = [x[2] * x[3] for x in rows]
                by_kind &= (inv(2) if lo % 2 else given(2)) and (inv(3) if hi % 2 else given(3))
                by_kind &= all(pair[t] != pair[t + 1] for t in range(3)) if kd == "one odd and one even" else len(set(pair)) == 1
                if lo % 2 == 0:
                    even_given[lo].add(rows[0][2])
                if hi % 2 == 0:
                    even_given[hi].add(rows[0][3])
                pair_at.add("±" if kd == "one odd and one even" else ("+" if pair[0] > 0 else "−"))
        tri[(lo, hi)] = "".join(sorted(pair_at))
        if kd == "two odd":
            odd_sum[(lo + hi) % 4] = odd_sum.get((lo + hi) % 4, set()) | set(tri[(lo, hi)])
    own["tri"], own["tally"], own["locs"] = tri, dict(tally), dict(locs)
    phase = odd_sum == {0: {"+"}, 2: {"−"}}
    say("is" if opposite and by_kind and phase else "is-not", f"bi-coupled, me 1 with me 1: any two natural numbers 1 to {UP_TO}, all "
        f"{sum(tally.values())} pairs, from all {sum(locs.values()):,} locations, at the two the bi-coupling mes other-than one another at all "
        "moments; an odd universe's all-parity inverting at all moments, an even's given. One odd and one even, "
        f"{tally['one odd and one even']} pairs and {locs['one odd and one even']:,} locations: one all-parity inverting and one given, "
        "other-than-the-other, and the pair's all-parity inverting at all moments, as one me at the two. Two odd, "
        f"{tally['two odd']} pairs: both inverting, the pair's given, in phase at sums of four times a number and podal at sums two more. Two even, "
        f"{tally['two even']} pairs: both given, the pair's given")

    # 4 · the even's given at the two, from the bi-coupling
    gv = {n: sorted(v) for n, v in sorted(even_given.items())}
    own["even_given"] = {n: v[0] for n, v in gv.items()}
    ok = all(v == [(-1) ** (n // 2)] for n, v in gv.items())
    minus = [n for n, v in gv.items() if v == [-1]]
    plus = [n for n, v in gv.items() if v == [1]]
    say("found" if ok and plus else "is-not", f"an even universe's all-parity at the two, given by the bi-coupling: {c.join([f'the {n}' for n in minus])}'s −, "
        f"its opening's; {c.join([f'the {n}' for n in plus])}'s +, other-than its opening's: the alternation's, at all locations of all pairs")

    # 5 · the two dots on the torusing surface, alone and at the two
    dots = {}
    ok = True
    for (lo, hi), kd in THREE_WAYS:
        alone = {(x[1], x[2]) for x in t78.dots(ns, *t78.side_at(lo, hi, 1, 1), lo, hi, 4 * hi + 2)}
        r, m = c.the_round(ns, *k.at(lo, hi, 1, 1))
        two = {(x[1], x[2]) for x in t78.dots(ns, *k.at(lo, hi, 1, 1), lo, hi, m + 6) if x[0] >= m + 1}
        dots[(lo, hi)] = (sorted(alone), sorted(two), m)
        a_rows, a_cols = {x for x, _ in alone}, {y for _, y in alone}
        if kd == "one odd and one even":
            ok &= len(alone) == 4 and len(a_cols) == 1 and len(two) == 2 and len({y for _, y in two}) == 1
        elif kd == "two odd":
            ok &= len(alone) == 4 and len(a_rows) == 4 and len(a_cols) == 4 and len(two) == 2
        else:
            ok &= len(alone) == 1 and len(two) == 1
    own["dots"] = dots
    say("is" if ok else "is-not", "the two dots on the torusing surface, the 74th's circle by its circle, the 78th's, at the 5 and the 4, the 5 and the 7, "
        "and the 4 and the 6, one − at me 1 apiece: alone, one odd and one even a line of the odd's circle at one point of the even's, all four "
        "of its points; two odd the 78th's straight line; two even one point. At the two, one odd and one even two points of the odd's circle "
        "at the even's one point; two odd two points; two even one point")

    # 6 · the 81st's explaining at all three
    expl = collections.Counter()
    for lo, hi in itertools.combinations(range(1, UP_TO + 1), 2):
        for a in range(1, lo + 1):
            for b in range(1, hi + 1):
                expl[(kind(lo, hi), t81.explained(*t81.spiralled(ns, *k.at(lo, hi, a, b), [("A", lo), ("B", hi)])))] += 1
    own["explained"] = dict(expl)
    ok = all(v for (kd, e), v in expl.items() if e) and not [kd for (kd, e) in expl if not e]
    say("found" if ok else "is-not", "the 81st's explaining at all three: one odd and one even, two odd and two even come to the two at all their "
        f"locations, {c.join([f'{expl[(kd, True)]:,}' for kd in ('one odd and one even', 'two odd', 'two even')])}, the moment by the crossing: "
        "the other-than-the-other is at the all-parities, the living conditions, and not at the coming to the two")

    # 7 · the alone and the two rows, the drawing's
    rows_alone = {}
    for n in ALONE:
        soc, routes = c.spiral(n, "A")
        rs = []
        for _ in range(ROWS):
            ps = parities(soc, "A", n)
            rs.append((ps, the_one_me(ps)[0], math.prod(ps)))
            soc = ns["_17_next_existing"](soc, routes)
        rows_alone[n] = rs
    strips = {}
    for (lo, hi), kd in THREE_WAYS:
        soc, routes = k.at(lo, hi, 1, 1)
        r, m = c.the_round(ns, soc, routes)
        st = []
        for _ in range(m + 4):
            pa, pb = parities(soc, "A", lo), parities(soc, "B", hi)
            st.append((math.prod(pa), math.prod(pb)))
            soc = ns["_17_next_existing"](soc, routes)
        strips[(lo, hi)] = (st, m)
    own["alone"], own["strips"] = rows_alone, strips
    say("is", f"the drawing's rows: the 5 and the 4 alone, moments 1 to {ROWS}, the 5's one me its all-parity and the 4's all-parity −; and the 5 and "
        f"the 4, the 5 and the 7, and the 4 and the 6 bi-coupled, one − at me 1 apiece, the two at {c.join([str(strips[x][1]) for x, _ in THREE_WAYS])}")

    # 8 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 82]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"other-than-the-other|male number|female number|the one me is all-parity", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: the other-than-the-other bi-coupling, and "
        "a male number and a female, in none")

    # 9 · the drawing's own
    say("placing", "which of an odd and an even is the male number and which the female, a partner's: the drawing names neither, with *Either parent "
        "can be odd: odd offers bi-coupling and even accepts*, v408primes' page of a partner's naming; the spirals alone as rows, the all-parities "
        "as strips, the pairs as a triangle and the dots as three torusing surfaces: the drawing's own")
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
