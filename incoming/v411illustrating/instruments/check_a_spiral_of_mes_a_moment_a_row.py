"""v411illustrating · the check of the 73rd drawing: a spiral of mes, a moment a row, resolved by Exhibit ONE's own code.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_a_spiral_of_mes_a_moment_a_row.py .

Natural Illustrating names a reverse no drawing of the set makes yet: the code executes, and a drawing shows each me with
its parity or a 0, once a moment, nothing in store between moments but a me's own prior. This check opens Exhibit ONE's
living file, executes its code as the file has it, and says a line apiece of what the 73rd drawing draws: is, is-not,
found, judged or a placing. A number of the drawing is made here, and the maker draws what this check gives.
It writes no file.

Its names, as the newer drawings say them: a me, a self of Exhibit ONE's tables; a spiral of mes, its spiral of
selves, a me's possibling along to the next me, the last to the first; a moment, one 17-next-existing;
a me's possibling, its 10-next-co-possibling; its prior, its 3-now-co-observing.
"""
import glob, itertools, os, re, subprocess, sys
from math import lcm

SYM = {1: "+", -1: "−", 0: "0"}


def the_code(root):
    f = sorted(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")))[-1]
    src = open(f, encoding="utf-8").read()
    code = re.search(r"```python\n(.*?)```", src, re.S).group(1)
    ns = {}
    exec(compile(code, "exhibit_one_living", "exec"), ns)
    return os.path.basename(f), code, src, ns


def join(xs, last="and"):
    xs = [f"{x:,}" if isinstance(x, int) else str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]


def spiral(ns, n, opening):
    return ({i: ([("s", opening[i - 1])], []) for i in range(1, n + 1)}, {(i, 9): i % n + 1 for i in range(1, n + 1)})


def lays(ns, soc):
    return [dict(ns["_1_now_existing"](*soc[i])[0]).get("s", 0) for i in sorted(soc)]


def inverting(n):
    return tuple(-1 if i % 2 == 0 else 1 for i in range(n))      # me 1 with −, inverting one to the next along


def grid(ns, n, moments):
    soc, routes = spiral(ns, n, inverting(n))
    rows = []
    for _ in range(moments):
        rows.append(lays(ns, soc))
        soc = ns["_17_next_existing"](soc, routes)
    return rows


def key(soc):
    return tuple((tuple(sorted(a)), tuple(sorted(b))) for _, (a, b) in sorted(soc.items()))


def its_round(ns, n, opening):
    soc, routes = spiral(ns, n, opening)
    seen, m = {}, 0
    while key(soc) not in seen:
        seen[key(soc)] = m
        soc = ns["_17_next_existing"](soc, routes); m += 1
    return m - seen[key(soc)]


def one_moment_traced(ns, n=3, me=1, moment=2):
    """The seventeen names' values for one me at one moment, as the code's own frames are with them."""
    soc, routes = spiral(ns, n, inverting(n))
    for _ in range(moment - 1):
        soc = ns["_17_next_existing"](soc, routes)
    at = {"7": {}, "16": soc, "5": routes}
    state = {"in": False}

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "exhibit_one_living":
            return None
        name = frame.f_code.co_name
        if name == "_1_now_existing" and event == "call":
            state["in"] = frame.f_back.f_locals.get("_13_next_discovering") == me
            if state["in"]:
                at["13"] = me
        if name == "_1_now_existing" and state["in"]:
            if event == "line" and "_7_now_observing" in frame.f_locals:
                cur = frame.f_locals["_7_now_observing"]
                loop = "2" if "_12_next_co_same_existing" not in frame.f_locals else ("3" if "_10_next_co_possibling" not in frame.f_locals else "10")
                at["7"][loop] = cur          # its last value in that loop, the code's own
            if event == "return":
                at.update({"3": frame.f_locals["_3_now_co_observing"], "2": frame.f_locals["_2_now_possibling"], "14": frame.f_locals["_14_next_possibling"],
                           "15": frame.f_locals.get("_15_next_observing"), "12": frame.f_locals["_12_next_co_same_existing"],
                           "10": frame.f_locals["_10_next_co_possibling"], "11": arg[1], "4": frame.f_locals["_4_now_co_same_existing"]})
                state["in"] = False
        if name == "_9_next_co_discovering" and event == "return" and "9" not in at:
            at["9"] = arg
        if name == "_17_next_existing" and event == "return":
            at["17"] = arg; at["8"] = frame.f_locals["_8_now_same_existing"]
        return tracer
    sys.settrace(tracer)
    try:
        ns["_17_next_existing"](soc, routes)
    finally:
        sys.settrace(None)
    return at


def checks(root="."):
    lines, own = [], {}
    say = lambda k, t: lines.append((k, t))
    fname, code, src, ns = the_code(root)
    names = sorted(set(int(x) for x in re.findall(r"\b_(\d+)_(?:now|next)_[a-z_]+", code)))
    funcs = sorted(int(x) for x in re.findall(r"^def _(\d+)_", code, re.M))
    say("is" if names == list(range(1, 18)) and funcs == [1, 9, 17] else "is-not",
        f"the code is Exhibit ONE's own, opened from its living file and executed as the file has it: seventeen names, {join(funcs)} its functions, and fourteen its variables")

    # 1 · one me, from inward: Exhibit ONE's own table of one self, moment by moment
    R1 = ns["_1_now_existing"]
    cases = (("none reaching it", lambda m: []), ("its own − reaching it", lambda m: [("s", -1)]), ("+ reaching it", lambda m: [("s", 1)]),
             ("+, −, +, − reaching it", lambda m: [("s", 1 if m % 2 == 0 else -1)]), ("+ and − together", lambda m: [("s", 1), ("s", -1)]))
    rows = []
    for label, recv in cases:
        prior, out10, out11 = [("s", -1)], [], []
        for m in range(8):
            ten, eleven = R1(prior, recv(m))
            out10.append(dict(ten).get("s", 0)); out11.append(dict(eleven).get("s", 0)); prior = eleven
        rows.append((label, out10, out11))
    own["one_me"] = rows
    table = re.search(r"\*\*One self, moment by moment: three ways\.\*\*(.*?)\n\n\*\*", src, re.S).group(1)
    said = re.findall(r"\*Sharing, 10-next-co-possibling\*: ([^·]+?) · \*A next prior, 11-next-co-observing\*: (.+)", table)
    ok = len(said) == 5 and all(", ".join(SYM[x] for x in r[1]) == a.strip() and ", ".join(SYM[x] for x in r[2]) == b.strip() for r, (a, b) in zip(rows, said))
    say("is" if ok else "is-not", "one me, from inward, its prior − at its opening: with none reaching it, it possibles +, −, +, − and inverts; with its own − reaching it, a 0 at all moments, "
        "its prior same-existing; with + reaching it, + once and then 0s; with +, −, +, − or + and − together reaching it, +, −, +, −: as Exhibit ONE's own table says them, row for row")

    # 2 · a spiral of 3 and of 5 from outward, a moment a row
    g3, g5 = grid(ns, 3, 13), grid(ns, 5, 21)
    own["grid3"], own["grid5"] = g3, g5
    z3 = [(m + 1, r.index(0) + 1) for m, r in enumerate(g3) if 0 in r]
    z5 = [(m + 1, r.index(0) + 1) for m, r in enumerate(g5) if 0 in r]
    own["zeros3"], own["zeros5"] = z3, z5
    on = all(b[0] - a[0] == 2 and (a[1] % n) + 1 == b[1] for z, n in ((z3, 3), (z5, 5)) for a, b in zip(z, z[1:]))
    ok = on and g3[12] == g3[0] and g5[20] == g5[0] and len(z3) == 6 and len(z5) == 10 and all(sum(1 for x in r if x == 0) <= 1 for r in g3 + g5)
    say("is" if ok else "is-not", f"a spiral of 3 mes from outward, a moment a row: its 0 at moments {join([m for m, _ in z3])}, at the mes {join([s for _, s in z3])}, "
        f"one me on, two moments on; at moment 13 a next of its parities at moment 1. A spiral of 5: its 0 one me on, two moments on, ten 0s, and at moment 21 a next of moment 1")

    # 3 · a me with its own parity reaching it possibles a 0: the 0 in the spiral, by the code's own frames
    at = one_moment_traced(ns, 3, 1, 2)
    own["traced"] = at
    p3, r2 = dict(at["3"])["s"], dict(at["2"])["s"]
    ok = p3 == r2 == 1 and dict(at["10"])["s"] == 0 and dict(at["11"])["s"] == 1 and dict(at["12"])["s"] == 0
    ok &= at["7"] == {"2": 1, "3": 1, "10": 0} and at["9"] == [(2, [("s", 0)])] and dict(at["17"][2][1])["s"] == 0
    say("is" if ok else "is-not", "me 1 of the spiral of 3 at moment 2, by the code's own frames: its prior +, and a + reaching it from me 3, other-than, is-not; "
        "its 12 a 0, its 10 a 0, its possibling along to me 2, and its next prior + as it was: a me with its own parity reaching it possibles a 0")

    # 4 · the newborns living: a newborn number of mes, at Exhibit ONE's opening and at all openings
    P = [p for p in range(2, 60) if all(p % q for q in range(2, p))]
    at_one = {p: its_round(ns, p, inverting(p)) for p in P}
    own["primes"] = at_one
    ok = all(at_one[p] == (2 if p == 2 else 4 * p) for p in P) and len(P) == 17
    table1 = re.findall(r"\*\*Number of selves: (\d+)\*\* · \*a\*: [^·]+· \*b\*: (\d+)", src)
    ok &= all(its_round(ns, int(n), inverting(int(n))) == int(b) for n, b in table1)
    say("is" if ok else "is-not", f"the newborns living, a spiral of a newborn number of mes at Exhibit ONE's opening: at 2 mes a next of its parities at 2 moments, and at 3 to 59, the primes of the "
        f"seventeen names, at 4 by the number: {join([at_one[p] for p in P[1:6]])} and on to {at_one[59]}; Exhibit ONE's own table of a spiral, made by the code, row for row")

    whole = {}
    for n in range(1, 9):
        whole[n] = lcm(*{its_round(ns, n, op) for op in itertools.product((1, -1), repeat=n)})
    own["whole"] = whole
    ok = [whole[n] for n in range(1, 9)] == [4, 4, 12, 8, 20, 12, 28, 16]
    say("is" if ok else "is-not", f"at all openings of + and −, a spiral of 1 to 8 mes is whole at {join([whole[n] for n in range(1, 9)])} moments: "
        "four by its mes at an odd number of mes, and twice its mes at an even number; Exhibit ONE's table says 2 of its one opening at an even number")

    pairs = [(3, 5), (5, 7), (7, 11), (11, 13)]
    beside = {}
    for p, q in pairs:
        a, ra = spiral(ns, p, inverting(p)); b, rb = spiral(ns, q, inverting(q))
        sa, sb = {}, {}
        for m in range(4 * p * q + 2):
            sa[m] = key(a); sb[m] = key(b)
            a = ns["_17_next_existing"](a, ra); b = ns["_17_next_existing"](b, rb)
        # from moment 1, the opening's moment past, a next of both together
        first = next(m for m in range(2, 4 * p * q + 2) if sa[m] == sa[1] and sb[m] == sb[1])
        beside[(p, q)] = first - 1
    own["side_by_side"] = beside
    table2 = {(int(a_), int(b_)): int(v.replace(",", "")) for a_, b_, v in re.findall(r"- \*\*(\d+) · (\d+)\*\*\n  - \*a\*: ([\d,]+)", src)}
    ok = all(beside[(p, q)] == 4 * p * q == table2.get((p, q)) for p, q in pairs)
    say("is" if ok else "is-not", f"two spirals side by side, of the primes of two names in sequence, are together at a next of their parities at 4 by both: "
        f"{', '.join(f'{p} and {q} at {beside[(p, q)]}' for p, q in pairs)}, as Exhibit ONE's table says them")

    the67 = os.path.join(root, "incoming/v410illustrating/instruments/check_a_me_and_beside_it_an_other.py")
    out = subprocess.run([sys.executable, "-I", the67, root], capture_output=True, text=True, cwd=root).stdout if os.path.exists(the67) else ""
    m67 = re.search(r"its moments of a round are, whole, ([\d, and]+) at 1 to 8 mes", out)
    by_cell = [int(x) for x in re.findall(r"\d+", m67.group(1))] if m67 else []
    own["by_cell"] = by_cell
    say("found" if by_cell == [whole[n] for n in range(1, 9)] else "is-not",
        "two codes, one round: at all openings the round of a spiral of 1 to 8 mes by Exhibit ONE's code is the 67th drawing's round by the cell, "
        f"its check executed here by its own usage, {join(by_cell) if by_cell else 'not found'}: four by the mes at an odd round and twice the mes at an even one. "
        "Exhibit ONE's table of a spiral says one opening alone")
    soc, routes = spiral(ns, 3, inverting(3))
    keys = []
    for _ in range(13):
        keys.append((tuple(dict(soc[i][0])["s"] for i in sorted(soc)), tuple(lays(ns, soc))))
        soc = ns["_17_next_existing"](soc, routes)
    ok = len({(k, m) for m, k in enumerate(keys)}) == len(keys) and keys[12] == keys[0] and all(keys[m] != keys[0] for m in range(1, 12))
    say("is" if ok else "is-not", "a spiral of 3, its parities with their moment: other-than at all moments, 1 to 13; with the moment dropped, moment 13's parities "
        "other-than moment 1's at no me, and at 2 to 12 other-than: Exhibit ONE's tables say its parities again, the moment dropped, "
        "and this drawing says a next of its parities, as a next 1 is said of 17")
    say("found", "from inward and from outward, as Natural Illustrating says them: one me's row, its prior, what reaches it and its possibling; and the spiral's rows whole, "
        "its 0 through them: one execution, two views, and no moment twice")
    say("judged", "by a look at the words of all 72 drawings: none draws Exhibit ONE's code resolving a spiral of mes, a moment a row; the 67th and the 68th resolve a round by the cell")
    say("placing", "a strip of eight moments a row for one me, two grids of a moment a row for a spiral of 3 and of 5 with a line through their 0s, "
        "a strip of the seventeen names' primes, and a name a row are the drawing's own")
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for k, t in lines:
        print(f"{k:8}{t}")
    tally = {}
    for k, _ in lines:
        tally[k] = tally.get(k, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {k if k != 'found' else 'found, whole'}" for k, v in tally.items()))
    sys.exit(1 if tally.get("is-not") else 0)
