# v410primes: breaking tests for candidate sentences at the row of twins. Whole numbers only.
import math, sys

def primes_to(n):
    s = bytearray([1])*(n+1); s[0:2] = b'\x00\x00'
    for i in range(2, math.isqrt(n)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return s

N = 100_000_000
s = primes_to(N+2)
P = [i for i in range(2, 10_001) if s[i]]

def factor(n):
    f = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            f.append(d); n //= d
        d += 1 if d == 2 else 2
    if n > 1: f.append(n)
    return f

print("A. the same twin at all seams of 30 (the place of 11 and 13):")
out = []
for k in range(0, 10):
    a = 12 + 30*k
    out.append(f"{a-1},{a+1}:" + ("twin" if s[a-1] and s[a+1] else "no " + "/".join(f"{x}={'x'.join(map(str,factor(x)))}" for x in (a-1,a+1) if not s[x])))
print("   ", "; ".join(out))

print("B. a seam's own -1 and +1 (the seam of all me-parities to p):")
seam = 1
for p in P[:9]:
    seam *= p
    if p >= 3:
        lo, hi = factor(seam-1), factor(seam+1)
        print(f"    to {p}: seam {seam}: -1 {'me-parity' if len(lo)==1 else 'x'.join(map(str,lo))}; +1 {'me-parity' if len(hi)==1 else 'x'.join(map(str,hi))}")

print("C. one side alone, by the own -1: 6 by the named, less 1, has a part at a -1 of a seam of 6, none of the named")
named = [5]
for step in range(6):
    n = 6*math.prod(named) - 1
    f = factor(n)
    new = [q for q in f if q % 6 == 5]
    assert new and all(q not in named for q in f), n
    print(f"    named {named}: {n} = {'x'.join(map(str,f))}; at a -1: {new[0]} (between {new[0]+1})")
    named.append(min(new))

print("D. one side alone, the +1: x by x and x and 1, x a seam of 6 by the named: all its parts are at a +1 of a seam of 6")
named = []
for step in range(5):
    x = 6*math.prod(named) if named else 6
    n = x*x + x + 1
    f = factor(n)
    assert all(q % 6 == 1 for q in f) and all(q not in named for q in f), n
    print(f"    named {named}: x {x}: {n} = {'x'.join(map(str,f))}; at a +1: {f[0]} (between {f[0]-1})")
    named.append(f[0])
# breaking test of D's step at all x to 200,000: a part of x^2+x+1 is 3 or one past a seam of 6
bad = 0
for x in range(1, 200_001):
    n = x*x + x + 1
    for q in set(factor(n)) if x <= 3000 else ():
        if q != 3 and q % 6 != 1: bad += 1
# cheaper whole test: for all me-parities q to 10,000 at a -1 of a seam of 6 (and 2): no x round q has x^2+x+1 a turn of q
for q in P:
    if q == 2 or q % 6 == 5:
        if any((x*x + x + 1) % q == 0 for x in range(q)): bad += 1
print(f"    D's step, all me-parities to 10,000 at a -1 (and 2): is-nots {bad}")

print("E. from a me-parity's me again to the next me-parity's me again: twins born in the stretch")
fewest = None; none = []
counts = []
for i in range(1, len(P)-1):
    p, q = P[i], P[i+1]
    if q*q > N: break
    c = 0
    a = ((p*p)//6 + 1)*6
    while a + 1 < q*q:
        if s[a-1] and s[a+1]: c += 1
        a += 6
    counts.append((p, q, c))
    if c == 0: none.append((p, q))
print(f"    stretches gone through: {len(counts)}, to the me again of {counts[-1][1]}; with no twin born: {none}")
print("    the fewest, by spans of the stretches:", [min(c for _,_,c in counts[i:i+200]) for i in range(0, len(counts), 200)])
# the longest run of betweens (seams of 6) with no twin born, beside the stretch it is in
best = 0; run = 0; where = 0
a = 6
while a + 1 <= N:
    if s[a-1] and s[a+1]:
        if run > best: best, where = run, a
        run = 0
    else: run += 1
    a += 6
print(f"    longest row of betweens with no twin, to {N:,}: {best} betweens, ending at {where:,}; a stretch there is about {2*math.isqrt(where)*  (math.log(math.isqrt(where))) / 6:,.0f} betweens")
