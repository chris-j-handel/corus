import time
t0 = time.time()
N = 4_000_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N, i)))
fails, inn_fail, rises = [], [], []
for d in range(6, 2_000_001, 2):
    lo, hi = -(-23 * d // 128), 105 * d // 128
    # 3 in: a me-parity in the universe
    if not any(s[p] for p in range(lo, min(hi, lo + 2000) + 1)): inn_fail.append(d)
    # 7 out: co-chaining along past both zeros, from the universe's lower edge: p and p + d both me-parities
    p = lo
    while p <= hi and not (s[p] and s[p + d]): p += 1
    if p > hi: fails.append(d)
    else:
        u = p - lo
        if not rises or u > rises[-1][1]: rises.append((d, u, p))
print("3 in, a me-parity in the universe, is-not at:", inn_fail[:10])
print("7 out, a me-parity pair at the step with its lower self in the universe, is-not at:", fails[:20], len(fails))
print("the betweens past which the climb from the universe's lower edge rises:", rises[:40])
print(round(time.time() - t0), "s")
