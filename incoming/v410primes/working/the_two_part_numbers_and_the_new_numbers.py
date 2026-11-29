# Breaking tests in small numbers: two-part numbers round 5 and round 3, and the new numbers of doublings.
from math import gcd, comb
from fractions import Fraction
def sieve(n):
    s = bytearray([1])*(n+1); s[0:2] = b"\0\0"
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
P = sieve(5000)
isnots = {}
def no(k, cond, what=None):
    isnots.setdefault(k, 0)
    if not cond:
        isnots[k] += 1
        if isnots[k] < 4: print("  is-not at", k, what)
F = [0, 1]; 
while len(F) < 6000: F.append(F[-1] + F[-2])
L = [2, 1]
while len(L) < 6000: L.append(L[-1] + L[-2])
# T0 the beside number: the Fibonacci numbers at the -1 and the +1, added
for n in range(1, 200): no("T0 beside", L[n] == F[n-1] + F[n+1])
# T1 the pair at two numbers added
for m in range(1, 61):
    for n in range(1, 61):
        no("T1 pair law", 2*L[m+n] == L[m]*L[n] + 5*F[m]*F[n] and 2*F[m+n] == L[m]*F[n] + F[m]*L[n])
# T2 the two-part number 1 and 1 round 5, by itself a number of times
def mul(x, y, d, m=None):
    a = x[0]*y[0] + d*x[1]*y[1]; b = x[0]*y[1] + x[1]*y[0]
    return (a % m, b % m) if m else (a, b)
def power(x, n, d, m=None):
    r = (1, 0)
    while n:
        if n & 1: r = mul(r, x, d, m)
        x = mul(x, x, d, m); n >>= 1
    return r
t = (1, 0)
for n in range(1, 61):
    t = mul(t, (1, 1), 5)
    no("T2 1 and 1 round 5", t == (2**(n-1)*L[n], 2**(n-1)*F[n]))
# T3 the ways of some of a me-parity of things
for p in [q for q in P if q < 200]:
    for k in range(1, p): no("T3 ways", comb(p, k) % p == 0)
# T4 a two-part number by itself a me-parity's number of times
for d in (3, 5):
    for p in [q for q in P if 2 < q < 60 and q != d]:
        e = pow(d, (p-1)//2, p); no("T4 e", e in (1, p-1))
        for a in range(p):
            for b in range(p):
                no("T4 two-part power", power((a, b), p, d, p) == (a, (e*b) % p))
# T5, T7 the beside number and the Fibonacci number at a me-parity; the law
for p in P:
    if p in (2, 5): continue
    e = pow(5, (p-1)//2, p)
    no("T5 beside at place 1", L[p] % p == 1)
    no("T5 Fibonacci at e", F[p] % p == e)
    if p % 5 in (1, 4): no("T7 law", e == 1 and F[p-1] % p == 0 and F[p+1] % p != 0, p)
    else: no("T7 law", e == p-1 and F[p+1] % p == 0 and F[p-1] % p != 0, p)
# T6 the count: a number by 1 to the middle, some inverting
for d, seam in ((3, 12), (5, 10), (2, 8)):
    for p in P:
        if p == 2 or p == d: continue
        mid = (p-1)//2; seen = set(); inv = 0
        for k in range(1, mid+1):
            r = d*k % p
            if r > mid: inv += 1; r = p - r
            seen.add(r)
        no("T6 all places once", len(seen) == mid)
        e = pow(d, mid, p)
        no("T6 inverting even alone at place 1", (inv % 2 == 0) == (e == 1))
        if d == 3: no("T6 3 round 12", (inv % 2 == 0) == (p % 12 in (1, 11)), p)
        if d == 5: no("T6 5 round 5", (inv % 2 == 0) == (p % 5 in (1, 4)), p)
        if d == 2: no("T6 2 round 8", (inv % 2 == 0) == (p % 8 in (1, 7)), p)
# T7b the numbers at which a me-parity crosses the Fibonacci number: the crossings of one least number
for p in [q for q in P if q < 200]:
    at = [n for n in range(1, 2001) if F[n] % p == 0]
    no("T7b crossings of the least", all(n % at[0] == 0 for n in at) and len(at) == 2000//at[0], p)
for n in range(1, 500): no("T7c next to next, no part the same", gcd(F[n], F[n+1]) == 1)
# T8 pairs round 3
for q in [x for x in P if 3 < x < 300]:
    pairs = [(a, b) for a in range(q) for b in range(q) if (a*a - 3*b*b) % q == 1]
    e = pow(3, (q-1)//2, q)
    no("T8 pairs at most the me-parity and 1", len(pairs) <= q + 1 and len(pairs) == (q - 1 if e == 1 else q + 1), q)
    slopes = {}
    for a, b in pairs:
        if b: s = (a - 1)*pow(b, -1, q) % q; slopes[s] = slopes.get(s, 0) + 1
    no("T8 one pair a slope, none at 0", all(v == 1 for v in slopes.values()) and 0 not in slopes, q)
    S = set(pairs)
    if q < 60:
        for x in pairs:
            no("T8 inverse", mul(x, (x[0], (-x[1]) % q), 3, q) == (1, 0))
            for y in pairs: no("T8 a pair by a pair is a pair", mul(x, y, 3, q) in S)
# T9 the sequence and the -1 of 2 by itself a me-parity of times
def isprime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d = n-1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
both = []
for p in [q for q in P if 2 < q < 620]:
    M = 2**p - 1; s = 4
    for _ in range(p-2): s = (s*s - 2) % M
    pr = isprime(M)
    no("T9 both ways", (s == 0) == pr, p)
    no("T10 the -1 at 7 round 8 and 7 round 12", M % 8 == 7 and M % 12 == 7)
    w = power((2, 1), 2**(p-2), 3, M); no("T9 the sequence is the pair's one, doubled", 2*w[0] % M == s)
    if pr:
        both.append(p)
        no("T10 3 at no me again's place", pow(3, (M-1)//2, M) == M-1)
        no("T10 2 at a me again's place", pow(2, (M-1)//2, M) == 1)
        no("T9 1 and 1 by itself the -1's +1 times: 2 inverting", power((1, 1), M+1, 3, M) == (M-2, 0))
        no("T9 the pair at the middle times: the -1 and 0", power((2, 1), 2**(p-1), 3, M) == (M-1, 0))
print("the -1 a me-parity, the odd times 3 to 619:", both)
seq = [4]
for _ in range(3): seq.append(seq[-1]**2 - 2)
x = (2, 1); ones = []
for _ in range(4): ones.append(x); x = mul(x, x, 3)
print("the sequence:", seq, "; the pairs at 1, 2, 4 and 8 times:", ones)
pw = [(1, 0)]
for _ in range(5): pw.append(mul(pw[-1], (2, 1), 3))
print("the pairs at 1 to 5 times:", pw[1:])
# T11 the new numbers of doublings
def mu(n):
    r = 1; q = 2
    while q*q <= n:
        if n % q == 0:
            n //= q
            if n % q == 0: return 0
            r = -r
        q += 1
    return -r if n > 1 else r
def phi(n):
    r = n; q = 2; m = n
    while q*q <= m:
        if m % q == 0:
            r -= r//q
            while m % q == 0: m //= q
        q += 1
    if m > 1: r -= r//m
    return r
def parts(n): return [d for d in range(1, n+1) if n % d == 0]
def largest(n):
    q = 2; best = 1
    while q*q <= n:
        while n % q == 0: best = q; n //= q
        q += 1
    return n if n > 1 else best
NEW = {}
no_new = []
for n in range(1, 1201):
    num = 1; den = 1
    for d in parts(n):
        m = mu(n//d)
        if m == 1: num *= 2**d - 1
        elif m == -1: den *= 2**d - 1
    no("T11 the new number whole", num % den == 0, n)
    N = num//den; NEW[n] = N
    prod = 1
    for d in parts(n): prod *= NEW[d]
    no("T11 the -1: the new numbers at all parts, multiplied", prod == 2**n - 1, n)
    no("T11 past 9 over 32", 32*N > 9*2**phi(n), n)
    carried = 1
    for d in parts(n):
        if d < n: carried = carried*gcd(N, 2**d - 1)
    g = N
    for d in parts(n):
        if d < n:
            while True:
                h = gcd(g, 2**d - 1)
                if h == 1: break
                g //= h
    q = largest(n)
    c = N//g                                    # the carried part of the new number
    no("T11 the carried part: 1 or the largest me-parity part, once", c in (1, q), (n, c, q))
    if c > 1:
        e = next(k for k in range(1, q) if pow(2, k, q) == 1)
        m = n//e if n % e == 0 else 0; 
        while m and m % q == 0: m //= q
        no("T11 carried: the number is the least times by the me-parity by itself", m == 1 and n > e, (n, q, e))
    if g == 1: no_new.append(n)
print("no new me-parity, the numbers 1 to 1,200:", no_new)
print("the new numbers at 1 to 12:", [NEW[n] for n in range(1, 13)])
# LTE: one more of the me-parity
for q in [x for x in P if 2 < x < 200]:
    e = next(k for k in range(1, q) if pow(2, k, q) == 1)
    def v(n):
        k = 0
        while n % q == 0: n //= q; k += 1
        return k
    base = v(2**e - 1)
    no("T11 by the me-parity: one more", v(2**(e*q) - 1) == base + 1 and v(2**(e*q*q) - 1) == base + 2, q)
    for c in (2, 3, 4, 5, 6, 7):
        if c % q: no("T11 by an uncrossed number: the same", v(2**(e*c) - 1) == base, (q, c))
pr = Fraction(1)
for d in range(1, 80): pr *= Fraction(2**d - 1, 2**d)
print("1 less 1 over 2, 4, 8, on, multiplied, 79 numbers:", float(pr), "; 9 over 32:", 9/32, "; 3 over 8 by 3 over 4:", Fraction(3,8)*Fraction(3,4))
# T13 Fibonacci me-parities, the numbers 1 to 65
print("Fibonacci me-parities at the numbers:", [n for n in range(1, 66) if isprime(F[n])])
# the Fibonacci numbers' least number round a me-parity's me again
def fibpair(n, m):
    if n == 0: return (0, 1)
    a, b = fibpair(n >> 1, m)
    c = a*((2*b - a) % m) % m; d = (a*a + b*b) % m
    return (d, (c + d) % m) if n & 1 else (c, d)
same = []
for p in sieve(1000000):
    if p in (2, 5): continue
    n = p - 1 if p % 5 in (1, 4) else p + 1
    if fibpair(n, p*p)[0] == 0: same.append(p)
print("crossed by the me-parity's me again at the same number, the me-parities to 1,000,000:", same)
print("is-nots:", {k: v for k, v in isnots.items()}, "; all:", sum(isnots.values()))
