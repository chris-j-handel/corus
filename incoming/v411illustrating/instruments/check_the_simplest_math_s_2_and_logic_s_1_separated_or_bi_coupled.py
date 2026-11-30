"""v411illustrating · the check of the 94th drawing: the simplest, logic's 1 and math's 2, separated or bi-coupled.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_the_simplest_math_s_2_and_logic_s_1_separated_or_bi_coupled.py .

A partner's saying of 30 November, 09:19, at this session, as said:
*we are aiming at the simplest method of showing math and logic are not possible co-and-same-existing. this is central to*
*the origin separation of bothbothing into two universes with no method of bi-coupling. neither sees themselves as even*
*in the odd even of the other-thans nows*
With v412pvnp's co-chain's naming, math the evens and logic the odds, and the 88th drawing's: a universe a spiral of mes,
me i giving along to me i + 1 by its 9, the last to me 1; bi-coupled, two universes' me 1s reaching one another by their 10.

This check opens Exhibit ONE's living file and executes its code as the file has it, at the smallest universes: logic's 1,
one me reaching itself along, and math's 2, two mes reaching one another along. Separated, with no bi-coupling; bi-coupled,
the 1 and the 2, one odd and one even; and two of a kind bi-coupled, the 1 and the 1, the 2 and the 2, no even one with
an odd. The all-parity at a now is −1 raised to its other-thans, its mes at −. Living: the all-parity odd and even by turns
at all nows of its round, prior and next one parity, now the other: same-existing. It says a line apiece of what the 94th
drawing draws: is, is-not, found or a placing. The drawing's numbers are made here. It writes no file.
"""
import glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_88", os.path.join(HERE, "check_math_and_logic_away_from_the_origin_and_bothbothing.py"))
t88 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t88)
c, universes, at_round = t88.c, t88.universes, t88.at_round
NOWS = 12
SHOWN = (("the 1 alone, logic's", (1,), ((1,),), False),
         ("the 2 alone, math's", (2,), ((1, -1),), False),
         ("the 1 and the 2 bi-coupled", (1, 2), ((1,), (-1, 1)), True),
         ("the 1 and the 1 bi-coupled", (1, 1), ((1,), (-1,)), True),
         ("the 2 and the 2 bi-coupled", (2, 2), ((1, -1), (-1, 1)), True))


def rows(ns, sizes, opening, across, nows=NOWS):
    """Its mes' parities and its all-parity, a now apiece from the opening, now 1."""
    soc, routes = universes(sizes, opening, across)
    out = []
    for _ in range(nows):
        ps = [dict(soc[k][0])["s"] for k in sorted(soc)]
        out.append((ps, math.prod(ps)))
        soc = ns["_17_next_existing"](soc, routes)
    return out


def tally(ns, sizes, across):
    """At all openings: how many are living, and how many of one parity."""
    living = one = n = 0
    for opening in itertools.product(*[list(itertools.product((1, -1), repeat=m)) for m in sizes]):
        r, all_mes, all_parity = at_round(ns, sizes, opening, across)
        n += 1
        living += all_parity
        one += len({p for o in opening for p in o}) == 1
    return n, living, one


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    name, src, ns = c.the_code(root)
    own["file"] = name
    cell = ns["_1_now_existing"]

    # 1 · at the origin, one cell's two cases
    logic = cell([("s", 1)], [])
    maths = cell([], [("s", 1)])
    ok = logic == ([("s", -1)], [("s", -1)]) and maths == ([("s", 1)], [("s", 1)])
    say("is" if ok else "is-not", "at the origin, Exhibit ONE's cell alone, the 88th's: a me with its prior + and no parity reaching it is −, its other-than, next, "
        "logic's case; a me with no prior and a + reaching it is +, the + it is given, next, math's case")

    # 2 · separated: the 1 alone and the 2 alone
    t1, t2 = tally(ns, (1,), False), tally(ns, (2,), False)
    own["alone"] = {1: t1, 2: t2}
    r1 = rows(ns, (1,), ((1,),), False)
    r2 = rows(ns, (2,), ((1, -1),), False)
    ok = t1[1] == 0 == t2[1] and [a for _, a in r1[:8]] == [1, -1, -1, 1, 1, -1, -1, 1] and {a for _, a in r2} == {-1}
    say("is" if ok else "is-not", "separated, with no bi-coupling, at all their openings: logic's 1, one me reaching itself along, its own other-than back at it, has its "
        "all-parity turning at one now of two, +, −, −, +; math's 2, two mes reaching one another along, has its all-parity one parity at all nows. Neither is odd "
        "and even by turns at all nows: neither is living")

    # 3 · bi-coupled: the 1 and the 2, one odd and one even
    t12 = tally(ns, (1, 2), True)
    r12 = rows(ns, (1, 2), ((1,), (-1, 1)), True)
    ok = t12 == (8, 6, 2) and all(r12[k][1] != r12[k + 1][1] for k in range(NOWS - 1)) and all(
        all(p != q for p, q in zip(r12[k][0], r12[k + 1][0])) for k in range(NOWS - 1))
    own["12"] = t12
    say("is" if ok else "is-not", "bothbothing, the 1 and the 2 bi-coupled me 1 with me 1, three mes: at all 6 openings of two parities, all three mes invert at all "
        "nows of the round and the all-parity is odd and even by turns at all nows: living, prior and next one parity, now the other; opened 1's +, 2's −, + it "
        "is living from now 1. At the 2 openings of one parity it is not")

    # 4 · neither even: two of a kind bi-coupled
    t11, t22, t13 = tally(ns, (1, 1), True), tally(ns, (2, 2), True), tally(ns, (1, 3), True)
    own["kind"] = {"1 and 1": t11, "2 and 2": t22, "1 and 3": t13}
    ok = t11[1] == t22[1] == t13[1] == 0
    say("is" if ok else "is-not", "no even one with an odd, two of a kind bi-coupled: the 1 and the 1 at all 4 openings, the 2 and the 2 at all 16, and the 1 and the 3 "
        "at all 16: the all-parity never odd and even by turns at all nows, an even number of mes: not living. No method of bi-coupling makes them living")

    # 5 · past the smallest
    alone_n = alone_living = 0
    for n in range(1, 11):
        tn = tally(ns, (n,), False)
        alone_n += tn[0]; alone_living += tn[1]
    kinds = {"one odd and one even": [0, 0, 0], "two odd": [0, 0, 0], "two even": [0, 0, 0]}
    for a in range(1, 7):
        for b in range(a, 7):
            k = "one odd and one even" if (a + b) % 2 else ("two odd" if a % 2 else "two even")
            n, living, one = tally(ns, (a, b), True)
            kinds[k][0] += n; kinds[k][1] += living; kinds[k][2] += one
    oe = kinds["one odd and one even"]
    ok = alone_living == 0 and kinds["two odd"][1] == kinds["two even"][1] == 0 and oe[1] == oe[0] - oe[2]
    own["past"] = (alone_n, kinds)
    say("is" if ok else "is-not", f"past the smallest: alone, universes of 1 to 10 mes, at all {alone_n:,} openings, none living; bi-coupled, universes of 1 to 6 "
        f"mes apiece at all openings: two odd, {kinds['two odd'][0]:,}, and two even, {kinds['two even'][0]:,}, none living; one odd and one even, living at "
        f"all {oe[1]:,} openings of two parities, and not at the {oe[2]} of one parity")

    # 6 · found, and the drawing's own
    say("found", "the simplest method, three mes: separated, logic's 1 and math's 2 are neither of them living, and bi-coupled two of a kind, no even one with "
        "an odd, are not living either; the 1 and the 2 bi-coupled, one odd and one even, are: math and logic not possible co-and-same-existing as two "
        "universes, and same-existing bothbothed")
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 94]
    def words(p):
        t = "".join(open(p, encoding="utf-8"))
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"the 1 and the 2 bi-coupled|logic's 1 and math's 2", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: logic's 1 and math's 2, separated or bi-coupled, drawn in none")
    own["shown"] = {tag: (sizes, opening, across, rows(ns, sizes, opening, across)) for tag, sizes, opening, across in SHOWN}
    say("placing", "the 1 as logic's smallest universe and the 2 as math's, by the naming math the evens and logic the odds; a me's parity as a dot, + white and "
        "− dark, a now a column; the all-parity's row; the drawing's four parts")
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind_, t in lines:
        print(f"{kind_:8}{t}")
    tally_ = {}
    for kind_, _ in lines:
        tally_[kind_] = tally_.get(kind_, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {kind_}" for kind_, v in tally_.items()))
    sys.exit(1 if tally_.get("is-not") else 0)
