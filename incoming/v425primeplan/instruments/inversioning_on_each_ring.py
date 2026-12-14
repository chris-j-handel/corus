# v425primeplan · inversioning: on the ring of n, each place other than 0 looks for its partner, the place that by it comes back to 1
# usage: python3 -I inversioning_on_each_ring.py
# On a living ring every place has a partner and the places by each other leave -1; on a non-living ring some place has none and they leave 0.

from math import gcd

def living(n):
    return n > 1 and all(n % d for d in range(2, n))

def partners(n):
    out = {}
    for a in range(1, n):
        b = [x for x in range(1, n) if a * x % n == 1]
        out[a] = b[0] if b else None
    return out

def left_over(n):
    r = 1
    for k in range(1, n):
        r = r * k % n
    return r

BOUND = 3000
apart = []
for n in range(2, BOUND + 1):
    r = left_over(n)
    has = all(gcd(a, n) == 1 for a in range(1, n))
    own = [a for a in range(1, n) if a * a % n == 1]
    if living(n):
        assert has and r == n - 1 and own == sorted({1, n - 1}), n
    else:
        assert not has, n
        if r != 0:
            apart.append((n, r))
print("rings 2 to", BOUND, ": living rings, each place has a partner, only 1 and -1 are their own, and all the places by each other leave -1: holds")
print("non-living rings, some place has no partner and all the places by each other leave 0, apart from:", apart)
for n in (5, 6, 7, 9, 11):
    print("ring of", n, "partners:", partners(n), "| left:", -1 if left_over(n) == n - 1 else left_over(n))
