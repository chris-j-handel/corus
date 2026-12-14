# v425primeplan · each thirty has eight open places, 1 7 11 13 17 19 23 29; a thirty is one row of eight bits, 1 where living
# usage: python3 -I the_eight_bits_of_each_thirty.py

def living(n):
    return n > 1 and all(n % d for d in range(2, n))

OPEN = [1, 7, 11, 13, 17, 19, 23, 29]
print("the open places of a thirty:", OPEN)
for k in range(8):
    row = "".join("1" if living(30 * k + r) else "0" for r in OPEN)
    out = [30 * k + r for r in OPEN if not living(30 * k + r)]
    print(f"{30*k:>4} to {30*k+29:<4} {row}   non-living at the open places: {out}")

# each living ring sends one 0 through the eight places, one time each, in p thirties
for p in (7, 11, 13, 17, 19, 23, 29, 31):
    hits = sorted(p * r for r in OPEN)
    assert sorted(h % 30 for h in hits) == OPEN and all(h < 30 * p for h in hits)
print("for 7, 11, 13, 17, 19, 23, 29, 31: the 0 of the ring of p passes through each of the eight places one time within p thirties: holds")
print("the ring of 7 at the open places:", sorted(7 * r for r in OPEN), "-> places", [h % 30 for h in sorted(7 * r for r in OPEN)])

# eight bits rolled by a fixed other-than step come round
def roll(s, taps=(8, 6, 5, 4)):
    bit = 0
    for t in taps:
        bit ^= (s >> (8 - t)) & 1
    return ((s >> 1) | (bit << 7)) & 0xFF
s, seen = 1, 0
while True:
    s = roll(s); seen += 1
    if s == 1:
        break
print("eight bits rolled by a fixed other-than step come round to same after", seen, "steps; 255 = 3 by 5 by 17 =", 3 * 5 * 17)
