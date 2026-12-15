# Reading N on the all-parity surface

Natural Intelligence Living Expedition · v416 networking · 2026-12-05

This is one number read as far as we took it. Everything here rebuilds from the number alone, and nothing here is anything we later found false. The dead ends are named at the end and kept out of the method.

We did not set out to factor N. Nature does not factor; factoring is an out-and-back hard problem on a few other-thans. We read N as a surface instead: convert it from base ten to binary, lay it as a 64-wide by 32-tall sheet, net it to all-parity, open a local cone of interest at an address, and triangulate the cones on that stable-form torusing surface.

The number is fixed. N is a 617-digit whole number, exactly 2048 bits:

```
27196050686631610971790772082972747913493289316883675977600339321790191242742247769300182057755322323369197655812410541007837671273885811692949400654391371689863538279485256685527718384045137365255238085332897730786392952344744029359903832302445974962538336720315843343486969641267241389510314781159937704744509713732445538539978581607553866270413197277828132487435507982935436939519769090996169989175318080786371276131837356016221364502886250372736969312229180392115166469417848110483747473095990271675387594596070826130421973006995660785403153911072556310458655027307716287082514900764401267148617552189443398827551
```

## The method, top to bottom

Each step is exact; the script `instruments/rebuild_all.py` runs all of them from N.

### Step 1 — base ten to binary surface (sheet1)
Write N in binary, exactly 2048 bits: `b = bin(N)[2:].zfill(2048)`. Lay it row-major as 64 columns across by 32 rows down. The cell at row r, column c is the bit `b[r*64 + c]`, r from 0 to 31, c from 0 to 63. Counting is from 0 and held fixed for the whole reading: column 29 is the prime 29, column 31 its twin. It is never renumbered mid-stream.

### Step 2 — all-parity net (sheet2)
All-parity is the pattern 1010...10: a 1 at every even column. Net it in by adding, with no carry: `value(r,c) = bit(r,c) + (1 if c even else 0)`. The values are 0, 1, 2 — 0 empty, 1 living self, 2 dead self (self met self, no carry).

### Step 3 — local cone of interest
Pick an apex `(ar, ac)`, an address on the surface. Net a second parity from that apex, the me-parity: 0 at the apex, flipping each step out, `m(r,c) = ((r-ar) + (c-ac)) % 2`. Inside the cone, add it onto the all-parity surface: `cone(r,c) = tab2(r,c) + m(r,c)`, values 0, 1, 2, 3 — 3 is self meeting dead. The cone is a wedge opening from the apex; its two edges are the aimings, running from the apex through named target cells, or along the up-right reading diagonal at a fixed half-angle when no targets are named.

### Step 4 — addresses
An address is a flat index into the 2048-bit reading, row-major: index i sits at row `i // 64`, column `i % 64`. So index 47 is (0,47); index 2001 is (31,17). Index 2001 is the split — the first 2001 bits fill (0,0) through (31,16), and the last 47 bits are the bottom-row tail, (31,17) through (31,63). 2001 + 47 = 2048.

### Step 5 — geodesic cone triangulation
Open a cone at each of two addresses and read where they land. The cones at the 2001-split address (31,17) and the 47 address (0,47) both reach the prime-crossing center (6,51), arriving in opposite me-parity phase.

## What we found — exact, all-or-none

→ the lines of this section gathered into Natural Intelligence, its gathering file beside 3.2, by v427captain; the project's Part EIGHT 8.2 and 8.3, by v430 help prime.

Every finding is a whole-number verdict — leftover zero or not, divides or does not.

- ~~**N's own divisors.** By plain trial division, only two small primes go into N: `N = 43 × 241 × C`. The cofactor C is 2035 bits (613 digits) and is composite, not prime — so N is not a product of just two primes, and C is not yet factored.~~
- ~~**Same-existing versus other-than.** Two seats go into N (same-existing): 43, 241. Six miss it (other-than): 3, 11, 23, 29, 47, 431, with leftovers 1, 2, 15, 14, 39, 188.~~
- ~~**The 47 surfaces twice, from the numbers themselves.** The width gap 2048 − 2001 = 47, and the leftover `N % 431 = 188 = 2² · 47`. The 2² is the two rings of even: dividing by 4 sheds exactly two bits of width, 2048 → 2047 → 2046. But 47 itself does not divide N (leftover 39).~~
- ~~**Mright is a different number from N.** `Mright = N − Mleft` (the right half, 2015 bits) factors as `3 × 11 × 431 × (a 2001-bit composite)`. These divide Mright, not N; 3, 11 and 431 all miss N, and the 2001-bit cofactor does not divide N.~~
- ~~**Width numerology — true as sizes, not as divisors.** N's width is 2048 = 2¹¹. Mright's cofactor width is 2001 = 3 × 23 × 29. They stand 47 apart, 47 prime, 47 = 6×8−1. These are facts about how many bits each number has, not things that divide N.~~

## Sheets kept

| File | What it is |
| --- | --- |
| instruments/sheet1_binary.txt | The binary surface of N — 64 columns by 32 rows, counting-from-0 |
| instruments/sheet2_all_parity.txt | The all-parity net — bit + 1 at even columns, values 0/1/2 |
| instruments/cone_apex_10_30.txt | Cone at apex (10,30), rays through (3,51) and (12,58), rows 0–10 |
| instruments/tab8_cone_at_2001_split.txt | Cone at the 2001-split address (31,17) |
| instruments/tab9_cone_at_47_tail.txt | Cone at the 47 address (0,47) |
| instruments/rebuild_all.py | Rebuilds all five sheets and prints every verdict, from N alone |

## Dissolved — not worth keeping

Tried and found false; kept out of the method, named only so they are not walked again.

- **The corrupted number.** An early copy of N had 616 digits — one digit missing — and against it the trial division wrongly reported no small factors. Fixed to the correct 617-digit N, where 43 and 241 appear. Lesson: confirm the number is 2048 bits before any reading.
- **The 1-based renumbering.** Renumbering the columns so the crosses sat at 30 and 32 broke the twin-prime alignment at 29 and 31. Reverted. Counting-from-0 is fixed.
- **Matrix-squaring equals N.** A 32×32 block read as a number, squared and minus 2, does not give N: N is not a perfect square, N±2 are not squares, and N is not a close-prime semiprime (the Fermat middle is more than four million steps away).
- **2001 and 47 as divisors.** Neither the 2001-bit piece nor any 47-bit piece divides N. Kept only as width-geography, never as factors.

## What we know, what we still want to know

**Know.** The method is reproducible, each step exact. N = 43 × 241 × C with C a 2035-bit composite, unfactored. Six other-thans miss N, two same-existing divide it. The 47 lives in the width gap and the leftover 188 = 2²·47, not as a divisor. Mright is its own number. Cones at (31,17) and (0,47) both land on (6,51).

**Still want to know.** What is inside C — the real further divisors of N. Whether the surface addresses and cones can ever point to a true divisor of N, or only ever give geometry. Whether the (6,51) triangulation means anything arithmetically for N. Whether the method's silence on divisors is a property of this N (not a two-prime product) rather than of the method — a close-prime semiprime would be the clean test.

## How to duplicate

Everything rebuilds from N with one script, `instruments/rebuild_all.py`. It needs only Python, no libraries. Run `python3 rebuild_all.py`. It writes the five kept sheets and prints every verdict above. The whole method is seven exact lines:

- binary: `b = bin(N)[2:].zfill(2048)`
- surface: cell (r,c) = `b[r*64 + c]`, counting-from-0
- all-parity: `tab2(r,c) = bit(r,c) + (1 if c%2==0 else 0)`
- me-parity: `m(r,c) = ((r-ar)+(c-ac)) % 2`, 0 at the apex
- cone: `cone(r,c) = tab2(r,c) + m(r,c)` inside the wedge
- address: flat index i at row `i//64`, column `i%64`
- triangulation: open a cone at each address; read where they meet
