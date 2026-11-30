# Which openings of odd me-parities lie between their own now and next; and, at the next opening,
# the doubling's cells on no line of the round: a newborn, or two newborns, one under the universe's opener and one past.
# Executed apart in this session's own workspace; reads no file of the set.
from sympy import prime, isprime, factorint, primepi, prevprime
odd = [prime(i) for i in range(2, 14)]          # 3, 5, 7, 11, ...
O = 1
for k in range(1, 11):
    O *= odd[k-1]
    top, nxt = odd[k-1], odd[k]
    now, next_ = top*top, nxt*nxt
    place = "under its now" if O < now else ("between its now and next" if O < next_ else "past its next")
    print(f"{k} odd me-parities to {top}: opening {O}; its own universe {now} to {next_}: {place}")
print()
O = 3*5*7*11
opener = prevprime(int(O**0.5)+1)
print(f"the next opening {O}, in the universe of the opener {opener} ({opener*opener} to {(prevprime(opener*3) if False else 0) or ''})")
for k in range(1, 7):
    for c in (O - 2**k, O + 2**k):
        f = factorint(c)
        if isprime(c): print(f"  {c}: a newborn")
        else:
            ps = sorted(f.elements() if hasattr(f,'elements') else [p for p,e in f.items() for _ in range(e)])
            ps = sorted([p for p,e in f.items() for _ in range(e)])
            two = len(ps) == 2
            print(f"  {c}: {' by '.join(map(str,ps))}" + (f"  (a two: {ps[0]} under the opener {opener}, {ps[1]} past)" if two and ps[0] <= opener < ps[1] else ""))
