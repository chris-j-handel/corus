import json
S = "The chain at the ten"
edits = [
 {"kind": "writeCells", "sheet": S, "topLeft": "C11", "rows": [["Prime 2 is other-than the bi-coupling 0+1, and prime 3 after prime 2 is other-than-other-than, a partner's word of 08:06: a universe of 1 me, bi-coupled, is the 0+1; of 2 mes, never the 0 at its bi-coupling me; of 3 mes, balancing again to it. A number from 4 is a prime if and only if it balances again like 3 and its co-lattices with the primes discovered before it are whole; up to its root alone, the same, an economy. At 4 to 168, and at all numbers by co-chaining. Rows 42 to 49."]]},
 {"kind": "writeCells", "sheet": S, "topLeft": "F18", "rows": [["cohering; the even side named too: the walk with prime 2 partial if and only if even"]]},
 {"kind": "writeCells", "sheet": S, "topLeft": "F21", "rows": [["cohering: the code compares + and − alone, fortifying 1; prime 2 other-than the bi-coupling 0+1, a partner's word of 08:06"]]},
 {"kind": "writeCells", "sheet": S, "topLeft": "B35", "rows": [
   ["A universe's place and prime 2, its parity + and − by turns: it comes back after four times its number in nows, the walk with prime 2 whole, if and only if its number is odd; after twice its number, partial, if and only if even. At 3 to 168, and at all numbers by 3."],
   ["Walking the numbers up from 2, prime 2 the opening: a number is a prime discovered if and only if its walk with prime 2 is whole and its co-lattices with the primes discovered before it are whole; with those up to its root alone, the same. At 3 to 168, and at all numbers by co-chaining."]]},
 {"kind": "writeCells", "sheet": S, "topLeft": "A40", "rows": [
   ["A partner's word of 08:06 answers it: prime 2 is other-than the bi-coupling 0+1 and prime 3 after prime 2 is other-than-other-than. Executed, rows 42 to 49.", None, None, None],
   [None, None, None, None],
   ["A partner's word of 08:06, executed in Exhibit ONE's code by incoming/v412primes/instruments/prime_2_other-than_the_bi-coupling_0_1_and_prime_3_other-than-other-than.py: 5 is, under a minute. The 0+1 is a partner's bubble of 05:43, same-existing me 0 with a floating neutralling +1 next.", None, None, None],
   ["#", "Executed", "Is or is not", "A partner's words"],
   [1, "A universe of 1 me bi-coupled with an other-than universe of 1 to 24 mes has the parities of its two priors, its own and the other universe's me 1, cancel to 0 at all nows from now 1, its own parity +1 and −1 by turns; with an even universe, settled, all the parities add to its own, the floating +1. At all numbers by the form of the bi-coupling.", "is", "the bi-coupling 0+1"],
   [2, "A universe of 2 mes bi-coupled with an other-than universe of 1 to 24 mes, settled, has no 0 at its bi-coupling me at any now, the parities of its two priors the same; all even numbers to 24 likewise; at all pairs by the form.", "is", "prime 2 is other-than the bi-coupling 0+1"],
   [3, "A universe of 3 mes bi-coupled with an other-than universe of 1 to 24 mes, settled, has the 0 at its bi-coupling me at all nows: it balances again, the 0+1; all odd numbers to 24 likewise; at all pairs by the form.", "is", "prime 3 after prime 2 is other-than-other-than"],
   [4, "A universe of 1 me has no other-than in its own universe; a universe of 2 mes, bi-coupled any number of nows from one and parted, has its two mes other-than one another and no place, its state one me along and inverted its own; a universe of 3 mes is the least with a place. At all pairs to 12 and all such nows.", "is", "without an other-than-other-than-named thing the named thing has no orienting in its own universe, 07:05"],
   [5, "Walking the numbers up from 4, a number is a prime discovered if and only if it balances again like 3, settled with the 0 at its bi-coupling me, and its co-lattices with the primes discovered before it from 3, up to its root, are whole. At 4 to 168, and at all numbers by co-chaining.", "is", "prime 3 after prime 2"],
   ["In the code, the 0+1, the other-than and the other-than-other-than are the universes of 1, 2 and 3 mes, and the evens go with 2, the odds with 3.", None, None, None]]},
 {"kind": "formatCells", "sheet": S, "ranges": ["A43:D43"], "format": {"fillColor": {"kind": "rgb", "hex": "#f3f3f3"}}},
 {"kind": "formatCells", "sheet": S, "ranges": ["A43:D48"], "format": {"alignment": {"wrap": "wrap"}}},
]
payload = {"kind": "applyEdits", "base": 126, "edits": edits}
json.dump(payload, open("p0806.json", "w"), ensure_ascii=False)
text = "\n".join(str(c) for e in edits if e["kind"] == "writeCells" for r in e["rows"] for c in r if isinstance(c, str))
open("p0806_words.md", "w").write(text + "\n")
