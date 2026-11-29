# The 63 rows of the interests in the primes by seat among the ten, beside the Hard Problem Registry's 255 by unchangeable,
# and beside the tables of philosophy, physics, equilibria and medicine. Numbers alone. A test proves nothing past its numbers.
import csv, sys
from collections import Counter
D = sys.argv[1]
TEN = ["an opening fixing as a place", "an observing fixing from behind", "a two-way fixing to one side", "a sequencing fixing to one beat",
       "a between fixing as a cut", "a middle fixing as an end", "a completing fixing as a last", "a rate fixing as a value",
       "a parity fixing as a magnitude", "a same-existing fixing as a store"]
ab = dict(zip(["place", "behind", "two-way", "beat", "cut", "end", "completing", "rate", "magnitude", "store"], TEN))
rows = """1 completing R|2 store R|3 cut R|4 two-way R|5 place R|6 place R|7 place R|8 place R|9 behind R|10 place R|11 cut R|12 beat R|13 completing M|14 completing M|15 store M|16 completing M|17 completing M|18 place R|19 cut R|20 beat R|21 behind R|22 store R|23 store R|24 two-way R|25 rate M|26 two-way M|27 completing M|28 completing M|29 beat M|30 beat R|31 completing M|32 completing M|33 completing M|34 cut R|35 beat R|36 completing M|37 completing M|38 beat M|39 beat M|40 beat M|41 rate M|42 end M|43 two-way R|44 magnitude R|45 rate M|46 rate M|47 end M|48 magnitude M|49 magnitude M|50 magnitude M|51 end M|52 place R|53 completing M|54 store M|55 completing R|56 two-way R|57 place R|58 store R|59 two-way R|60 cut R|61 magnitude M|62 completing R|63 completing R"""
pr = [(int(a), ab[b], c) for a, b, c in (x.split() for x in rows.split("|"))]
allp = Counter(s for _, s, _ in pr); mp = Counter(s for _, s, c in pr if c == "M"); rp = Counter(s for _, s, c in pr if c == "R")
def table(path, col):
    R = list(csv.DictReader(open(path, encoding="utf-8")))
    key = next(k for k in R[0] if col in k)
    c = Counter()
    for r in R:
        v = (r[key] or "").strip().lower()
        for part in [x.strip() for x in v.split("·")]:
            if part in TEN: c[part] += 1
    return len(R), c
nh, hp = table(D + "/Each_hard_problem_by_its_two_names.csv", "its unchangeable")
others = {"philosophy": table(D + "/Each_dilemma_of_philosophy_by_its_two_names.csv", "its unchangeable"),
          "physics": table(D + "/Each_observing_of_physics_by_its_two_names.csv", "its unchangeable"),
          "equilibria": table(D + "/Each_observing_of_equilibria_by_its_two_names.csv", "the unchangeable"),
          "medicine": table(D + "/Each_row_of_medicine_with_its_two_names.csv", "its unchangeable [living")}
print("rows of the Hard Problem Registry:", nh, "; seated:", sum(hp.values()))
print(f"{'seat':36} {'primes 63':>9} {'in 100':>6} {'not res. 30':>11} {'in 100':>6} {'resolved 33':>11} | {'hard 255':>8} {'in 100':>6}")
for s in TEN:
    print(f"{s:36} {allp[s]:9} {round(100*allp[s]/63):6} {mp[s]:11} {round(100*mp[s]/30):6} {rp[s]:11} | {hp[s]:8} {round(100*hp[s]/sum(hp.values())):6}")
print("order of seats, most to fewest:"); 
print("  primes, all 63:   ", [(s.split(" fixing ")[0][2:].strip(), allp[s]) for s in sorted(TEN, key=lambda s: -allp[s])])
print("  primes, the 30:   ", [(s.split(" fixing ")[0][2:].strip(), mp[s]) for s in sorted(TEN, key=lambda s: -mp[s])])
print("  hard problems:    ", [(s.split(" fixing ")[0][2:].strip(), hp[s]) for s in sorted(TEN, key=lambda s: -hp[s])])
for k, (n, c) in others.items(): print(" ", k, n, "rows; seated", sum(c.values()), ":", [(s.split(" fixing ")[0][2:].strip(), c[s]) for s in sorted(TEN, key=lambda s: -c[s]) if c[s]])
# the registry's own parts, and its fold to four
R = list(csv.DictReader(open(D + "/Each_hard_problem_by_its_two_names.csv", encoding="utf-8")))
print("the registry's parts:", sorted(Counter(r["part"] for r in R).items(), key=lambda x: int(x[0]) if x[0].isdigit() else 99))
four = Counter(r["ten fold to four: its fixing by a coarser grain"] for r in R); print("ten fold to four:", dict(four))
f4 = {}
for r in R: f4.setdefault(r["its unchangeable"].strip().lower(), Counter())[r["ten fold to four: its fixing by a coarser grain"]] += 1
for s in TEN: print("  ", s, "->", dict(f4.get(s, {})))
import re
pm = [(r["its number in the Hard Problem Registry"], r["hard problem"], r["its unchangeable"]) for r in R if re.search(r"prime|riemann|goldbach|number theor|P versus NP|collatz|arithmetic", r["hard problem"], re.I)]
print("rows of the registry of numbers:", pm)
