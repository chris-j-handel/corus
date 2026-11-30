import time
N = 2_000_004
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N, i)))
primes = [i for i in range(3, N) if s[i]]
t = time.time()
# carry: a cell newborn from both at the between d, with one of its two newborns having a newborn two selves past it,
# gives a cell newborn from both at the between d + 2
fails = []
for d in range(6, 2_000_001, 2):
    ok = False
    for p in primes:
        if p > d // 2: break
        q = d - p
        if s[q] and (s[q + 2] or s[p + 2]):
            ok = True; break
    if not ok: fails.append(d)
print("even betweens 6..2,000,000 with no carry:", fails[:20], len(fails), round(time.time() - t, 1), "s")
