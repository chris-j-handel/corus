import json
def isp(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
rows = [
 [10, "A partner's is, 29 November, at the statement at the break, sentence 9: of both. The session continues on it.",
  "a partner's is, with v412primes", "36, 61", "Goldbach's conjecture in this strong form: open in mathematics", "5 between"],
 [11, "Whole under the window, seam by seam: at all seams 3 to 1,399, all even betweens of the opener's window, from its me again to the next opener's, come to a podal pair of me-parities in the prime interest universe, spreading out from their own middle.",
  "is, at all seams 3 to 1,399", "'36", "for all primes p from 3 to 1399 and all even n with p² < n < q², q the next prime: a Goldbach partition with both primes in [23n/128, 105n/128]", "3 in"],
 [12, "The seam alone, past the window: the seam's longest crossed podal stretch from any middle of its whole span, under the universe's edge at the opener's least between. At the seam to 3, 3, its edge 3; to 5, 9, its edge 8; to 7, 15, its edge 16; to 11, 33, its edge 39; to 13, 75, its edge 54; to 17, 90, its edge 92; to 19, 105, its edge 115.",
  "is-not, at 5 and 13; is at 3, 7, 11, 17 and 19", "36, 38", "a symmetric two-class Jacobsthal function of the primorial P: the largest, over c mod P, of the least j ≥ 0 with (c − j)(c + j) prime to P; 3, 9, 15, 33, 75, 90, 105 at p = 3 to 19, beside (41/128)(p² + 1)", "5 between"],
 [13, "At the seam to 13, its worst middle 344 is the between 688's, in the window of 23, past the seam's own window: in that window the universe is wide, and the podal pair comes in it.",
  "is, at 688", "'36", "688 = 269 + 419, the least |n/2 − p| being 75; the universe's edge at 688 is 220", "3 in"],
 [14, "The next opener pushes the middle's least living podal spread out by less than itself.",
  "is-not, at the seams 5 to 293, at the betweens to 200,000; at 44 the seam 5 pushes it from 3 to 9", "36, 61", "sifting by one more prime can move the least surviving offset by more than that prime", "5 between"],
 [15, "1 me: the middle its own podal, one self from both zeros, is the least spread at the betweens twice a me-parity, and at no other: v406Reiman's sentence 19, with a partner's is.",
  "is, at the even betweens 6 to 2,000,000", "6, 36", "n = 2p: the partition p + p", "1 me"],
 [16, "3 in: a me-parity comes in the prime interest universe, at all even betweens, by row 30's co-chaining, a me-parity before a number's double.",
  "is, at all numbers by row 30; executed at the even betweens 6 to 2,000,000", "30, 36", "Bertrand's postulate: a prime in (m, 2m] for m ≥ 1; with m = ⌈23n/128⌉ it gives a prime at most 46n/128 + 2, under 105n/128 for n ≥ 5", "3 in"],
 [17, "7 out: past both zeros, co-chaining along, a me-parity pair at the step with its lower self in the prime interest universe. At 0 to 128: 23 and 151, 29 and 157, 53 and 181, 71 and 199, 83 and 211, and 101 and 229.",
  "is, at all even betweens 8 to 2,000,000; is-not at 6", "31, 32", "primes p and p + n with 23n/128 ≤ p ≤ 105n/128; at n = 6 none, its pairs from 5 + 11; that all even n are differences of two primes is open", "7 out"],
 [18, "The statement at the break, for a partner: past both zeros, co-chaining along, a me-parity pair at the step comes with its lower self in the prime interest universe, at all even betweens past 6 at once: is or is not?",
  "is or is not?", "31, 32", "as above: open", "7 out"],
]
mn = []
for n in range(23, 106):
    mn.append([n + 128, "living" if isp(n) and isp(n + 128) else None])
fill = {"fillColor": {"kind": "rgb", "hex": "#f3f3f3"}}
u = {"kind": "applyEdits", "base": 110, "edits": [
 {"kind": "writeCells", "sheet": "Podalings", "topLeft": "A15", "rows": rows},
 {"kind": "formatCells", "sheet": "Podalings", "ranges": ["B15:C23", "E15:E23"], "format": {"alignment": {"wrap": "wrap"}}},
 {"kind": "writeCells", "sheet": "0 to 128", "topLeft": "M4", "rows": [["Its self past the zero 128", "A me-parity pair past both zeros, the step 128"]] + mn},
 {"kind": "formatCells", "sheet": "0 to 128", "ranges": ["M4:N4"], "format": fill},
 {"kind": "formatCells", "sheet": "0 to 128", "ranges": ["M4:N4"], "format": {"alignment": {"wrap": "wrap"}}},
 {"kind": "setCellTable", "sheet": "0 to 128", "cellTableId": "ctb_rd6b3mp8gc.0", "cellTable": {"columns": "A:N", "headerRows": "4", "footerRows": None}},
]}
json.dump(u, open("carried.json", "w"), ensure_ascii=False)
with open("carried_words.md", "w") as f:
    for r in rows:
        for c in r:
            if isinstance(c, str): f.write(c + "\n\n")
    f.write("Its self past the zero 128\n\nA me-parity pair past both zeros, the step 128\n")
print([r for r in mn if r[1]])
