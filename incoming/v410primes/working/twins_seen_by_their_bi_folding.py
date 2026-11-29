# breaking test: a between a births twins exactly when, round its bi-folding a*a-1,
# 4*((a-2)! + 1) + (a-1) is 0.   Whole numbers only.
import math
def is_p(n):
    if n < 2: return False
    for d in range(2, math.isqrt(n)+1):
        if n % d == 0: return False
    return True
LIM = 6000
bad = []; twins = 0
f = 1  # (a-2)!
for a in range(3, LIM+1):
    f *= (a-2)
    seen = (4*(f + 1) + (a-1)) % (a*a - 1) == 0
    twin = is_p(a-1) and is_p(a+1)
    twins += twin
    if seen != twin: bad.append(a)
print(f"betweens 3 to {LIM}: twins {twins}; is-nots {bad}")
