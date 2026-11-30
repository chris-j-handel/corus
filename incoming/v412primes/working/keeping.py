import math, time
t = time.time()
N = 2_000_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N, i)))
# r(d): cells newborn from both zeros 0 and d, in the between (ordered pairs)
buf = bytearray(3 * N)
for q in range(2, N):
    if s[q]: buf[3 * q] = 1
X = int.from_bytes(buf, "little")
Y = (X * X).to_bytes(6 * N, "little")
both = lambda d: int.from_bytes(Y[3 * d: 3 * d + 3], "little")
print("convolution", round(time.time() - t, 1), "s")
# lowest newborn part table for odd parts of d
low = list(range(N))
for i in range(2, int(N ** 0.5) + 1):
    if low[i] == i:
        for m in range(i * i, N, i):
            if low[m] == m: low[m] = i
newborns = [p for p in range(3, 1500) if s[p]]
def round_share(d):
    """the round of the priors whose me again is at or under the between: its living share from both zeros 0 and d"""
    r = math.isqrt(d)
    sh = 0.5
    for p in newborns:
        if p > r: break
        sh *= (p - 1) / p if d % p == 0 else (p - 2) / p
    return sh
def one_share(d):
    r = math.isqrt(d); sh = 0.5
    for p in newborns:
        if p > r: break
        sh *= (p - 1) / p
    return sh
# one zero: newborns under d against the round's living share of one zero times d
pi = 0; pis = {}
for x in range(N):
    if s[x]: pi += 1
    if x in (10**3, 10**4, 10**5, 10**6, 2 * 10**6): pis[x] = pi
for x, c in pis.items():
    r = math.isqrt(x); small = sum(1 for p in range(2, r + 1) if s[p])
    living = c - small + 1          # cells 1..x on no line of the priors to the me again root: 1 and the newborns past the root
    print(f"one zero, to {x:>9,}: living by the round {x * one_share(x):>12,.0f}, newborns past the root and 1 {living:>9,}, keeping {living / (x * one_share(x)):.4f}")
print("e^gamma/2 =", round(math.exp(0.5772156649) / 2, 4), " squared:", round((math.exp(0.5772156649) / 2) ** 2, 4))
for D in (1_000, 10_000, 100_000, 1_000_000):
    ks = []
    for d in range(D, 2 * D, 2):
        r = math.isqrt(d)
        small = [p for p in newborns if p <= r]
        # cells in the between on no line of the priors to the root from both zeros: newborns from both, past the root at both sides
        c = both(d) - 2 * sum(1 for p in [2] + small if s[d - p])
        ks.append((c / (d * round_share(d)), d, c))
    lo, hi = min(ks), max(ks)
    avg = sum(k for k, _, _ in ks) / len(ks)
    least = min(ks, key=lambda z: z[2])
    print(f"two zeros, betweens {D:>9,} to {2*D:>9,}: keeping from {lo[0]:.3f} at {lo[1]:,} to {hi[0]:.3f} at {hi[1]:,}, mean {avg:.3f}; at the least cell's between {least[1]:,}: {least[0]:.3f}")
print(round(time.time() - t, 1), "s")
