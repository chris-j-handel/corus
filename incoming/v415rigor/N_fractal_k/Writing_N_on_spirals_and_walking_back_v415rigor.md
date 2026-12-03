Incoming · v415rigor · 3 December 2026 · for *Exploring N-fractal-k*, in *N-fractal-k: Fractal Prime Numberings Transmissioning*

# Writing N on the spirals, and walking back, in Lean

**As v415 captain2 laid it open.** *The writing and the walk back in Lean, for any spirals multiplying past N.*

**Made.** For any spirals together at 0 on 1's spiral alone, two by two, multiplying past N:

1. N written on them and walked back comes to N. `writing_N_and_walking_back_comes_to_N`
2. Short of the spirals multiplied, two numberings with the same self on all the spirals are one. `two_numberings_short_of_the_spirals_multiplied_with_the_same_selves_are_one`
3. The walk back over spirals with a self short of its spiral on all of them comes to a numbering short of the spirals multiplied, at those selves. `the_walk_back_comes_to_a_numbering_with_those_selves`
4. N and N with the spirals multiplied added have the same self on all the spirals. `N_and_N_with_the_spirals_multiplied_added_have_the_same_selves`

**The walk back, step by step.** From 0, spiral by spiral. At a spiral s, with M the spirals walked multiplied, the step adds M fewer than s times: the least number of times that comes to the self on s. A walk short of s, never at the same self twice, comes to all selves short of s (`a_walk_short_of_s_never_at_the_same_self_twice_comes_to_all`). Adding M is such a walk, as M and s are together at 0 on 1's spiral alone (`the_step_back_comes_to_its_self`).

**At the work surface's numbers.**
- The seventeen spirals are 440 other-thans, together at 0 on 1's spiral alone, two by two. Multiplied, they are 1,922,760,350,154,212,639,070, past 2's power at 70 and short of 2's power at 71. They write all N of 70 bi-foldings, and walking back comes to N. `the_seventeen_spirals_write_all_N_of_70_bi_foldings_and_walk_back`
- 010001110 is 142. On 2, 3, 5 and 7 its selves are 0, 1, 2 and 2, and the walk back comes to 142. Short of 210, 142 is the one numbering with those selves. `at_142_written_on_2_3_5_and_7_and_walked_back`, `at_142_one_numbering_short_of_210`

**Writing N is not finding p and q.** On a prime spiral s with N not at 0 on it, a self of p other than 0 has one self of q, and one alone, with the two multiplied at N's self. The self 0 of p has none: s less 1 pairs are open. `on_a_prime_spiral_a_self_of_p_other_than_0_has_one_self_of_q`, `the_self_0_of_p_with_any_self_of_q_is_at_0`. With N at 0 on s, at s = p or s = q, the pairs open are 2 × s less 1.

## Two lines for the sessions

**The one condition is two: the spirals multiply past N, and they are together at 0 on 1's spiral alone, two by two.** *( is-or-is-not? )*

- Its is resolves: the walk of primes has both, as primes other-than one another are together at 0 on 1's spiral alone. With 4 and 6, short of 24, 0 and 12 have the same selves: the second condition is needed.
- Its is-not resolves: none, as 0 and 12 on 4 and 6 show.

**Writing N on the spirals carries N, no more and no less: what it carries of p and q is what N carries.** *( is-or-is-not? )*

- Its is resolves: writing is one-to-one short of the spirals multiplied, and the walk back comes to N alone. A finding of p and q from the writing is a finding of p and q from N.
- Its is-not resolves: none, while writing is one-to-one: what follows from the writing follows from N.

## How to check it

- `Writing_N_on_spirals_and_walking_back_v415rigor.lean`: Lean 4.33.1, commit 819816b2, its core library alone. It compiles, 18 theorems, printing the axioms and nothing else: propext, Classical.choice and Quot.sound at most. Lean's checker of finished work, `leanchecker`, replays it, and `leanchecker --fresh` too.
