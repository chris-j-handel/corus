"""v415 rigor, at the partner's word of 16:04:
*consider teaching one prime string to the resolver be scattering it among gaps of zeros over enough to get the*
*440 other-thans to prior parities. then use a different prime string scattered in zeros and watch and it may be*
*the product prime string that comes out*

The resolver's keys are the 440 other-thans, the selves of the seventeen spirals 2 to 59. A moment is a
numbering, and its selves on the seventeen spirals are the seventeen other-thans it falls on.
Teaching: p's string, lowest place at the start, scattered among gaps of zeros, laid into 1 at the moment's
seventeen other-thans (a 1 as +, a 0 as -), over enough moments that all 440 have prior parities.
Watching: q's string scattered the same way, arriving into 2; the moments from 0 again (q's places
on the other-thans of p's places) or going on after the teaching.
Seen: (a) at 17 and 9 at the scattered places of N's string, a digit a moment: other-than at most of the
seventeen spirals, or + at most of them, and the inversions; is it N's string? (b) after the watching, on a
spiral, the one other-than + (or -) among its selves: is it N's self on that spiral? Seventeen such selves
locate N, walked back.
One living society opened once; the next pair's N, seen the same ways, is the measure of chance.

python3 -I teaching_one_prime_then_the_other.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import itertools, re, sys
from multiprocessing import Pool

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e17 = ex1["_17_next_existing"]
SEVENTEEN = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
T, R = "the resolver", "reader"
ROUTES = {(T, 9): R}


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


def scattered(x, gap, length):
    """x's string, lowest place at the start, a digit and then gap zeros, over length moments."""
    out = [0] * length
    for i in range(x.bit_length()):
        if i * (gap + 1) < length:
            out[i * (gap + 1)] = (x >> i) & 1
    return out


def the_way(way):
    gap, aligned = way
    society = {T: ([], []), R: ([], [])}                        # opened once, and never again
    string_n = string_chance = 0
    selves_n = selves_chance = 0
    for i, (p, q) in enumerate(PAIRS):
        n = p * q
        c = PAIRS[(i + 1) % len(PAIRS)][0] * PAIRS[(i + 1) % len(PAIRS)][1]
        teach_len = max(p.bit_length() * (gap + 1), 59)         # enough for all 440 to have prior parities
        watch_len = max(n.bit_length() * (gap + 1), 59)
        for t, d in enumerate(scattered(p, gap, teach_len)):     # teaching, into 1
            prior = dict(society[T][0])
            prior.update({(s, t % s): 1 if d else -1 for s in SEVENTEEN})
            society = e17({T: (list(prior.items()), list(society[T][1])), R: society[R]}, ROUTES)
        digits = {rule: [] for rule in range(4)}
        for t, d in enumerate(scattered(q, gap, watch_len)):     # watching, into 2
            m = t if aligned else teach_len + t
            arriving = [((s, m % s), 1 if d else -1) for s in SEVENTEEN]
            society = e17({T: (list(society[T][0]), list(society[T][1]) + arriving), R: society[R]}, ROUTES)
            if t % (gap + 1) == 0:
                nine = dict(society[R][1])
                eight = dict(society[T][0])
                other = sum(1 for s in SEVENTEEN if nine.get((s, m % s), 0) != 0)
                plus = sum(1 for s in SEVENTEEN if eight.get((s, m % s), 0) > 0)
                for rule, bit in enumerate((other >= 9, other < 9, plus >= 9, plus < 9)):
                    digits[rule].append(int(bit))
        found = {sum(b << k for k, b in enumerate(ds)) for ds in digits.values()}
        string_n += n in found
        string_chance += c in found
        eight = dict(society[T][0])
        for s in SEVENTEEN:
            for v in (1, -1):
                at = [r for r in range(s) if eight.get((s, r), 0) == v]
                if len(at) == 1:
                    selves_n += at[0] == n % s
                    selves_chance += at[0] == c % s
    return way, string_n, string_chance, selves_n, selves_chance


if __name__ == "__main__":
    print(f"{len(PAIRS)} pairs of two primes apart, N odd and below 4,096; the 440 other-thans of the seventeen spirals")
    ways = list(itertools.product((1, 3, 7), (True, False)))
    with Pool(2) as pool:
        for (gap, aligned), sn, sc, vn, vc in pool.imap(the_way, ways):
            print(f"gaps of {gap} zeros | q's moments {'from 0 again' if aligned else 'going on    '} | N's string at 17 or 9: "
                  f"{sn} pairs (the next pair's N: {sc}) | a spiral's one + or - other-than at N's self: {vn} "
                  f"(at the next pair's N's self: {vc})")
