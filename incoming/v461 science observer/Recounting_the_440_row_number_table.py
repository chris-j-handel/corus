"""Recounting the 440 row number table: each number's boxes recounted from the number.

From session v461 science observer. Run from the top of our team github files:
    python3 "incoming/v461 science observer/Recounting_the_440_row_number_table.py"
The recounting reads the 440 row number table, kept as managing-table-v456-next/16_The_441_now_boxes.csv,
changes nothing, and says for each column how many of the rows come out other-than.
"""
import csv
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "managing-table-v456-next/16_The_441_now_boxes.csv"
N = 440
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")

rows = list(csv.reader(open(PATH, encoding="utf-8", newline="")))
h = next(i for i, r in enumerate(rows) if r and r[0].strip() == "Number")
hdr, data = rows[h], rows[h + 1:]


def col(prefix):
    return next(i for i, c in enumerate(hdr) if c.startswith(prefix))


C = {k: col(p) for k, p in {
    "span": "Odd or even", "form": "Its form", "name": "Its name by rounds",
    "b2": "Two before", "b1": "One before", "a1": "One after", "a2": "Two after",
    "far440": "Its far side with 440", "radius": "Its radius", "far120": "Its far side with 120",
    "closed": "Closed with", "open": "Open with", "outside": "Outside",
    "cascade": "its naming cascaded", "lands": "How many numbers", "places": "How many places",
}.items()}
row = {int(r[0]): r for r in data}
names = {i: row[i][C["name"]].split("-", 1)[1] for i in range(1, 17)}


def ints(s):
    return [int(x) for x in re.findall(r"-?\d+", s.replace("(itself)", ""))]


def directions(n):
    return [n - 2, n - 1, n + 1, n + 2, 0 if n == 0 else N - n, abs(n - 220), (-n) % 120]


def factors(n):
    f, p = [], 2
    while p * p <= n:
        while n % p == 0:
            f.append(p)
            n //= p
        p += 1
    if n > 1:
        f.append(n)
    return f


def prime_name(p):
    if p <= 16:
        return f"{p}-{names[p]}"
    if p == 17:
        return row[17][C["cascade"]]
    return f"{(p - 1) % 16 + 1}-{names[(p - 1) % 16 + 1]}, {(p - 1) // 16} up, of {p}"


bad = {k: [] for k in ("neighbours", "far440", "radius", "far120", "closed", "open", "outside",
                       "name", "span", "form", "cascade", "lands", "places")}
for n, r in row.items():
    if [r[C[k]] for k in ("b2", "b1", "a1", "a2")] != [str(m) if 0 <= m <= N else "" for m in (n - 2, n - 1, n + 1, n + 2)]:
        bad["neighbours"].append(n)
    if int(r[C["far440"]]) != (0 if n == 0 else N - n):
        bad["far440"].append(n)
    if int(r[C["radius"]]) != abs(n - 220):
        bad["radius"].append(n)
    if int(r[C["far120"]]) != (-n) % 120:
        bad["far120"].append(n)
    inside = []
    for m in directions(n):
        if 0 <= m <= N and m not in inside:
            inside.append(m)
    if sorted(ints(r[C["closed"]])) != sorted(m for m in inside if n in directions(m)):
        bad["closed"].append(n)
    if sorted(ints(r[C["open"]])) != sorted(m for m in inside if n not in directions(m)):
        bad["open"].append(n)
    if sorted(ints(r[C["outside"]])) != sorted(set(m for m in directions(n) if not 0 <= m <= N)):
        bad["outside"].append(n)
    if n >= 1:
        k, i = (n - 1) // 16, (n - 1) % 16 + 1
        if r[C["name"]] != f"{i}-{names[i]}" + (f", sixteen up {k}" if k else ""):
            bad["name"].append(n)
        if r[C["span"]] != ("odd" if n % 2 else "even") + ", " + ("now" if i <= 8 else "next"):
            bad["span"].append(n)
    if n >= 2:
        f = factors(n)
        if len(f) == 1:
            form, cascade = "prime", prime_name(n)
        else:
            form = " · ".join(str(p) + (str(f.count(p)).translate(SUP) if f.count(p) > 1 else "") for p in sorted(set(f)))
            cascade = " with ".join(prime_name(p) for p in f)
        if r[C["form"]] != form:
            bad["form"].append(n)
        if r[C["cascade"]] != cascade:
            bad["cascade"].append(n)
    if n >= 1:
        lands, places = ints(r[C["lands"]]), ints(r[C["places"]])
        if not lands or lands[0] != sum(1 for d in range(1, n + 1) if n % d == 0):
            bad["lands"].append(n)
        if not places or places[0] != N // n + 1:
            bad["places"].append(n)

print(f"{PATH}: {len(data)} rows, {len(hdr)} columns")
for k, v in bad.items():
    print(f"  {k}: {len(v)} rows differ" + (f", the first at {v[:5]}" if v else ""))
individuals = [n for n in range(1, 18) if " with " not in row[n][C["cascade"]]]
print("  individuals among the seventeen names:", individuals, "adding to", sum(individuals))
primes17 = [n for n in row if row[n][C["form"]] == "prime"][:17]
print("  the first seventeen marked prime:", primes17[0], "to", primes17[-1], "adding to", sum(primes17))
