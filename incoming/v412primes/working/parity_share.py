X = 1_000_000
om = bytearray(X + 1)          # number of newborn parts, with me agains
rest = list(range(X + 1))
for p in range(2, X + 1):
    if rest[p] == p and om[p] == 0:   # p is a newborn
        q = p
        while q <= X:
            for m in range(q, X + 1, q):
                om[m] += 1
            q *= p
for d in (1, 2, 3, 5, 6, 7, 11, 30, 210):
    cells = range(d, X + 1, d)
    odd = sum(1 for m in cells if om[m] % 2)
    print(d, len(cells), odd, round(odd / len(cells), 4))
