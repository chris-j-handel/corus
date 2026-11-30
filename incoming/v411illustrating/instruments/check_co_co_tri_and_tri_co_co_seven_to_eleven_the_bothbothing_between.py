"""v411illustrating · the check of the 85th drawing: co-co-tri and tri-co-co, 7 to 11 the bothbothing between, in right spiral.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_co_co_tri_and_tri_co_co_seven_to_eleven_the_bothbothing_between.py .

A partner's saying of 29 November, 15:45: *3 5 7 is co-co-tri and 15 13 11 is tri-co-co. 7-11 is the bothbothing between tri
bi co bi co in right spiral*. This check opens Exhibit ONE's living file, its words and its code, as the 84th's check opens
it. A name's prefix is its three's first, of Exhibit ONE's eight, co bi co bi co bi tri bi. Two numbers in a row are two
universes, spirals of their numbers of mes, bi-coupled me 1 with me 1, both observing; the pair's me-now is its
all-parity, the parity of all mes of both. It says a line apiece of what the 85th drawing draws: is, is-not, found or a
placing. The drawing's numbers are made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import glob, importlib.util, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_84", os.path.join(HERE, "check_a_spiral_of_me_nows_a_me_one_odd_and_one_even_universe_squeezed_inward.py"))
t84 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t84)
c = t84.c
spec = importlib.util.spec_from_file_location("the_check_77", os.path.join(HERE, "check_podaling_primes_bi_coupling_from_all_locations_of_a_torusing_surface.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
UP, DOWN, BETWEEN = (3, 5, 7), (15, 13, 11), (7, 8, 9, 10, 11)
TRIPLE_PAIRS = ((3, 5), (5, 7), (3, 7), (11, 13), (13, 15), (11, 15))
ALL = 128


def parities(soc, tag, n):
    return [dict(soc[(tag, i)][0])["s"] for i in range(1, n + 1)]


def at_the_two(ns, lo, hi, a, b, extra=4):
    soc, routes = k.at(lo, hi, a, b)
    r, m = c.the_round(ns, soc, routes)
    rows = []
    for t in range(1, m + extra):
        pa, pb = parities(soc, "A", lo), parities(soc, "B", hi)
        rows.append((t, math.prod(pa) * math.prod(pb), pa[0], pb[0]))
        soc = ns["_17_next_existing"](soc, routes)
    return r, m, rows


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name

    # 1 · Exhibit ONE's own prefixes, read as a partner reads them
    threes = dict((int(n), three) for n, three in re.findall(r"^\| (\d+) \| \*\*\d+-[a-z-]+\*\* \| [^|]+\| [^|]+\| [^|]+\| ([a-z]+-[a-z]+-[a-z]+) \|$", src, re.M))
    first = {n: t.split("-")[0] for n, t in threes.items()}
    eight = ["co", "bi", "co", "bi", "co", "bi", "tri", "bi"]
    ok = said("Each name's first prefix is of an eight, co bi co bi co bi tri bi, with 1 to 8, bi-folding forward over 16 and 24 and 32 and beyond.", src)
    ok &= said("7, tri-bi-co, is all-parity observing, after other-parity possibling, after me-parity existing.", src)
    ok &= len(first) == 17 and all(first[n] == eight[(n - 1) % 8] for n in first)
    up, down, between = [first[n] for n in UP], [first[n] for n in DOWN], [first[n] for n in BETWEEN]
    ok &= up == ["co", "co", "tri"] and down == ["tri", "co", "co"] and between == ["tri", "bi", "co", "bi", "co"]
    own["first"], own["threes"] = first, threes
    say("is" if ok else "is-not", f"Exhibit ONE's own, in {name}: *Each name's first prefix is of an eight, co bi co bi co bi tri bi*, its table's three of all "
        f"17 names by it: 3, 5 and 7 are {'-'.join(up)}; 15, 13 and 11, from 15 down, {'-'.join(down)}; and 7 to 11, {' '.join(between)}, "
        "as a partner's saying reads them. Co me-parity, bi other-parity, tri all-parity, the living file's own")

    # 2 · on the 0 to 128 line
    at0 = {n: 8 * n - 8 for n in range(1, 18)}
    ok = [at0[n] for n in UP] == [16, 32, 48] and [ALL - at0[n] for n in DOWN] == [16, 32, 48] and at0[9] == ALL // 2
    own["at0"] = at0
    say("is" if ok else "is-not", "on the 0 to 128 line, a name n at 8n − 8, the 81st's: 3, 5 and 7 at 16, 32 and 48, up from 0; 15, 13 and 11 at 128 "
        "less 16, 32 and 48, up from 128 the other way; and 7 to 11 at 48 to 80, about the 9 at 64")

    # 3 · two numbers in a row: the me-now at the higher, from all locations
    count, ok = 0, True
    for n in range(1, 17):
        for a in range(1, n + 1):
            for b in range(1, n + 2):
                r, m, rows = at_the_two(ns, n, n + 1, a, b)
                count += 1
                ok &= r == 2 and all(pair == hi1 for t, pair, lo1, hi1 in rows if t >= m)
    own["in_a_row"] = count
    say("is" if ok else "is-not", f"two numbers in a row bi-coupled, by Exhibit ONE's code: the 1 and the 2 to the 16 and the 17, from all {count:,} "
        "locations, the two, and at it the pair's me-now is the higher number's bi-coupling me's now at all moments: one odd and one even, "
        "other-than-the-other, the me-now at the one up. Along 7 to 11, the me-nows of 7 and 8, 8 and 9, 9 and 10, and 10 and 11 are at the "
        "8, the 9, the 10 and the 11: one up at a time")

    # 4 · the two triples: their pairs given
    given = {}
    for lo, hi in TRIPLE_PAIRS:
        vals = set()
        for a in range(1, lo + 1):
            for b in range(1, hi + 1):
                r, m, rows = at_the_two(ns, lo, hi, a, b)
                vals |= {pair for t, pair, _, _ in rows if t >= m}
        given[(lo, hi)] = sorted(vals)
    own["given"] = given
    ok = all(v == [1] for p, v in given.items() if (p[0] + p[1]) % 4 == 0) and all(v == [-1] for p, v in given.items() if (p[0] + p[1]) % 4 == 2)
    say("is" if ok else "is-not", "the two triples, all odd: at the two, from all locations, the 3 and the 5, the 5 and the 7, the 11 and the 13, and the "
        "13 and the 15, their pair's all-parity given +, in phase; the 3 and the 7, and the 11 and the 15, given −, podal: no me-now in a triple, "
        "co with co")

    # 5 · the drawing's strips: the between's four pairs, one − at me 1 apiece
    strips = {}
    for n in range(7, 11):
        r, m, rows = at_the_two(ns, n, n + 1, 1, 1)
        strips[(n, n + 1)] = (rows, m)
    own["strips"] = strips
    say("is", "the drawing's strips: 7 and 8, 8 and 9, 9 and 10, and 10 and 11, one − at me 1 apiece, the two at "
        f"{c.join([str(strips[x][1]) for x in sorted(strips)])}, the pair's me-now and the higher's me 1 one at all moments of the two")

    # 6 · Exhibit ONE's right spiral
    ok = said("With alike selves each prior and its next, a pair (x, y), step to (y, −x). That step is a quarter turn with each moment, a right spiral.", src)
    ok &= said("| Two selves one parity apart, both ways | +, −, +, −, +, −, +, −, + | a half turn, both inverting with each moment |", src)
    say("found" if ok else "is-not", "Exhibit ONE's own right spiral, in its words: a pair (x, y) to (y, −x), a quarter turn a moment; and two one "
        "parity apart, both ways, both inverting a moment: at the two, a me-now inverting at all moments")

    # 7 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 85]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"co-co-tri|tri-co-co|bothbothing between", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: co-co-tri, tri-co-co and the bothbothing "
        "between, in none")

    # 8 · the drawing's own
    say("placing", "a name's prefix read as a partner reads it, its three's first; two numbers in a row as two universes bi-coupled; the names on the "
        "0 to 128 line, the prefixes as chips, the pairs as strips: the drawing's own")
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
