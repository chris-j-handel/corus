import json
S = "The chain at the ten"
colC = [
 ["Fortified, a partner's word of 07:16"],
 ["A naming; unchanged."],
 ["At all pairs by co-chaining: the code the same at all mes, mes all the same go on all the same; at a bi-coupling me two parities the same reaching it resolve as one. Fortifyings 1 and 2."],
 ["At all pairs by co-chaining: the form at all nows. Fortifying 4."],
 ["At all pairs by co-chaining: the halving, and the two at twice the larger number. Fortifyings 4 and 5."],
 ["Bi-coupled any number of nows from one to twice its number less four, then parted: its place, the same-existing me next along from its inverting mes, is me j+1 at the now 2j, however many nows they were bi-coupled. At all pairs and such nows by co-chaining. Fortifyings 3 and 6."],
 ["Whole if and only if no prime in common, however many nows they were bi-coupled; at all pairs by co-chaining. Fortifying 7."],
 ["A me's two parities, + and −, are the prime 2, the opening of the primes. A number from 3 is a prime if and only if its walk with the two parities is whole, its round four times its number, odd, and its co-lattices with the primes discovered before it are whole; up to its root alone, the same, an economy. At 3 to 168, and at all numbers by co-chaining. Fortifyings 9 and 10."],
]
colF = [
 ["Fortified standing"],
 ["cohering: the code the same at all mes, fortifying 2"],
 ["cohering: bi-coupled any number of nows from one, the same place, fortifying 6; concern a met"],
 ["cohering: steps 3 and 4 by the form at all its 86 cases, at all pairs; steps 5 to 7 by six mes and the sameness; concern b met"],
 ["cohering"],
 ["cohering; the even side named too: the walk with the two parities partial if and only if even"],
 ["cohering: the bi-coupling goes on for as many nows as it goes on, no now fixed; concern a met"],
 ["cohering"],
 ["cohering: the code compares + and − alone, fortifying 1; the prime 2 a me's two parities, not a universe's"],
 ["cohering"],
 ["cohering: a me at its own nows, in any order, the same parities, fortifying 8; the code's one moment a writing of all selves' nows side by side, not a beat; concern c met"],
]
rows = [
 ["Fortifying, executed in Exhibit ONE's code by incoming/v412primes/instruments/the_chain_fortified_at_the_ten_the_code_s_own_steps_at_all_numbers.py: 10 is, about a minute.", None, None, None],
 ["#", "Executed", "Is or is not", "At the ten"],
 [1, "A me's resolving, the code's own, at all its 80 inputs: a me is same-existing, a 0 reaching on from it, if and only if the parities reaching it, conflicting ones cancelling, come to its own parity; otherwise it inverts and its new parity reaches on. All inverted, it resolves inverted; in any order, the same.", "is", "parity fixed as a magnitude, 7 · 15"],
 [2, "The code the same at all mes and at both parities: a spiral's state turned one me along resolves turned one me along, and inverted, inverted. At 200 states apiece of 2 to 12 mes; at all spirals by co-chaining, the parities reaching along the routes alone.", "is", "opening fixed as a place, 1 · 9"],
 [3, "A lone spiral from any state spirals as a whole: from three nows on, its state two nows on is its state one me along, inverted. At all states of 2 to 6 mes, and at all numbers by co-chaining: a me's state five nows on rests on its own and its five priors' states, all gone through at six mes.", "is", "completing fixed as a last, 6 · 14"],
 [4, "Bi-coupled other-than universes, at all nows: at an even now 2k the mes 1 to k of the + universe invert, +, −, + along, and the mes past k are same-existing at the parity of k; at an odd now all invert; the − universe the same, inverted. The code's own states at all pairs 2 to 30; at all pairs by co-chaining, the form carried from a now to the next at all its 86 cases, all at pairs to 12, none more at pairs to 40.", "is", "completing fixed as a last, 6 · 14, at steps 3 and 4"],
 [5, "With 4, the orienting spirals through both universes from their bi-coupling mes one me in two nows, and the two, all mes inverting at all nows, comes at twice the larger number. At all pairs 2 to 30, and at all pairs by 4.", "is", "rate fixed as a value, 7 · 15"],
 [6, "Bi-coupled any number of nows from one to twice its number less four, and parted, a universe has its place, me j+1 at the now 2j, however many nows they were bi-coupled; bi-coupled no now, none. At all pairs 3 to 14 and all such nows; at all pairs and nows by co-chaining: a me's place at the next even nows rests on its own state and its six priors' at the parting, all 1,168 cases at numbers to 20, none more to 40, and 3 carries it on.", "is", "coming fixed from behind, 2 · 10; between fixed as a cut, 5 · 13"],
 [7, "With 6, the two places walk their co-lattice one diagonal step in two nows, whole if and only if the two numbers have no prime in common, however many nows they were bi-coupled. At all pairs 3 to 14 and all such nows, and at all pairs by co-chaining.", "is", "two-way fixed to one side, 3 · 11"],
 [8, "Mes resolving at their own nows, in any order in which the parities of a me's priors' now have reached it, go through the same parities as at the code's one moment. At 192 random orders; at all orders by co-chaining, a me's next resting on its own now and its priors' now alone.", "is", "sequencing fixed to one beat, 4 · 12"],
 [9, "A universe's place and its two parities: its round is four times its number, the walk with the two parities whole, if and only if its number is odd; twice its number, partial, if and only if even. At 3 to 168, and at all numbers by 3.", "is", "two-way fixed to one side, 3 · 11"],
 [10, "Walking the numbers up from 2, the two parities' own two the opening prime: a number is a prime discovered if and only if its walk with the two parities is whole and its co-lattices with the primes discovered before it are whole; with those up to its root alone, the same. At 3 to 168, and at all numbers by co-chaining.", "is", "completing fixed as a last, 6 · 14, at step 7"],
 [None, None, None, None],
 ["A mending: the exchange line of 15:19 said the chain stood cohering at eight, three concerns at the ten. The table of that hour had six of the ten cohering, three cohering in part and one a concern. Now all ten are cohering, both sides, column F.", None, None, None],
 ["For the co-chaining group still: the natural words of the root's economy, Exhibit THREE's composite folding; the co-chainings by locality and by cases, to lay as the register's own steps or not; the register's sections 14, 16, 42 and 44 and step 319.", None, None, None],
 ["For a partner's is or is-not: the prime 2 as a me's two parities, + and −, step 7.", None, None, None],
]
payload = {"kind": "applyEdits", "base": 123, "edits": [
  {"kind": "writeCells", "sheet": S, "topLeft": "C4", "rows": colC},
  {"kind": "writeCells", "sheet": S, "topLeft": "F13", "rows": colF},
  {"kind": "writeCells", "sheet": S, "topLeft": "A25", "rows": rows},
  {"kind": "formatCells", "sheet": S, "ranges": ["C4", "F13", "A26:D26"], "format": {"fillColor": {"kind": "rgb", "hex": "#f3f3f3"}}},
  {"kind": "formatCells", "sheet": S, "ranges": ["C4:C11", "F13:F23", "A26:D36"], "format": {"alignment": {"wrap": "wrap"}}},
  {"kind": "setColumnWidths", "sheet": S, "columns": "F", "widthInPixels": 300},
]}
json.dump(payload, open("fortified.json", "w"), ensure_ascii=False)
print(len(json.dumps(payload)))
