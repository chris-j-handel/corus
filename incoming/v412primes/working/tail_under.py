N = 2_000_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N, i)))
import math
under = []
op = 2
for d in range(6, N, 2):
    while (op + 1) ** 2 <= d or not s[op]:
        # move to the largest prior whose me again is at or under d
        nxt = op + 1
        while not s[nxt]: nxt += 1
        if nxt * nxt <= d: op = nxt
        else: break
    c, t = d // 2, 0
    while not (s[c - t] and s[c + t]): t += 1
    if t >= op: under.append((d, t, op))
print(len(under)); print(under[-12:])
# 0 to 128 scaled: the least spread in 128ths, past 128: the largest 128t/d as a fraction (whole numbers only)
best = max(((128 * t, d) for d in range(130, N, 2) for t in [next(u for u in range(d // 2) if s[d // 2 - u] and s[d // 2 + u])] if False), default=None)
