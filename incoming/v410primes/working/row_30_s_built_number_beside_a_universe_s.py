# Row 30's built number beside a universe's built number: the cancelling. A universe's built number: the universe's numbers multiplied,
# over 1 to the universe's length multiplied: the triangle's number. A me-parity's times in the built number, by the crossings of the stretch
# less the crossings of 1 to the length. Breaking tests, exact. A test proves nothing past its numbers.
from math import comb
def isp(n): return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
def times(t, n):
    k = 0
    while n % t == 0: n //= t; k += 1
    return k
no = {}
def chk(k, bad): no[k] = no.get(k, 0) + (1 if bad else 0)
P = [t for t in range(2, 11000) if isp(t)]
for p in (7, 23, 97, 199):
    q = P[P.index(p) + 1]; a, b = p * p - 1, q * q - 1; h = b - a
    B = comb(b, h)
    chk("the built number: the universe's numbers multiplied over 1 to the length multiplied", B != __import__("math").prod(range(a + 1, b + 1)) // __import__("math").factorial(h))
    kept = []; cancelled = []; born = []
    for t in P:
        if t > b: break
        e = times(t, B)
        chk("a me-parity's part of the built number is at most the row", t ** e > b)
        if t > h:      # past the universe's length: one number of the universe at most, and no number of 1 to the length
            cr = [n for n in range(a + 1, b + 1) if n % t == 0]
            chk("past the length: in the built number with a number of the universe crossed, alone, and once", e != len(cr) or len(cr) > 1)
            if cr: (born if cr[0] == t else kept).append((t, cr[0] // t))
        elif t * t > b:  # under the length, past the row's side: the crossings of the stretch less the crossings of 1 to the length
            e2 = b // t - a // t - h // t
            chk("under the length: the stretch's crossings less the crossings of 1 to the length", e != e2)
            if b // t - a // t and e == 0: cancelled.append(t)
    print(f"the universe of {p}: {a+1} to {b}, {h} numbers; kept, a newborn past the length by a prior: {len(kept)} {kept[:5]}; cancelled, under the length: {len(cancelled)} {cancelled[:6]}; the universe's newborns in the built number: {len(born)}")
# row 30: the stretch as long as the opening: a me-parity past 2 over 3 of the number and to the number cancels; past the number, once
for n in (8, 50, 500):
    M = comb(2 * n, n)
    chk("row 30: past 2 over 3 of the number and to the number: cancelled", any(M % t == 0 for t in P if 3 * t > 2 * n and t <= n and n > 2))
    chk("row 30: no me-parity past the double crosses", any(M % t == 0 for t in P if t > 2 * n and t < 4 * n))
print("is-nots:", {k: v for k, v in no.items() if v}, "; lines:", len(no), "; all:", sum(no.values()))
