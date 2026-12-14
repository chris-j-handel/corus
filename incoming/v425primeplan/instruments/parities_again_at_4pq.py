# v425primeplan · Natural Intelligence 3.5: two spirals of odd numbers p and q, coprime, come to their parities again together first with moment 4pq
# usage: python3 -I parities_again_at_4pq.py
# A spiral of n selves: its zero moves one self on with each second moment, so one round is 2n moments; each self's parity inverts when the zero passes it,
# so the spiral is at its parities again after two rounds, 4n moments. Two spirals are at their parities again together first at the least common 4n.

from math import gcd

def parities_again_together(p, q):
    """the first moment m > 0 at which both spirals are at their parities again"""
    m = 0
    while True:
        m += 1
        if m % (4 * p) == 0 and m % (4 * q) == 0:
            return m

for p, q in ((3, 5), (5, 7), (3, 7), (7, 11), (9, 25), (3, 9), (5, 15)):
    first = parities_again_together(p, q)
    print(f"p = {p}, q = {q}, coprime: {gcd(p, q) == 1}: parities again together first at moment {first}"
          f"{' = 4pq' if first == 4 * p * q else ' = 4pq over the shared factor ' + str(gcd(p, q))}")

# the same as the loops of p and q landing: the loop of p lands every p steps; one step is two moments; parities again at every second landing
def landings_together(p, q):
    out = []
    for step in range(1, 2 * p * q + 1):
        if step % p == 0 and step % q == 0:
            out.append((step, step // p, step // q))
    return out

for p, q in ((3, 5), (5, 7)):
    (s1, a1, b1), (s2, a2, b2) = landings_together(p, q)
    print(f"loops of {p} and {q}: land together first at step {s1} = pq, having landed {a1} and {b1} times (both odd: both at inverted parities);"
          f" second at step {s2} = 2pq, {a2} and {b2} times (both even: parities again); in moments {2*s1} and {2*s2} = 4pq")
