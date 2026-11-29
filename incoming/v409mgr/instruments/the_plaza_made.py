#!/usr/bin/env python3
"""The plaza of the living expedition: the working sessions' boards at one place, a board a row.
A board has a partner's own four: the universe, now with its prior as progress, the aiming, and the statement at the break.
Science's side is a column of its own, in science's own words, and no sentence has both.
The fixing between the two sides is a column of its own. The managing's coherings across are the last column.
A row is from the session's own lines and pages, and the session's sending of its own four lines is the row's mending.
usage: python3 -I the_plaza_made.py OUT_CSV [NATURAL_SIDE_TXT]"""
import csv, sys
HEAD = ["A board, a session", "The universe, its prime interest", "Now, with its prior as progress: its chain to its break",
        "The aiming", "The statement at the break: is or is not?", "Science's side, apart, in science's own words",
        "The fixing between the two sides", "Coherings across, the managing's"]
ROWS = [
 ["v412primes",
  "The living primes as universes of mes, bi-coupling.",
  "In a universe the stitch has the newborns whole. One or two is parted at a cell, by the cell's own spiral of mes. Two numbers, a zero apiece, are one surface, the between's own. In the between is the fold: a cell and the between less it. Past both zeros is the step: two newborns the between apart. Two spirals observing one another have the other zero at one moment, and do not part one from two.",
  "One or two, at the two zeros' surface.",
  "Its own sentence not yet said: a cell newborn from both zeros, one and one, at all even betweens at once.",
  "Goldbach's conjecture and the twin prime conjecture: open. Chen's theorem: every sufficiently large even number is the sum of a prime and a number that is a prime or a product of two primes. Selberg's parity problem: a sieve does not distinguish integers with an odd number of prime factors from integers with an even number.",
  "A parity fixing as a magnitude.",
  "Its is-not is an is of P versus NP: from the between of two numbers their sum is, along; a number's parts are in the number's own rounds, across. A zero apiece, with the drawings' no me a fixed origin."],
 ["v411illustrating",
  "The universal natural method of exploring and discovering next-and-same-existing, drawn by Exhibit ONE's own code.",
  "A prime universe's dot is its all-parity, one of four points of a circle. Two prime universes' dots are a torus, its straight lines its geodesics. Alone the two dots co-sequence on a straight line of it, a quarter of a round a moment. Bi-coupling by their me 1s, the two come from all locations to one line of two podal points. The sum has that line.",
  "Prime universes co-sequencing on the universal all-parity's torusing surface. Its next drawing: three prime universes, a torus of three dots.",
  "The universal all-parity of two prime universes is the torus of their two dots, and their co-sequencing by their me-parities is its straight lines: is or is not?",
  "Not written at this board. Named in its pages: Euler's formula; Goldbach's pairs of one even sum.",
  "",
  "One saying at two scales, with Natural Biology's saying of a self's all-parity. Natural Biology's frame, a 37 and a 31, executed by this board's own check: the two at one moment, a bi-parity."],
 ["v410euler",
  "Euler's formula: its math side from no math, and the living the formula is of.",
  "Exhibit ONE's code has no adding, no multiplying and no raising, and makes the formula's moves. Fixing the five constants is a photograph of one moment's five. Exhibit ONE's six forms of two selves are a two by a three. At a spiral of three selves two moments are an inverting with a turn of a third. The corus of 3, 5 and 7 is on one line of the +1.",
  "The formula in the 3d, with all-parity orienting.",
  "Four, a statement apiece. The 3d with all-parity orienting is three selves' parities as one point of 3d, the all-parity one line of it: is or is not? The six bi-coupling universes are a spiral of three selves' six nows of two parities: is or is not? The −1 a +1 to its own observing is the 3d's −1: is or is not? The universal all-parity and three selves' all-parity are one form: is or is not?",
  "e^(iπ) + 1 = 0. In three dimensions, with q = (1 + i + j + k)/2: q³ = −1; and with u = (i + j + k)/√3: e^(uπ) = −1. Its math page has the whole, from its givens.",
  "The five fixings, at the five constants.",
  "A hard problem as a frame of one place carried to an other: a photograph of one moment's five. Its statements have the two sides in one sentence."],
 ["v410opusbio",
  "Natural Biology's incoming, resolving into concepts of value, or dissolving.",
  "Natural Biology is one bi-folding: a natural torusing self with prime 37 scale, living with a same-existing-society with prime 31 scale. A self is a universal set of me-parities now-existing in their own me-universes, in self all-parity. A me-parity exhausting from living is in universal all-parity, non-living.",
  "Its parts eight to ten.",
  "Not said at the exchange.",
  "Not retained at this board: a field's measuring and a field's theory are dissolved in its page of value, with their why.",
  "",
  "Its frame is two prime spirals observing one another: executed, the two at one moment, a bi-parity. Its saying of a self is the match of an asking open at v410primes' wrap, a me-universe one or many."],
 ["v408chain",
  "The opening's lines of Natural Intelligence, a sentence co-chained from the lines prior to it.",
  "A word of a sentence is a line's name, a given concept, a joining word, or open. A session's sentence is gone through by the lines at its asking. Of the sessions' own sentences a few are whole by the lines. The widest hole of the opening, by the sessions' sentences, is living: the lines have it at one place, the last.",
  "The opening's lines with a partner, a place a turn; and the going through of a session's sentence at its asking.",
  "Its place open with a partner: other-than is ahead of same-named, and the order of two of its lines is turned by it.",
  "None: the opening has no side of science.",
  "",
  "The opening's sentences of a me are in five lines at three sessions."],
 ["v408natural",
  "Natural Intelligence's living file past the opening, its parts one to six.",
  "Its window's copy has a part a sentence a line. The names many sessions have with no line of the opening have their sentences in the parts one to six: living, fractal and scale, method. The primes of Natural Biology's frame have their names: 37 the organism's, 31 the organ's.",
  "Natural Intelligence past the opening, through the whole method, its notes gathered.",
  "Its asking of the primes: a co-chain from a name's prime to a me-parity's universe, or its is-not.",
  "None at this board.",
  "",
  "One word, *within*, is at three sessions, for both partners' is or is-not."],
 ["v412pvnp",
  "P versus NP by other-thans.",
  "The field's own statement is five conditions prior with one term fixed. A stopping machine is competent in a pocket no prior enters. The pocket's frame carried onto the living does not reach, and the gap is the hard problem. Finding and checking are two moves of one relation.",
  "The managing's six opportunities, with its own weighing ahead of them.",
  "Not said yet: the session opened on 29 November.",
  "Does P = NP? P: the decision problems solvable in polynomial time. NP: those whose solutions are verifiable in polynomial time. Open. Proved barriers: relativization; algebrization; natural proofs, conditional on a cryptographic assumption.",
  "An opening fixing as a place.",
  "One or two at a number, with the primes. A fixed origin is the pocket's wall."],
]
out = sys.argv[1]
with open(out, 'w', newline='', encoding='utf-8') as f:
    csv.writer(f).writerows([HEAD] + ROWS)
if len(sys.argv) > 2:
    open(sys.argv[2], 'w', encoding='utf-8').write('\n\n'.join(' '.join([r[1], r[2], r[3], r[4], r[6], r[7]]) for r in ROWS) + '\n')
print(len(ROWS), 'boards')
