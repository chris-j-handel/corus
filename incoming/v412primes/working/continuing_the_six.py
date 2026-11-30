# Continuing the six of the one three, executed apart in this session's workspace; writes no file.
import numpy as np, itertools, sys
N = 10_100 ** 2 + 10
s = np.ones(N, dtype=bool); s[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = False
nb = lambda n: 0 <= n < N and bool(s[n])
P = np.flatnonzero(s[:10_200]).tolist()
def parts(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0: out.append(d); n //= d
        d += 1
    return out + ([n] if n > 1 else [])
# 1 · the doubling's six nows below the corus 105, both directions
print("1 · the doubling's nows below the corus 105:")
for k in range(1, 7):
    d = 2 ** k; a, b = 105 - d, 105 + d
    kb = "newborn" if nb(b) else ("a next universe's now, %d by %d" % (round(b ** .5), round(b ** .5)) if round(b ** .5) ** 2 == b and nb(round(b ** .5)) else "x".join(map(str, parts(b))))
    print(f"   now {k}, {d}: - {a} {'newborn' if nb(a) else parts(a)}; + {b} {kb}; their bi-coupling {a*b} = 105 by 105 less {d*d}")
# 2 · past the corus, the + direction: newborn, a next universe's now, or two
print("2 · past the corus, the + cell of the doubling from 105:")
first_two = None
for k in range(7, 40):
    c = 105 + 2 ** k
    if c < N: isnb = nb(c)
    else:
        isnb = len(parts(c)) == 1
    r = round(c ** .5)
    kind = "newborn" if isnb else (f"{r} by {r}, a next universe's now" if r * r == c and len(parts(r)) == 1 else " by ".join(map(str, parts(c))))
    if first_two is None and not isnb and not (r * r == c and len(parts(r)) == 1): first_two = (k, c, kind)
    if k <= 16: print(f"   now {k}: {c} {kind}")
print("   the first two:", first_two)
# 3 · coruses whole in the - direction: n less 2 by itself k times a newborn at all nows below n
whole = [n for n in range(3, 20_000_000) if all(nb(n - 2 ** k) for k in range(1, n.bit_length()) if 2 ** k < n)] if False else None
