import time, sys
t = time.time()
N = 2_000_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N, i)))
B = 3  # bytes a coefficient
buf = bytearray(B * N)
for p in range(2, N):
    if s[p]: buf[B * p] = 1
X = int.from_bytes(buf, "little")
Y = (X * X).to_bytes(2 * B * N, "little")
r = lambda d: int.from_bytes(Y[B * d: B * d + B], "little")
print(round(time.time() - t, 2), "s", r(60), r(210), r(30030), r(30028), r(30032))
for D in (10, 100, 1000, 10000, 100000, 1000000):
    ds = range(D, 2 * D, 2)
    c = [(r(d), d) for d in ds if d >= 6]
    print(D, min(c), max(c)[0])
print(sys.version)
