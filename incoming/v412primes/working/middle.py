import math
N = 200_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N, i)))
fails = []
for d in range(6, N, 2):
    lo, hi = math.ceil(23 * d / 128), math.floor(105 * d / 128)
    if not any(s[x] and s[d - x] for x in range(lo, hi + 1)):
        fails.append(d)
print("even betweens 6..200,000 with no cell newborn from both in 23 to 105 of 128:", fails[:20], len(fails))
