"""v410illustrating · the check of the 71st drawing, and of its working view: a newborn priming a surface.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/check_a_newborn_priming_a_surface.py .

A partner's saying of 28 November, as said: prime-priming surface into transmissioning pixelation into open spaces
in a prime universing from a local 0 me now. v410primes' page of 28 November lays the numbers of a newborn, of a
universe and of a universe a pixel of the surface, and says one picture of them for this session. This check makes
those numbers anew, apart, by this session's hand, and executes two of v410primes' instruments by their own usage.
A number is executed here ahead of its saying: the working view's numbers are this check's own.

One thing, two names: a newborn is a me-parity at its opening; a cell on no line is a cell between the crossings;
a universe is a window under a square, from a newborn's square to the next newborn's.

The 71st is one drawing of the ninth, the tenth and the eleventh figures, beside the three drawings it gathers, the
63rd, the 64th and the 65th. Their three checks are executed here by their own usage, whole.

Do no harm: it opens Natural Transmissioning and v403mgr's one table; it executes v410primes' two instruments and this
session's three checks; and it writes in no file.
A line is an is, executed here; found, a thing found and laid whole; or a placing, the view's own.
"""
import csv, math, re, subprocess, sys
from math import gcd, prod
from pathlib import Path

TOP = 1_050_000
def sieve(n):
    least = list(range(n + 1))                                             # a number's least crosser past 1
    for p in range(2, int(n ** 0.5) + 1):
        if least[p] == p:
            for m in range(p * p, n + 1, p):
                if least[m] == m: least[m] = p
    return least
def join(xs, last="and"):
    xs = [f"{x:,}" if isinstance(x, int) else str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]
def by_its_own_usage(root, path, *more):                                   # an instrument, executed as its own usage says
    made = subprocess.run([sys.executable, "-I", str(Path(root) / path), *more], cwd=str(root), capture_output=True, text=True, timeout=900)
    return made.returncode, (made.stdout.strip().splitlines() or [""])[-1]

def checks(root):
    root = Path(root).resolve(); lines = []; own = {}
    def line(kind, ok, words_): lines.append((kind if ok else "is-not", words_))
    least = sieve(TOP); newborns = [n for n in range(2, TOP + 1) if least[n] == n]
    to_1000 = [p for p in newborns if p <= 1000]; nxt = {p: q for p, q in zip(newborns, newborns[1:])}
    N = 7; priors = [p for p in newborns if p < N]; seam = prod(priors); own.update(N=N, priors=priors, seam=seam, next=nxt[N])

    # ---- a local 0, a me-now: a newborn at the 0 of its own round, on no line of its priors
    line("is", all(p % p == 0 and all(p % q for q in newborns[:i]) for i, p in enumerate(to_1000)),
         f"a newborn is at the 0 of its own round, and on no line of its priors: {N} at the 0 of {N}, and at no 0 of {join(priors)}; at all newborns to 1,000")

    # ---- priming: its crossing is silent to its square
    silent = [N * m for m in range(2, N)]
    line("is", all(least[p * m] < p for p in to_1000 for m in range(2, p)) and all(least[p * p] == p for p in to_1000),
         f"a newborn's crossing is silent to its square: {N} by {join(range(2, N))} are on a prior's line, and {N} by {N} is {N * N}, its opening; at all newborns to 1,000")
    own.update(silent=silent, opening=N * N)

    # ---- transmissioning: its new crossings are the newborn by the prior set, from the newborn on
    ok = True
    for p in [q for q in newborns if q <= 100]:
        new = [n for n in range(2, 100_001) if least[n] == p and n != p]
        by = [p * m for m in range(p, 100_000 // p + 1) if least[m] >= p]
        ok = ok and new == by
    lo, hi = N * N, nxt[N] ** 2 - 1
    new_in = [n for n in range(lo, hi + 1) if least[n] == N]; own.update(universe=(lo, hi), new_in=new_in, by_in=[n // N for n in new_in])
    line("is", ok and new_in == [N * m for m in own["by_in"]],
         f"a newborn's new crossings are the newborn by the prior set, from the newborn on: {N} by {join(own['by_in'])} is {join(new_in)}, in its universe; at all newborns to 100, in the numbers to 100,000")

    # ---- pixelation: a cell of the prior set in as many copies as the newborn, one copy crossed
    opened = [c for c in range(1, seam + 1) if gcd(c, seam) == 1]
    grid = [[seam * r + c for c in opened] for r in range(N)]              # a row a round of the prior seam, a column a cell of the prior set
    crossed = [n for row in grid for n in row if n % N == 0]
    a_column = all(sum(1 for r in range(N) if (seam * r + c) % N == 0) == 1 for c in opened)
    sets, s = [], 1
    for p in newborns[:6]:
        s *= p; sets.append((p, s, sum(1 for c in range(1, s + 1) if gcd(c, s) == 1)))
    grows = all(b[2] == a[2] * b[0] - a[2] for a, b in zip(sets, sets[1:]))
    one_a_column = all(all(sum(1 for r in range(p) if (S * r + c) % p == 0) == 1 for c in range(1, S + 1) if gcd(c, S) == 1) for (_, S, _), (p, _, _) in zip(sets[1:4], sets[2:5]))
    own.update(opened=opened, grid=grid, crossed=crossed, sets=sets)
    line("is", a_column and len(crossed) == len(opened) and grows and one_a_column and [x[2] for x in sets[1:]] == [2, 8, 48, 480, 5760],
         f"a cell of the prior set is in as many copies as the newborn, and the newborn crosses one copy: {len(opened)} cells in {N} rounds of {seam} are {len(opened) * N}; "
         f"{N} by the {len(opened)} are {len(crossed)}, one a column; {len(opened) * N - len(crossed)} are open. At the newborns {join([x[0] for x in sets[1:]])} the open cells are {join([x[2] for x in sets[1:]])}")

    # ---- open spaces: the next round's open cells, a newborn, or two earlier newborns multiplied
    S2 = seam * N; open2 = [n for n in range(1, S2 + 1) if gcd(n, S2) == 1]
    born = [n for n in open2 if n > 1 and least[n] == n]; two = [n for n in open2 if n > 1 and least[n] != n]
    def parts(n):
        out = []
        while n > 1: out.append(least[n]); n //= least[n]
        return out
    window = nxt[N] ** 2
    line("is", len(open2) == 1 + len(born) + len(two) and all(len(parts(n)) == 2 for n in two) and all(n >= window for n in two) and two[0] == window,
         f"the round of {S2}'s {len(open2)} open cells are 1, {len(born)} newborns, and {len(two)} of two earlier newborns multiplied: {join(two)}. "
         f"Under {window}, the next newborn's square, an open cell past 1 is a newborn")
    own.update(S2=S2, open2=open2, born=born, two=two, window=window, two_parts={n: parts(n) for n in two})

    # ---- a prime universing: a universe, from a newborn's square to the next newborn's
    numbers = hi - lo + 1; between_ = nxt[N] - N
    ident = all(nxt[p] ** 2 - p * p == (nxt[p] - p) * (nxt[p] + p) for p in to_1000)
    line("is", numbers == between_ * (N + nxt[N]) and ident,
         f"the universe of {N} is {lo} to {hi}, {numbers} numbers: the between of {N} and {nxt[N]}, {between_}, by the two added, {N + nxt[N]}. At all newborns to 1,000 a universe's numbers are the between by the two added")
    carried = {p: sum(1 for n in range(lo, hi + 1) if least[n] == p and n != p) for p in priors + [N]}
    born_in = [n for n in range(lo, hi + 1) if least[n] == n]
    line("is", numbers - sum(carried.values()) == len(born_in) and all(least[n] <= N or least[n] == n for n in range(lo, hi + 1)),
         f"the universe of {N}: {numbers}, less {join(list(carried.values()))} carried in by {join(list(carried))}, is {len(born_in)} newborns, {born_in[0]} to {born_in[-1]}")
    own.update(numbers=numbers, between=between_, carried=carried, born_in=born_in, least={n: least[n] for n in range(lo, hi + 1)})

    def universe(p):
        a, b = p * p, nxt[p] ** 2 - 1; k = sum(1 for n in range(a, b + 1) if least[n] == n)
        rate = math.prod(1 - 1 / q for q in newborns if q <= p)
        return dict(p=p, a=a, b=b, numbers=b - a + 1, between=nxt[p] - p, born=k, in100=100 * k / ((b - a + 1) * rate))
    table = [universe(p) for p in (5, 7, 11, 13, 17, 19, 23)]; own["table"] = table
    line("is", [(u["numbers"], u["between"], u["born"]) for u in table] == [(24, 2, 6), (72, 4, 15), (48, 2, 9), (120, 4, 22), (72, 2, 11), (168, 4, 27), (312, 6, 47)],
         f"the universes of the newborns {join([u['p'] for u in table])}: numbers {join([u['numbers'] for u in table])}; betweens {join([u['between'] for u in table])}; "
         f"newborns {join([u['born'] for u in table])}, as v410primes' table says them")

    # ---- a universe a pixel: of 100 newborns by the round's own rate
    us = [universe(p) for p in to_1000 if p >= 5]; big = sorted(u["in100"] for u in us if u["p"] > 100)
    middle = big[len(big) // 2]; gamma = 0.5772156649015329; field = 100 * math.exp(gamma) / 2
    own.update(in100=(math.floor(big[0]), round(middle), math.ceil(big[-1])), field=round(field), field_1000=round(10 * field), universes=len(us), fewest=min(u["born"] for u in us if u["p"] > 100))
    line("is", all(u["in100"] <= 100 for u in us) and all(u["born"] > 0 for u in us) and round(field) == 89,
         f"of 100 newborns by the round's own rate, a universe of the newborns 101 to 1,000 is with {math.floor(big[0])} to {math.ceil(big[-1])}, {round(middle)} in the middle, "
         f"and with more than the 100 at no universe of the {len(us)} from 5 to 1,000; at all of them a newborn. e to Euler's gamma, over 2, is {round(field)} in 100")

    # ---- a universe is not ending: at the next newborn's square it is next, the priors' crossings going on and one crossing more
    def newly(p): return {least[n] for n in range(p * p, nxt[p] ** 2) if least[n] != n}        # the rounds with a new crossing in a universe
    span = newborns[1:25]
    goes_on = all(p in newly(p) and nxt[p] not in newly(p) and nxt[p] in newly(nxt[p]) and newly(p) <= {r for r in newborns if r <= p} for p in span)
    idle = [(r, p) for p in span for r in newborns if r < p and r not in newly(p)]
    line("is", goes_on and newly(N) == set(priors + [N]) and newly(nxt[N]) == set(priors + [N, nxt[N]]) and idle == [(43, 71), (83, 97)],
         f"a universe is not ending: at the next newborn's square, {nxt[N] ** 2}, it is next. {nxt[N]}'s crossing, silent to it, newly crosses from it on, beside the new crossings of {join(priors + [N])}; "
         f"at the newborns 3 to 97. A prior newly crosses no cell in two universes of them: 43 in the universe of 71, and 83 in the universe of 97")
    own["idle"] = idle

    # ---- a next local 0: a universe's newborns open their own crossings past it
    squares = [n * n for n in born_in]
    line("is", all(q > hi for q in squares),
         f"a newborn of a universe is a next local 0: the {len(born_in)} newborns of the universe of {N} open their own crossings at their squares, {squares[0]:,} to {squares[-1]:,}, past the universe")
    own["squares"] = squares

    # ---- v410primes' two instruments, by their own usage
    for path, want in (("incoming/v410primes/instruments/a_newborn_s_new_crossings_the_prior_set_by_the_newborn.py", r"is-nots: \{\}.*all: 0"),
                       ("incoming/v410primes/instruments/a_universe_a_pixel_of_the_surface.py", r"universes with more: 0")):
        code, last = by_its_own_usage(root, path)
        line("is", code == 0 and re.search(want, last) is not None, f"v410primes' {Path(path).name}, executed here by its own usage: {last}")

    # ================= the 71st drawing's own: a +1 in a seam, a torus, a seam of six's sides, the seventeen names =================
    # ---- a seam's +1, crossed by none of the seam's own
    seams, s_ = [], 1
    for p in newborns[:6]:
        s_ *= p
        if p >= 3: seams.append((s_, s_ + 1, least[s_ + 1] == s_ + 1, least[s_ + 1]))
    line("is", all(all((s + 1) % q for q in newborns if q <= 13 and s % q == 0) for s, _, _, _ in seams) and [b for _, _, b, _ in seams] == [True, True, True, True, False]
         and seams[-1][1] == 59 * 509,
         f"a seam's +1 is crossed by none of the seam's own: {'; '.join(f'{a:,} and {b:,}' for a, b, _, _ in seams[:4])}, a seam and a newborn; 30,030 and 30,031, a seam and 59 by 509")
    own["seams"] = seams

    # ---- an open cell is a seam of six's +1 or its −1, four and four; and two about one centre
    side = {c_: "+1" if c_ % 6 == 1 else "−1" for c_ in opened}
    ties = [(n, n + 2) for n in range(5, S2) if least[n] == n and least[n + 2] == n + 2]
    in_rows = [(a, b) for a, b in ties if a > N and gcd(a, seam) == 1]
    six = [k for k in range(6, S2 + 1, 6)]; both = [k for k in six if least[k - 1] == k - 1 and least[k + 1] == k + 1]
    one_side = [k for k in six if (least[k - 1] == k - 1) != (least[k + 1] == k + 1)]
    line("is", all(c_ % 6 in (1, 5) for c_ in opened) and list(side.values()).count("+1") == 4 and len(both) + len(one_side) + len([k for k in six if k not in both and k not in one_side]) == len(six)
         and [(a, b) for a, b in ties if lo <= a and b <= hi] == [(59, 61), (71, 73), (101, 103), (107, 109)],
         f"an open cell of a row of 30 is a seam of six's +1 or its −1, four and four: {join([c_ for c_ in opened if side[c_] == '+1'])} its +1, {join([c_ for c_ in opened if side[c_] == '−1'])} its −1. "
         f"Of the {len(six)} seams of six to {S2}, {len(both)} are with a newborn at both sides, two about one centre, and {len(one_side)} at one; in the universe of {N}: 60, 72, 102 and 108")
    own.update(side=side, ties=in_rows, both=both)

    # ---- the same cells on a torus of the prior round by the newborn
    cells_ = {(n % seam, n % N): n for n in range(1, S2 + 1)}
    torus = [[cells_[(c_ % seam, k)] for c_ in opened] for k in range(N)]
    between_ = [n for n in range(1, S2 + 1) if gcd(n, S2) == 1]
    line("is", len(cells_) == S2 and sorted(torus[0]) == sorted(crossed) and sorted(n for row in torus[1:] for n in row) == between_ and len(between_) == len(opened) * (N - 1),
         f"on a torus of {seam} by {N} a winding by +1 numbers all {S2} cells, a number a cell; the row at the 0 of {N} is {N}'s crossing, {join(sorted(torus[0]))}; "
         f"and the cells between the crossings are {len(opened)} by {N - 1}, {len(between_)}")
    own["torus"] = torus

    # ---- beside Natural Transmissioning: its own two sayings
    trans = sorted(root.glob("Exhibit_SIX_Natural_Transmissioning_*.md"))[0].read_text(encoding="utf-8")
    line("is", "A **parity** goes across, and a parity is sizeless" in trans and "and a carry stays" in trans,
         "Natural Transmissioning says a parity goes across, and a parity is sizeless; and a carry stays")

    # ---- the seventeen names: a name's prime, its seam of six, its opening and its universe
    table_ = list(csv.reader(open(root / "incoming/v403mgr/The_seventeen_names_in_one_table.csv", encoding="utf-8")))
    names = {n: table_[n][1] for n in range(1, 18)}
    col = next(i for i, h in enumerate(table_[0]) if h.startswith("its prime, by its position")); primes = {n: int(table_[n][col]) for n in range(1, 18)}
    row_ = {}
    for n in range(1, 18):
        p = primes[n]; u = universe(p)
        row_[n] = dict(name=names[n], prime=p, six="none" if p < 5 else "its +1" if p % 6 == 1 else "its −1", opening=p * p, numbers=u["numbers"], between=u["between"], born=u["born"])
    line("is", [primes[n] for n in range(1, 18)] == newborns[:17] and all(row_[n]["numbers"] == row_[n]["between"] * (primes[n] + nxt[primes[n]]) for n in row_) and all(row_[n]["born"] > 0 for n in row_)
         and row_[4]["prime"] == N and (row_[4]["numbers"], row_[4]["born"]) == (numbers, len(born_in)),
         f"a name of the seventeen is with its prime by its position, its seam of six, its opening and its universe: the 4th, {names[4]}, with {N}, its +1, {N * N}, and {numbers} numbers with {len(born_in)} newborns; "
         f"the 17th, {names[17]}, with {primes[17]}, its −1, {primes[17] ** 2:,}, and {row_[17]['numbers']} numbers with {row_[17]['born']} newborns")
    own.update(names=names, primes=primes, rows=row_)

    # ---- the three drawings it gathers: their own checks, executed whole
    for nth_, path in (("63rd", "check_rows_of_30_eight_mes_a_row.py"), ("64th", "check_two_primes_one_torus.py"), ("65th", "check_a_me_parity_in_a_seam_even_odd_even.py")):
        code, last = by_its_own_usage(root, "incoming/v410illustrating/instruments/" + path, ".")
        line("is", code == 0 and "IS-NOT" not in last and "are is" in last, f"the {nth_} drawing's check, executed here by its own usage: {last}")

    line("found", True, "a partner's saying of 28 November, as said: prime-priming surface into transmissioning pixelation into open spaces in a prime universing from a local 0 me now. "
         "Executed here by its numbers: a local 0, a silence to a square, a prior set carried by a newborn, a cell in copies with one crossed, open cells, and a universe")
    line("found", True, "not executed, one saying beside Natural Transmissioning: a parity goes across a between and a carry stays its own side. Of a cell, on a line or on no line goes across to "
         "the next round in copies; a round's own number of cells is the round's alone")
    line("found", True, "by the field's own saying, not executed: the 89 in 100 is the round's rate by Mertens beside the newborns' rate by the prime number theorem, e to Euler's gamma over 2")
    line("found", True, "with the three drawings it gathers, as they were: the 63rd's rows of 30 and a square's opening; the 64th's torus of two and its cells between the crossings; "
         "the 65th's seam of six, even, odd, even. One drawing of three figures, and the twelve figures as they were beside it")
    line("placing", True, "a strip of seven cells with a newborn's mark; a table of seven rows of 30 by eight columns, a cell a number, with a mark a kind and a tie for two about one centre; "
         "the same cells on a torus, a row a cell of the newborn; a strip of the universe's 72 numbers, a tint a crosser; and a name a row are the drawing's own")
    return lines, own

if __name__ == "__main__":
    lines, own = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind, words_ in lines: print(f"{kind:<8}{words_}")
    n = {k: sum(1 for a, _ in lines if a == k) for k in ("is", "found", "placing", "is-not")}
    print(f"\n{n['is']} are is; {n['found']} are found, whole; {n['placing']} is a placing" + (f"; {n['is-not']} IS-NOT" if n["is-not"] else ""))
    sys.exit(1 if n["is-not"] else 0)
