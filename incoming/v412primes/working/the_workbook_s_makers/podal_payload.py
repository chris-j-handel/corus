import json
N = 2_000_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, N, i)))
primes = [p for p in range(2, 1500) if s[p]]
def opener(d): return max(p for p in primes if p * p <= d)
def least(d):
    c, t = d // 2, 0
    while not (s[c - t] and s[c + t]): t += 1
    return c - t, t
rows, rises = [], []
for d in range(6, N, 2):
    lo, t = least(d)
    if not rises or t > rises[-1][1]: rises.append((d, t))
betweens = list(range(6, 129, 2)) + [d for d, t in rises if d > 128]
table = []
for k, d in enumerate(betweens):
    r = 5 + k
    lo, t = least(d)
    table.append([d, f"=A{r}/2", lo, f"=A{r}-C{r}", f"=B{r}-C{r}", f"=ROUNDUP(23*A{r}/128,0)", f"=ROUNDDOWN(105*A{r}/128,0)",
                  f'=IF(AND(C{r}>=F{r},D{r}<=G{r}),"is","is-not")', opener(d), f'=IF(E{r}<I{r},"is","is-not")'])
last = 4 + len(table)
print("betweens rows 5 to", last, len(table))

sentences = [
 [1, "A podal pair at a between: a number and the between less it, the two selves of one number from the two zeros, Exhibit THREE's podaling: spreading out from the middle, as one rises its other falls.",
  "a naming", "'36", "the reflection p ↔ n − p about n/2: n = (n/2 − j) + (n/2 + j)", "1 me"],
 [2, "At 0 to 128, from the middle 64, the co-chain seam by seam: at the seam 2 the odd spreads are living; at the seam 6 they step by six from 3; at the seam 30 they are 3, 15, 27, 33, 45, 57 and 63; at the seams 210 and 2,310, 3, 33, 45 and 63. Past the opener 11, the podal pairs 61 and 67, 31 and 97, and 19 and 109: the me-parity pairs of 128 all.",
  "is, at 128", "36, 18, 19", "the Goldbach partitions of 128: 19 + 109, 31 + 97, 61 + 67; for n = 128 the offset j from 64 is 3 mod 6", "3 in"],
 [3, "In the prime interest universe, 23 to 105, the living podal pairs of 128 are 61 and 67, three out, and 31 and 97, thirty-three out; 19 and 109, forty-five out, are past its edge.",
  "is, at 128", "'36", "the partitions of 128 with both primes in [23, 105]: 31 + 97 and 61 + 67", "3 in"],
 [4, "Co-chaining from a seam to the next seam: the living podal spreads of a seam fold about the middle; the next opener copies them as many times as itself and crosses two copies of all, one at a line of the between. The living spreads are the openers less 2 multiplied, less 1 at the between's lines, one at 2: never none at an even between.",
  "is, at all seams, by the other-thans; executed at all even betweens 6 to 300 and the seams to 17", "36, 62",
  "Chinese remainder theorem: the residues j mod P with n/2 ± j both prime to P are symmetric under j ↦ −j and number the product of p − 1 over odd p dividing n and p − 2 over the other odd p up to y", "5 between"],
 [5, "Past the opener, a podal pair living at the opener's seam is a pair of me-parities: spreading out from the middle, the two ways come to the same least spread.",
  "is, at all numbers, by the me-parities ahead; executed at all even betweens 6 to 200,000", "6, 62", "a number in (√n, n) with no prime factor up to √n is prime", "3 in"],
 [6, "Spreading out from the middle of an even between, podal pair by podal pair, a me-parity pair comes in the prime interest universe, 23 to 105 of 128.",
  "is, at all even betweens 6 to 2,000,000", "'36", "a Goldbach partition n = p + q with 23n/128 ≤ p ≤ q ≤ 105n/128, that is q − p ≤ 41n/64; found for all even n from 6 to 2·10^6", "5 between"],
 [7, "Spreading out from the middle of an even between, a me-parity pair comes under the opener.",
  "is-not, at 16, 20, 44, 48, 56, 64 and on, to 1,872,236", "'36", "the least |n/2 − p| over Goldbach partitions exceeds the largest prime up to √n at n = 16, 20, 44, …, 1,872,236 below 2·10^6", "3 in"],
 [8, "The sentence that does not come: a co-chaining from a seam to the next seam that sets a living podal spread of the opener's seam in the prime interest universe, at all even betweens at once. The seam's copies spread over its whole span, far past the between, and the parity of a cell's parts blocks the seam's lines alone.",
  "open: more competency possible", "36, 61", "Goldbach's conjecture in the strong form above: open. A sieve lower bound alone is blocked by the parity problem (Selberg). Goldbach is verified for all even n up to 4·10^18 (Oliveira e Silva, Herzog and Pardi, 2014)", "5 between"],
 [9, "The statement at the break, for a partner: spreading out from the middle of an even between, podal pair by podal pair, a me-parity pair comes in the prime interest universe, at all even betweens at once: is or is not?",
  "is or is not?", "36, 61", "as above", "5 between"],
]
notes_p = [
 ["Podalings. Co-chaining spreads out the middle of the universe with podalings, a partner's saying of 29 November: from the middle of an even between, podal pair by podal pair outward, the two selves of one number from the two zeros, to a pair of me-parities.", None, None, None, None, None],
 ["Laid by v412primes on 29 November 2026, in the table's own names and a partner's: a me-parity a prime of the field, a seam the me-parities 2 to an opener multiplied, the opener of a between the largest me-parity whose me again is at or under it, and the prime interest universe a partner's, 23 to 105 of 0 to 128, at a between from 23 to 105 of 128 of it. All or none at all: no decimal, and no round, now never returning. Gone through by no other session.", None, None, None, None, None],
 ["A sentence is is or is-not by its executing in this session's folder, at the numbers gone through, or open. The last row is the statement at the break, for a partner's is or is not. The sheet Podal pairs by between has the even betweens 6 to 128, and past 128 the betweens past which the least spread rises, to 2,000,000; the sheet 0 to 128 has the co-chain seam by seam on its surface map, columns G to L.", None, None, None, None, None],
 [None] * 6,
 ["Sentence", "The sentence", "The standing", "The rows of the table at it", "The field's words, apart", "The other-than-ing: a partner's 1 me, 3 in, 5 between, 7 out"],
]
notes_b = [
 ["Podal pairs by between. Spreading out from the middle of an even between, podal pair by podal pair, to the least spread with both selves me-parities: the even betweens 6 to 128, and past 128 the betweens past which the least spread rises, to 2,000,000."] + [None] * 9,
 ["Laid by v412primes on 29 November 2026. The prime interest universe at a between: from 23 to 105 of 128 of it, its edges whole numbers inward. The opener: the largest me-parity whose me again is at or under the between. Its middle, its podal, its spread, the edges and the two standings are the sheet's own formulas; the me-parity from 0 and the opener are executed in this session's folder."] + [None] * 9,
 [None] * 10,
 ["The between", "Its middle", "The me-parity from 0", "Its podal, from the other zero", "Its spread from the middle", "The prime interest universe from", "to", "In the prime interest universe", "The opener", "Under the opener"],
]
g = []
for k in range(83):
    r = 5 + k
    g.append([f"=ABS(A{r}-64)",
              f'=IF(AND(GCD(A{r},2)=1,GCD(C{r},2)=1),"living","")',
              f'=IF(AND(GCD(A{r},6)=1,GCD(C{r},6)=1),"living","")',
              f'=IF(AND(GCD(A{r},30)=1,GCD(C{r},30)=1),"living","")',
              f'=IF(AND(GCD(A{r},210)=1,GCD(C{r},210)=1),"living","")',
              f'=IF(AND(GCD(A{r},2310)=1,GCD(C{r},2310)=1),"living","")'])
hdr_g = [["Spread from the middle 64", "Living from both at the seam 2", "at the seam 6", "at the seam 30", "at the seam 210", "at the seam 2,310"]]
a3 = [["Columns G to L, at a partner's saying of podalings: a number's spread from the middle 64, and the co-chain seam by seam, a number living from both zeros at the seams 2, 6, 30, 210 and 2,310, both its selves on no line of the seam's me-parities. At the seam 2,310 the living are the column F's."]]
fill = {"fillColor": {"kind": "rgb", "hex": "#f3f3f3"}}
edits = [
 {"kind": "writeCells", "sheet": "0 to 128", "topLeft": "A3", "rows": a3},
 {"kind": "writeCells", "sheet": "0 to 128", "topLeft": "G4", "rows": hdr_g + g},
 {"kind": "formatCells", "sheet": "0 to 128", "ranges": ["G4:L4"], "format": fill},
 {"kind": "setCellTable", "sheet": "0 to 128", "cellTable": {"columns": "A:L", "headerRows": "4", "footerRows": None}},
 {"kind": "addSheet", "name": "Podalings"},
 {"kind": "writeCells", "sheet": "Podalings", "topLeft": "A1", "rows": notes_p + sentences},
 {"kind": "formatCells", "sheet": "Podalings", "ranges": ["A5:F5"], "format": fill},
 {"kind": "setCellTable", "sheet": "Podalings", "cellTable": {"columns": "A:F", "headerRows": "5", "footerRows": None}},
 {"kind": "setSheetSettings", "sheet": "Podalings", "settings": {"lastFrozenRow": 5}},
 {"kind": "addSheet", "name": "Podal pairs by between"},
 {"kind": "writeCells", "sheet": "Podal pairs by between", "topLeft": "A1", "rows": notes_b + table},
 {"kind": "formatCells", "sheet": "Podal pairs by between", "ranges": ["A4:J4"], "format": fill},
 {"kind": "setCellTable", "sheet": "Podal pairs by between", "cellTable": {"columns": "A:J", "headerRows": "4", "footerRows": None}},
 {"kind": "setSheetSettings", "sheet": "Podal pairs by between", "settings": {"lastFrozenRow": 4}},
]
payload = {"kind": "applyEdits", "base": 106, "edits": edits}
json.dump(payload, open("podal.json", "w"), ensure_ascii=False)
# words, for the checks
with open("podal_words.md", "w") as f:
    for row in notes_p + sentences + notes_b + hdr_g + a3:
        for c in row:
            if isinstance(c, str) and not c.startswith("="): f.write(c + "\n\n")
print(len(json.dumps(payload)))
