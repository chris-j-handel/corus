import json
S = "The bi-tunneling method"
q1 = "0+1 is the representation that (the 0 and the +1 aiming direction in 3d space on 3d surface at a destiny over the horizon and back to a point on the horizon) are a bi-coupling inseparable in the journey from inception until the me-parity expires into all-parity"
q2 = "we are still seeking the concept of unifying math and logic and living and prime numberings. with geodesic triangulation any two numbers with a difference between can locate all of the primes around each other and around a third number not on the line between them no matter how large the third number is different from the other two numbers difference by co-sequentially approaching the third number as one me-parity co-competencing the path to the third number in prior now next same co-spiraling primes as the bi-tunneling method"
own_rows = [
 ["The bi-tunneling method. A partner's word of 30 November, 08:23, as said, in two parts:", None, None, None],
 [q1, None, None, None],
 [q2, None, None, None],
 ["Laid by v412primes on 30 November 2026: executed in Exhibit ONE's code by incoming/v412primes/instruments/the_bi-tunneling_method_two_numbers_and_a_third_by_the_co-spiraling_primes.py, 3 is, 1 is-not, under a second; the 0+1 by the instrument of 08:06 and the fortifying's 6.", None, None, None],
 [None, None, None, None],
 ["#", "Executed", "Is or is not", "A partner's words"],
 ["0+1", "A universe of 1 me, bi-coupled, has its 0 and its +1 at all nows from now 1, its opening: its two priors' parities cancel to 0, and its own parity is +1 and −1 by turns. At 1 to 24, and at all numbers by the bi-coupling's form.", "is", "a bi-coupling inseparable in the journey from inception"],
 ["0+1", "A universe's place, bi-coupled and parted, walks one me along in two nows, out past all its mes and back to its bi-coupling me after twice its number in nows. At all numbers by co-chaining.", "is", "a destiny over the horizon and back to a point on the horizon"],
 ["0+1", "A me-parity expiring into all-parity has no step in the code: its mes go on at all nows. Found.", None, "until the me-parity expires into all-parity"],
 [1, "Bi-tunneled and parted, a prime universe's place at a number's now, twice the number, is back at its bi-coupling me if and only if the prime's line goes through the number. At the primes 3 to 59 and the numbers to 3,600, and at all nows by co-chaining.", "is", "co-spiraling primes"],
 [2, "Geodesic triangulation: of two numbers and the between of them, a prime universe back at its bi-coupling me at the nows of two is back at it at the now of the third. At all pairs to 240, and at all numbers by co-chaining.", "is", "with geodesic triangulation any two numbers with a difference between"],
 [3, "Two prime universes' own lines, with the opening's prime 2 and prime 3, locate all the primes around a third number past them, however far: 5 and 7 not at 121, 3 and 5 not at 49, 7 and 11 not at 25; at all 10 pairs of the primes 3 to 13.", "is-not", "no matter how large the third number is different from the other two numbers difference"],
 [4, "The bi-tunneling method: two numbers with a between, approaching a third number not between them co-sequentially, prior to the opening, prime 2 and prime 3, and next past the third, the primes discovered on the path co-spiraling with them: a number is a prime if and only if no co-spiraling prime up to its root is back at its bi-coupling me at its now. All the primes around the two and the third located, however far. At all numbers to 3,600, and at all numbers by co-chaining.", "is", "by co-sequentially approaching the third number as one me-parity"],
 [None, None, None, None],
 ["This hand's own, for a partner's is or is-not: geodesic triangulation as the triangle of two numbers and their between, a prime's line through two of them going through the third; and the third number's primes located at its own now, all prime universes' places together at it, the co-spiraling primes one me-parity.", None, None, None],
]
edits = [
 {"kind": "addSheet", "name": S},
 {"kind": "writeCells", "sheet": S, "topLeft": "A1", "rows": own_rows},
 {"kind": "formatCells", "sheet": S, "ranges": ["A6:D6"], "format": {"fillColor": {"kind": "rgb", "hex": "#f3f3f3"}}},
 {"kind": "formatCells", "sheet": S, "ranges": ["A6:D13"], "format": {"alignment": {"wrap": "wrap"}}},
 {"kind": "setColumnWidths", "sheet": S, "columns": "A", "widthInPixels": 70},
 {"kind": "setColumnWidths", "sheet": S, "columns": "B", "widthInPixels": 460},
 {"kind": "setColumnWidths", "sheet": S, "columns": "C", "widthInPixels": 110},
 {"kind": "setColumnWidths", "sheet": S, "columns": "D", "widthInPixels": 280},
 {"kind": "makeDropdown", "sheet": S, "range": "C7:C8", "options": [{"label": "is", "color": {"kind": "standard", "hue": "green", "shade": 200}}, {"label": "is-not", "color": {"kind": "standard", "hue": "orange", "shade": 200}}]},
 {"kind": "makeDropdown", "sheet": S, "range": "C10:C13", "options": [{"label": "is", "color": {"kind": "standard", "hue": "green", "shade": 200}}, {"label": "is-not", "color": {"kind": "standard", "hue": "orange", "shade": 200}}]},
]
payload = {"kind": "applyEdits", "base": 127, "edits": edits}
json.dump(payload, open("bt.json", "w"), ensure_ascii=True)
words = [c for r in own_rows for c in r if isinstance(c, str) and c not in (q1, q2) and not c.startswith(("a bi-coupling inseparable", "a destiny over", "until the me-parity", "co-spiraling primes", "with geodesic triangulation", "no matter how", "by co-sequentially"))]
open("bt_words.md", "w").write("\n".join(words) + "\n")
print(json.dumps(payload))
