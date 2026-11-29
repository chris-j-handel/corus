# Part c: the later all-or-none cores, as laid in the workbook, and the co-chains of the interests past the 63 rows.
C = []
def cc(rows, title, sentences, small): C.append({"rows": rows, "title": title, "sentences": sentences, "small": small})
SEAM = "From a seam to the next seam"; OPEN = "open: more competency possible; the row's standing the same"; OPENS = "open: more competency possible; the rows' standings the same"
R8 = "2 at a me again's place, round 8"
cc("13, 14, 24", R8 + ": rows 13, 14 and 24", [
 ["The middle of an odd me-parity is the me-parity's −1 over 2. The even numbers 2 to the me-parity's −1 are the numbers 1 to the middle, doubled: multiplied, 2 by itself the middle's number of times, by the numbers 1 to the middle multiplied.", "a naming; proved at all odd me-parities"],
 ["An even number past the middle is the me-parity less an odd number of 1 to the middle: at the odd number's place, inverting. Round the me-parity the even numbers 2 to the −1 are the even numbers of 1 to the middle, and the odd numbers of 1 to the middle inverting: multiplied, the numbers 1 to the middle multiplied, inverting once an odd number.", "by other-thans"],
 ["The numbers 1 to the middle, multiplied, are uncrossed by the me-parity: 2 by itself the middle's number of times is at place 1 with the odd numbers of 1 to the middle an even number, and at the −1 with an odd number.", "1, 2; row 2"],
 ["The odd numbers of 1 to the middle are an even number with the me-parity at the −1 or the +1 of a seam of 8, and an odd number with the me-parity at 3 or 5 round 8.", "proved at all odd me-parities"],
 ["A number is at a me again's place round an odd me-parity with the number by itself the middle's number of times at place 1, alone.", "the co-chain of rows 23 and 24, both ways"],
 ["2 is at a me again's place round an odd me-parity at the −1 or the +1 of a seam of 8, alone: all, both ways.", "proved at all odd me-parities; 3, 4, 5"],
 ["A number at a me again's place, by itself the middle's number of times, is at place 1: its least times is a part of the middle, and never the me-parity's −1. 2 has the most least times round no me-parity at the −1 or the +1 of a seam of 8.", "proved at all odd me-parities; 5, 6"],
 ["A me-parity crossing the −1 of 2 by itself an odd number of times: 2 by itself the +1 of the number of times is at place 2, and is a me again. 2 is at a me again's place, and the crossing me-parity is at the −1 or the +1 of a seam of 8.", "proved at all odd numbers of times; 6"],
 ["Me-parities with 2 of the most least times, past any number: is or is-not. Not laid.", "open: more competency possible; row 13's standing the same"]],
 "In small numbers: round 7, the middle 3. 2, 4 and 6 multiplied are 48, and 1, 2 and 3 multiplied are 6: 48 is 8 by 6. 4 is 7 less 3, and 6 is 7 less 1: two odd numbers, inverting twice. 8 is at place 1, and 3 by 3 is 9, at place 2: 2 is at a me again's place round 7. Round 5, the middle 2: 4 is 5 less 1, inverting once. 2 by itself 2 times is 4, at the −1: 2 is at no me again's place round 5, and has the most least times, 4. 23 and 89, crossing 2,047: 23 is the −1 of 24, and 89 the +1 of 88. Gone through, the odd me-parities 3 to 2,741: is-nots 0, and 2 of the most least times at 155 of 399.")
cc("32, 33", "Row 33, the all-or-none core: a pattern of places", [
 ["A pattern is a number and the number some selves on, at all the pattern's places: the selves on are the same at all numbers.", "a naming"],
 ["A pattern taking all the places round a me-parity: at all numbers the me-parity crosses one number of the pattern, or is one. Me-parities are at all the pattern's places at the numbers with the me-parity a number of the pattern, alone.", "proved at all numbers, by other-thans"],
 ["A me-parity past the pattern's number of places leaves a place open: a pattern is whole, a place open round all me-parities, by the me-parities to the pattern's number of places alone.", "proved at all patterns"],
 ["Round all seams a whole pattern has uncrossed copies: the opener less the pattern's places round the opener, of the opener copies, one or more.", "proved at all seams; " + SEAM + ", 4 and 6, the same way"],
 ["Two places an even number of selves apart are a whole pattern, at all even numbers.", "3"],
 ["Me-parities at all the places of a whole pattern, past any number: is or is-not. Not laid.", OPEN]],
 "In small numbers: the pattern 0, 2 and 4 takes the places 0, 2 and 1 round 3. Not whole: 3, 5 and 7 alone. The pattern 0, 2 and 6 leaves place 1 open round 3, and places 3 and 4 round 5. Whole, with 2 uncrossed copies round 30 and 8 round 210: 5, 7 and 11; 11, 13 and 17; 17, 19 and 23; 41, 43 and 47. The pattern 0, 6, 12, 18 and 24 takes all places round 5: 5, 11, 17, 23 and 29 alone.")
cc("36, 37", "Rows 36 and 37, the all-or-none cores: a podal pair about a middle", [
 ["A podal pair about a middle is the middle less a step, and the middle and the step. An even number is two numbers added with the two a podal pair about the even number's middle.", "a naming; Podaling out and back, 1"],
 ["Round a me-parity crossing the middle, the two of a podal pair are uncrossed at all places of the step but 0: the me-parity less 1. Round a me-parity past 2 not crossing the middle, at all places of the step but two: the me-parity less 2.", "by other-thans"],
 ["Round all seams, about all middles, uncrossed podal pairs are: the steps round the seam are the seam's me-parities past 2, a me-parity less 1 or less 2, multiplied.", "proved at all seams and all middles; 2; " + SEAM + ", 4"],
 ["With a podal pair of me-parities about all middles past 1, an odd number past 5 is three me-parities added: the odd number less 3 is an even number past 2.", "proved: row 37 whole with row 36 whole"],
 ["A podal pair of me-parities about all middles past 1: is or is-not. Not laid.", OPENS]],
 "In small numbers: about 15, 13 and 17, 11 and 19, and 7 and 23. About 14, 11 and 17, and 5 and 23. About 16, 13 and 19, and 3 and 29. Round 210 the steps with both uncrossed are 40 about 15, 18 about 14 and 15 about 16: 2 by 4 by 5, 1 by 3 by 6, and 1 by 3 by 5. Gone through, the middles 2 to 250,000: a podal pair of me-parities about all.")
cc("51, 54", "Row 54, an all-or-none core: one curve round the me-parities at the −1 of a seam of 4", [
 ["The curve: an along place and an across place round a me-parity, with the across place's me again at the along place by itself by itself, less the along place. The curve's places are the pairs, and one place apart.", "a naming; the field's curve"],
 ["Round an odd me-parity, a place past 0 at a me again's place has two across places, the place 0 one, and a place at no me again's place none.", "the co-chain of rows 23 and 24"],
 ["With the along place inverting, the along place by itself by itself, less the along place, inverts.", "by other-thans"],
 ["Round a me-parity at the −1 of a seam of 4, the −1 is at no me again's place: of a place past 0 and the place inverting, one is at a me again's place and one at none.", "Rows 25 and 28, the all-or-none cores round 4, 5; the co-chain of rows 23 and 24"],
 ["The along places 0, 1 and the −1 have the across place 0: 3 places. The other along places are pairs, an along place and the along place inverting, and a pair has two places: the me-parity less 3. With the one place apart, the curve's places are the me-parity and 1.", "2, 3, 4"],
 ["Round all me-parities at the −1 of a seam of 4, the curve's lean is 0: all.", "proved at all such me-parities; 5"],
 ["At all curves and all me-parities, the lean multiplied by itself at most 4 by the me-parity: a co-chain in the field, long, and not laid in natural naming.", "more competency possible; the row's standing the same"]],
 "In small numbers: round 7, the along places 0, 1 and 6 have the across place 0. 4 by 4 by 4, less 4, is 60, at place 4, the me again of 2 and of 5: the along place 4 has two across places, and the along place 3, inverting, none. The along place 5 has two, and 2 none. With the one place apart: 8, the me-parity and 1. Round 3: 4. Round 11: 12. Round 5, at the +1 of a seam of 4: 8 places, and the lean is −2. Gone through, the me-parities 3 to 659: lean 0 at all at the −1 of a seam of 4. Over the plane of 3, 7, 11, 19 and 23 the curve's places are the me-parity's +1 by itself: 16, 64, 144, 400 and 576.")
cc("61", "Row 61, the all-or-none core and the break: uncrossed by an earlier seam", [
 ["A number uncrossed by the me-parities to an earlier opener is 1, a me-parity past the earlier opener, or a crossing with all its me-parity parts past the earlier opener.", "row 2"],
 ["In a universe, with the me-parity next past the earlier opener, by itself and by itself, past the universe's end, the crossing is two me-parities multiplied: the uncrossed places of the earlier seam in the universe are the universe's me-parities, and its crossings of two me-parities past the earlier opener.", "proved at all such universes; 1"],
 ["A me-parity and a crossing of two me-parities, both past the earlier opener, are both at uncrossed places of the earlier seam: no sentence of the earlier seam's places parts the one from the other.", "proved at all seams, by other-thans; the break"],
 ["All me-parities of a universe are among the earlier seam's uncrossed places, and no me-parity is carried from the uncrossed places.", "The carrying at most, 3 and 5"],
 ["A sentence parting an odd number of me-parity parts from an even number, in a universe: the all-parity of rows 42, 47, 49 and 50. Not laid.", OPENS]],
 "In small numbers: the universe of 13, 169 to 288. Uncrossed by 2, 3 and 5: 32 numbers. 22 are me-parities. 10 are crossings of two me-parities past 5: 169, 187, 203, 209, 217, 221, 247, 253, 259 and 287. 187 is 11 by 17, at place 7 round 30, and 191 is a me-parity, at place 11 round 30: both uncrossed places.")
cc("42, 44, 50", "Rows 42 and 44, an all-or-none core: the all-parity with no part twice, added", [
 ["The all-parity with no part twice is the all-parity of a number with no me-parity part twice, and 0 at a number with a me-parity part twice.", "a naming; the table's row 49"],
 ["The parts of a me-parity by itself a number of times have 1 at +, the me-parity at −, and all other parts at 0: added, 0.", "1"],
 ["With two numbers of no me-parity part the same, the adding over the parts of the two multiplied is the one's adding by the other's: added over a number's parts, 1 at the number 1 and 0 at all other numbers.", "proved at all numbers; 2; Row 49, the all-or-none core, 3, the same way"],
 ["Added at the numbers 1 to a named number, by the named number over the number, whole: 1, at all named numbers.", "proved at all numbers; 3; Row 49, the all-or-none core, 5, the same way"],
 ["Added along alone, at all numbers, beside the side of the number: rows 42 and 50. Not laid.", OPENS]],
 "In small numbers, the named number 10: the numbers 1 to 10 have +, −, −, 0, −, +, −, 0, 0 and +, by 10, 5, 3, 2, 2, 1, 1, 1, 1 and 1: 10 less 5 less 3 less 2 and 1 less 1 and 1 is 1. Added along alone to 10, 100, 1,000 and 1,000,000: −1, 1, 2 and 212. Gone through at seven named numbers to 1,000,000: is-nots 0.")
cc("32, 40", "Rows 32 and 40, all-or-none cores: the selves from a me-parity to the next", [
 ["Round all seams the uncrossed pairs a step apart are the seam's me-parities past 2, multiplied: a me-parity less 1 with the me-parity crossing the step, and less 2 with the me-parity not crossing the step.", "proved at all seams and all even steps; " + SEAM + ", 6, the same way"],
 ["Round all seams the uncrossed pairs 4 apart and 8 apart are as many as the uncrossed pairs 2 apart, and the uncrossed pairs 6 apart and 12 apart are twice as many.", "proved at all seams; 1"],
 ["Three me-parities with the two steps the same, past 3, 5 and 7: the step is a crossing of 6.", "proved at all numbers; Row 27, the all-or-none core, 3"],
 ["A me-parity and the next me-parity all even numbers of selves on, past any number: is or is-not. The most-met number of selves a seam, 6, then 30, then 210: is or is-not. Not laid.", OPENS]],
 "In small numbers, round 210: 15 uncrossed pairs 2 apart, 15 pairs 4 apart, 30 pairs 6 apart, 20 pairs 10 apart and 40 pairs 30 apart. Gone through, the me-parities to 100,000,000: 2 selves on at 440,312, 4 selves on at 440,257, and 6 selves on the most-met, at 768,752. Three me-parities with the two steps the same: 167,031, the step a crossing of 6 at all past 3, 5 and 7.")
# the interests past the 63 rows
cc("64", "Interest 64: the seam and 1", [
 ["The seam of the me-parities 2 to an opener, and 1: the seam's me-parities cross the seam, and no number past 1 crosses two numbers 1 apart. The me-parity parts of the seam and 1 are all past the opener.", "row 1's way"],
 ["The seam and 1 is a me-parity, or a crossing of me-parities past the opener: one of two, at all openers.", "proved at all openers; 1"],
 ["A me-parity at the openers 2, 3, 5, 7 and 11: 3, 7, 31, 211 and 2,311. A crossing at 13, 17 and 19: 30,031 is 59 by 509.", "named numbers"],
 ["The seam and 1 a me-parity, past any number: is or is-not. Not laid.", "open"]],
 "In small numbers: 2 by 3 by 5, and 1, is 31, a me-parity. 2 by 3 by 5 by 7 by 11 by 13, and 1, is 30,031, 59 by 509. 510,511 is 19 by 97 by 277, and 9,699,691 is 347 by 27,953.")
cc("65", "Interest 65: a me-parity at the −1 of a seam of 4, with its double and 1 a me-parity", [
 ["The me-parity is at 3 round 4, its double at 6 round 8, and the double and 1 at 7: the double and 1 is at the −1 of a seam of 8.", "by other-thans"],
 ["2 is at a me again's place round the double and 1.", R8 + ", 6"],
 ["The middle of the double and 1 is the me-parity: 2 by itself the me-parity's number of times is at place 1 round the double and 1.", "2; the co-chain of rows 23 and 24"],
 ["The double and 1 crosses the −1 of 2 by itself the me-parity's number of times: past the me-parity 3, the −1 is a crossing.", "proved at all such me-parities; 3"],
 ["With the me-parity at the +1 of a seam of 4 and its double and 1 a me-parity, 2 by itself the me-parity's number of times is at the −1 round the double and 1.", "proved the same way; " + R8 + ", 6"],
 ["Me-parities with the double and 1 a me-parity, past any number: is or is-not. Not laid.", "open"]],
 "In small numbers: 11, the double and 1 is 23, and 23 crosses 2,047. 23: 47 crosses 8,388,607, 47 by 178,481. 83: 167. Gone through, the me-parities to 3,000: 44 at the −1 of a seam of 4 with the double and 1 a me-parity: is-nots 0.")
cc("66", "Interest 66: the +1 of 2 by itself a number of times, and 3", [
 ["The number: the +1 of 2 by itself a number of times, the number of times 1 doubled once or more. The number is at 2 round 3, and at the +1 of a seam of 4.", "by other-thans"],
 ["With the number a me-parity, 3 and the number are at a me again's place round one another both, or neither. The number is at 2 round 3, at no me again's place: 3 is at no me again's place round the number.", "the co-chain of rows 23 and 24"],
 ["With the number a me-parity, 3 by itself the number's middle's number of times is at the −1 round the number.", "2; the co-chain of rows 23 and 24"],
 ["With 3 by itself the middle's number of times at the −1 round the number: 3 by itself the −1's number of times is at place 1, and the least times of 3 is a part of the −1, 2 by itself a number of times, and no part of the middle: the −1. A number with a least times its −1 is a me-parity.", "row 9's co-chain"],
 ["The number is a me-parity with 3 by itself the middle's number of times at the −1 round the number, alone: all, both ways.", "proved at all such numbers; 3, 4"]],
 "In small numbers: 5, the middle 2, and 3 by 3 is 9, the −1 of 10. 17, the middle 8, and 3 by itself 8 times is 6,561, the −1 of 6,562, 386 by 17. Gone through, the times 2 to 256: at the −1 at 2, 4, 8 and 16, and not at 32, 64, 128 and 256.")
cc("68", "Interest 68: the parts of one of a me-parity, in doublings", [
 ["1 over an odd me-parity, in doublings: the number at hand is doubled; with the me-parity out of the double the place is 1, and with none out 0; the number over is the number at hand at the next place. The number at hand at a place is 2 by itself the place's number of times, round the me-parity.", "a naming; by other-thans"],
 ["The number at hand is 1 at the opening, and is 1 next at the least times of 2 round the me-parity: the places are one spiral, as long as the least times of 2 and no shorter.", "proved at all odd me-parities; row 12"],
 ["With the least times even, 2 by itself the middle of the least times is at the −1 round the me-parity: by itself at place 1, and not at place 1.", "the co-chain of rows 23 and 24: a number by itself at place 1 is at place 1 or at the −1"],
 ["The number at hand a middle on is the me-parity less the number at hand: the place a middle on is the other of 0 and 1. The spiral's two parts, added place for place, are all 1s.", "proved at all odd me-parities with the least times even; 3"]],
 "In small numbers: 1 over 7 is 001, 3 places, the least times of 2 round 7. 1 over 11 is 00010 and 11101, 10 places. 1 over 13 is 000100 and 111011. 1 over 19 is 000011010 and 111100101. Gone through, the odd me-parities 3 to 1,223: is-nots 0.")
cc("71", "Interest 71: the parts of one of the numbers of a seam's me-parities, added", [
 ["The parts of one of 1, a me-parity, the me-parity by itself, and on, added along, are smaller than the me-parity over the me-parity less 1, and larger than any smaller number named.", "proved at all me-parities"],
 ["A number with all its me-parity parts to an opener is the me-parities to the opener, a me-parity by itself some times, multiplied, one way: its part of one is the parts of one multiplied.", "row 2"],
 ["The parts of one of all the numbers with all me-parity parts to an opener, added along, are smaller than the me-parities to the opener, a me-parity over the me-parity less 1, multiplied, and larger than any smaller number named.", "proved at all openers; 1, 2"],
 ["The numbers 1 to a named number have all me-parity parts to the named number: the parts of one of 1 to the named number, added, are smaller than the multiplied of sentence 3. The parts of one of all numbers, added along, are larger than any number named: the multiplied is larger than any number named at some opener, and no opener is the last.", "3; row 46; row 1 by an other co-chain"]],
 "In small numbers: the opener 2, 1 and 1 over 2 and 1 over 4, on: smaller than 2. The openers 2 and 3, the numbers 1, 2, 3, 4, 6, 8, 9, 12, on: smaller than 3, 2 by 3 over 2. The openers 2, 3 and 5: smaller than 15 over 4. Gone through to 1,000,000: 1.999998, 2.999979 and 3.749890.")
import json; json.dump(C, open("cochains_c.json", "w"), ensure_ascii=False, indent=1); print(len(C), "co-chains,", sum(len(c["sentences"]) for c in C), "sentences")
