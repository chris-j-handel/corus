import numpy as np, time
t = time.time()
N = 2_000_001
s = np.ones(N, dtype=bool); s[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = False
f = s.astype(np.float64)
L = 1 << (2 * N - 1).bit_length()
F = np.fft.rfft(f, L)
conv = np.rint(np.fft.irfft(F * F, L)[:N]).astype(np.int64)   # conv[d] = ordered pairs x + y = d, both newborn
print("conv done", round(time.time() - t, 1), "s")
for D in (10, 100, 1_000, 10_000, 100_000, 1_000_000):
    ds = np.arange(D if D % 2 == 0 else D + 1, 2 * D, 2)
    ds = ds[ds >= 6]
    c = conv[ds]
    i = int(np.argmin(c))
    print(f"even betweens {D:>9,} to {2*D:>9,}: least cells newborn from both {int(c[i]):>6,} at {int(ds[i]):,}; most {int(c.max()):,}")
# alike lines: at a between with many priors' lines through both zeros, more
for d in (208, 210, 212, 2308, 2310, 2312, 30028, 30030, 30032):
    print(d, int(conv[d]))
