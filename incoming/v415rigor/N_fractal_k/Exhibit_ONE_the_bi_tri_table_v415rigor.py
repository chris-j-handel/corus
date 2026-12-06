"""v415 rigor, at the partner's word of 06:04:
*build this into a table. there is no wall. this is bothbothing. q-p is a column q+p is a column. show both*
*ends aiming at each other. the larger primes are extending now from 0-8 and transmissioning this in the*
*all-parity geodesic of the two primes. i would like to see this grow down the rows of prime pairs and begin*
*interleaving the betweens like 5 and 11 and 5 and 13 and 7 and 13 ....*

As v415 rigor sees it: no wall, both ends aiming at the center. p and q are the two ends; q - p is the across
(the width, 2r), q + p is the along (the length, 2m), and they aim at the center m, at which m x m - N is r x r.
The rows go by the center m, and all the pairs aiming at one m sit together: the interleaved betweens (5 and
11, 5 and 13, 7 and 13) sit by their own m, beside the consecutive pairs.

The table's columns:
  m (the center) | p (end) | q (end) | q - p (across, 2r) | q + p (along, 2m) | r | r x r = m x m - N | N |
  m x m | p on 24 | q on 24
The rows: all prime pairs p < q from the primes 5..47, by the center m, then the across. r x r = m x m - N at
all rows; the across and the along aim at the one m.

python3 -I the_bi_tri_table.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>   (writes the_bi_tri_table.csv)"""
import csv
import sys


def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


primes = [x for x in range(5, 48) if is_prime(x)]
rows = []
for i, p in enumerate(primes):
    for q in primes[i + 1:]:
        m, r = (p + q) // 2, (q - p) // 2
        n = p * q
        assert m * m - n == r * r
        rows.append((m, p, q, q - p, q + p, r, r * r, n, m * m, p % 24, q % 24))
rows.sort(key=lambda t: (t[0], t[5]))

header = ["m the center", "p end", "q end", "q - p across", "q + p along", "r reach",
          "r x r = m x m - N", "N", "m x m", "p on 24", "q on 24"]
out = "the_bi_tri_table.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(header)
    w.writerows(rows)

# show the table, and mark the centers that more than one pair aims at
print("The bi-tri table: prime pairs by the center m, both ends aiming at m. r x r = m x m - N.")
print("  " + " | ".join(h.rjust(4) if len(h) <= 4 else h for h in header))
last_m = None
for t in rows:
    m = t[0]
    bar = "" if m != last_m else ""
    aiming = sum(1 for u in rows if u[0] == m)
    tag = f"   <- {aiming} ends aiming at {m}" if m != last_m and aiming > 1 else ""
    print("  " + " | ".join(str(x).rjust(4) for x in t) + tag)
    last_m = m

centers = sorted({t[0] for t in rows})
many = [(m, [(t[1], t[2]) for t in rows if t[0] == m]) for m in centers if sum(1 for t in rows if t[0] == m) > 1]
print(f"\n{len(rows)} prime pairs, {len(centers)} centers; the centers more than one pair aims at:")
for m, ps in many:
    rr = [(q - p) // 2 for p, q in ps]
    print(f"   m = {m} (on 12's spiral at {m % 12}): {', '.join(f'{p} x {q}' for p, q in ps)}; "
          f"the reaches r = {rr}, r x r = {[x * x for x in rr]}")
print(f"\nthe interleaved betweens: 5 x 11 at m = {(5 + 11) // 2}, 5 x 13 at m = {(5 + 13) // 2}, "
      f"7 x 13 at m = {(7 + 13) // 2}; all three by their own center, beside the consecutive pairs")
print(f"\nthe table is written to {out}")
