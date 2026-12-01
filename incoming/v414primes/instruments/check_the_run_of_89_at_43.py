# The run of 89 at 43, gone through by plain dividing: a laying the search found, its start by the Chinese remainder theorem.
from math import prod
ps = [2,3,5,7,11,13,17,19,23,29,31,37,41,43]
rs = [0,0,2,1,2,5,8,4,19,12,11,12,12,12]   # the search's witness classes
M = prod(ps)
# N + x divisible by p exactly when x = r_p (mod p): so N = -r_p (mod p), by the Chinese remainder theorem
N = 0
for p, r in zip(ps, rs):
    Mi = M // p
    N += (-r % p) * Mi * pow(Mi, -1, p)
N %= M
small = lambda m: next((p for p in ps if m % p == 0), None)
run = [small(N + x) for x in range(89)]
print("start N =", N)
print("all 89 covered:", all(q is not None for q in run))
print("the place before and after:", N - 1, small(N - 1), "|", N + 89, small(N + 89))
print("43^2 to 44^2 holds", 44*44 - 43*43 - 1, "numbers strictly between")
