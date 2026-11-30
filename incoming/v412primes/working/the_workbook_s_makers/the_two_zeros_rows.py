title = [
 "The two zeros. Two numbers, a zero apiece, with a between: the interests of a two on one surface, the fold in the between and the step past both zeros, and the seam's stretches with none living from both zeros.",
 "Laid by v412primes on 29 November 2026, in the table's own names: a me-parity is a prime of the field, a crossing a number two smaller numbers multiply to, a me again a number by itself, a seam the me-parities 2 to an opener multiplied, and a spiral of mes Exhibit ONE's. All or none at all: no decimal, and no round, now never returning. Gone through by no other session.",
 "A sentence is is or is-not by its executing in this session's folder, at the numbers gone through, or open. The last row is the statement at the break, for a partner's is or is not.",
]
header = ["Sentence", "The sentence", "The standing", "The rows of the table at it", "The field's words, apart"]
rows = [
 ["Two numbers, a zero apiece: a number is some selves from the one zero and some from the other.", "a naming", "31, 32, 36", "two shifted origins: Goldbach and Polignac pairs"],
 ["The numbers with me-parities from both zeros are the between's own: at any two zeros the between apart, at the same selves.", "is, at all numbers, by the selves", "32, 36", "a pair (p, q) depends on n = p + q or n = q − p alone"],
 ["In the between, a number with me-parities from both zeros is the fold of the between: two me-parities added to the between.", "a naming", "36", "Goldbach partitions, n = p + q"],
 ["Past both zeros, it is the step of the between: two me-parities the between apart.", "a naming", "31, 32", "prime pairs with difference n; twin primes at n = 2"],
 ["Three zeros at 0, 2 and 4 have one number with me-parities from all three: 7, at 7, 5 and 3 selves, the one three.", "is, at all numbers, by the other-thans of 3", "33, 34", "(3, 5, 7), the one prime triplet of odd numbers 2 apart"],
 ["With enough nows, two spirals of mes both observing come to the two, all their parities inverting at all nows, from twice their sum less 1, no matter how far; a number with itself never.", "is, at all pairs of 2 to 30 and at far pairs", "36", "Exhibit ONE's code, both observing: period 2 from step 2(a + b) − 1"],
 ["An egg in its mother's universe: a spiral observing a spiral of A mes comes to its mother's same-existing from the moment six times itself and 1 at a mother whose line goes through it, and at no other.", "is, at the mothers 3 to 13 and the eggs 2 to 60", "6", "Exhibit ONE's code, one observing: transient 6B + 1 if and only if A divides B, the period then 4A"],
 ["A number's me-parities co-discovered by one observing at the me-parities from 3: the odd numbers with no line through them are the me-parities.", "is, at the odd numbers 3 to 99", "6, 62", "trial division by the odd primes to √n"],
 ["Side by side, two spirals are same-existing at four times the two multiplied at other-than me-parities, and at alike lines at the larger's own: imparity an other-than.", "is, at the pairs gone through", "5", "Exhibit ONE's code, side by side: period the least common multiple of 4a and 4b"],
 ["The seam's numbers living from both zeros are its other-thans multiplied: never none at an even between.", "is, at all seams, by the other-thans", "33, 36", "two-sided sieve over the primorial: the product of p − 1 at p dividing n and p − 2 at the others, nonzero for even n"],
 ["At an even between, the seam to the between's opener has its longest stretch with none living from both zeros shorter than the opener's me again less 3.", "is, at all even betweens 10 to 528", "36, 38", "a two-class Jacobsthal-type gap at the primorial of the primes up to √n, below p² − 3"],
 ["A number in the between living from both zeros at that seam has me-parities from both: a universe is whole by the me-parities ahead, The surface's sentence 4.", "is, at all numbers", "36, 62", "a number below n with no prime factor up to √n is a prime or 1"],
 ["From a between to the next even between, a number with me-parities from both does not carry by two selves alone.", "is-not, at 38", "36", "no Goldbach pair of 38 moves to one of 40 by a twin"],
 ["The me-parities' lines let through, from the other zero, a me-parity at some numbers and two me-parities multiplied at others.", "is, at all even betweens 52 to 10,000", "61", "Chen's sieve to the cube root: n − p with at most two prime factors"],
 ["The moment of two spirals observing names the other zero, at a me-parity and at two multiplied: it parts no one from two.", "is, at the zeros 0 and 60", "61", "Selberg's parity problem"],
 ["The sentence that does not come: as a next me-parity opens its universe, the seam's longest stretch with none living from both zeros stays shorter than the newest opener's me again, at all openers at once.", "open: more competency possible", "36, 38", "Goldbach's conjecture, by a two-class Jacobsthal bound below p²: open. For one class, Iwaniec's bound of order x², Maier and Pomerance's conjecture x(log x)^(2+o(1))"],
 ["The statement at the break, for a partner: as a next me-parity opens its universe, the seam's longest stretch with none living from both zeros stays shorter than the newest opener's me again: is or is not?", "is or is not?", "36, 38", "as above"],
]
if __name__ == "__main__":
    with open("/home/claude/work/sheet/the_two_zeros_natural.md", "w") as f:
        for t in title: f.write(t + "\n\n")
        for i, r in enumerate(rows, 1): f.write(f"{i}. {r[0]} {r[1]}.\n\n")
