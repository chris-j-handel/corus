import math, time
t0 = time.time()
N = 2_000_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N, i)))
primes = [p for p in range(2, 1500) if s[p]]
def opener(d):
    return max(p for p in primes if p * p <= d)
worst = []
fail_opener = []
for d in range(6, N, 2):
    c = d // 2
    t = 0
    while not (s[c - t] and s[c + t]):
        t += 1
    if t >= opener(d): fail_opener.append((d, t, opener(d)))
    if not worst or t > worst[-1][1]: worst.append((d, t))
print("records of the first living podal spread:", worst)
print("even betweens 6..2,000,000 with the spread at or past the opener:", fail_opener[:15], len(fail_opener))
print(round(time.time() - t0, 1), "s")
