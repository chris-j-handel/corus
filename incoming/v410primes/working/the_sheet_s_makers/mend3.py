# The third mending: no asking sentence, and no story of a doing. A sentence in a span names its span.
import json, re
NOT = "Past the span, a co-chain to a next is not now-existing."
EXACT = {
 "A next me-parity at the −1 of 2 by itself a number of times, past any number: is or is-not. Not laid.":
   "The −1 of 2 by itself a number of times is a me-parity at the times 2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521 and 607, in the times 2 to 619. " + NOT,
 "An odd number with parts adding to the number's double: is or is-not. Even ones past any number: is or is-not. Not laid.":
   "Numbers with parts adding to the number's double are 6, 28, 496 and 8,128, all even, in the numbers 1 to 10,000,000. A co-chain to an odd one, or to none, is not now-existing, and past the span a co-chain to a next even one is not now-existing.",
 "A next me-parity at the +1 of 2 by itself a number of times, past 65,537: is or is-not. Not laid.":
   "The +1 of 2 by itself a number of times is a me-parity at the times 1, 2, 4, 8 and 16 alone, in the times 1 to 40. Past the span, a co-chain to a next, or to none, is not now-existing.",
 "The same least times is at 1,093 and at 3,511, and at no other odd me-parity to 4,000. A next: is or is-not. Not laid.":
   "The same least times is at 1,093 and at 3,511 alone, in the odd me-parities 3 to 4,000. Past the span, a co-chain to a next, or to none, is not now-existing.",
 "Me-parities at the +1 of a me again, past any number: is or is-not. Not laid. Round a number, me-parities at all uncrossed places: a co-chain in the field, long, and not laid in natural naming.":
   "Me-parities at the +1 of a me again are 2, 5, 17, 37 and 101, in the numbers 1 to 101. " + NOT + " Round a number, me-parities at all uncrossed places: a co-chain in the field, long, and not now-existing in natural naming.",
 "Me-parities at the −1 and the +1 of one between, past any number: is or is-not. Not laid.":
   "Me-parities at the −1 and the +1 of one between: 2,160 betweens, in the numbers 1 to 200,000. " + NOT,
 "The all-parity added along, odd beside even, at all numbers: rows 42, 47, 49 and 50. Not laid.":
   "The all-parity added along, odd beside even, at all numbers: rows 42, 47, 49 and 50. A co-chain is not now-existing.",
 "Me-parities with 2 of the most least times, past any number: is or is-not. Not laid.":
   "Me-parities with 2 of the most least times are 155 of the 399 odd me-parities of 3 to 2,741. " + NOT,
 "Me-parities at all the places of a whole pattern, past any number: is or is-not. Not laid.":
   "Me-parities are at all the places of the whole pattern 0, 2 and 6 at 5, 11, 17 and 41, in the numbers 1 to 47. " + NOT,
 "A podal pair of me-parities about all middles past 1: is or is-not. Not laid.":
   "A podal pair of me-parities is about all middles, in the middles 2 to 250,000. Past the span, a co-chain is not now-existing.",
 "A sentence parting an odd number of me-parity parts from an even number, in a universe: the all-parity of rows 42, 47, 49 and 50. Not laid.":
   "A sentence parting an odd number of me-parity parts from an even number, in a universe: the all-parity of rows 42, 47, 49 and 50. Not now-existing.",
 "Added along alone, at all numbers, beside the side of the number: rows 42 and 50. Not laid.":
   "Added along alone, at all numbers, beside the side of the number: rows 42 and 50. A co-chain is not now-existing.",
 "A me-parity and the next me-parity all even numbers of selves on, past any number: is or is-not. The most-met number of selves a seam, 6, then 30, then 210: is or is-not. Not laid.":
   "A me-parity and the next me-parity 2, 4 and 6 selves on are at 440,312, 440,257 and 768,752 me-parities, in the me-parities to 100,000,000, with 6 the most-met. Past the span, a co-chain to all even numbers of selves on, and a co-chain to the most-met 30 and 210, are not now-existing.",
 "The seam and 1 a me-parity, past any number: is or is-not. Not laid.":
   "The seam and 1 is a me-parity at the openers 2, 3, 5, 7 and 11, and a crossing at 13, 17, 19 and 23, in the openers 2 to 23. " + NOT,
 "Me-parities with the double and 1 a me-parity, past any number: is or is-not. Not laid.":
   "Me-parities at the −1 of a seam of 4 with the double and 1 a me-parity are 44, in the me-parities to 3,000. " + NOT,
 "gone through, the odd me-parities 3 to 4,000; open: more competency possible; the row's standing the same": "open: more competency possible; the row's standing the same",
 "The stretches of 29 to 167 are the field's table, not gone through by v410 primes.": "The stretches of 29 to 167 are the field's table, with no sentence in small numbers of 27 November.",
 "a naming, offered": "a naming",
 # the surface
 "The row's is-or-is-not, not laid": "Past the core: a co-chain not now-existing",
 "proved at all openers by a co-chain. The seam and 1 a me-parity past any number: is or is-not, not laid.":
   "proved at all openers by a co-chain. A me-parity at the openers 2, 3, 5, 7 and 11, in the openers 2 to 23; past the span, a co-chain to a next is not now-existing.",
 "proved at all such me-parities by a co-chain. Such me-parities past any number: is or is-not, not laid.":
   "proved at all such me-parities by a co-chain. 44 such me-parities, in the me-parities to 3,000; past the span, a co-chain to a next is not now-existing.",
 "gone through, the me-parities to 3,000: 5, 13 and 563. A next: is or is-not, not laid.":
   "5, 13 and 563, in the me-parities to 3,000. " + NOT,
 "none: both co-chains are laid, for a second session's going through": "none: both co-chains are laid; a second self's proving is not now-existing",
 "Not gone through by v410 primes.": "No sentence in small numbers of 27 November.",
 "none found": "none",
 "The one sentence not laid:": "The one sentence with no co-chain now-existing:",
}
SUB = [
 (r"a co-chain in the field, long, and not laid in natural naming", "a co-chain in the field, long, and not now-existing in natural naming"),
 (r"\bGone through, ", "In "), (r"\bGone through at ", "At "), (r"\bGone through to ", "To "), (r"\bGone through by ", "By "),
 (r"\bgone through, ", "in "), (r"\bgone through: ", "in "),
 (r"\bExecuted from ", "From "), (r"\bExecuted by ", "By "),
 (r"The seams of 2 to 23 are gone through whole by v410 primes: ", "The seams of 2 to 23, whole: "),
 (r"The stretches of 29 to 167 are the field's table, not gone through by v410 primes\.", "The stretches of 29 to 167 are the field's table, with no sentence in small numbers of 27 November."),
 (r"Laid by v410 primes on 27 November 2026, in the table's own names, and gone through by no other session\.", "Laid on 27 November 2026, in the table's own names. A second self's proving of the sentences is not now-existing."),
 (r"The 30 rows are gone through\. ", "The 30 rows are seated, a row at its core or its named universe. "),
 (r"The co-chains of the sitting are 27, in the sheet Co-chains of 27 November, laid by v410 primes and gone through by no other session\.", "The co-chains of 27 November are 31, in the sheet Co-chains of 27 November. A second self's proving of the co-chains is not now-existing."),
 (r"and eight interests past the 63 rows", "and nine interests past the 63 rows"),
 (r"the 30 rows of more competency possible gone through;", "the 30 rows of more competency possible, a row at its core;"),
 (r"The one sentence not laid: ", "The one sentence with no co-chain now-existing: "),
 (r"5, 6; executed to the seam of 13", "5, 6; in the seams to the seam of 13"),
 (r"with the seam's longest stretch gone through round the whole seam: ", "with the seam's longest stretch named round the whole seam: "),
 (r"a naming, offered\. Executed at the 445 universes", "a naming. In the 445 universes"),
 (r"Gone through round the whole seam, the seams of 3 to 23: ", "Round the whole seam, in the seams of 3 to 23: "),
 (r"with the seam of 29 not gone through\.", "with the seam of 29 not whole in small numbers."),
 (r"^Gone through$", "In a named universe"),
]
def mend(t):
    if not isinstance(t, str): return t
    t = EXACT.get(t, t)
    for a, b in SUB: t = re.sub(a, b, t)
    return t
for f in ("cochains_a.json", "cochains_b.json", "cochains_c.json", "cochains_d.json"):
    d = json.load(open(f))
    for c in d:
        c["title"] = mend(c["title"]); c["small"] = mend(c["small"])
        c["sentences"] = [[mend(a), mend(b)] for a, b in c["sentences"]]
    json.dump(d, open(f, "w"), ensure_ascii=False, indent=1)
S = json.load(open("surface.json")); S = [[mend(x) for x in r] for r in S]
I67 = "proved at all numbers of doublings past 1 but 6 by a co-chain: Interest 67. In the numbers 2 to 1,200: 6 alone with none."
I69 = "proved at all me-parities by a co-chain: Interest 69, with Two-part numbers round a named number. Fibonacci me-parities at 3, 4, 5, 7, 11, 13, 17, 23, 29, 43 and 47, in the numbers 1 to 65; past the span, a co-chain to a next is not now-existing."
R72 = [72, "The −1 of 2 by itself an odd me-parity of times is a me-parity with the sequence's number at the times less 1 crossed by the −1, alone. The sequence: 4, and a number by itself less 2. The field: the sentence of Lucas and Lehmer.",
       "proved at all odd me-parities of times, both ways, by a co-chain: Interest 72. A me-parity at 13 odd times, in the odd times 3 to 619; past the span, a co-chain to a next is not now-existing.",
       "The times 3: 14 is 2 by 7. The times 5: 37,634 is 1,214 by 31."]
out = []
for r in S:
    if r and r[0] == 67: r = [r[0], r[1], I67, r[3]]
    if r and r[0] == 69: r = [r[0], r[1], I69, r[3]]
    if r and r[0] == 72: continue
    out.append(r)
    if r and r[0] == 71: out.append(R72)
json.dump(out, open("surface.json", "w"), ensure_ascii=False, indent=0)
pat = re.compile(r"is or is-not\.|is or is-not,|Not laid|not laid|[Gg]one through|[Ee]xecuted|v410|session|sitting|offered|\?")
left = 0
for f in ("cochains_a.json", "cochains_b.json", "cochains_c.json", "cochains_d.json", "surface.json"):
    for m in pat.finditer(open(f, encoding="utf-8").read()):
        left += 1; t = open(f, encoding="utf-8").read(); print("  left in", f, ":", t[max(0, m.start()-70):m.end()+40].replace("\n", " "))
print("left:", left, "; surface rows:", len(out))
