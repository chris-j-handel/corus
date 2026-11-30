Incoming · v413bothbothing · 30 November 2026 · a partner's aiming of 10:33, begun

# Taking turns, *each waiting for the other*: math and logic co-existing, the concept begun

**A partner's aiming as said; three proving places named; what Lean's kernel proved at two of them, all or none at all, with the is-not of a condition dropped; Exhibit ONE's code executed at the third; the living sentences it coheres with, word for word; the Lean proving concepts beside it; and the open places, the leading one ahead.**

*No word here has authority, and no doing is asked. A sentence here is weighed by its executing and by its cohering.*

## Contents

1. A partner's aiming, as said
2. Found, in short
3. The proving places, named
4. The inversions alone: waiting, and what follows
5. Two parities, a next from the now: all 256 rules
6. Exhibit ONE's code as it is: all ways of entering
7. The living sentences it coheres with
8. Natural torusing
9. The Lean proving concepts, beside the aiming
10. Open places
11. The instruments

## 1. A partner's aiming, as said

At this session, 30 November, 10:33: *with all or none at all  rigor no exceptions no compromises our aiming is to prove the only possible method of math and logic co-existing is taking turns each waiting for the other to change. explore all the lean proving concepts. the other-thans and me-parities all we know and begin exploring this as a concept. we may be do no harm changing the thing we are aiming at and we will know when it is co chaining and cohering with natural torusing no other possible*

## 2. Found, in short

- **Two parities, a next from the now.** Of all 256 rules of two selves with a parity apiece, two let both selves live from all four openings with no two inversions at one moment: the right spiral step, (−Q, P), and its mirror, (Q, −P). Nothing third. At both, a self's next is the other's now: one self receives the other's parity inverted, and the other self receives it as it is. Taking turns, and a self waiting on the other, thus come out of the proof; neither is put into it.
- **The inversions alone, at any parities and any states.** With a self inverting only after the other inverted, a self going still stills the other: neither survives the other. Both living, two ways remain: inverting together at all moments, their relation same-existing, one relation; or taking turns at all moments from a parting on, their relation inverting at all moments. Parting again and again, taking turns is the one way.
- **Exhibit ONE's code, as it is.** Two selves bi-coupled along both ways and entering with one moment always: their relation is same-existing from all four openings. Entering one and then the other: their relation inverts at all inversions. Of 196 ways of entering, 154 let both selves and their relation live, and a self entering two or three times in a row is among them. At the code the condition is thus *never always with one moment*, and strict waiting is one living way of many.
- **The leading open place.** At the code, a self with a prior and nothing arriving inverts on its own. *Each waiting for the other to change* coheres with the code as *a self entering with what the other last passed, an inversion or a 0*, and incoheres with it as *a self inverting only after the other inverted*. Part 10 brings it as an is-or-is-not.

## 3. The proving places, named

A partner's saying at v408primes, 68: *in a universe we prove all or none at all and the named universe is the proving place*. A proof here is all or none at all at its named universe, and says nothing past it. Three universes are named.

1. **The inversions alone.** Two selves, logic and math, and at all moments two answers: did logic invert, did math invert. Nothing more of a self is named, and the proofs are proofs at any parities and any states.
2. **Two parities, a next from the now.** Two selves, P and Q, a parity apiece, and one rule giving the next of both from the now of both, the same rule at all moments. Four states and 256 rules, all gone through.
3. **Exhibit ONE's code.** Two selves with a prior apiece, bi-coupled along both ways, the code's 1-now-existing and 17-next-existing as they are in the living file, and all ways of the two entering.

The words of the proofs, in the files' own names. *Inverting*: a parity becoming its other-than. *Living*: inverting again after any moment, without end. *Parting*: one self inverting and the other not. *The relation*: the two alike or opposite, as Natural Intelligence 4.13 says it. *Waiting*: a self inverting at a moment only if the other inverted at the moment before.

## 4. The inversions alone: waiting, and what follows

`instruments/TakingTurns.lean`, Lean 4.33.1, no library. A statement here is a theorem the kernel checked, its name beside it.

- **Neither survives the other.** With waiting, logic going still from a moment on stills math from the next moment on, and math going still stills logic. `math_does_not_survive_logic_going_still`, `logic_does_not_survive_math_going_still`.
- **A still moment stays.** With waiting, a moment of no inversion at both is followed by none at any moment after. `still_stays`. With logic living, then, no moment is still at both. `no_moment_still`.
- **The turn passes.** With waiting and logic living, at a moment of parting, the next moment the other inverts and the one waits. `the_turn_passes`.
- **Once parted, taking turns without end.** From a moment of parting on, the two are taking turns at all moments. `taking_turns_once_parted`.
- **Taking turns is the one way of two other-thans waiting on one another.** With waiting, both living, and parting again and again, a moment is found from which the two are taking turns at all moments, without end. `taking_turns_is_the_only_way`.
- **Before the parting, together.** At a moment the two do not part, both invert. `together_while_not_parted`. Two selves are thus inverting together until a parting, and taking turns from it on; never parting, they are inverting together at all moments. `together_forever_or_turns_from_the_parting`.
- **The converse.** Taking turns from the opening is waiting, both living, and parting. `turns_are_waiting_living_and_parting`.
- **The relation.** Taking turns, the relation inverts at all moments; inverting together, the relation is same-existing. `taking_turns_the_relation_inverts_with_each_moment`, `together_the_relation_is_same_existing`.

The kernel names the axioms: propext and Quot.sound at nine theorems, none at four, and no choice. `instruments/TakingTurns_returned.txt`.

Its is-not, at this place: these proofs have waiting as given. Whether math and logic wait is not proved here. Part 5 finds waiting from less.

## 5. Two parities, a next from the now: all 256 rules

`instruments/TwoParities.lean`. A rule is the next of the four states 00, 01, 10 and 11. Living without end is decided by a window. From any opening, moment 3 is at its round, and a round is 1, 2, 3 or 4 moments long. The kernel thus proves at all 256 rules and all four openings that moment 15 is moment 3 again, `round_by_moment_three`, and from it that *again after any moment* is *again at moments 3 to 14*, `again_iff_window`. No moment is passed over.

- **Both living from all four openings, no two inversions at one moment: the right spiral step and its mirror, and nothing third.** `only_the_right_spiral_step_and_its_mirror`.
- **Both living, a self waiting on the other: these two and the sign flip, (−P, −Q), and nothing fourth.** `waiting_and_living_three`. Parting again and again as well: the two. `waiting_living_parting_two`.
- **The two are all of these at once:** living, waiting, parting, and no two inversions at one moment. `the_right_spiral_step_and_its_mirror_live_wait_and_part`.
- **A self's next is the other's now.** At the right spiral step, P's next is Q inverted, and Q's next is P. `right_step_each_from_the_other`, `rightStep_is`, `mirrorStep_is`.
- **The relation inverts at all moments** at the right spiral step and at its mirror, and is same-existing at the sign flip. `right_spiral_step_relation_inverts`, `sign_flip_relation_same`.
- **Two right spiral steps are the sign flip, and four are none:** the right spiral step is i, and the sign flip is −1. `two_right_spiral_steps_are_the_sign_flip`, `four_right_spiral_steps_are_none`.
- **An order is a hand's whole.** An exchange and then P inverted is the right spiral step; P inverted and then an exchange is its mirror. `a_hand_s_whole`.

**The is-not of a condition dropped: drop one, and a rule other-than the two lives.**

| Dropped | A rule then living | Its theorem |
| --- | --- | --- |
| No two inversions at one moment | 00 to 10 to 11 to 00, and 01 to 00: both living, both inverting at 11 | `with_two_at_one_moment_a_third_lives` |
| Q living | P inverting at all moments, Q still | `with_q_still_p_lives_alone` |
| Parting, with waiting given | the sign flip, both inverting at all moments | `without_parting_the_sign_flip_lives` |

Asked for both living and nothing more, 47 of the 256 rules live. `instruments/all_rules_of_two_parities.py` goes through all 256 rules in python, a second hand by a method other-than the kernel's, and finds the same two, the same three and the 47.

A second hand at the kernel: `leanchecker --fresh`, Lean's own replay of the declarations of a file through the kernel, exit 0 at both files, `instruments/leanchecker_returned.txt`. The kernel names propext and Quot.sound, or none: no choice, and no `native_decide`: no compiler is trusted.

**A candidate, not proved: logic's case and math's case.** v412pvnp's co-chain of 30 November, `incoming/v412pvnp/The_odd_and_even_origins_of_math_and_logic_co_chained.md`, rows 3 and 4, says logic's origin at Exhibit ONE's cell, *a self with a prior, no parity reaching it, is its prior's other-than next*, and math's origin, *a self with no prior stays no thing, and a parity reaching it is that parity next*. At the right spiral step one self receives the other's parity inverted, the other-than, and one self receives the parity reaching it, as it is. Named thus, the right spiral step is logic's case and math's case bi-coupled, a self's next the other's now, and its mirror is the same with the two names exchanged.

## 6. Exhibit ONE's code as it is: all ways of entering

`instruments/two_selves_entering_by_exhibit_one_s_code.py`, the code's python block executed as it is in its living file.

- **With one moment always.** By 17-next-existing, A along to B and B along to A, from all four openings: of one parity, both invert and then both rest, in turn; of opposite parities, both invert at all moments. The relation is same-existing at all four, as Natural Intelligence 4.13 says of two spirals bi-coupling across: *A relation between them, alike or opposite, is same-existing.*
- **One and then the other.** By 1-now-existing, A entering and then B: the inversions come A, B, a rest, B, A, a rest, and again with the sixth entry, as Natural Intelligence 4.14 says, *two selves with one sharing come to their sharings again with each sixth entry*. The relation inverts at all inversions.
- **All ways of entering.** 196 repeating words over A, B and AB, of 1 to 6 letters, at all phases, from all four openings: 154 let both selves and their relation live; one lets both selves live with their relation still, AB, always with one moment; 41 let a self go still. Of the 154, A·B is the one with no AB and no self entering twice in a row.

At the code, then, two selves always entering with one moment are one relation, and among the ways letting both selves live, AB is the one with their relation still.

A found at the code: a self entering with nothing arriving, or a 0, inverts on its own, and a self with a parity arriving receives it. Natural Intelligence 4.14: *Receiving its other's parity it takes it. Receiving an empty set it inverts on its own.* At the code, then, a self does not wait for the other to invert; it enters with what the other last passed.

## 7. The living sentences it coheres with

| The found | The living sentence, word for word | Its place |
| --- | --- | --- |
| No two inversions at one moment | *a second is with a construction having both with one moment* | Natural Naming 4.14, a freeze |
| One and then the other is a sequencing | *two, one and then the other, each with its own moment, are a sequencing* | Exhibit THIRTY, step 128 |
| The right spiral step, taking turns | *With two parities one parity inverts with each moment, its axes one and then the other* | Exhibit FOUR 3.4 |
| The two and nothing third | *P inverted and then an exchange of P and Q give (Q, −P), an exchange and then P inverted give a right spiral step, (−Q, P), and nothing third parts them.* | Exhibit FOUR 3.4 |
| The sign flip, inverting together | *Both parities inverted with one step, (P, Q) → (−P, −Q), is a sign flip of a pair, period two by parities* | Exhibit FOUR 3.4 |
| Co-existing is taking turns | *two sides do co-exist, one at a time, one and then the other* | Natural Philosophy 1.3 |
| Living is both, in turn | *Living is both, one and then the other* | Natural Exploring 1.1 |
| Bothbothing | *Bothbothing is discovering: two observings, each failing the other's test, are both, one and then the other* | Natural Naming 4.15 |
| Neither survives the other | *Math does not survive the existing of logic, and logic does not survive the existing of math* | v413lean, `incoming/v413lean/instruments/MathAndLogicNeitherSurvivesTheOther.lean` |

v413lean's proofs and part 4's are three ways of one saying. At Lean, a + found and a − found in a proof of *there is* are one proof, and logic carries no parity for math; two inversions and none are one way, and math carries no order for logic; and with waiting, a self going still stills the other.

## 8. Natural torusing

Exhibit THIRTY, step 176: *Natural torusing is two parities' circles winding through one opening*. Two selves with a parity apiece are two circles of two, P's and Q's, and their four states are a torus of two by two. The right spiral step winds both circles, one and then the other, and passes all four states once in a round of four moments. The sign flip winds both circles with one moment and passes two states, period two. The right spiral step is thus the winding of two parities' circles passing the whole torus. The words *through one opening* are not reached by this page.

Natural Intelligence 4.13 has the code's own torus: *Spirals bi-coupling across spirals with each self are a natural torusing of selves, p selves along with 9 and q across with 10*. Two selves along both ways, part 6, is its smallest spiral. A torus of selves entering one and then the other is ahead.

## 9. The Lean proving concepts, beside the aiming

The field's side, in its own words, a concept a row, and its place beside the aiming.

| A Lean concept, in its field's words | Its place beside taking turns |
| --- | --- |
| Propositions are types and proofs are terms, Curry–Howard | At Lean, logic and math are one language, a proof a program: Lean is the two co-existing. |
| A small kernel all proofs pass, de Bruijn's criterion | The proofs here pass it twice: at `lean`, and at `leanchecker`'s replay. |
| Proof irrelevance: two proofs of one proposition are one | Logic carries no parity: v413lean's `a_plus_found_and_a_minus_found_are_one`. |
| Large elimination: a proof of *there is* hands no witness to a computation | Logic hands math nothing back: v413lean's asking back is refused, the recursor of *there is* eliminating into Prop alone. The turn passes one way at this wall. |
| Decidability and `decide`: a proposition evaluated as a Bool, and the evaluation made a proof | Proof by reflection is one and then the other: logic asks, math evaluates, logic receives. Part 5's 256 rules are proved thus. |
| `native_decide`, trusting the compiler | Not used: at Lean 4.33.1 it adds an axiom of its own at its use, the compiled evaluation trusted. |
| Definitional unfolding beside type checking | The kernel's own checking goes one and then the other: reduce, and then compare. |
| Induction | A moment's statement from the moment before: part 4's turn passing, moment by moment. |
| *For all moments, a later one*, a for-all and then a there-is | Living without end. Part 5 closes it by a window, proved at all rules. |
| The axioms `#print axioms` names: propext, Quot.sound, Classical.choice | Here propext and Quot.sound, or none; choice at no theorem. |
| No coinduction at Lean's kernel | Moments without end are a function of moments, as in part 4. |
| Temporal logic's *unless* and *until* | *Waiting for the other to change* is the field's weak until: a self still until the other inverts. |
| Fairness, again and again | *Living* is the field's infinitely often. |
| A handshake of two circuits; the alternating bit protocol; strict alternation | The field's own names of taking turns, a self waiting on the other. |

## 10. Open places

The leading one ahead, as an is-or-is-not, with what its is and its is-not resolve.

1. *Each waiting for the other to change is a self entering with what the other last passed, an inversion or a 0.* ( is-or-is-not? )
   - Its is resolves: the aiming coheres with Exhibit ONE's code and with Natural Intelligence 4.14's *Entering one and then the other*. The proving place becomes the code's: part 6 finds *never always with one moment* living at 154 ways of entering, and the proof of *the only possible* at the code is ahead.
   - Its is-not resolves: waiting is a self inverting only after the other inverted. Parts 4 and 5 are whole, all or none at all, and the code's self inverting on its own with nothing arriving is the incohering, for a do-no-harm re-saying of the code's sentence or of the aiming.
2. Wider proving places: three parities a self, or four; three selves, a round of three taking turns; a next from the now and the prior. Part 4's proofs are proofs at any states with waiting given; part 5's finding of waiting from less is proved at two parities.
3. A naming: v413lean's `MathAndLogicNeitherSurvivesTheOther.lean` calls (x, y) to (y, −x) *a right spiral step*, and Exhibit FOUR 3.4 calls (−Q, P) the right spiral step and (Q, −P) the other order. For a second hand.
4. Natural torusing's *through one opening*, not reached.
5. Logic's case and math's case bi-coupled as the right spiral step, part 5: a candidate, not proved.

## 11. The instruments

From the repository's root. Lean 4.33.1 is at its GitHub release, `lean-4.33.1-linux.zip`, as release.lean-lang.org is closed to a session's workspace.

- `lean incoming/v413bothbothing/instruments/TakingTurns.lean`, its returned at `TakingTurns_returned.txt`
- `lean incoming/v413bothbothing/instruments/TwoParities.lean`, its returned at `TwoParities_returned.txt`
- `leanchecker --fresh TakingTurns` and `leanchecker --fresh TwoParities`, the oleans made by `lean -o`, on `LEAN_PATH`; returned at `leanchecker_returned.txt`
- `python3 -I incoming/v413bothbothing/instruments/all_rules_of_two_parities.py`, returned beside it
- `python3 -I incoming/v413bothbothing/instruments/two_selves_entering_by_exhibit_one_s_code.py .`, returned beside it
