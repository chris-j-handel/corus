"""v411illustrating · the check of the 87th drawing: the even universes line the me-nows up, a spiral of pairs linked at the even's me 1.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_even_universes_line_the_me_nows_up_linked_at_the_even_s_me_1.py .

A partner's saying of 30 November, 04:34, at this session: *yes continue*, at this session's next as said: what in the
openings lines the me-nows up along a spiral of pairs, the 84th's 93 of 480. This check opens Exhibit ONE's living file
and executes its code as the file has it, at the 84th's spiral of pairs: an odd universe and an even universe bi-coupled
me 1 with me 1, both observing, a pair; pair j's link me, its odd's me 1 or its even's me 1, reaching pair j + 1's link me
by its 6, round the spiral of pairs. Here an opening is any parity at any me: all openings of eight small spirals, at both
links. It says a line apiece of what the 87th drawing draws: is, is-not, found or a placing. The drawing's numbers are
made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, from 1, the opening.
"""
import collections, glob, importlib.util, itertools, math, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_84", os.path.join(HERE, "check_a_spiral_of_me_nows_a_me_one_odd_and_one_even_universe_squeezed_inward.py"))
t84 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t84)
c = t84.c
S307 = ("With an even spiral, from an opening of each self with a parity inverting one to the next along, each self inverts with each moment, "
        "its parities again each second moment, a spiral of two in its own inverting")
FAMILIES = ((1, 2, 2), (1, 2, 3), (1, 2, 4), (3, 2, 2), (3, 2, 3), (1, 4, 2), (5, 2, 2), (3, 4, 2))   # the odd, the even, the pairs
SHOWN = (3, 2, 4)                                                                                     # the drawing's spirals: four pairs of the 3 and the 2
PANEL1 = (3, 4, ((1, 1, -1), (1, -1, 1, -1)), ((1, 1, -1), (1, -1, 1, 1)), 14)                         # a pair of the 3 and the 4 from two openings
parity = lambda st: dict(st[0])["s"]


def built(n, odd, even, link, opening):
    """The 84th's spiral of n pairs, its parities as the opening has them: a pair apiece, (the odd's parities, the even's)."""
    soc, routes = t84.squeezed(n, odd, even, link)
    for j, (xo, ye) in enumerate(opening, start=1):
        for i in range(1, odd + 1):
            soc[(("O", j), i)] = ([("s", xo[i - 1])], [])
        for i in range(1, even + 1):
            soc[(("E", j), i)] = ([("s", ye[i - 1])], [])
    return soc, routes


def inverting_along(ps):
    """Parities inverting one to the next along, round the spiral: all mes in a row other-than one another."""
    return all(ps[i] != ps[(i + 1) % len(ps)] for i in range(len(ps)))


def executed(ns, n, odd, even, link, opening):
    """To the two and two moments on: the round, its moment, the even universes' stays, and the state at moment m + 2."""
    soc, routes = built(n, odd, even, link, opening)
    r, m = c.the_round(ns, soc, routes, cap=50000)
    stayed = [False] * n
    for _ in range(m + 1):
        nxt = ns["_17_next_existing"](soc, routes)
        for j in range(1, n + 1):
            stayed[j - 1] |= any(parity(soc[(("E", j), i)]) == parity(nxt[(("E", j), i)]) for i in range(1, even + 1))
        soc = nxt
    return r, m, stayed, soc


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name

    # 1 · Exhibit ONE's own: a me stays at its prior's parity surfacing alone; parities inverting one to the next along
    ok = said("if _15_next_observing != 0 and (_15_next_observing > 0) == (_7_now_observing > 0):", src)
    ok &= said("_12_next_co_same_existing[_4_now_co_same_existing] = 0", src)
    ok &= said("Its selves' parities invert one to the next along and across.", src) and said("with an even number, 2;", src)
    say("is" if ok else "is-not", f"Exhibit ONE's own, in {name}: a me stays at its prior's parity surfacing alone, *_12_next_co_same_existing"
        "[_4_now_co_same_existing] = 0*, and inverts otherwise; its words of a pattern, *Its selves' parities invert one to the next along and "
        "across*, and of a spiral alone, its parities along again *with an even number, 2*")
    versions = sorted(glob.glob(os.path.join(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md")),
                      key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    thirty = open(versions[-1], encoding="utf-8").read() if versions else ""
    own["thirty"] = os.path.basename(versions[-1]) if versions else ""
    ok = said(S307, thirty) and said("With an odd spiral a 0 a self shares with 10 sits with one like pair and moves one self on each second moment", thirty)
    say("is" if ok else "is-not", f"Exhibit THIRTY's own, in {own['thirty']}: its 307 of an even spiral alone, *{S307}*; and its 306 of a like pair, "
        + "*With an odd spiral a 0 a self shares with 10 sits with one like pair and moves one self on each second moment*")

    # 2, 3 and 4 · all openings of eight small spirals, at both links
    tally = collections.Counter()
    for odd, even, n in FAMILIES:
        cells = [(xo, ye) for xo in itertools.product((1, -1), repeat=odd) for ye in itertools.product((1, -1), repeat=even)]
        sign = (-1) ** ((odd * (odd - 1) + even * (even - 1)) // 2)
        for link in ("even", "odd"):
            for opening in itertools.product(cells, repeat=n):
                r, m, stayed, soc = executed(ns, n, odd, even, link, opening)
                tally[(link, "spirals")] += 1
                if r != 2:
                    one = len({v for xo, ye in opening for v in xo + ye}) == 1
                    tally[(link, "four", one)] += r == 4
                    tally[(link, "other round")] += r != 4
                    continue
                tally[(link, "two")] += 1
                x1 = [parity(soc[(("O", j), 1)]) for j in range(1, n + 1)]
                y1 = [parity(soc[(("E", j), 1)]) for j in range(1, n + 1)]
                nows = t84.me_nows(soc, n, odd, even)
                tally[(link, "me-now the odd's me 1")] += all(nows[j] == x1[j] * sign for j in range(n))
                tally[(link, "odd's me 1 other-than even's")] += all(a != b for a, b in zip(x1, y1))
                held = [j for j in range(n) if x1[j] == y1[j]]
                tally[(link, "pairs held by the link")] += len(held)
                tally[(link, "held, other-than the pair ahead")] += sum(x1[j] != x1[j - 1] for j in held)
                for j, (xo, ye) in enumerate(opening):
                    if inverting_along(ye):
                        tally[(link, "inverting evens")] += 1
                        tally[(link, "inverting evens never stay")] += not stayed[j]
                        tally[(link, "inverting evens' me 1 the opening's")] += y1[j] == ye[0] * (-1) ** (m + 1)
                if all(inverting_along(ye) for _, ye in opening):
                    opened = [ye[0] for _, ye in opening]
                    tally[(link, "all evens inverting")] += 1
                    tally[(link, "line-up the evens'")] += all((nows[j] != nows[(j + 1) % n]) == (opened[j] != opened[(j + 1) % n]) for j in range(n))
    own["tally"] = dict(tally)
    T = lambda *key: tally.get(key, 0)
    total = T("even", "spirals")
    ok = T("even", "two") + T("even", "four", True) == total and T("even", "four", False) == 0 and T("even", "other round") == 0
    ok &= T("even", "me-now the odd's me 1") == T("even", "two") == T("even", "odd's me 1 other-than even's")
    sizes = ", ".join(f"{n} of the {o} and the {e}" for o, e, n in FAMILIES)
    say("is" if ok else "is-not", f"executed at all {total:,} openings of {len(FAMILIES)} spirals of pairs, any parity at any me, {sizes}, linked at the "
        f"even's me 1: all come to the round of two but the {T('even', 'four', True)} openings of one parity, a round of four; at the two a pair's me-now "
        "is its odd's me 1, inverted or not by its sizes alone, and its odd's me 1 other-than its even's me 1: the me-nows line up as the even me 1s")
    ok = all(T(l_, "inverting evens never stay") == T(l_, "inverting evens") == T(l_, "inverting evens' me 1 the opening's") for l_ in ("even", "odd"))
    say("is" if ok else "is-not", f"an even universe opening with its parities inverting one to the next along never stays, at both links: "
        f"{T('even', 'inverting evens') + T('odd', 'inverting evens'):,} of them at the two; its me 1 at a moment is its opening's, inverted a moment: "
        "Exhibit THIRTY's 307, bi-coupled in a pair and linked in a spiral of pairs")
    ok = T("even", "line-up the evens'") == T("even", "all evens inverting") > 0
    say("is" if ok else "is-not", f"linked at the even's me 1, at all {T('even', 'all evens inverting'):,} openings with all even universes opening inverting one to the next along: "
        "the me-nows line up as the evens open, two pairs in a row other-than one another at all moments of the two with their even me 1s opening "
        "other-than one another, and at no other")
    own["odd_link"] = (T("odd", "two"), T("odd", "two") - T("odd", "odd's me 1 other-than even's"), T("odd", "all evens inverting"),
                       T("odd", "line-up the evens'"), T("odd", "four", True) + T("odd", "four", False), T("odd", "four", True))
    two_o, same_o, all_o, lined_o, four_o, four_one = own["odd_link"]
    ok = T("odd", "me-now the odd's me 1") == two_o and same_o > 0 and lined_o < all_o and T("odd", "other round") == 0
    say("found" if ok else "is-not", f"linked at the odd's me 1, the link parts at an odd's me 1 in place of its across: at the two an odd's me 1 has one "
        f"parity with its even's at {same_o:,} of {two_o:,} spirals, and the line-up is the evens' at {lined_o:,} of {all_o:,} openings; {four_o} spirals "
        f"come to a round of four, {four_one} of them of one parity; the me-nows line up as the odd me 1s at all")
    held, held_ok = T("odd", "pairs held by the link"), T("odd", "held, other-than the pair ahead")
    own["held"] = (held, held_ok)
    say("is" if held == held_ok > 0 and T("even", "pairs held by the link") == 0 else "is-not", f"at the two a me 1 inverts with any parity "
        f"reaching it other-than its prior: linked at the odd's me 1, a pair whose odd's me 1 has one parity with its even's is other-than the pair "
        f"ahead of it on the link, {held_ok:,} of {held:,} pairs; linked at the even's me 1, no pair at one parity")

    # 5 · the 84th's 93 of 480 again, by its own sequence of openings
    rnd = random.Random(84)
    tried, alt, sub, sub_ok, sub_alt = 0, 0, 0, 0, 0
    for odd, even in ((3, 2), (5, 4), (3, 4), (7, 2)):
        for n in (3, 4, 5):
            for link in ("odd", "even"):
                for _ in range(20):
                    opening, b1 = [], []
                    for j in range(1, n + 1):
                        pos = [rnd.randint(1, size) for size in (odd, even)]
                        opening.append((tuple(-1 if i == pos[0] else 1 for i in range(1, odd + 1)),
                                        tuple(-1 if i == pos[1] else 1 for i in range(1, even + 1))))
                    r, m, stayed, soc = executed(ns, n, odd, even, link, opening)
                    nows = t84.me_nows(soc, n, odd, even)
                    alternates = t84.alternating(nows) == n
                    tried += 1; alt += alternates
                    if even == 2 and link == "even":
                        opened = [ye[0] for _, ye in opening]
                        sub += 1; sub_alt += alternates
                        sub_ok += alternates == (t84.alternating(opened) == n)
    own["the84th"] = (tried, alt, sub, sub_alt)
    ok = tried == 480 and alt == 93 and sub_ok == sub == 120
    say("found" if ok else "is-not", f"the 84th's {tried} openings again, by its own sequence, one − at a random me of all universes: {alt} alternate. At its "
        f"{sub} spirals of the 3 and the 2 or the 7 and the 2 linked at the even, their evens of two mes inverting one to the next along, {sub_alt} "
        "alternate: those whose even me 1s alternate along from pair 1, and no other. The rest, linked at the odd or with evens of four mes, by the "
        "stays on the way")

    # 6 · the drawing's figures
    odd, even, (xa, ya), (xb, yb), steps = PANEL1
    figs = []
    for xo, ye in ((xa, ya), (xb, yb)):
        soc, routes = built(1, odd, even, "even", [(xo, ye)])
        routes.pop(((("E", 1), 1), 6), None)
        r1, m1 = c.the_round(ns, soc, routes, cap=50000)
        grid, stays = [], []
        for _ in range(steps):
            nxt = ns["_17_next_existing"](soc, routes)
            grid.append([parity(soc[(("E", 1), i)]) for i in range(1, even + 1)])
            stays.append([parity(soc[(("E", 1), i)]) == parity(nxt[(("E", 1), i)]) for i in range(1, even + 1)])
            soc = nxt
        figs.append((xo, ye, grid, stays, m1))
    own["panel1"] = figs
    n_, o_, e_ = SHOWN[2], SHOWN[0], SHOWN[1]
    evens_a = [(-1, 1), (1, -1), (-1, 1), (1, -1)]
    evens_b = [(-1, 1), (-1, 1), (1, -1), (1, -1)]
    shown = None
    for odds in itertools.product(list(itertools.product((1, -1), repeat=o_)), repeat=n_):
        r, m, stayed, soc = executed(ns, n_, o_, e_, "odd", list(zip(odds, evens_b)))
        nows = t84.me_nows(soc, n_, o_, e_)
        if r == 2 and t84.alternating(nows) == n_:
            shown = odds
            break
    rows, why, why_ok = {}, {}, True
    for tag, link, evens in (("A", "even", evens_a), ("B", "even", evens_b), ("C", "odd", evens_b)):
        opening = list(zip(shown, evens))
        soc, routes = built(n_, o_, e_, link, opening)
        r, m = c.the_round(ns, soc, routes, cap=50000)
        strip = []
        for t_ in range(1, m + 7):
            strip.append(t84.me_nows(soc, n_, o_, e_))
            if t_ == m:
                at_two = soc
            soc = ns["_17_next_existing"](soc, routes)
        rows[tag] = (link, opening, strip, m)
        if tag in ("A", "C"):
            pp = lambda tg, j, i: parity(at_two[((tg, j), i)])
            x1 = [pp("O", j, 1) for j in range(1, n_ + 1)]; y1 = [pp("E", j, 1) for j in range(1, n_ + 1)]
            j = 2 if tag == "A" else 1 + next(i for i in range(n_) if x1[i] == y1[i])
            ahead = (j - 2) % n_ + 1
            mes = {}
            for tg, size, other in (("O", o_, "E"), ("E", e_, "O")):
                came = [("along", pp(tg, j, size)), ("across", pp(other, j, 1))]
                if (tg == "O") == (link == "odd"):
                    came.append(("link", pp(tg, ahead, 1)))
                got = sorted(v for _, v in at_two[((tg, j), 1)][1] if v != 0)
                why_ok &= got == sorted(v for _, v in came)
                mes[tg] = (pp(tg, j, 1), came, pp(tg, j, 1) != parity(ns["_17_next_existing"](at_two, routes)[((tg, j), 1)]))
            why[tag] = (j, ahead, mes, [pp("O", i, 1) for i in range(1, n_ + 1)], [pp("E", i, 1) for i in range(1, n_ + 1)])
    own["shown"], own["why"] = rows, why
    lined = lambda tag: [rows[tag][2][rows[tag][3] - 1][j] for j in range(n_)]
    ok = shown is not None and t84.alternating(lined("A")) == n_ and lined("B")[0] == lined("B")[1] != lined("B")[2] == lined("B")[3]
    ok &= t84.alternating(lined("C")) == n_ and why_ok and all(inv for tag in why for _, _, inv in why[tag][2].values())
    pm = lambda ps: "".join("+" if v > 0 else "−" for v in ps)
    own["odds_shown"] = shown
    say("found" if ok else "is-not", f"drawn: four pairs of the 3 and the 2, their odds opening {', '.join(pm(x) for x in shown)}; linked at the even, evens "
        "opening −, +, −, + at me 1, the me-nows alternate at the two; evens opening −, −, +, +, they line up two and two; linked at the odd, evens "
        "opening −, −, +, +, they alternate")

    # 7 · the set's artboards ahead
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 87]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"never stays|even universes line", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: an even universe never staying, "
        "the even universes lining the me-nows up, in none")

    # 8 · the drawing's own
    say("placing", "the even universes named as lining the me-nows up, by the drawing; the grids, the strips and the four pairs as figures: "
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
