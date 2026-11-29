"""v411illustrating · the check of the 76th drawing: two spirals of mes observing one another.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py .

Two spirals of mes, Exhibit ONE's spirals of selves, resolved by its own code from its living file: in a spiral a me's
possibling reaches its next me along, by its 9, and the last me's reaches me 1. Observing one another, me 1 of the one
and me 1 of the other are a bi-coupling across: a me's possibling reaches the other spiral's me 1 by its 10, as Exhibit
ONE says across with 10-next-co-possibling. One − at the opener of a spiral, me 1, and + at its other mes. Three ways:
side by side, no me across; one observing, the observed's me 1 reaching the observer's; both observing, me 1 of the one
and me 1 of the other reaching one another. This check says a line apiece of what the 76th drawing draws: is, is-not, found or a placing. The drawing's
numbers are made here, and the maker draws what this check gives. It writes no file.

A moment is one 17-next-existing, counted from 1, the opening. A round is the moments to a next of the state of both
spirals, the moment dropped; the moment of a round is the moment from which the state is in it.
"""
import glob, itertools, os, re, sys

SYM = {1: "+", -1: "−", 0: "0"}
A, B = 3, 5                                   # the two spirals the drawing has a moment a row
NEWBORNS = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
WAYS = ("side by side", "one observing", "both observing")


def the_code(root):
    f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    src = open(f, encoding="utf-8").read()
    ns = {}
    exec(compile(re.search(r"```python\n(.*?)```", src, re.S).group(1), "exhibit_one_living", "exec"), ns)
    return os.path.basename(f), src, ns


def spiral(n, tag):
    opening = [-1] + [1] * (n - 1)
    return ({(tag, i): ([("s", opening[i - 1])], []) for i in range(1, n + 1)},
            {((tag, i), 9): (tag, i % n + 1) for i in range(1, n + 1)})


def two(a, b, way):
    sa, ra = spiral(a, "A")
    sb, rb = spiral(b, "B")
    routes = {**ra, **rb}
    if way != "side by side":
        routes[(("A", 1), 10)] = ("B", 1)             # the A's me 1 reaching the B's me 1 across: the B observing the A
    if way == "both observing":
        routes[(("B", 1), 10)] = ("A", 1)
    return {**sa, **sb}, routes


def key(soc, tag=None):
    return tuple((str(k), tuple(sorted(a)), tuple(sorted(b))) for k, (a, b) in sorted(soc.items(), key=lambda kv: str(kv[0])) if tag is None or k[0] == tag)


def the_round(ns, soc, routes, tag=None, cap=20000):
    """The round of the state (of both, or of one spiral's mes), and the moment it is in it from, counted from 1."""
    seen, m = {}, 0
    while m < cap:
        k = key(soc, tag)
        if k in seen:
            return m - seen[k], seen[k] + 1
        seen[k] = m
        soc = ns["_17_next_existing"](soc, routes)
        m += 1
    return None, None


def its_own_round(ns, soc, routes, tag):
    """A spiral's own round with both resolving: the least period of its mes' states in the round of both."""
    r, m = the_round(ns, soc, routes)
    for _ in range(m - 1):
        soc = ns["_17_next_existing"](soc, routes)
    seq = []
    for _ in range(r):
        seq.append(key(soc, tag))
        soc = ns["_17_next_existing"](soc, routes)
    return next(d for d in range(1, r + 1) if r % d == 0 and all(seq[k] == seq[(k + d) % r] for k in range(r)))


def priors(soc, tag, n):
    return tuple(dict(soc[(tag, i)][0])["s"] for i in range(1, n + 1))


def join(xs):
    xs = [f"{x:,}" if isinstance(x, int) else str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def checks(root):
    lines, own = [], {}
    say = lambda kind, text: lines.append((kind, text))
    name, src, ns = the_code(root)
    own["file"] = name

    # 1 · side by side: their own rounds, and both together, a torus
    ra, ma = the_round(ns, *spiral(A, "A"))
    rb, mb = the_round(ns, *spiral(B, "B"))
    rs, ms = the_round(ns, *two(A, B, "side by side"))
    soc, routes = two(A, B, "side by side")
    states_a, states_b, cells = {}, {}, []
    for m in range(1, ms + rs):
        if m >= ms:
            ka, kb = key(soc, "A"), key(soc, "B")
            ia, ib = states_a.setdefault(ka, len(states_a)), states_b.setdefault(kb, len(states_b))
            cells.append((ia, ib))
        soc = ns["_17_next_existing"](soc, routes)
    own["side"] = {"a": ra, "b": rb, "both": rs, "cells": cells}
    ok = (ra, rb) == (4 * A, 4 * B) and rs == 4 * A * B and len(set(cells)) == rs and len(states_a) == ra and len(states_b) == rb
    say("is" if ok else "is-not", f"side by side, not observing, a {A} and a {B}, one − at the opener apiece, by Exhibit ONE's code from {name}: "
        f"their own rounds {ra} and {rb}, and both a round of {rs}, the four once and both numbers; the two states at {len(set(cells))} of the "
        f"{ra * rb} cells of a torus of {ra} by {rb}")

    # 1b · side by side, one spiral of the product: v412primes' torus of mes, 15 at 3 and 5, 35 at 5 and 7
    product = {}
    for p, q in itertools.combinations(NEWBORNS[1:6], 2):
        product[(p, q)] = (p * q, the_round(ns, *spiral(p * q, "A"))[0], the_round(ns, *two(p, q, "side by side"))[0])
    one_number = (9, the_round(ns, *spiral(9, "A"))[0], the_round(ns, *two(3, 3, "side by side"))[0])
    own["product"] = {**product, (3, 3): one_number}
    ok = all(r == s == 4 * m for m, r, s in product.values()) and one_number[1] != one_number[2]
    say("is" if ok else "is-not", f"side by side, two spirals of newborn numbers other-than one another are one round with one spiral of the product's "
        f"mes, one − at its me 1: {'; '.join(f'{p} by {q}, {m} mes, {r}' for (p, q), (m, r, _) in list(product.items())[:4])}; and on, at all "
        f"{len(product)} pairs of newborns {NEWBORNS[1]} to {NEWBORNS[5]}; the 5 and the 7, {product[(5, 7)][0]} mes, 1 under 36, the centre 6 squared; "
        f"at one number not, a 3 and a 3 at {one_number[2]}, a spiral of 9 mes at {one_number[1]}")

    # 2 · one observing: the observer's own round is-not, both at a round of the observed's
    r1, m1 = the_round(ns, *two(A, B, "one observing"))
    rB1 = its_own_round(ns, *two(A, B, "one observing"), "B")
    own["one"] = {"both": r1, "observer": rB1, "alone": rb}
    every = []
    for p, q in itertools.permutations(NEWBORNS[1:7], 2):
        r, _ = the_round(ns, *two(p, q, "one observing"))
        rq = its_own_round(ns, *two(p, q, "one observing"), "B")
        every.append(r % (4 * p) == 0 and rq % (4 * p) == 0 and rq != 4 * q)
    ok = rB1 != rb and r1 % ra == 0 and all(every)
    say("is" if ok else "is-not", f"the {B} observing the {A}, the {A}'s me 1 reaching the {B}'s me 1 across by its 10: the {B}'s own round of {rb} is-not, "
        f"and both are a round of {r1}, {r1 // ra} of the {A}'s {ra}; at all {len(every)} ordered pairs of newborns {NEWBORNS[1]} to {NEWBORNS[6]}, the observer's round a round "
        "of the observed's, once or a few times")

    # 3 · both observing: the two, −1 a moment
    r2, m2 = the_round(ns, *two(A, B, "both observing"))
    soc, routes = two(A, B, "both observing")
    rows = []
    for _ in range(m2 + 3):
        rows.append((priors(soc, "A", A), priors(soc, "B", B)))
        soc = ns["_17_next_existing"](soc, routes)
    own["both"] = {"round": r2, "from": m2, "rows": rows}
    alt = lambda v: [i for i in range(len(v)) if v[i] == v[i - 1]]
    late = rows[m2 - 1:]
    ok = r2 == 2 and all(late[k + 1] == (tuple(-x for x in late[k][0]), tuple(-x for x in late[k][1])) for k in range(len(late) - 1))
    ok &= all(alt(a) == [0] and alt(b) == [0] for a, b in late)
    two_alone, _ = the_round(ns, *spiral(2, "A"))
    ok &= two_alone == 2
    say("is" if ok else "is-not", f"both observing: from moment {m2} both are a round of two, a me along both spirals other-than its next me by 9 "
        "but at the one pair of me 1, the observing me, and all parities inverting at all moments, −1 a moment: the round of a spiral of two mes")

    # 4 · the moment of the two: twice the two numbers together, less 1, at all pairs; one sum, one moment
    moments, other = {}, 0
    for i, p in enumerate(NEWBORNS):
        for q in NEWBORNS[i + 1:]:
            r, m = the_round(ns, *two(p, q, "both observing"))
            moments[(p, q)] = m
            other += not (r == 2 and m == 2 * (p + q) - 1)
    sums = {}
    for (p, q), m in moments.items():
        sums.setdefault(p + q, []).append(((p, q), m))
    own["sums"] = {s: v for s, v in sorted(sums.items()) if len(v) > 1 or s in (8, 10, 12, 14)}
    centre = {(p, q): m for (p, q), m in moments.items() if q == p + 2}
    own["at_a_centre"] = centre
    inverse = True                                     # me 1 with me 1 across, at all moments of the two: one inversion
    for (p, q), m in moments.items():
        soc, routes = two(p, q, "both observing")
        for k in range(1, m + 6):
            if k >= m:
                inverse &= dict(soc[("A", 1)][0])["s"] == -dict(soc[("B", 1)][0])["s"]
            soc = ns["_17_next_existing"](soc, routes)
    own["inverse"] = inverse
    ok = other == 0 and all(len({m for _, m in v}) == 1 for v in sums.values())
    ok &= all(m == 4 * (p + 1) - 1 for (p, q), m in centre.items()) and inverse
    say("is" if ok else "is-not", f"at all {len(moments)} pairs of newborns 2 to 31 other-than one another, the two from moment twice the two numbers "
        f"together, less 1: the moment names the sum alone, and the pairs of one sum are at one moment, as 3 and 13, 5 and 11 at "
        f"{moments[(3, 13)]}; me 1 with me 1 across inverse at all moments of the two, a bi-parity; at two newborns at a centre's sides, "
        f"four times the centre, less 1: {join([f'{m} at {p} and {q}' for (p, q), m in centre.items()])}")

    # the round of both, three ways, at pairs of numbers
    own["three_ways"] = {(p, q): [the_round(ns, *two(p, q, w)) for w in WAYS] for p, q in ((3, 5), (3, 7), (5, 7), (3, 11), (3, 3))}

    # 5 · two spirals of one number: no two
    same = {n: the_round(ns, *two(n, n, "both observing"))[0] for n in (3, 5, 7, 11)}
    own["same"] = same
    soc, routes = two(3, 3, "both observing")
    stay = True
    for _ in range(30):
        stay &= priors(soc, "A", 3) == priors(soc, "B", 3)
        soc = ns["_17_next_existing"](soc, routes)
    ok = stay and all(same[n] == 2 * n - 1 for n in same)
    say("is" if ok else "is-not", "two spirals of one number observing one another, at one opening: other-than at no me at all moments, a co-parity, and a round of "
        f"{join([f'{same[n]} at {n} and {n}' for n in same])}, twice the number less 1, never the two")

    # 6 · Exhibit ONE says across and along, and its co-parity and bi-parity; Natural Intelligence says them
    ok = "across with 6-now-co-possibling and 10-next-co-possibling, along with 9-next-co-discovering" in src
    ok &= "Co-parity and bi-parity are its two meetings" in src
    ni = max(glob.glob(os.path.join(root, "Natural_Intelligence_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    said = lambda text, words: text in words                  # a living file's own words, quoted
    found_ = re.search(r"Its two meetings are co-parity, [^.]*bi-parity, one inversion\.", open(ni, encoding="utf-8").read())
    meetings = found_.group(0) if found_ else ""
    ok &= said("Its two meetings are co-parity, the same, sharing 0, and bi-parity, one inversion.", meetings)
    say("is" if ok else "is-not", "Exhibit ONE says a parity to a self of 5-now-co-existing's bi-couplings across with 6-now-co-possibling and "
        "10-next-co-possibling, along with 9-next-co-discovering: the two spirals along by 9, and across by 10. And its co-parity and bi-parity, "
        f"Natural Intelligence's by {os.path.basename(ni)}: *{meetings}* Two spirals of one number at co-parity, of other-than numbers at bi-parity")

    # 7 · the set's drawings, their words
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m.group(1)) if (m := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 76]            # the drawings ahead of this one: a later drawing naming it is no drawing of it
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"observing one another(?!, ahead)", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: two spirals of mes observing one another "
        "drawn in none; the 75th names them as its next")

    say("placing", "a torus of the two rounds with the moments of both, a grid of moments of both spirals observing one another, a table of rounds "
        "three ways and of one spiral of the product's mes, a table of sums and moments, and the three ways as two circles of mes: the drawing's own")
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
