import time
N = 20_004
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N, i)))
primes = [i for i in range(3, N) if s[i]]
fails = []
for d in range(6, 20_001, 2):
    ok = False
    for p in primes:
        if p > d // 2: break
        q = d - p
        if s[q] and (s[q + 2] or s[p + 2]):
            ok = True; break
    if not ok: fails.append(d)
print(len(fails), fails[:30])
