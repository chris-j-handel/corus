import numpy as np, time, sys
primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
upto = int(sys.argv[1]) if len(sys.argv) > 1 else 19
M = 1
for p in primes:
    if p > upto: break
    t0 = time.time()
    M *= p
    r = np.arange(M, dtype=np.int64)
    cop = np.ones(M, dtype=bool)
    for q in primes:
        if q > p: break
        cop &= (r % q) != 0
    del r
    least = np.full(M, -1, dtype=np.int32)
    t = 0
    while (least < 0).any():
        ok = np.roll(cop, t) & np.roll(cop, -t)   # cop[c - t] and cop[c + t]
        new = ok & (least < 0)
        least[new] = t
        t += 1
    R = int(least.max())
    worst = np.flatnonzero(least == R)
    edge = 41 * (p * p + 1) // 128
    print(f"seam to {p}: span {M:,}; the longest crossed podal stretch from any middle {R}, at the middles {list(worst[:4])}...; "
          f"the universe's edge at the opener's least between {p*p+1}: {edge}; {'is' if R <= edge else 'is-not'}  ({time.time()-t0:.1f} s)", flush=True)
