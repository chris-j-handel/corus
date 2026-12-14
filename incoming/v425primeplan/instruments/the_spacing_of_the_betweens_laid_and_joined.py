# v425primeplan · the spacing of the betweens: when a living number arrives, the spacing is laid down that many times and the two betweens beside each landing join
# usage: python3 -I the_spacing_of_the_betweens_laid_and_joined.py

from math import gcd

def living(n):
    return n > 1 and all(n % d for d in range(2, n))

def spacing(m):
    opens = [r for r in range(1, m + 2) if gcd(r, m) == 1]
    return [b - a for a, b in zip(opens, opens[1:])]

def arrive(sp, m, p):
    places = [1]
    for g in sp * p:
        places.append(places[-1] + g)
    out, joins, carry = [], 0, 0
    for a, b in zip(places, places[1:]):
        g = b - a + carry
        if b % p == 0 and b <= p * m:
            carry = g; joins += 1
        else:
            out.append(g); carry = 0
    return out, joins

m, sp = 6, spacing(6)
print("ring of 6, spacing of the betweens:", sp)
for p in (5, 7, 11, 13):
    new, joins = arrive(sp, m, p)
    assert new == spacing(m * p), p
    print(f"{p} arrives: {len(sp)} betweens laid {p} times = {len(sp)*p}, {joins} joins, {len(new)} betweens = the spacing of the ring of {m*p}")
    if p == 5:
        print("   ring of 30:", new)
    m, sp = m * p, new

BOUND = 10**6
P = [n for n in range(2, BOUND) if all(n % d for d in range(2, int(n**0.5) + 1)) and n > 1]
gaps = [(a, b - a) for a, b in zip(P, P[1:])]
assert all(g % 2 == 0 for a, g in gaps if a > 2)
kinds = [g % 6 for a, g in gaps if a > 3]
turn = [k for k in kinds if k != 0]
assert set(kinds) == {0, 2, 4} and all(x != y for x, y in zip(turn, turn[1:]))
print("the living to", BOUND, ": each between holds an odd count of non-living; a between is two-kind, four-kind or same; two-kind and four-kind take turns: holds")
print("the kinds from 5 on:", [g if g % 6 else "same" for a, g in gaps if a > 3][:24])
