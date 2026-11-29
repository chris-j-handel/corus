"""v410illustrating · the check of the 72nd drawing: a prime's round, along and across.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/check_a_prime_s_round_along_and_across.py .

The 72nd is a drawing beside the 71st, for interests of the prime table that no drawing draws: its rows 7, 9, 10,
11, 12, 13, 17, 52 and 63, with the rows 14 and 56 whose surface alone is drawn, and row 16, drawn in the 69th. By a
partner's saying of 28 November nothing of the primes' interests is not in the illustrating. The prime table's own
naming is along and across: along, a prime's round by +1; across, its round by multiplying. This check executes
what the 72nd says, in small numbers, ahead of its laying. A number is executed here ahead of its saying.

All its sentences of the numbers are the field's own, known mathematics, in the prime table's naming. It resolves
no interest, and alters no standing of the prime table.

Do no harm: it opens v408primes' table and v403mgr's one table, and writes in no file.
A line is an is, executed here; found, a thing found and laid whole; or a placing, the drawing's own.
"""
import csv, sys
from math import gcd
from pathlib import Path

def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
def join(xs, last="and"):
    xs = [f"{x:,}" if isinstance(x, int) else str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]
def across(a, n):                                                          # the round of a number by multiplying, from 1 to a next 1
    out, x = [1], a % n
    while x != 1:
        out.append(x); x = x * a % n
        if len(out) > n: return None
    return out
def parts(n):
    out, d = [], 2
    while n > 1:
        while n % d == 0: out.append(d); n //= d
        d += 1
    return out
def other(c, p): return pow(c, -1, p)                                      # a cell's other across: the two multiplied are 1
def pairs(p): return sorted({tuple(sorted((c, other(c, p)))) for c in range(2, p - 1)})
def path(n, k):                                                            # a path of n mes: a next me is either but not both of two priors
    s = [1] + [0] * (n - 1); seen = 0; start = tuple(s)
    while True:
        s = [s[-1] ^ s[k - 1]] + s[:-1]; seen += 1
        if tuple(s) == start: return seen

def checks(root):
    root = Path(root).resolve(); lines = []; own = {}
    def line(kind, ok, words_): lines.append((kind if ok else "is-not", words_))
    table = list(csv.DictReader(open(root / "incoming/v408primes/The_interests_in_the_primes.csv", encoding="utf-8")))
    k = list(table[0].keys()); rows = {int(r["Row"]): r for r in table}
    one = list(csv.reader(open(root / "incoming/v403mgr/The_seventeen_names_in_one_table.csv", encoding="utf-8")))
    names = {n: one[n][1] for n in range(1, 18)}
    col = next(i for i, h in enumerate(one[0]) if h.startswith("its prime, by its position")); primes = {n: int(one[n][col]) for n in range(1, 18)}
    odd = [primes[n] for n in range(2, 18)]; to_3000 = [p for p in range(3, 3001) if is_prime(p)]
    P = 11; own.update(P=P, names=names, primes=primes)

    said = {7: "A prime's loop multiplied is −1 round it", 9: "a tree of primes below it, to 2", 10: "four places have the me again 1", 11: "It passes as a prime by doubling",
            12: "Along, a prime's loop is whole; across, it is its prior's loop", 13: "doubling passes all places", 17: "doubling's loop is the prime's loop by the prime",
            52: "a step number along its across loop", 56: "the xor of two priors", 63: "M by an even number and 1"}
    line("is", all(said[r] in rows[r][k[6]] for r in said) and rows[14][k[1]] == "Primes one less than a doubling",
         f"the prime table's own sentences of the rows {join(sorted(list(said) + [14]))} are opened, as v408primes laid them: along, a prime's round by +1; across, its round by multiplying")

    # ---- along and across, round a prime: rows 12 and 52
    along = [(i * 1) % P for i in range(P)]; ac = across(2, P)
    line("is", sorted(along) == list(range(P)) and ac == [1, 2, 4, 8, 5, 10, 9, 7, 3, 6] and len(ac) == P - 1 and ac.index(7) == 7,
         f"round {P}: along, by +1, all {P} cells; across, by a doubling, {join(ac)}, and a next 1 at the {len(ac)}th step. A number's own cell across is its step: 7 is at the 7th")
    order = {p: len(across(2, p)) for p in to_3000}
    line("is", all((p - 1) % order[p] == 0 for p in to_3000),
         f"across, a doubling's round is a part of the prime's prior: {order[7]} of 6 round 7, {order[P]} of 10 round {P}, {order[17]} of 16 round 17; at all {len(to_3000)} odd me-parities to 3,000")
    own.update(across=ac, order=order)

    # ---- a doubling passing all the cells, or a part: row 13
    whole = [p for p in odd if order[p] == p - 1]; part = [p for p in odd if order[p] != p - 1]
    w3000 = [p for p in to_3000 if order[p] == p - 1]
    seven = [across(2, 7), [3 * c % 7 for c in across(2, 7)]]
    line("is", whole == [3, 5, 11, 13, 19, 29, 37, 53, 59] and part == [7, 17, 23, 31, 41, 43, 47] and seven == [[1, 2, 4], [3, 6, 5]],
         f"of the sixteen odd primes of the seventeen names, a doubling passes all the cells at {len(whole)}, {join(whole)}, and a part at {len(part)}, {join(part)}. "
         f"Round 7 the six cells are two rounds of three: 1, 2 and 4; 3, 6 and 5. To 3,000: all the cells at {len(w3000)} of {len(to_3000)}")
    own.update(whole=whole, part=part, seven=seven)

    # ---- a cell and its other: all multiplied, a prime's −1: rows 7 and 10
    def all_multiplied(n):
        x = 1
        for c in range(1, n): x = x * c % n
        return x
    wilson = all(all_multiplied(p) == p - 1 for p in [2] + to_3000) and all(all_multiplied(n) == 0 for n in range(5, 3001) if not is_prime(n)) and all_multiplied(4) == 2
    pr = {p: pairs(p) for p in (11, 13, 17)}
    own_other = lambda n: [c for c in range(1, n) if c * c % n == 1]
    line("is", wilson and all(len(pairs(p)) == (p - 3) // 2 and own_other(p) == [1, p - 1] for p in to_3000[1:60]) and [len(pr[p]) for p in pr] == [4, 5, 7],
         f"a cell and its other across, multiplied, are 1; 1 and the −1 are their own other. Round 11 the pairs are {len(pr[11])}: {join([f'{a} with {b}' for a, b in pr[11]])}; "
         f"round 13, {len(pr[13])}; round 17, {len(pr[17])}. All the cells multiplied are the −1 at all me-parities to 3,000, and 0 at all crossed numbers past 4")
    two = [(p, q) for p in to_3000 for q in to_3000 if p < q and p * q <= 1000]
    line("is", own_other(15) == [1, 4, 11, 14] and own_other(77) == [1, 34, 43, 76] and all(len(own_other(p * q)) == 4 for p, q in two),
         f"round a crossing of two odd primes four cells are their own other: 1, 4, 11 and 14 round 15; 1, 34, 43 and 76 round 77; at all {len(two)} such crossings to 1,000. Round a prime, two")
    own.update(pairs=pr, fifteen=own_other(15))

    # ---- a crossing passing as a prime by doubling, and seen crossed: row 11
    passing = [n for n in range(3, 1001, 2) if not is_prime(n) and pow(2, n - 1, n) == 1]
    line("is", passing == [341, 561, 645] and parts(341) == [11, 31] and len(across(2, 341)) == 10 and 340 % 10 == 0 and all_multiplied(341) == 0,
         f"341 is 11 by 31. A doubling's round at it is 10, a part of 340: it passes as a prime by doubling. Its cells multiplied are 0: seen crossed. To 1,000 three pass: {join(passing)}")
    own["passing"] = passing

    # ---- a doubling round a prime's own square: row 17
    sq = {p: len(across(2, p * p)) for p in odd}
    same = [p for p in range(3, 10001) if is_prime(p) and pow(2, p - 1, p * p) == 1]
    line("is", all(sq[p] == order[p] * p for p in odd) and same == [1093, 3511],
         f"round a prime's own square a doubling's round is the prime's round by the prime: 2 to 6 at 3, 4 to 20 at 5, 3 to 21 at 7; at all sixteen. To 10,000 it is the prime's own round at two alone, {join(same)}")
    own["same"] = same

    # ---- a prime one less than a doubling, and one more than a doubling's doubling: rows 14 and 16
    mers = [(d, 2 ** d - 1) for d in range(2, 21) if is_prime(2 ** d - 1)]
    line("is", [d for d, _ in mers] == [2, 3, 5, 7, 13, 17, 19] and all(len(across(2, m)) == d for d, m in mers[:5]) and parts(2 ** 11 - 1) == [23, 89] and order[23] == 11 and order[89] == 11
         and [order[p] for p in (3, 5, 17, 257)] == [2, 4, 8, 16],
         f"a prime one less than a doubling: {join([m for _, m in mers[:4]])}, at {join([d for d, _ in mers[:4]])} doublings, its round across its doublings. 11 doublings less 1 is 23 by 89, "
         f"a round of 11 at both. A prime one more than a doubling's doubling, 3, 5, 17 and 257: its round a doubling, 2, 4, 8 and 16")
    own["mers"] = mers

    # ---- a path of mes, a next either but not both of two priors: row 56
    reg = {n: path(n, t) for n, t in ((3, 1), (4, 1), (5, 2), (7, 1), (15, 1), (17, 3))}
    line("is", all(reg[n] == 2 ** n - 1 for n in reg),
         f"a path of 3 mes, a next me either but not both of two priors, passes all 7 cells of 3 binaries but the all-0; of 4 mes, 15; of 5, 31; of 7, 127; of 17, {reg[17]:,}: a doubling less 1")
    own["reg"] = reg

    # ---- a me-parity transmitting across to a larger one, and a tree of primes to 2: rows 63 and 9
    chain = [2, 3, 7, 29, 59]; by = [(n - 1) // m for m, n in zip(chain, chain[1:])]
    def proved(m, n):                                                      # the larger one's own round, aimed by the giver
        return any(pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // m, n) - 1, n) == 1 for a in (2, 3, 5)) and m * m > n - 2 * m and all(q % m == 1 for q in parts(n))
    tree = {n: sorted(set(parts(n - 1))) for n in chain[1:]}
    line("is", all((n - 1) % m == 0 for m, n in zip(chain, chain[1:])) and by == [1, 2, 4, 2] and all(proved(m, n) for m, n in zip(chain, chain[1:])) and all(is_prime(n) for n in chain)
         and tree == {3: [2], 7: [2, 3], 29: [2, 7], 59: [2, 29]} and primes[17] == 59,
         f"a me-parity transmitting across to a larger one: {' to '.join(map(str, chain))}; the larger is its giver by {join(by)}, and 1. The larger one's own round, aimed by its giver, says all its parts 1 past "
         f"a crossing of the giver, and past its side. 59's tree of primes to 2 is the same four from the far side: 58 is 2 by 29, 28 is 2 by 2 by 7, 6 is 2 by 3")
    own.update(chain=chain, by=by)

    # ---- a name a row
    row_ = {}
    for n in range(1, 18):
        p = primes[n]
        row_[n] = dict(name=names[n], prime=p, round=None if p == 2 else order[p], share="none" if p == 2 else "all" if order[p] == p - 1 else f"1 of {(p - 1) // order[p]}",
                       pairs=0 if p < 5 else (p - 3) // 2, giver=None if p == 2 else max(parts(p - 1)))
    line("is", row_[5]["prime"] == P and row_[5]["round"] == 10 and row_[5]["share"] == "all" and row_[5]["pairs"] == 4 and row_[17]["giver"] == 29 and row_[4]["share"] == "1 of 2",
         f"a name of the seventeen is with its prime's round across by a doubling, its part of the prime's prior, its pairs across, and the largest prime of its prior: the 5th, {names[5]}, with {P}: "
         f"10, all, 4 and 5; the 17th, {names[17]}, with 59: 58, all, 28 and 29")
    own["rows"] = row_

    line("found", True, "the prime table's own naming of its 63rd row, a me-parity transmitting across to a larger one, resolver to resolver, beside a partner's saying of 28 November of transmissioning: "
         "one word in both, and no saying here that they are one thing")
    line("found", True, "beside a partner's loose suggesting of 28 November, seven podalings beside five, a pattern alone and no saying of its meaning: across, the pairs of a cell and its other are five "
         "round 13 and seven round 17")
    line("found", True, "all the sentences of the numbers are the field's own, in small numbers: the 72nd draws them, proves none at all numbers, and resolves no interest")
    line("placing", True, "two rows of cells, along and across; a cell tied to its other; a chain of five; and a name a row are the drawing's own")
    return lines, own

if __name__ == "__main__":
    lines, own = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind, words_ in lines: print(f"{kind:<8}{words_}")
    n = {k: sum(1 for a, _ in lines if a == k) for k in ("is", "found", "placing", "is-not")}
    print(f"\n{n['is']} are is; {n['found']} are found, whole; {n['placing']} is a placing" + (f"; {n['is-not']} IS-NOT" if n["is-not"] else ""))
    sys.exit(1 if n["is-not"] else 0)
