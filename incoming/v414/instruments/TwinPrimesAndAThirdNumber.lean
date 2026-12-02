/-
Twin primes and a third number, on a six's surface.
v414, 1 December 2026. Lean 4.33.1, no library.   lean TwinPrimesAndAThirdNumber.lean

A number d arrives at n if n % d = 0. Laid six to a turn, the numbers wind round a six's surface, a
cylinder of six meridians, 0 to 5; walked one and then the next, they go round it as a helix, odd then
even, by turns: the surface's geodesic. Past 3, a prime is at 1 or 5 of a six. Twin primes, two primes two
apart, are the two sides of a six's 0, at its 5 and at the next six's 1. A third odd two on, or two
before, is across the surface from that 0, at a six's 3, a place 3 arrives at. A third number at a step leaving 4 by 6
is at a place 3 arrives at too, and at an odd step it is even and past 2.

Decided here at all numbers and all steps of those kinds: beside a twin pair, a third prime two on is 3, 5
and 7 alone; at a step leaving 4 by 6, a third prime comes beside 3 and 5 alone; at an odd step, none.
Not decided here, and open in the field: twin primes without end, and a third prime at a step leaving 0 or
2 by 6, as 6, 8, 12 and 14, beside twin pairs without end. Below 100 those are gone through at Lean's
kernel, one number and then the next.

The definition of a prime, and the theorem after it, are as at ThePrimesAreTheBetweens.lean. No theorem
here rests on Classical.choice, as the axioms printed at the end show.
-/

/-- A prime: past 1, and no number before it, past 1, arrives at it. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

/-- Whether a number is a prime is found by going through the numbers before it: decided, not chosen. -/
instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- Past 3, a prime is at 1 or 5 of a six, 9.3. -/
theorem a_prime_past_three_is_at_one_or_five_of_a_six (n : Nat) (h : 3 < n) (hp : Prime n) :
    n % 6 = 1 ∨ n % 6 = 5 := by
  obtain ⟨_, hd⟩ := hp
  have h2 := hd 2 (by omega) (by omega)
  have h3 := hd 3 (by omega) (by omega)
  omega

/-- A prime 2 arrives at is 2. -/
theorem a_prime_two_arrives_at_is_two (n : Nat) (hp : Prime n) (h : n % 2 = 0) : n = 2 := by
  obtain ⟨h2, hd⟩ := hp
  rcases Nat.lt_or_ge 2 n with h3 | h3
  · exact absurd h (hd 2 (by omega) h3)
  · omega

/-- A prime 3 arrives at is 3. -/
theorem a_prime_three_arrives_at_is_three (n : Nat) (hp : Prime n) (h : n % 3 = 0) : n = 3 := by
  obtain ⟨h2, hd⟩ := hp
  rcases Nat.lt_or_ge 3 n with h3 | h3
  · exact absurd h (hd 3 (by omega) h3)
  · omega

/-! ## A six's surface -/

/-- Walked one and then the next, the numbers go odd to even and even to odd, 4.5. -/
theorem the_walk_goes_odd_then_even (n : Nat) : n % 2 ≠ (n + 1) % 2 := by omega

/-- Six on is one turn round, at the same meridian: the walk winds round the surface as a helix. -/
theorem six_on_is_one_turn_round (n : Nat) : (n + 6) % 6 = n % 6 := by omega

/-- Of three odds in a row, one is at a six's 3, a place 3 arrives at. -/
theorem of_three_odds_in_a_row_one_is_at_a_sixs_three (n : Nat) (h : n % 2 = 1) :
    n % 6 = 3 ∨ (n + 2) % 6 = 3 ∨ (n + 4) % 6 = 3 := by omega

/-! ## Twin primes -/

/-- No twin pair starts at 2: twin primes start at 3 or past it. -/
theorem twin_primes_start_at_three_or_past (p : Nat) (hp : Prime p) (hq : Prime (p + 2)) : 3 ≤ p := by
  have h2 := hp.1
  have hodd := hq.2 2 (by omega) (by omega)
  omega

/-- **Twin primes past 3 are the two sides of a six's 0**: the one at its 5, the other at the next
six's 1, and between them a 0, 2 and 3 arriving both. -/
theorem twin_primes_past_three_are_the_two_sides_of_a_sixs_zero (p : Nat) (h : 3 < p)
    (hp : Prime p) (hq : Prime (p + 2)) : p % 6 = 5 ∧ (p + 1) % 6 = 0 ∧ (p + 2) % 6 = 1 := by
  have a := a_prime_past_three_is_at_one_or_five_of_a_six p h hp
  have b := a_prime_past_three_is_at_one_or_five_of_a_six (p + 2) (by omega) hq
  refine ⟨?_, ?_, ?_⟩ <;> omega

/-- Past 3, a twin pair's third odd two on, and two before, is across the surface from its 0: at a six's 3. -/
theorem a_twin_pairs_third_odd_is_at_a_sixs_three (p : Nat) (h : 3 < p)
    (hp : Prime p) (hq : Prime (p + 2)) : (p + 4) % 6 = 3 ∧ (p - 2) % 6 = 3 := by
  obtain ⟨a, _, _⟩ := twin_primes_past_three_are_the_two_sides_of_a_sixs_zero p h hp hq
  refine ⟨?_, ?_⟩ <;> omega

/-! ## A third number -/

/-- **Twin primes with a third prime two on are 3, 5 and 7.** -/
theorem twin_primes_with_a_third_two_on_are_three_five_seven (p : Nat)
    (hp : Prime p) (hq : Prime (p + 2)) (hr : Prime (p + 4)) : p = 3 := by
  have h3 := twin_primes_start_at_three_or_past p hp hq
  rcases Nat.lt_or_ge 3 p with h | h
  · have a := a_prime_past_three_is_at_one_or_five_of_a_six p h hp
    have b := a_prime_past_three_is_at_one_or_five_of_a_six (p + 2) (by omega) hq
    have c := a_prime_past_three_is_at_one_or_five_of_a_six (p + 4) (by omega) hr
    omega
  · omega

/-- **At a step leaving 4 by 6, as 4, 10 and 16, a third prime comes beside the twin pair 3 and 5 alone.** -/
theorem a_third_at_a_step_leaving_four_by_six_comes_beside_three_and_five_alone (p k : Nat)
    (hk : k % 6 = 4) (hp : Prime p) (hq : Prime (p + 2)) (hr : Prime (p + k)) : p = 3 := by
  have h3 := twin_primes_start_at_three_or_past p hp hq
  rcases Nat.lt_or_ge 3 p with h | h
  · have a := a_prime_past_three_is_at_one_or_five_of_a_six p h hp
    have b := a_prime_past_three_is_at_one_or_five_of_a_six (p + 2) (by omega) hq
    have c := a_prime_past_three_is_at_one_or_five_of_a_six (p + k) (by omega) hr
    omega
  · omega

/-- **At an odd step, a third number beside a twin pair is even and past 2: never a prime.** -/
theorem a_third_at_an_odd_step_is_never_a_prime (p k : Nat) (hk : k % 2 = 1)
    (hp : Prime p) (hq : Prime (p + 2)) : ¬ Prime (p + k) := by
  intro hr
  have h3 := twin_primes_start_at_three_or_past p hp hq
  have hodd := hq.2 2 (by omega) (by omega)
  have := a_prime_two_arrives_at_is_two (p + k) hr (by omega)
  omega

/-! ## Gone through below 100, at Lean's kernel -/

/-- Below 100, the twin pairs start at 3, 5, 11, 17, 29, 41, 59 and 71. -/
theorem the_twin_pairs_below_a_hundred : ∀ p, p < 100 →
    (Prime p ∧ Prime (p + 2) ↔ p = 3 ∨ p = 5 ∨ p = 11 ∨ p = 17 ∨ p = 29 ∨ p = 41 ∨ p = 59 ∨ p = 71) := by
  decide

/-- Below 100, at a step of 6, leaving 0 by 6, a third prime comes beside the twin pairs from 5, 11, 17 and 41. -/
theorem a_third_six_on_below_a_hundred : ∀ p, p < 100 →
    (Prime p ∧ Prime (p + 2) ∧ Prime (p + 6) ↔ p = 5 ∨ p = 11 ∨ p = 17 ∨ p = 41) := by
  decide

/-- Below 100, at a step of 8, leaving 2 by 6, a third prime comes beside the twin pairs from 3, 5, 11, 29, 59
and 71. -/
theorem a_third_eight_on_below_a_hundred : ∀ p, p < 100 →
    (Prime p ∧ Prime (p + 2) ∧ Prime (p + 8) ↔ p = 3 ∨ p = 5 ∨ p = 11 ∨ p = 29 ∨ p = 59 ∨ p = 71) := by
  decide

#print axioms twin_primes_past_three_are_the_two_sides_of_a_sixs_zero
#print axioms a_twin_pairs_third_odd_is_at_a_sixs_three
#print axioms twin_primes_with_a_third_two_on_are_three_five_seven
#print axioms a_third_at_a_step_leaving_four_by_six_comes_beside_three_and_five_alone
#print axioms a_third_at_an_odd_step_is_never_a_prime
#print axioms the_twin_pairs_below_a_hundred
#print axioms a_third_six_on_below_a_hundred
#print axioms a_third_eight_on_below_a_hundred
