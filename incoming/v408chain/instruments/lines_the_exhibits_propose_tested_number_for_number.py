"""Lines Exhibit THIRTY proposes at a six, two spirals and rounds, tested number for number.

v408chain, 1 December 2026, at the team's object, Logic, math & prime numbers are now living.
Python 3, no library beyond its own. It reads no file and writes none; it prints its findings.

  python3 -I lines_the_exhibits_propose_tested_number_for_number.py [N or the set's root]

N is the last number gone through, ten million with none given or with the set's root given.

  1. Exhibit THIRTY's lines of the primes to fifty-nine, 25.347, 27.360, 27.361, 27.363, 27.371 and
     27.372, each as it says it, or other.
  2. A six's bi-fold, 1 with 5, 27.372 and the team's object's a six: from five on, a prime is one
     before a six or one after it. Number for number to N: the primes at each side, the primes at
     which the two sides are level, and the first prime at which the side one after is ahead, or none.
  3. Two spirals, the team's object's crossings: a prime with remainder 1 by 4 is crossed, a prime
     with remainder 3 by 4 is not. Number for number to N: the crossed and the uncrossed, the primes
     at which they are level, and the first prime at which the crossed are ahead.
  4. Rounds, 23.236: a round reaching each joint form of k parities once is 1 to 2^k + 1. The k to 64
     with 2^k + 1 a prime.
"""
import sys


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


def is_prime(n):
    if n < 2:
        return False
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for q in bases:
        if n % q == 0:
            return n == q
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def two_sides(primes, side_a, side_b, start):
    a = b = 0
    level, first_b_ahead, b_ahead = [], None, 0
    for p in primes:
        if p < start:
            continue
        if side_a(p):
            a += 1
        elif side_b(p):
            b += 1
        if a == b:
            level.append(p)
        if b > a:
            b_ahead += 1
            if first_b_ahead is None:
                first_b_ahead = p
    return a, b, level, first_b_ahead, b_ahead


def main(argv):
    n = int(argv[1]) if len(argv) > 1 and argv[1].isdigit() else 10_000_000
    p59 = primes_upto(59)
    print("1. Exhibit THIRTY's lines of the primes to fifty-nine")
    print(f"   27.360, seventeen primes one to fifty-nine: {len(p59)}")
    print(f"   25.347, they add to four hundred forty: {sum(p59)}")
    behind = [p for p in p59 if p < 24]
    ahead = [p for p in p59 if p > 24]
    print(f"   27.361, nine behind twenty-four, 2 to 23, and eight ahead, 29 to 59: "
          f"{len(behind)}, {behind[0]} to {behind[-1]}; {len(ahead)}, {ahead[0]} to {ahead[-1]}")
    pairs = [(p, 60 - p) for p in p59 if p < 30 and 60 - p in p59]
    print(f"   27.363, six prime pairs adding to sixty: {len(pairs)}, "
          + ", ".join(f"{a} with {b}" for a, b in pairs))
    gaps = [b - a for a, b in zip(p59, p59[1:])]
    print(f"   27.371, sixteen gaps, 1 once, 2 six times, 4 five times and 6 four times, the first 6 "
          f"23 to 29: {len(gaps)}, " + ", ".join(f"{g} {gaps.count(g)} times" for g in sorted(set(gaps)))
          + f", the first 6 {p59[gaps.index(6)]} to {p59[gaps.index(6) + 1]}")
    before = [p for p in p59 if p >= 5 and p % 6 == 5]
    after = [p for p in p59 if p >= 5 and p % 6 == 1]
    print(f"   27.372, from five on one before a six or one after, nine before and six after: "
          f"{all(p % 6 in (1, 5) for p in p59 if p >= 5)}, {len(before)} before, {len(after)} after")
    primes = primes_upto(n)
    print(f"2. A six's bi-fold, 1 with 5, number for number to {n:,}")
    a, b, level, first, b_ahead = two_sides(primes, lambda p: p % 6 == 5, lambda p: p % 6 == 1, 5)
    print(f"   one before a six {a:,}; one after {b:,}; level at {len(level)} primes, "
          f"{', '.join(map(str, level))}; the side one after first ahead at {first}; ahead at {b_ahead} primes")
    print(f"3. Two spirals, crossed and uncrossed, number for number to {n:,}")
    a, b, level, first, b_ahead = two_sides(primes, lambda p: p % 4 == 3, lambda p: p % 4 == 1, 3)
    print(f"   uncrossed, remainder 3 by 4, {a:,}; crossed, remainder 1 by 4, {b:,}; level at {len(level)} "
          f"primes, the earliest {', '.join(map(str, level[:5]))}; the crossed first ahead at {first}; "
          f"ahead at {b_ahead} primes")
    print("4. Rounds, 1 to 2^k + 1")
    print("   k to 64 with 2^k + 1 a prime: " + ", ".join(str(k) for k in range(1, 65) if is_prime(2 ** k + 1))
          + "; at 23.236's six rounds, 3, 5, 9, 17, 33 and 65: "
          + ", ".join(f"{2 ** k + 1} {'a prime' if is_prime(2 ** k + 1) else 'not a prime'}" for k in range(1, 7)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
