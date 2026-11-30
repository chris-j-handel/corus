import math, time
N = 200_000
s = bytearray([1])*(N+1); s[0]=s[1]=0
for i in range(2, int(N**0.5)+1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N+1, i)))
nb = lambda x: x >= 2 and s[x]
primes = [i for i in range(2, N+1) if s[i]]
def omega_big(x):
    # number of newborn parts with multiplicity
    c=0; y=x
    for p in primes:
        if p*p>y: break
        while y%p==0: y//=p; c+=1
    if y>1: c+=1
    return c
def icbrt(d):
    r = round(d ** (1/3))
    while r**3 > d: r -= 1
    while (r+1)**3 <= d: r += 1
    return r
def lines_to_cube_root(d):
    r = icbrt(d)
    pr = [p for p in primes if p <= r]
    ones = twos = other = 0
    for x in range(2, d - 1):
        if not nb(x): continue
        y = d - x
        if y < 2: continue
        if any(y % p == 0 for p in pr): continue
        k = omega_big(y)
        if k == 1: ones += 1
        elif k == 2: twos += 1
        else: other += 1
    return r, ones, twos, other
for d in (60, 100, 210, 1000, 2310, 10_000, 30030, 100_000):
    print(d, lines_to_cube_root(d))
# from which even between on are both kinds let through, at all even betweens to M
M = 20_000
t=time.time()
last_missing_two = None; other_seen = 0
for d in range(4, M+1, 2):
    r, o, tw, ot = lines_to_cube_root(d)
    other_seen += ot
    if tw == 0: last_missing_two = d
print("last even between with no two let through, to", M, ":", last_missing_two, " cells of three or more parts let through:", other_seen, round(time.time()-t,1),"s")
