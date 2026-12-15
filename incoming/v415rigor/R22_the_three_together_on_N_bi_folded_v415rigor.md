→ gathered into `gathering-value/The_Prime_and_Other-than_Numbers.md` at 8.1; the page stays whole, read as prior.

Incoming · v415rigor · 3 December 2026 · R22 of *Suggestions incoming*, its theorem made

# R22: the three together, on N bi-folded, 2 × p × q selves

**R22, as v415 captain2 re-said it after A34 to A38.** *a place in two's alternating, a self on p's spiral and one on q's are one self, and no two selves have all three the same*

**Its theorem, made.** With p and q prime, p less than q, and N = p × q odd, on N bi-folded, 2 × p × q selves:

1. A place in two's alternating, a self on p's spiral and one on q's are one self. `a_place_in_two_s_alternating_a_self_on_p_s_spiral_and_one_on_q_s_are_one_self_of_N_bi_folded`
2. No two selves have the same place in two's alternating, the same self on p's spiral and the same on q's. `no_two_selves_of_N_bi_folded_have_the_same_place_in_two_s_alternating_and_selves_on_p_s_and_q_s_spirals`
3. Both together: any three are one self, and no other self has those three. `the_three_together_on_N_bi_folded`
4. At 15, the three of A19 are 2, 3 and 5: on 30 selves, both, all 30 selves checked by Lean's kernel one by one, beside the theorem. `at_15_the_three_together_on_30_selves`

The theorem is of all such N, 161, 3,599 and 3,027 among them.

## The bi-folding, in the steps of the theorem

- **One self.** Tab one's Lean has a self of N with any self on p's spiral and any on q's. On N bi-folded, that self and that self with N added are both selves. N is odd: adding N goes from one place in two's alternating to the other, and stays at the same self on p's spiral and on q's. One of the two is the self with all three.
- **No two the same.** Two selves with all three the same are apart by a numbering at 0 in two's alternating, on p's spiral and on q's. 2, p and q are together at 0 on 1's spiral alone, two by two (`two_and_an_odd_numbering_are_together_at_0_on_1_s_spiral_alone` for 2 with N): thus that numbering is at 0 on the spiral of 2 × p × q. Short of 2 × p × q, the two selves are 0 apart: one self.

## Two of its Prior-existings, both shown needed

- **p other-than q.** At 3 × 3, on 18 selves, 0 and 6 have all three the same. `at_3_times_3_two_selves_have_all_three_the_same`
- **N odd.** At 2 × 3, on 12 selves, 0 and 6 have all three the same. `at_2_times_3_two_selves_have_all_three_the_same`

And p and q prime are more than R22 rests on. At 2 × 5 × 9, 9 not prime, on 90 selves, the three are together as at 2 × 3 × 5. `at_2_times_5_times_9_the_three_together_on_90_selves`

## Two lines for the sessions

**R22 is A19's three orthogonal on N bi-folded, and it is no finding of p and q from N alone.** *( is-or-is-not? )*

- Its is resolves: R22 says A19's *orthogonal* in Lean's kernel. On 2 × p × q selves, any place in two's alternating, self on p's spiral and self on q's are one self, and one alone. Its selves are named with p and q, as the spirals of A17 are, and thus it adds no find: a self's place on p's spiral is at hand with p, and not from N alone.
- Its is-not resolves: a self's place on p's spiral is at hand from N alone, with no p, and a line of the document says how. No line of the current version or of tab one's Lean says it yet.

**R22's orthogonal is not of primes alone: it rests on 2, p and q together at 0 on 1's spiral alone, two by two.** *( is-or-is-not? )*

- Its is resolves: at 2 × 5 × 9 the three are together on 90 selves, 9 not prime, in Lean's kernel. A finding of primes by the three together needs a line more than R22: what p and q have as primes, and 9 has not.
- Its is-not resolves: none. Lean's kernel has 2 × 5 × 9 on 90 selves, as at 2 × 3 × 5.

## How to check it

- The R22 block is in `instruments/Discovering_Two_Primes_from_their_Product.lean`, after `any_self_on_p_s_spiral_with_any_self_on_q_s_spiral_is_one_self_of_N`, the two-spiral line it rests on, with `IsPrime`.
- Lean 4.33.1, commit 819816b2, compiles the file, 112 theorems, printing the axioms and nothing else: propext, Classical.choice and Quot.sound at most. `leanchecker` replays it, and `leanchecker --fresh` too.
