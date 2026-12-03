"""v415 rigor, at the partner's word of 14:37:
*Why the product can't form in this wiring do the inversions on all the wrong possible ways*

Part one, the sixteen ways at a place: with the places apart (R27), what a place has at 17 and 9 is a way
of putting p's digit and q's digit at that place together into one digit. Two digits to one digit is
sixteen ways, all of them inversions of one another (the outcome inverted, p's digit inverted, q's digit
inverted, p and q swapped). Does any of the sixteen have all of N's places, for the 798 pairs?

Part two, Exhibit ONE as it is, in all the inversions of feeding and of seeing, the 798 pairs of two
primes apart with N = p x q odd and below 4,096, thirteen places an item (N has at most twelve).
Feeding, 3,456 ways:
  a 1 and a 0 into 1 as (+,-) (-,+) (+,nothing) (-,nothing) (nothing,+) (nothing,-), and the six into 2;
  the smaller prime into 1, or the larger;
  spoken (one place, one digit a moment) or laid (thirteen places at one moment);
  together, 1 speaking before 2, or 2 speaking before 1;
  lowest place at the start, or highest;
  2 or 3 0s after an item (the number of 0s matters by even or odd alone);
  one living society opened once, or a society opened anew for a pair.
Seeing, the same for all pairs:
  17's self's 8 and 14, 17's reader's 8 and 14 (the reader's 14 is 9's routed 10, checked);
  + as 1, - as 1, other-than as 1, and their inversions (+ as 0, - as 0, other-than as 0);
  in the speaking's order or its inversion;
  spoken: from an item's opening moment and one and two moments after; laid: at all moments of a pair.
A way of seeing forms the product if N is seen in it at many pairs. The next pair's N, seen in the same
ways, is the measure of chance.

python3 -I all_the_inversions.py <Exhibit_ONE_Natural_Resolver_v402mgr.md> <a file for the ways as they finish>"""
import itertools, json, re, sys
from multiprocessing import Pool

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e9, e17 = ex1["_1_now_existing"], ex1["_9_next_co_discovering"], ex1["_17_next_existing"]

S, R = "self", "reader"
ROUTES = {(S, 9): R}
W = 13
MASK = (1 << W) - 1
REV = [int(format(x, f"0{W}b")[::-1], 2) for x in range(1 << W)]
LISTS = ("17 self's 8", "17 self's 14", "17 reader's 8", "17 reader's 14 = 9")
NB = ("+", "-", "other-than")


def two_primes(n):
    fs, m, d = [], n, 2
    while d * d <= m:
        while m % d == 0:
            fs.append(d)
            m //= d
        d += 1
    if m > 1:
        fs.append(m)
    return fs


PAIRS = [tuple(two_primes(n)) for n in range(9, 4096, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]


def digits(n, lowest):
    d = [(n >> i) & 1 for i in range(W)]
    return d if lowest else d[::-1]


# ---------------- part one: the sixteen ways at a place ----------------
def part_one():
    print("Part one: the sixteen ways of putting p's digit and q's digit together at a place, the same way at all places")
    print("way = its digit for (0,0) (0,1) (1,0) (1,1), p's digit, then q's")
    for t in range(16):
        f = {(0, 0): (t >> 3) & 1, (0, 1): (t >> 2) & 1, (1, 0): (t >> 1) & 1, (1, 1): t & 1}
        has_n, at_top, above = 0, 0, 0
        for p, q in PAIRS:
            n = p * q
            got = sum(f[((p >> k) & 1, (q >> k) & 1)] << k for k in range(W))
            has_n += got == n
            top = n.bit_length() - 1
            at_top += f[((p >> top) & 1, (q >> top) & 1)] != 1
            above += f[((p >> (top + 1)) & 1, (q >> (top + 1)) & 1)] != 0
        print(f"   way {format(t, '04b')}: all of N's places at {has_n} of {len(PAIRS)} pairs; "
              f"wrong at N's highest place at {at_top}, at the place above it at {above}")


# ---------------- part two: Exhibit ONE in all the inversions ----------------
IN = (("+", "-"), ("-", "+"), ("+", "nothing"), ("-", "nothing"), ("nothing", "+"), ("nothing", "-"))
PLUS_MINUS = {"+": 1, "-": -1, "nothing": None}
WAYS = list(itertools.product(range(6), range(6), ("smaller", "larger"), ("spoken", "laid"),
                              ("together", "1 before 2", "2 before 1"), ("lowest", "highest"), (2, 3),
                              ("living", "anew")))


def slot_of(a, b, arrangement, timing, pause):
    zero = [0] * W
    areas = ([(a, b)] if timing == "together" else
             [(a, zero), (zero, b)] if timing == "1 before 2" else [(zero, b), (a, zero)])
    moments = []
    for ai, (x, y) in enumerate(areas):
        if arrangement == "spoken":
            moments += [({0: x[t]}, {0: y[t]}, ai if t == 0 else None) for t in range(W)]
            moments += [({0: 0}, {0: 0}, None)] * pause
        else:
            moments.append((dict(enumerate(x)), dict(enumerate(y)), ai))
            moments += [(dict.fromkeys(range(W), 0), dict.fromkeys(range(W), 0), None)] * pause
    return moments


OPENED = {S: ([], []), R: ([], [])}


def masks(lst):
    plus = minus = 0
    for k, v in lst:
        if v > 0:
            plus |= 1 << k
        elif v < 0:
            minus |= 1 << k
    return plus, minus, plus | minus


def one_way(w):
    return gather(w, speak(w))


def speak(w):
    """Pair by pair: (p, q, N, the next pair's N, all the numbers seen, how many moments the slot has)."""
    i1, i2, which, arrangement, timing, order, pause, society_kind = WAYS[w]
    n1 = {1: PLUS_MINUS[IN[i1][0]], 0: PLUS_MINUS[IN[i1][1]]}
    n2 = {1: PLUS_MINUS[IN[i2][0]], 0: PLUS_MINUS[IN[i2][1]]}
    lowest = order == "lowest"
    check9 = w < 48
    society = OPENED
    for pi, (p, q) in enumerate(PAIRS):
        a, b = (p, q) if which == "smaller" else (q, p)
        n = p * q
        c = PAIRS[(pi + 1) % len(PAIRS)][0] * PAIRS[(pi + 1) % len(PAIRS)][1]
        if society_kind == "anew":
            society = OPENED
        seen, starts = [], []
        for j, (into1, into2, ai) in enumerate(slot_of(digits(a, lowest), digits(b, lowest), arrangement, timing, pause)):
            prior = dict(society[S][0])
            for k, d in into1.items():
                v = n1[d]
                if v is not None:
                    prior[k] = v
            arrivings = list(society[S][1])
            for k, d in into2.items():
                v = n2[d]
                if v is not None:
                    arrivings.append((k, v))
            now = {S: (list(prior.items()), arrivings), R: society[R]}
            at17 = e17(now, ROUTES)
            if check9:
                assert e9([((S, 9), e1(*now[S])[0])], ROUTES)[0][1] == at17[R][1]
            seen.append((masks(at17[S][0]), masks(at17[S][1]), masks(at17[R][0]), masks(at17[R][1])))
            if ai is not None:
                starts.append((ai, j))
            society = at17
        found = {}
        if arrangement == "spoken":
            streams = [[0, 0, 0] for _ in LISTS]
            for j, m in enumerate(seen):
                for li in range(len(LISTS)):
                    for nb in range(3):
                        streams[li][nb] |= (m[li][nb] & 1) << j
            for ai, j0 in starts:
                for lag in (0, 1, 2):
                    for li in range(len(LISTS)):
                        for nb in range(3):
                            x = (streams[li][nb] >> (j0 + lag)) & MASK
                            for inv, y in ((0, x), (1, MASK ^ x)):
                                for o, z in ((0, y if lowest else REV[y]), (1, REV[y] if lowest else y)):
                                    found[(ai, lag, li, nb, inv, o)] = z
        else:
            for j, m in enumerate(seen):
                for li in range(len(LISTS)):
                    for nb in range(3):
                        x = m[li][nb]
                        for inv, y in ((0, x), (1, MASK ^ x)):
                            for o, z in ((0, y if lowest else REV[y]), (1, REV[y] if lowest else y)):
                                found[(j, li, nb, inv, o)] = z
        yield p, q, n, c, found, len(seen)


def gather(w, pairs_seen):
    i1, i2, which, arrangement, timing, order, pause, society_kind = WAYS[w]
    count_n, count_c, locked = {}, {}, {}
    for p, q, n, c, found, moments in pairs_seen:
        if arrangement == "laid":
            last = moments - pause
            for li in range(len(LISTS)):
                for nb in range(3):
                    for inv in (0, 1):
                        for o in (0, 1):
                            if all(found[(j, li, nb, inv, o)] == n for j in range(last, moments)):
                                locked[(li, nb, inv, o)] = locked.get((li, nb, inv, o), 0) + 1
        for key, z in found.items():
            if z == n:
                count_n[key] = count_n.get(key, 0) + 1
            if z == c:
                count_c[key] = count_c.get(key, 0) + 1
    best_n = max(count_n.items(), key=lambda kv: kv[1], default=(None, 0))
    best_c = max(count_c.items(), key=lambda kv: kv[1], default=(None, 0))
    best_locked = max(locked.values(), default=0)
    return {"way": w, "feeding": [IN[i1], IN[i2], which, arrangement, timing, order, pause, society_kind],
            "best N": best_n[1], "its seeing": best_n[0], "best next pair's N": best_c[1],
            "its seeing for the next pair's N": best_c[0], "N locked in, best": best_locked,
            "N seen, all seeings and pairs": sum(count_n.values()),
            "next pair's N seen, all seeings and pairs": sum(count_c.values())}


# ---------------- part three: the ways that see N above chance ----------------
def no_carrying(m, x):
    """m x x needs no carrying: x laid at m's 1-places, compared place by place, is m x x."""
    acc = 0
    for i in range(m.bit_length()):
        if (m >> i) & 1:
            acc ^= x << i
    return acc == m * x


def part_three(rows):
    chance = max(r["best next pair's N"] for r in rows)
    over = [r for r in rows if r["best N"] > chance]
    print(f"Part three: ways of feeding with a way of seeing that has N at more pairs than the next pair's N in any "
          f"way ({chance}): {len(over)}")
    kinds = {}
    for r in over:
        f = r["feeding"]
        kinds.setdefault((f[3], f[4], f[5], tuple(r["its seeing"])), r)
    for (arrangement, timing, order, seeing), r in sorted(kinds.items(), key=lambda kv: -kv[1]["best N"]):
        ways_alike = sum(1 for x in over if (x["feeding"][3], x["feeding"][4], x["feeding"][5], tuple(x["its seeing"]))
                         == (arrangement, timing, order, seeing))
        got = {(p, q): found[tuple(r["its seeing"])] for p, q, n, c, found, m in speak(r["way"])}
        n_at = [(p, q) for (p, q), x in got.items() if x == p * q]
        best = max(((m, side, sum(1 for (p, q), x in got.items() if x == m * (p if side == "p" else q)))
                    for m in range(1, 32) for side in ("p", "q")), key=lambda t: t[2])
        m, side, k = best
        no_carry_pairs = [(p, q) for p, q in PAIRS if no_carrying(m, p if side == "p" else q)]
        at_no_carry = sum(1 for pq in no_carry_pairs if got[pq] == m * (pq[0] if side == "p" else pq[1]))
        print(f"   {ways_alike} ways like {r['feeding']}, seeing {LISTS[seeing[2]] if arrangement == 'spoken' else LISTS[seeing[1]]} "
              f"{seeing}: N at {len(n_at)} pairs, p of these: {sorted(set(p for p, q in n_at))}")
        print(f"      this seeing has {m} x {side} at {k} pairs; {m} x {side} needs no carrying at {len(no_carry_pairs)} pairs, "
              f"and the seeing has it at {at_no_carry} of them")


if __name__ == "__main__":
    part_one()
    print()
    print(f"Part two: {len(WAYS)} ways of feeding, {len(PAIRS)} pairs")
    with open(sys.argv[2], "w", encoding="utf-8") as out, Pool(2) as pool:
        for k, r in enumerate(pool.imap_unordered(one_way, range(len(WAYS)), chunksize=8)):
            out.write(json.dumps(r) + "\n")
            out.flush()
            if (k + 1) % 288 == 0:
                print(f"   {k + 1} ways finished", flush=True)
    rows = [json.loads(x) for x in open(sys.argv[2], encoding="utf-8")]
    rows.sort(key=lambda r: (-r["best N"], r["way"]))
    print(f"ways finished: {len(rows)}")
    print(f"the best way of all for N: N seen at {rows[0]['best N']} of {len(PAIRS)} pairs")
    best_c = max(r["best next pair's N"] for r in rows)
    best_locked = max(r["N locked in, best"] for r in rows)
    all_n = sum(r["N seen, all seeings and pairs"] for r in rows)
    all_c = sum(r["next pair's N seen, all seeings and pairs"] for r in rows)
    print(f"the best way of all for the next pair's N: {best_c} of {len(PAIRS)} pairs")
    print(f"N locked in, the best laid way: {best_locked} of {len(PAIRS)} pairs")
    print(f"N seen over all ways, seeings and pairs: {all_n}; the next pair's N: {all_c}")
    print("the ten ways with the most pairs for N:")
    for r in rows[:10]:
        print("  ", json.dumps({k: r[k] for k in ("feeding", "best N", "its seeing", "best next pair's N")}))
    print()
    part_three(rows)
