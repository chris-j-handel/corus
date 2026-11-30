import time, sys
t0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_001
spf = list(range(N))
for i in range(2, int(N ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, N, i):
            if spf[j] == j: spf[j] = i
BIG = 10 ** 9
spf[1] = BIG; spf[0] = 0
primes = [p for p in range(2, 2000) if spf[p] == p]
fails = {}          # seam -> list of (d, from t, to t)
worst = {}
op = 2
for d in range(6, N, 2):
    while True:
        nxt = next(p for p in primes if p > op)
        if nxt * nxt <= d: op = nxt
        else: break
    c = d // 2
    t, rec_t, rec_s = 0, 0, min(spf[c], spf[c])
    s0 = rec_s
    # scan for records of s(t) = min spf of c - t and c + t, until s > opener
    while rec_s <= op:
        t += 1
        s = min(spf[c - t], spf[c + t])
        if s > rec_s:
            # the seam rec_s crossed rec_t; the least living spread moved from rec_t to t
            jump = t - rec_t
            if jump >= rec_s:
                fails.setdefault(rec_s, []).append((d, rec_t, t))
            w = worst.get(rec_s, (0,))
            if jump > w[0]: worst[rec_s] = (jump, d, rec_t, t)
            rec_t, rec_s = t, s
print(f"to {N-1:,}: {time.time()-t0:.0f} s")
print("seams where the next opener pushes the middle's least living podal spread out by itself or more:")
for p in sorted(fails):
    L = fails[p]
    print(f"  seam {p}: {len(L)} betweens, from {L[0]} ... to {L[-1]}")
print("the largest push at a seam, with its between, from, to:")
for p in sorted(worst)[:40]:
    print(f"  {p}: {worst[p]}")
