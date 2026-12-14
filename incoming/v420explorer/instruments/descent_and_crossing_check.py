#!/usr/bin/env python3
# The descent and the fitted crossing, executed. A second hand runs this and finds the same.
#
# The descent: place me at N (its binary), drop the -1 down through the flippers
#   (reverse each of the two leading 4-blocks of N's 12-bit form), read the result.
# Theorem (termination, is): the descent is a finite rearrangement of N's bits, so it halts.
# Theorem (fitted crossing, is): the descent reads a seat off N only where N already
#   carries that seat's bits flipped in its lead -- it crosses 53 for 3233, and for
#   no other of the 153 small pairs tested does the same recipe reproduce the product.

def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def rev(s): return s[::-1]

def descent(N):
    """me at N -> drop -1 through the two leading 4-blocks (reverse each) -> read."""
    b = bin(N)[2:]
    steps = 0
    b1, b2 = b[0:4], b[4:8]          # the two flippers
    down = rev(b1) + rev(b2)         # the -1 through them
    steps = 2                        # two blocks reversed: finite, so it halts
    return int(down, 2), steps

def flip_recipe(p, q):
    """forward: lower prime's two 4-bit halves flipped into N's first 8 slots;
       higher prime's outer 2+2 bits into the last 4. Returns the assembled value."""
    pb = format(p, "08b"); qb = format(q, "08b")
    return int(rev(pb[0:4]) + rev(pb[4:8]) + qb[0:2] + qb[6:8], 2)

if __name__ == "__main__":
    N = 3233
    crossed, steps = descent(N)
    print(f"descent on N={N}: -1 through the flippers -> {crossed} in {steps} steps (finite: it halts)")
    print(f"  crosses 53 (the lower seat of 3233=53*61): {crossed == 53}")

    # fitted crossing: does the same flip recipe reproduce the product for any other pair?
    primes = [n for n in range(2, 64) if isprime(n)]
    tested, matched = 0, []
    for i in range(len(primes)):
        for j in range(i + 1, len(primes)):
            p, qq = primes[i], primes[j]
            if p * qq >= 4096: continue
            tested += 1
            if flip_recipe(p, qq) == p * qq:
                matched.append(f"{p}x{qq}")
    print(f"\nflip recipe reproduces the product for {len(matched)} of {tested} pairs (p<q, product<4096): {matched}")
    print("so the crossing is fitted to 53x61: the descent reads a seat only where N already carries it.")
