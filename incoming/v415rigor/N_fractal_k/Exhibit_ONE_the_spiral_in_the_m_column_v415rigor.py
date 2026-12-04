"""v415 rigor, at the partner's word of 06:14, looking at the bi-tri table's m column:
*try to find a spiral in the m column. how many rows of each m does this stay stable and repeat*

As v415 rigor sees it: the rows at a center m are the prime pairs p < q with p + q = 2m, both ends aiming at m.
c(m) is how many pairs aim at m. The question: does c(m) stay stable and repeat on a spiral?

In the bounded table c(m) was capped by the prime cutoff 47. Here c(m) comes with all primes 5 up to 2m,
and it is the true value. Two things to part:
(a) does c(m) stay stable? No: it grows with m (the comet of two primes), never settling.
(b) is a spiral repeating? Yes: on the wheel of 2, 3, 5, c(m) splits into bands by m's small
    factors. m a multiple of 3 aims about twice as many pairs as m not; a multiple of 3 and 5 more again. The
    band ratio stays stable and repeats with the wheel, while c(m) itself grows.

python3 -I the_spiral_in_the_m_column.py"""
import statistics


def primes_to(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return sieve


M = 3000
sieve = primes_to(2 * M)
is_p = lambda x: 0 <= x <= 2 * M and sieve[x]


def c(m):
    """how many pairs p < q, both primes 5 up, aim at m: p + q = 2m."""
    return sum(1 for p in range(5, m + 1) if is_p(p) and is_p(2 * m - p) and 2 * m - p > p)


aiming = {m: c(m) for m in range(5, M + 1)}

# (a) does c(m) stay stable? c(m) by range of m
print("(a) c(m), how many pairs aim at m, by range of m — does it stay stable?")
print("   m range | least c | most c | mean c")
for lo in (5, 100, 500, 1000, 2000):
    hi = {5: 99, 100: 199, 500: 599, 1000: 1099, 2000: 2099}[lo]
    vals = [aiming[m] for m in range(lo, hi + 1)]
    print(f"   {lo}..{hi} | {min(vals)} | {max(vals)} | {statistics.mean(vals):.1f}")
print("   c(m) does not stay stable: it grows with m (the comet of two primes)")

# (b) the spiral: bands by m on 6's spiral, and by 3 | m
print("\n(b) the spiral on the wheel: c(m) by m on 6's spiral (the mean over 500..2500)")
band6 = {}
for m in range(500, 2501):
    band6.setdefault(m % 6, []).append(aiming[m])
for place in sorted(band6):
    print(f"   m at {place} on 6's spiral: mean c = {statistics.mean(band6[place]):.1f} "
          f"({'3 divides m' if place % 3 == 0 else '3 does not divide m'})")

print("\n   the band ratio (3 divides m, over 3 does not), across ranges — does it stay stable and repeat?")
print("   m range | mean c, 3 divides m | mean c, 3 does not | ratio")
for lo, hi in ((100, 599), (600, 1099), (1100, 1599), (1600, 2099), (2100, 2599)):
    yes = [aiming[m] for m in range(lo, hi + 1) if m % 3 == 0]
    no = [aiming[m] for m in range(lo, hi + 1) if m % 3 != 0]
    print(f"   {lo}..{hi} | {statistics.mean(yes):.1f} | {statistics.mean(no):.1f} | "
          f"{statistics.mean(yes) / statistics.mean(no):.2f}")

# (c) the wheel of 2, 3, 5: the factor from m's small primes
print("\n(c) the spiral of 2, 3, 5: the mean c(m) over 500..2500 by m's small factors")
groups = {
    "3 not, 5 not": lambda m: m % 3 and m % 5,
    "3 yes, 5 not": lambda m: m % 3 == 0 and m % 5,
    "3 not, 5 yes": lambda m: m % 3 and m % 5 == 0,
    "3 yes, 5 yes": lambda m: m % 3 == 0 and m % 5 == 0,
}
base = None
for name, fn in groups.items():
    vals = [aiming[m] for m in range(500, 2501) if fn(m)]
    mean = statistics.mean(vals)
    if base is None:
        base = mean
    print(f"   {name}: mean c = {mean:.1f}, times the 3-not-5-not band = {mean / base:.2f}")
print("   the factor (p - 1) / (p - 2) a prime p dividing m: 3 makes x2, 5 makes x4/3 = 1.33, together x2.67")

# the small m, as the table began
print("\nc(m) at the small m, as the bounded table began (all primes 5 up):")
print("   " + ", ".join(f"c({m})={aiming[m]}" for m in range(6, 31)))
print("   m a multiple of 3 (6, 9, 12, 15, 18, 21, 24, 27, 30) sits high; it is the spiral of 3")
