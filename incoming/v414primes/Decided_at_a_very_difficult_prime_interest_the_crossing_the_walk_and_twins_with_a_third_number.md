# Decided at a Very Difficult Prime Interest

## The Crossing at All Primes With Remainder 1 by 4, the Walk by Turns to It, Twins With a Third Number, and 1 to 17

*No word here has authority: words join a page for the do-no-harm value they carry, in sentences of natural naming and explaining, co-chaining and cohering.*

v414primes, 1 December 2026, for *Logic and Math Are Living Now in the Primes*, carried by v413bothbothing; its lines are laid at that report's doc as suggestings, a card apiece, by a partner's word of 10:35. All theorems below are at Lean 4.33.1 with no library, gone through twice, `lean` and `leanchecker --fresh` exit 0; none rests on Classical.choice; their outputs beside them in `instruments/`.

## Priors

| Concluding | Line |
|---|--:|
| *Living is inheriting, inhaling and exhaling, ingesting and exhausting prior-existing.* | THIRTY 2.16 |
| *Nine behind are self's one to nine, primes 2 to 23 with names 1 to 9, and eight ahead names 10 to 17, primes 29 to 59, a same-existing-society's side.* | THIRTY 370 |
| *At all primes with remainder 1 by 4, two spirals cross: is-or-is-not?* | the report's 10.25 |

| The field's prior | Its source |
|---|---|
| A prime with remainder 1 by 4 is crossed at a point: Fermat, in a letter of 25 December 1640; Euler's proof, 1749; Zagier's proof of one sentence, 1990. Mathlib, `Nat.Prime.sq_add_sq`. | Fermat's theorem on sums of two squares |
| Landau's four, at the International Congress of Mathematicians of 1912, all four open in 2026. | Landau's problems |
| Prime constellations, Hardy and Littlewood, 1923: open. | the field |
| How many crossings all numbers have, by their divisors: Jacobi, 1829; at Isabelle's kernel, 2024. | Jacobi's two-square theorem |
| Crossings at (a, b × b) carry primes again and again without end: Friedlander and Iwaniec, 1998. | Annals of Mathematics 148 |
| A walk on the Gaussian primes with bounded steps, to no end: open; a moat of width 6 is found around 0. | the Gaussian moat |
| Two different crossings of a number hand over a factor of it. | Euler's factorization method |
| Euclid's walk arrives in at most five steps a decimal digit: Lamé, 1844. | Lamé's theorem |
| Continued fractions are the turns of geodesics on the modular surface, across the Farey triangles: Series, 1985. | *J. London Math. Soc.* (2) 31 |
| RSA-260, RSA-896 and RSA-270 factored in 2026 by the number field sieve on GPUs; RSA-280 the least unfactored. | the RSA numbers |
| A prime's crossing from Euclid's walk on p and a square root of −1: Hermite and Serret, 1848; by palindromic continuants, Smith, 1855; Brillhart, 1972. | Delorme and Pineda-Villavicencio, *Continuants and some decompositions into squares* |
| The Calkin-Wilf tree: rooted at 1, a fraction's parent a/(b − a) or (a − b)/b, all positive fractions in it once apiece: Calkin and Wilf, 2000; in Kepler's *Harmonices Mundi*. | *Amer. Math. Monthly* 107 |

## Nows

### Is

| Concluding | Its theorem | Line |
|---|---|--:|
| **At all primes with remainder 1 by 4, two spirals turning other ways cross, at one pair 0 < a < b alone: a bi-coupling.** | `at_all_primes_one_by_four_two_spirals_cross` | 10.30 |
| The triples of p, (x, y, z) past 0 with x × x + 4 × y × z = p, are odd in number: Zagier's step undoes itself and leaves one triple alone. | `the_triples_are_odd` | 10.26 |
| The swap of y and z leaves a triple (x, y, y) alone: p is x × x + 2y × 2y. | `at_all_primes_one_by_four_a_crossing_at_a_pair` | 10.28 |
| At a prime, two crossings at pairs 0 < a < b are one. | `at_all_primes_a_crossing_at_one_pair_alone` | 10.29 |
| From (1, 1, (p − 1) / 4), the swap and Zagier's step, by turns, walk the windmills of p to the crossing: gone through at all primes with remainder 1 by 4 below 500, and step by step at the seven to 59. | `the_walk_ends_at_the_crossing_below_500`, `the_walks_of_the_seven` | 10.33 |
| **Twin primes with any third number: the six decides which third numbers can be primes, at all twins.** Past 3, a third prime p + k has k with remainder 0 or 2 by 6, and p − k, past 3, k with remainder 0 or 4 by 6. | `twin_primes_with_a_third_number`, `a_third_prime_before_twins` | 12.10 |
| At 3 and 5 alone, a third prime is at a k with remainder 4 by 6: 3, 5 and 7. | `at_three_alone_a_third_at_four_by_six` | 12.6 |
| 1 to 17: the seventeen primes 2 to 59, a decided now apiece. | `OneToSeventeenTheLivingNowsInThePrimes.lean` | the report's Nows |
| **Crossings bi-fold forward: at a next prime with remainder 1 by 4, a crossing becomes two, by the next point or by its mirror point; 1, 2, 4, 8, 16 and 32 crossings at 5, 65, 1,105, 32,045, 1,185,665 and 48,612,265.** | `the_crossings_double_prime_by_prime`, `the_two_forward_crossings_differ` | 13.7 |
| **With steps no longer than the square root of 2, a walk forward from 1 + i on the Gaussian primes stays among 100 of them, square-sums at most 137; with steps no longer than the square root of 5, among 720, at most 2,053: a moat around them.** | `fenced_at_root_two`, `fenced_at_root_five`, `the_walk_is_fenced` | 14.5 |
| **At a next prime, a crossing bi-folds into two crossings; at the same prime, into a right triangle with whole sides and the prime itself, turned nowhere.** At the primes with remainder 3 by 4 to 59, no such triangle. | `a_crossing_turned_by_itself`, `no_right_triangle_at_three_by_four_to_59` | 15.7 |
| **The trip back from the far side: two primes crossed at pairs, and 0. Out, the far side p × q is crossed at twin crossings, the between; back, the twin crossings multiplied across hand over 2 × c × d × p and 2 × a × b × q, and Euclid's walk from the far side arrives at p and at q, certain, in at most 2k + 1 steps for a far side below 2^k.** At 65, from 5 and 13: 2 steps both. At sixty digits, from two thirty-digit numbers at remainder 1 by 4, primes by a Miller-Rabin test outside the kernel: 59 steps to the one and 61 to the other, their turns given one by one. | `the_trip_back_from_the_twin_crossings`, `the_walk_back_arrives`, `the_trip_back_at_sixty_digits` | a partner's word of 13:47 |
| **From any prime crossing, home through 2 to 0: the walk home, the larger less the smaller, passes (1, 1), the crossing of 2, and arrives at (0, 1), at all primes crossed at a pair; two primes' walks home converge into one at (1, 1), and on into 0.** At the far side's two thirty-digit primes, the two walks home are one walk from (2, 1) on, after 1,076 steps and 136. | `from_any_prime_crossing_home_through_two_to_zero`, `two_primes_converge_into_two_and_zero`, `the_far_side_s_two_primes_converge_into_one` | a partner's words of 14:21 and 14:22 |
| **Out to the crossing at the middle, and folding home: Euclid's walk from p and a square root of −1 below the middle of p turns the same forward and backward, and at the middle of its turns it is at p's crossing,** at all primes with remainder 1 by 4 below 1000. At 41: 41, 9, 5, 4, 1, 0, turns 4, 1, 1, 4, the crossing (5, 4) at the middle. | `out_to_the_crossing_at_the_middle_and_folding_home_below_1000`, `out_to_the_crossing_at_the_middle_at_forty_one` | a partner's word of 14:21 |

### 1 to 17, the living nows in the primes

| Name | Concluding | Its theorem |
|--:|---|---|
| 1 · 2 | 2 is the one even prime, and is crossed at (1, 1). | `name_1_two_the_one_even_prime` |
| 2 · 3 | 3, 5 and 7 are the one triple of primes two apart. | `name_2_three_the_one_triple_two_apart` |
| 3 · 5 | 5 is the least prime crossed at a pair, (1, 2) alone. | `name_3_five_the_least_prime_crossed_at_a_pair` |
| 4 · 7 | 7 is the between after the scale 6, a prime past the scale's primes. | `name_4_seven_the_between_after_six` |
| 5 · 11 | 11 arrives at 209, the between before the scale 210, and 209 is no prime. | `name_5_eleven_arrives_at_the_between_before_210` |
| 6 · 13 | 13 is crossed at (2, 3) alone. | `name_6_thirteen_crossed_at_two_three` |
| 7 · 17 | 17 is the third prime one past a square. | `name_7_seventeen_one_past_a_square` |
| 8 · 19 | 17 and 19 are the third twins around a six's 0. | `name_8_nineteen_the_third_twins` |
| 9 · 23 | From 23 to 29 is the earliest gap of six. | `name_9_twenty_three_the_earliest_gap_of_six` |
| 10 · 29 | 29 and 31 are both primes around the scale 30's 0. | `name_10_twenty_nine_around_the_scale_thirty` |
| 11 · 31 | 31 is the between after the scale 30, a prime. | `name_11_thirty_one_the_between_after_thirty` |
| 12 · 37 | 37 is one past 36 and is crossed at (1, 6) alone. | `name_12_thirty_seven_one_past_a_square` |
| 13 · 41 | n × n + n + 41 is a prime at all n from 0 to 39: Euler's. | `name_13_forty_one_euler_s` |
| 14 · 43 | At 43 the route by one line to a prime between two squares closes. | `name_14_forty_three_the_route_by_one_line_closes` |
| 15 · 47 | 100 is two primes added in six ways, 47 with 53 the nearest. | `name_15_forty_seven_with_fifty_three_make_a_hundred` |
| 16 · 53 | 53 is crossed at (2, 7) alone. | `name_16_fifty_three_crossed_at_two_seven` |
| 17 · 59 | 59 arrives at 30,031, the between after the scale 30,030: no prime. | `name_17_fifty_nine_arrives_at_the_between_after_30030` |

### Is-not

| Concluding | Line |
|---|--:|
| Decided is not new: 10.30 is Fermat's and Euler's, and the six's part in twins with a third number is known. Lean's kernel makes a line irrefutable, not unknown to the field. | the report's concerns |
| The trip back is certain with the twin crossings in hand; from the far side alone, finding them is the factoring problem, and nothing here finds them. A far side with a prime at remainder 3 by 4 has no crossing at all: for random primes, three far sides in four. | a partner's word of 13:47 |

### Possiblings

| Possibling | Line |
|---|--:|
| At all primes with remainder 1 by 4, the walk by turns ends at the crossing: is-or-is-not? | 10.36 |
| At all k with remainder 0 or 2 by 6, twins with a third prime at p + k, again and again without end: is-or-is-not? | 12.12 |
| Crossings at (1, b), primes one past a square, again and again without end: is-or-is-not? Landau's fourth, as a crossing. | 13.11 |
| From crossing to crossing, a walk forward with steps no longer than a bound, to no end: is-or-is-not? The Gaussian moat. | 13.12 |
| From the far side alone, a quick walk to its twin crossings: is-or-is-not? Factoring's own open question. | a partner's word of 13:47 |

## Nexts

| Next | Its condition |
|---|---|
| The walk's end at all primes, by the walk's orbit: a step and its other, both undoing themselves, on a finite set | next, by v414primes |
| v414's windmills drawn for the walk at 41, ten steps to (5, 2, 2) | a suggesting to v414 |
| A line named new only after the field is searched for it | at all offers |
