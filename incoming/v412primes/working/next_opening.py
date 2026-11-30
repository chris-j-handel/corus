# The next opening after the one three: odd me-parities same-existing at one opening, 2 stepping by doubling.
# Executed apart in this session's own workspace; reads no file of the set.
from sympy import isprime, primerange, factorint
def openings():
    odd = [3,5,7,11,13]
    for n in range(2, len(odd)+1):
        O = 1
        for p in odd[:n]: O *= p
        yield odd[:n], O
for ps, O in openings():
    top = ps[-1]
    nxt = next(q for q in primerange(top+1, top*3) )
    own = (top*top, nxt*nxt)                       # the round's own universe: now to next
    where = "in its own universe" if own[0] <= O < own[1] else ("before" if O < own[0] else "past") + " its own universe"
    print(f"opening {'·'.join(map(str,ps))} = {O}: the round's own universe {own[0]} to {own[1]}; the opening is {where}")
    rows = []
    for k in range(1, 13):
        d = 2**k
        for c in (O-d, O+d):
            if c < 2: continue
            on_round = any(c % p == 0 for p in [2]+ps)
            kind = "newborn" if isprime(c) else "two or more: " + "·".join(f"{p}" + (f"^{e}" if e>1 else "") for p,e in factorint(c).items())
            rows.append((d, c, on_round, kind))
    nb = sum(1 for r in rows if r[3]=="newborn")
    off = sum(1 for r in rows if not r[2])
    print(f"   cells O±2^k, k 1..12: {len(rows)}; on no line of the round: {off}; newborns: {nb}")
    firstbreak = next((r for r in rows if r[3]!="newborn"), None)
    if firstbreak: print(f"   the first cell on no line of the round and no newborn: {firstbreak[1]} at the doubling {firstbreak[0]}, {firstbreak[3]}")
    print("   ", ", ".join(f"{r[1]}{'' if r[3]=='newborn' else '*'}" for r in rows[:12]))
