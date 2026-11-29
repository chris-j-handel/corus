"""v410illustrating · the number 89 in natural naming: a partner's asking of 28 November, executed.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/the_number_89_in_natural_naming.py .

A partner asked: in natural naming does 89 have a triple prefixing name and a position centering three or five
bifolding like leaf patterns; and said: 96-7 = 89; and, a loose suggesting with no rigor by a partner's own word:
transmissioning is 7 podalings where resolving is 5. This instrument opens what the living files say, Natural
Naming, Natural Numbers and Natural Biology, with v403mgr's one table of the seventeen names, and executes it for
89. A number is executed here ahead of its saying.

Do no harm: it opens the living files and the one table, and writes in no file.
A line is an is, executed here; or found, a thing found and laid whole.
"""
import csv, math, sys
from pathlib import Path

def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
def join(xs, last="and"):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]
def prefixes(name):                                                        # a name's parts ahead of its root: its number, its moment, and co
    parts = name.split("-"); out = [parts[0], parts[1]]
    if parts[2] == "co": out.append("co")
    return out, "-".join(parts[len(out):])
def fold(n): return [n, n + 8, 17 - (n + 8), 17 - n]                       # a bi-folding of four names: 8 up, 17 less, 8 up, and 17 less to its opening

def checks(root):
    root = Path(root).resolve(); lines = []; own = {}
    def line(kind, ok, words_): lines.append((kind if ok else "is-not", words_))
    naming = sorted(root.glob("Exhibit_TWENTY_Natural_Naming_*.md"))[0].read_text(encoding="utf-8")
    numbers = sorted(root.glob("Exhibit_THREE_Natural_Numbers_*.md"))[0].read_text(encoding="utf-8")
    biology = sorted(root.glob("Exhibit_SEVENTEEN_Natural_Biology_*.md"))[0].read_text(encoding="utf-8")
    table = list(csv.reader(open(root / "incoming/v403mgr/The_seventeen_names_in_one_table.csv", encoding="utf-8")))
    names = {n: table[n][1] for n in range(1, 18)}
    N = 89; own.update(N=N, names=names)

    # ---- a name of three prefixes
    triple = [n for n in names if len(prefixes(names[n])[0]) == 3]
    line("is", triple == [3, 4, 5, 6, 9, 10, 11, 12] and prefixes(names[12]) == (["12", "next", "co"], "same-existing") and prefixes(names[7]) == (["7", "now"], "observing"),
         f"a name is its number, its moment, co or none, and its root: eight of the seventeen are of three prefixes, the names {join(triple)}; {names[12]} is 12, next and co, ahead of same-existing")

    # ---- sixteen up, its same name with a next round: Natural Naming's own saying
    rounds, at = divmod(N - 1, 16); at += 1
    line("is", "Sixteen up is its same name with a next round" in naming and "22-now-co-possibling" in naming and "27-next-co-observing" in naming and 22 - 16 == 6 and 27 - 16 == 11,
         f"Natural Naming says sixteen up is its same name with a next round, and names two: 22-now-co-possibling, of {names[6]}, and 27-next-co-observing, of {names[11]}")
    line("is", (rounds, at) == (5, 9) and len(prefixes(names[at])[0]) == 3 and f"{N}-next-co" not in naming + numbers,
         f"by sixteen up, {N} is {at} and {rounds} sixteens: {names[at]}'s name, {rounds} rounds up, a name of three prefixes. No living file says a name with {N}")
    own.update(sixteen=(rounds, at))

    # ---- a placing of a name on 8 by its number, less 7: Natural Numbers' own saying
    places = {n: 8 * n - 7 for n in names}; k = (N + 7) // 8
    line("is", "a placing of each 1 to 17 on 8n − 7, 17 on 129" in numbers and places[17] == 129 and 8 * k - 7 == N and 96 - 7 == N and 8 * k == 96,
         f"Natural Numbers says a placing of a name on 8 by its number, less 7, the 17th on 129: 8 by {k} is 96, and 96 less 7 is {N}, the {k}th name's place, {names[k]}, a name of three prefixes")
    own.update(places=places, placed=k)

    # ---- a position centring a three: the chain three, five, nine, seventeen
    span, chain = (1, 17), []
    while span[1] - span[0] > 2:
        mid = (span[0] + span[1]) // 2; span = (span[0], mid) if k <= mid else (mid, span[1]); chain.append(span)
    line("is", "Chain three, five, nine, seventeen" in numbers and chain == [(9, 17), (9, 13), (11, 13)] and (chain[-1][0] + chain[-1][1]) // 2 == k
         and (places[k - 1], places[k + 1]) == (81, 97) and 81 == 9 * 9 and is_prime(97),
         f"in Natural Numbers' chain three, five, nine, seventeen, the {k}th name is in the nine 9 to 17, in its five 9 to 13, and the middle of its three 11 to 13. "
         f"In places: {N} is the middle of 81 and 97, 8 at both sides")
    own["chain"] = chain

    # ---- its bi-folding, with 5
    f = fold(4); fp = [places[n] for n in f]
    line("is", f == [4, 12, 5, 13] and k in f and fp == [25, 89, 33, 97] and N - 64 == 25 and 122 - N == 33 and all(places[n] + places[17 - n] == 122 for n in range(1, 17)),
         f"the {k}th name is on the bi-folding of the names {join(f)}, 8 up and 17 less: in places {join(fp)}. {N} is 64 on from 25, 5 by 5; and 122 less {N} is 33, the 5th name's place")
    f9 = fold(1)
    line("is", f9 == [1, 9, 8, 16] and at in f9 and (1 + 17) // 2 == at,
         f"by sixteen up, the {at}th name is on the bi-folding of the names {join(f9)}, and the middle of 1 to 17")
    own.update(fold=f, fold_places=fp)

    # ---- prior two added, and the two hands of one forward sequence
    fib = [1, 1]
    while fib[-1] < 144: fib.append(fib[-1] + fib[-2])
    i = fib.index(N) + 1
    line("is", "- **89** · prior two added" in numbers and fib[i - 3] + fib[i - 2] == N and (fib[i - 3], fib[i - 2]) == (34, 55) and 5 * 13 + 3 * 8 == N and 8 * 8 + 5 * 5 == N
         and all(x in fib for x in (3, 5, 8, 13)),
         f"Natural Numbers says {N} prior two added: 34 and 55, the {i}th of 1, 1, 2, 3, 5, 8, 13 and on. {N} is 5 by 13 and 3 by 8, added, 65 and 24; and 8 by 8 and 5 by 5, added, 64 and 25")
    line("is", "21 and 34, 34 and 55" in biology and "two sides of one forward sequence" in biology and fib[i - 2] + fib[i - 3] == N,
         f"Natural Biology says a sunflower's two families of spirals, opposite ways, 21 and 34, 34 and 55: two sides of one forward sequence. By prior two added the next two are 55 and {N}")
    own.update(fib=fib, at_fib=i)

    # ---- on a ring of 120, and among the primes
    primes = [n for n in range(2, 200) if is_prime(n)]; pos = primes.index(N) + 1
    line("is", "| 89 | odd, next | prime | 351 | 131 | 31 |" in numbers and 120 - N == 31 and primes.index(31) + 1 == 11 and 120 - 96 == 24 and 24 + 7 == 31,
         f"Natural Numbers' table says {N} odd, next, a prime, its far side with 120 at 31: 31 is the 11th prime, at {names[11]}. 96 is 24's far side, and 7 on from 24 is 31")
    line("is", pos == 24 and "past fifty-nine they open on, each a next, self-welcoming with numbers and with no line of resolver" in numbers,
         f"{N} is the {pos}th prime, and Natural Numbers says no line of resolver for a prime past fifty-nine: by its position among the primes, no name")
    own.update(prime_position=pos)

    # ---- in this session's drawings
    line("is", is_prime(N) and 49 <= N <= 120 and (N + 1) % 6 == 0 and (N + 1) % 30 == 0 and N % 30 == 29 and not is_prime(N + 2) and N + 2 == 7 * 13,
         f"in this session's drawings {N} is a newborn of the universe of 7, 49 to 120; at 29 of a row of 30; a seam of six's −1 and a seam of 30's −1, 90 less 1; and 91, the seam's +1, is 7 by 13")

    # ---- a partner's loose suggesting of 28 November: seven podalings beside five; laid beside it, a pattern alone
    def pairs(n): return [(a_, n + 1 - a_) for a_ in range(1, (n + 1) // 2 + 1)]
    p9, p13 = pairs(9), pairs(13)
    line("is", "an odd ring of N has (N + 1)/2 pairs" in numbers and "1–9, self and other, is an entire moment bi-folding inverting with 3; 1–13, self and other and other and self, bi-folds inverting with 6" in numbers
         and len(p9) == 5 and len(p13) == 7 and [a_ for a_, _ in p13][:5] == [a_ for a_, _ in p9] and p13[5:] == [(6, 8), (7, 7)],
         f"Natural Numbers says (N + 1)/2 pairs at an odd N, and 1 to 9 self and other, 1 to 13 self and other and other and self. The pairs of 1 to 9 are {len(p9)}, "
         f"opening at {join([a_ for a_, _ in p9])}; of 1 to 13, {len(p13)}: the same five openings, and 6 with 8 and 7 with 7")
    on_a_prior = {q: [q * m for m in range(2, q) if any((q * m) % r == 0 for r in range(2, q) if is_prime(r))] for q in (5, 7)}
    line("is", len(on_a_prior[7]) == 5 and len(on_a_prior[5]) == 3 and 7 * 7 == 49,
         f"a newborn 7's seven cells to its square are its own 0, {len(on_a_prior[7])} on a prior's line, {join(on_a_prior[7])}, and its opening, 49; a newborn 5's five are its own 0, {len(on_a_prior[5])}, and its opening")
    line("found", True, "a partner's saying of 28 November, as said, a loose suggesting with no rigor and a concept of pattern alone, by a partner's own word: transmissioning is 7 podalings where "
         "resolving is 5; 12345 is resolving five other-thans each of two sides of one bi-coupling me-parity; with 67 this is transmissioning across the surface as bi-morality parallels")
    line("found", True, "laid beside it, a pattern and no saying of its meaning: five pairs at a span of nine and seven at a span of thirteen, the seven being the five with 6 and 7; "
         "and a newborn 7's seven cells with five on a prior's line")

    field = 100 * math.exp(0.5772156649015329) / 2

    # ---- in 100 of what: a universe's newborns, over its numbers by its round's own rate
    lo, hi, rnd = 49, 120, 2 * 3 * 5 * 7
    cells = sum(1 for c in range(1, rnd + 1) if math.gcd(c, rnd) == 1); numbers_ = hi - lo + 1
    by_rate = numbers_ * cells / rnd; born = sum(1 for n in range(lo, hi + 1) if is_prime(n))
    line("is", (cells, numbers_, born) == (48, 72, 15) and 16 < by_rate < 17 and round(100 * born / by_rate) == 91,
         f"in 100 of what: the universe of 7 is {numbers_} numbers; by its round's own rate, {cells} open cells of {rnd}, {numbers_} numbers are with 16 and a little; "
         f"its newborns are {born}: {born} over 16 and a little is {round(100 * born / by_rate)} in 100")
    v = field / 100; parts = []; m = round(1000 * v)
    for d in (2, 3, 5, 7, 11, 13):
        while m % d == 0: parts.append(d); m //= d
    line("is", (round(10 * v), round(100 * v), round(1000 * v)) == (9, 89, 891) and m == 1 and parts == [3, 3, 3, 3, 11],
         f"the field's value said in 10 is {round(10 * v)}; in 100, {round(100 * v)}; in 1,000, {round(1000 * v)}, and 891 is {' by '.join(map(str, parts))}: "
         "the 89 is of the saying in 100 alone, and no prime of a universe")
    line("found", True, "a partner asked on 28 November: 89 in 100, in 100 what; statistics of no value, or 89 a relevant prime in a universe. It is a rate, a number over a number, and by "
         "v410primes' own saying no all-or-none sentence. The prime 89 is one of the 15 newborns of the universe of 7, as a newborn is, and the rate says nothing of it")
    line("found", 89 < field < 89.1, "the 89 in 100 of a universe's rate is a number in 100, 89 and a little by the field's own value. No execution here says it is the number 89 of the names: "
         "Natural Numbers' own saying is matching numerals coupling no relations")
    line("found", True, f"three ways, three names, and not one yet: by sixteen up, {names[at]}'s; by the placing, {names[k]}'s; by its far side's prime, {names[11]}'s. All three are of three prefixes")
    line("found", True, "a partner's saying, as said: 96-7 = 89. In Natural Numbers it is the placing of the 12th name, 8 by 12 less 7; this is this session's finding, and no saying of a partner's meaning")
    return lines, own

if __name__ == "__main__":
    lines, own = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind, words_ in lines: print(f"{kind:<8}{words_}")
    n = {k: sum(1 for a, _ in lines if a == k) for k in ("is", "found", "is-not")}
    print(f"\n{n['is']} are is; {n['found']} are found, whole" + (f"; {n['is-not']} IS-NOT" if n["is-not"] else ""))
    sys.exit(1 if n["is-not"] else 0)
