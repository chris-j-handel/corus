# Part e: the numbers between a me-parity's crossings. Laid in the reply of 27 November, 17:30. NOT in build.py and not in the workbook: the sheet and the set of parts a to d are 31 co-chains, 195 sentences.
# Breaking tests: /home/claude/v410primes/the_numbers_between_a_me_parity_s_crossings.py (is-nots 0, the seams of 2 to 13).
E = []
def cc(rows, title, sentences, small): E.append({"rows": rows, "title": title, "sentences": sentences, "small": small})
SEAM = "From a seam to the next seam"
cc("", "The numbers between a me-parity's crossings", [
 ["Between a crossing of a me-parity and the next crossing are the me-parity less 1 numbers: 1, 2, 4, 6, 10 and 12, at 2, 3, 5, 7, 11 and 13.", "proved at all me-parities, by other-thans"],
 ["A place round a seam is a place round all the seam's me-parities, one a me-parity; and all sets of such places are one place round the seam, alone.", "proved at all seams; " + SEAM + ", 3 and 4, seam by seam"],
 ["The numbers, one after an other, step one place on round all the seam's me-parities at once: one spiral through all the seam's places, once.", "proved at all seams; 2"],
 ["A me-parity crosses a number at the me-parity's place 0, alone: a place round the seam is uncrossed with no place 0. The uncrossed places are the numbers of sentence 1, multiplied: 1, 2, 8, 48, 480 and 5,760, round the seams of 2 to 13.", "proved at all seams; 1, 2; " + SEAM + ", 7"],
 ["An uncrossed place by an uncrossed place is an uncrossed place, place by place round the me-parities: a me-parity crossing two numbers multiplied crosses one of the two.", "proved at all seams; 2; row 2"],
 ["An uncrossed place has one uncrossed place with the two multiplied at place 1: an uncrossed place by all the uncrossed places is at all the uncrossed places, once.", "proved at all seams, by other-thans; 5"],
 ["The uncrossed places with the place by itself at place 1 are 2 by itself the number of the seam's odd me-parities: place 1 or the −1 round an odd me-parity, and place 1 round 2. 2, 4, 8, 16 and 32, round the seams of 3 to 13.", "proved at all seams; 2; the co-chain of rows 23 and 24"],
 ["In an opener's universe, the numbers uncrossed by the me-parities to the opener are the universe's me-parities, alone: a crossing in the universe has a me-parity part to the opener.", "proved at all universes; row 2"],
 ["The uncrossed places of a stretch of the seam are numbered by no sentence of the eight: at most is carried, and at least is not carried.", "open: the break; The carrying at most"]],
 "In small numbers: round 30, place 1 round 2, place 1 round 3 and place 2 round 5 is 7. The numbers 0 to 29, a line a place round 5 and along a line the places round 6: uncrossed, 4 lines by 2 places, 1, 7, 13, 19, 11, 17, 23 and 29. 7 by 11 is 77, at 17 round 30. 7 and 13; 17 and 23; and 1, 11, 19 and 29 with the same place. The universe of 5, 25 to 48: 29, 31, 37, 41, 43 and 47. The universe of 13: 120 numbers of the seam's 30,030, with 22 of the seam's 5,760 uncrossed places. In the seams of 2 to 13: is-nots 0. A partner's sentence of the pixels of a surface, as given, is in no sentence of the co-chain.")
import json; json.dump(E, open("cochains_e.json", "w"), ensure_ascii=False, indent=1); print(len(E), "co-chain,", sum(len(c["sentences"]) for c in E), "sentences; not in build.py")
