"""v411illustrating · the check of the 75th drawing: a spiral of five mes, one me other-than in a many with the four.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_a_spiral_of_five_mes_one_me_other_than.py .

A spiral of mes is Exhibit ONE's spiral of selves, resolved by its own code from its living file: a me's possibling
reaches its next me by its 9, and the last me's reaches me 1. A newborn number of mes is a number of them a newborn. With one − at the opener, me 1, and + at the other mes,
this check says a line apiece of what the 75th drawing draws: is, is-not, found or a placing. The drawing's numbers
are made here, and the maker draws what this check gives. It writes no file.

Its names: a me, a self of Exhibit ONE's tables; a moment, one 17-next-existing, counted from 1, the opening; a me's
prior, its 3-now-co-observing; a me's possibling, its 10-next-co-possibling; the other-than me, the one me whose prior
is other-than the priors of both mes at its sides; the many, the other mes; a round, the moments to a next of a state,
the moment dropped.
"""
import glob, itertools, os, re, sys

SYM = {1: "+", -1: "−", 0: "0"}
P = 5                      # the spiral the drawing has a moment a row, five mes
NEWBORNS = (3, 5, 7, 11)   # newborn numbers of mes: their rounds over all openings, and their families
NINE = 9                   # a newborn's square of mes: its rounds over all openings


def the_code(root):
    f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    src = open(f, encoding="utf-8").read()
    ns = {}
    exec(compile(re.search(r"```python\n(.*?)```", src, re.S).group(1), "exhibit_one_living", "exec"), ns)
    return os.path.basename(f), src, ns


def living(root, stem):
    f = max(glob.glob(os.path.join(root, stem + "_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    return open(f, encoding="utf-8").read()


def spiral(n, opening):
    return {i: ([("s", opening[i - 1])], []) for i in range(1, n + 1)}, {(i, 9): i % n + 1 for i in range(1, n + 1)}


def one_minus(n):
    return tuple(-1 if i == 0 else 1 for i in range(n))


def resolved(ns, n, opening, moments):
    """Priors and possiblings at moments 1 to moments, moment 1 the opening."""
    soc, routes = spiral(n, opening)
    priors, possiblings = [], []
    for _ in range(moments):
        priors.append(tuple(dict(soc[i][0])["s"] for i in range(1, n + 1)))
        possiblings.append(tuple(dict(ns["_1_now_existing"](*soc[i])[0]).get("s", 0) for i in range(1, n + 1)))
        soc = ns["_17_next_existing"](soc, routes)
    return priors, possiblings


def key(soc):
    return tuple((i, tuple(sorted(a)), tuple(sorted(b))) for i, (a, b) in sorted(soc.items()))


def its_round(ns, n, opening):
    soc, routes = spiral(n, opening)
    seen, m = {}, 0
    while key(soc) not in seen:
        seen[key(soc)] = m
        soc = ns["_17_next_existing"](soc, routes)
        m += 1
    return m - seen[key(soc)]


def other_than_mes(v):
    n = len(v)
    return [i + 1 for i in range(n) if v[i] != v[i - 1] and v[i] != v[(i + 1) % n]]


def join(xs):
    xs = [f"{x:,}" if isinstance(x, int) else str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def checks(root):
    lines, own = [], {}
    say = lambda kind, text: lines.append((kind, text))
    name, src, ns = the_code(root)
    own["file"] = name

    # 1 · a spiral of 5 mes: one me other-than, one me on at two moments
    priors, possiblings = resolved(ns, P, one_minus(P), 4 * P + 1)
    own["priors"], own["possiblings"] = priors, possiblings
    ot = [other_than_mes(v) for v in priors]
    own["other_than"] = [x[0] if len(x) == 1 else None for x in ot]
    ok = all(len(x) == 1 for x in ot) and all(ot[k][0] == (k // 2) % P + 1 for k in range(len(ot)))
    say("is" if ok else "is-not", f"a spiral of {P} mes, one − at the opener, by Exhibit ONE's code from {name}: at all {4 * P + 1} moments one me is "
        f"other-than both mes at its sides, the mes {join(own['other_than'][:8])} and on: one me on at two moments")

    # 2 · the many with the four, the spiral of one's prior; at odd sizes 3 to 39
    one, _ = resolved(ns, 1, (1,), 4 * 39 + 2)
    one = [v[0] for v in one]
    own["one"] = one[:4 * P + 1]
    many = lambda v: [x for i, x in enumerate(v) if i + 1 not in other_than_mes(v)]
    ok = True
    for n in range(3, 40, 2):
        pr, _ = resolved(ns, n, one_minus(n), 4 * n + 2)
        ok &= all(len(other_than_mes(v)) == 1 and set(many(v)) == {one[k]} for k, v in enumerate(pr))
    own["many"] = [many(v)[0] for v in priors]
    say("is" if ok else "is-not", "the many's parity at moment k is the spiral of one's prior at moment k, +, −, −, + and on: the four, at odd sizes "
        "3 to 39, all moments of a round and one more; at all of them one me other-than")

    # 3 · at twice the number of moments the opening's other-than, −1; at four times a next of the opening
    ok = True
    for n in range(3, 40, 2):
        pr, _ = resolved(ns, n, one_minus(n), 4 * n + 1)
        ok &= pr[2 * n] == tuple(-x for x in pr[0]) and pr[4 * n] == pr[0] and all(pr[k] != pr[0] and pr[k] != tuple(-x for x in pr[0]) for k in range(2, 2 * n))
    say("is" if ok else "is-not", f"at twice the number of moments and one all priors are the opening's other-than, −1, and at four times and one the opening's, 1, the moment "
        f"dropped: at {P} mes, moments {2 * P + 1} and {4 * P + 1}; at odd sizes 3 to 39")

    # 4 · over all openings, a newborn's two rounds; a 9's three
    rounds = {}
    for n in NEWBORNS + (NINE,):
        c = {}
        for o in itertools.product((1, -1), repeat=n):
            r = its_round(ns, n, o)
            c[r] = c.get(r, 0) + 1
        rounds[n] = dict(sorted(c.items()))
    own["rounds"] = rounds
    ok = all(rounds[p] == {4: 2, 4 * p: 2 ** p - 2} for p in NEWBORNS) and rounds[NINE] == {4: 2, 12: 6, 36: 504}
    say("is" if ok else "is-not", "over all openings, a newborn number of mes has two rounds alone, 4 at 2 openings and 4 by the number at all the others: "
        + "; ".join(f"{p}, {join([f'{r} at {k}' for r, k in rounds[p].items()])}" for p in NEWBORNS)
        + f". A 9 has three: {join([f'{r} at {k}' for r, k in rounds[NINE].items()])}")

    # 5 · the openings at a whole, families of the number by rotation: 5 divides 30, 7 divides 126
    rot = lambda v, s: v[s:] + v[:s]
    fam = {}
    ok = True
    for p in NEWBORNS:
        whole = [o for o in itertools.product((1, -1), repeat=p) if its_round(ns, p, o) == 4 * p]
        sizes = {len({rot(o, s) for s in range(p)}) for o in whole}
        families = {min(rot(o, s) for s in range(p)) for o in whole}
        fam[p] = len(families)
        ok &= sizes == {p} and len(families) * p == 2 ** p - 2 and all(its_round(ns, p, rot(o, 1)) == 4 * p for o in whole)
    own["families"] = fam
    say("is" if ok else "is-not", "the openings at a whole round are families of the number by rotation, a family the number of openings apiece: "
        + "; ".join(f"{p}, {fam[p]} families of {p}" for p in NEWBORNS) + ": the number divides 2 to the number, less 2, the field's little theorem of Fermat, "
        "as a number of a spiral's openings")

    # 6 · a 9 with an opening of period 3: a round of the 3 in it
    o9 = (-1, 1, 1) * 3
    pr9, _ = resolved(ns, NINE, o9, 13)
    own["nine"] = pr9
    ok = its_round(ns, NINE, o9) == 12 and pr9[12] == pr9[0] and all(other_than_mes(v) and len(other_than_mes(v)) == 3 for v in pr9)
    say("is" if ok else "is-not", "a 9 at the opening −, +, + three times: a round of 12, the 3's own, and three mes other-than at all moments, "
        "one in a three apiece: a round of a 3 in the 9")

    # 7 · Exhibit ONE's own table of a spiral, and Natural Mathematics
    table = dict((int(n), int(b)) for n, b in re.findall(r"\*\*Number of selves: (\d+)\*\* · \*a\*: [^·]+· \*b\*: (\d+)", src))
    four = living(root, "Exhibit_FOUR_Natural_Mathematics")
    ok = table.get(P) == 4 * P and "Four right spiral steps reach 1 again by parities, and by moments they reach none again" in four
    say("is" if ok else "is-not", f"Exhibit ONE's own table of a spiral says {table.get(P)} at {P} mes, of its opening; Natural Mathematics says four "
        "right spiral steps reach 1 again by parities, and by moments none again")

    # 8 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    number = lambda p: int(m.group(1)) if (m := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 75]            # the drawings ahead of this one: a later drawing naming it is no drawing of it
    named = [os.path.basename(p) for p in ahead if re.search(r"families of", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: a spiral's openings in families of its number, "
        "drawn in none")

    say("placing", "a grid of 21 moments for a spiral of 5 mes, the other-than me outlined and a dashed line through it; a strip of the many and "
        "the spiral of one; a table of rounds over all openings; a grid of the 9 at its opening of period 3: the drawing's own")
    return lines, own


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
