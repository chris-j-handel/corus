/-
1 to 17, the living nows in the primes: the seventeen primes 2 to 59, named 1 to 17, a line apiece
beside its theorem at Lean's kernel.
v414primes, 1 December 2026. Lean 4.33.1, no library.   lean OneToSeventeenTheLivingNowsInThePrimes.lean

For Logic and Math Are Living Now in the Primes, its Nows, at v413bothbothing's suggesting of
1 December, 18:36, and at the opportunity ahead of all in its living highlights: 1 to 17 labels the most
interesting things decidable about the primes, is or is-not. The names are Exhibit THIRTY's, its
line 370: nine behind, primes 2 to 23 with names 1 to 9, and eight ahead, names 10 to 17, primes 29
to 59. Names here are same-existing names with no authority over the all or none at all rigorizing:
the theorems are of the numbers, whatever their names.

The report's naming: a number arrives at another its adding, again and again from 0, reaches; a
scale is 6, 30, 210 and on, a scale times its next prime; the betweens of a scale are the places
around its 0; a number is crossed at a pair 0 < a < b with a * a + b * b the number.

No theorem here rests on Classical.choice.
-/

/-- A prime, as at `ThePrimesAreTheBetweens.lean`: past 1, and no number before it, past 1,
arrives at it. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- The seventeen primes to 59, named 1 to 17 by their places here. -/
def named : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]

/-- **The seventeen, named 1 to 17**: the primes below 60 are these, gone through. -/
theorem the_seventeen_named : (List.range 60).filter (fun n => decide (Prime n)) = named := by
  decide +kernel

/-- A crossing found by going through the pairs up to n is the crossing at all pairs: a pair of n
has both its numbers at most n. -/
theorem crossed_alone (n a0 b0 : Nat)
    (hgone : ∀ a, a < n + 1 → ∀ b, b < n + 1 → (0 < a ∧ a < b ∧ a * a + b * b = n) → a = a0 ∧ b = b0) :
    ∀ a b, 0 < a → a < b → a * a + b * b = n → a = a0 ∧ b = b0 := by
  intro a b ha hab h
  have ha' : a ≤ a * a := Nat.le_mul_self a
  have hb' : b ≤ b * b := Nat.le_mul_self b
  exact hgone a (by omega) b (by omega) ⟨ha, hab, h⟩

/-- **1 · 2 is the one even prime, and is crossed at (1, 1), one spiral, its own mirror.** -/
theorem name_1_two_the_one_even_prime :
    (∀ p, Prime p → p % 2 = 0 → p = 2) ∧ 1 * 1 + 1 * 1 = 2 := by
  refine ⟨fun p hp h2 => ?_, rfl⟩
  apply Decidable.byContradiction
  intro hne
  exact hp.2 2 (Nat.le_refl 2) (by have := hp.1; omega) h2

/-- **2 · 3, 5 and 7 are the one triple of primes two apart: at all other primes p, 3 arrives at one
of p, p + 2 and p + 4.** -/
theorem name_2_three_the_one_triple_two_apart :
    ∀ p, Prime p → Prime (p + 2) → Prime (p + 4) → p = 3 := by
  intro p hp hp2 hp4
  have h2 := hp.1
  have h3 : p % 3 = 0 ∨ p % 3 = 1 ∨ p % 3 = 2 := by omega
  rcases h3 with h | h | h
  · apply Decidable.byContradiction
    intro hne
    exact hp.2 3 (by omega) (by omega) h
  · exfalso
    exact hp2.2 3 (by omega) (by omega) (by omega)
  · exfalso
    exact hp4.2 3 (by omega) (by omega) (by omega)

/-- **3 · 5 is the least prime crossed at a pair, (1, 2) alone: two spirals.** -/
theorem name_3_five_the_least_prime_crossed_at_a_pair :
    Prime 5 ∧ 1 * 1 + 2 * 2 = 5 ∧ (∀ a b, 0 < a → a < b → a * a + b * b = 5 → a = 1 ∧ b = 2) ∧
    (∀ a b, 0 < a → a < b → 5 ≤ a * a + b * b) := by
  refine ⟨by decide, rfl, crossed_alone 5 1 2 (by decide), fun a b ha hab => ?_⟩
  have h1 : 1 * 1 ≤ a * a := Nat.mul_le_mul ha ha
  have h2 : 2 * 2 ≤ b * b := Nat.mul_le_mul (by omega) (by omega)
  omega

/-- **4 · 7 is the between after the scale 6, a prime past the scale's primes 2 and 3; 5 and 7 are
both primes around the six's 0.** -/
theorem name_4_seven_the_between_after_six :
    2 * 3 + 1 = 7 ∧ Prime 7 ∧ 3 < 7 ∧ 2 * 3 - 1 = 5 ∧ Prime 5 := by decide

/-- **5 · 11 arrives at 209, the between before the scale 210: a prime past the scale's primes 2, 3,
5 and 7, and 209, 11 × 19, not a prime.** -/
theorem name_5_eleven_arrives_at_the_between_before_210 :
    2 * 3 * 5 * 7 - 1 = 209 ∧ 209 = 11 * 19 ∧ 209 % 11 = 0 ∧ Prime 11 ∧ 7 < 11 ∧ ¬ Prime 209 := by
  refine ⟨rfl, rfl, rfl, by decide, by decide, fun h => h.2 11 (by decide) (by decide) rfl⟩

/-- **6 · 13 is crossed at (2, 3) alone: two spirals.** -/
theorem name_6_thirteen_crossed_at_two_three :
    Prime 13 ∧ 2 * 2 + 3 * 3 = 13 ∧ (∀ a b, 0 < a → a < b → a * a + b * b = 13 → a = 2 ∧ b = 3) :=
  ⟨by decide, rfl, crossed_alone 13 2 3 (by decide)⟩

/-- **7 · 17 is one past 16, a square: after 2 and 5, the third prime one past a square.** -/
theorem name_7_seventeen_one_past_a_square :
    17 = 4 * 4 + 1 ∧ Prime 17 ∧ (∀ n, n < 4 → (Prime (n * n + 1) ↔ n = 1 ∨ n = 2)) := by decide

/-- **8 · 17 and 19 are both primes around the six's 0 at 18: after 5 and 7, and 11 and 13, the
third twins.** -/
theorem name_8_nineteen_the_third_twins :
    18 = 6 * 3 ∧ (∀ k, k < 4 → 1 ≤ k → Prime (6 * k - 1) ∧ Prime (6 * k + 1)) := by decide

/-- **9 · From 23 to 29 is the earliest gap of six: before 23, a next prime is at most 4 past its
prior.** -/
theorem name_9_twenty_three_the_earliest_gap_of_six :
    (∀ n, n < 29 → 23 < n → ¬ Prime n) ∧ Prime 23 ∧ Prime 29 ∧
    (∀ p, p < 23 → Prime p → ∃ q, q < p + 5 ∧ p < q ∧ Prime q) := by
  decide +kernel

/-- **10 · 29 and 31 are both primes around the scale 30's 0; 29 is crossed at (2, 5) alone.** -/
theorem name_10_twenty_nine_around_the_scale_thirty :
    2 * 3 * 5 = 30 ∧ Prime 29 ∧ Prime 31 ∧ 2 * 2 + 5 * 5 = 29 ∧
    (∀ a b, 0 < a → a < b → a * a + b * b = 29 → a = 2 ∧ b = 5) :=
  ⟨rfl, by decide, by decide, rfl, crossed_alone 29 2 5 (by decide)⟩

/-- **11 · 31 is the between after the scale 30, a prime, and one before 32, 2 × 2 × 2 × 2 × 2.** -/
theorem name_11_thirty_one_the_between_after_thirty :
    2 * 3 * 5 + 1 = 31 ∧ Prime 31 ∧ 31 + 1 = 2 * 2 * 2 * 2 * 2 := by decide

/-- **12 · 37 is one past 36, a square, and is crossed at (1, 6) alone.** -/
theorem name_12_thirty_seven_one_past_a_square :
    37 = 6 * 6 + 1 ∧ Prime 37 ∧ (∀ a b, 0 < a → a < b → a * a + b * b = 37 → a = 1 ∧ b = 6) :=
  ⟨rfl, by decide, crossed_alone 37 1 6 (by decide +kernel)⟩

/-- **13 · n × n + n + 41 is a prime at all n from 0 to 39, and at 40 is 41 × 41: Euler's.** -/
theorem name_13_forty_one_euler_s :
    (∀ n, n < 40 → Prime (n * n + n + 41)) ∧ 40 * 40 + 40 + 41 = 41 * 41 := by
  decide +kernel

/-- The fourteen primes up to 43, as at `TheTwoWindowsOfTheSmallPrimes.lean`. -/
def thePrimesTo43 : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]

/-- **14 · From 5,646,521,354,328,798, 89 numbers in a row are arrived at by primes up to 43: at 43
the route by one line to a prime between two squares closes**, `the_one_line_route_closes_at_43`
at `TheTwoWindowsOfTheSmallPrimes.lean`. -/
theorem name_14_forty_three_the_route_by_one_line_closes :
    (∀ r, r ∈ thePrimesTo43 → Prime r ∧ r ≤ 43) ∧
    (∀ i, i < 89 → ∃ r, r ∈ thePrimesTo43 ∧ (5646521354328798 + i) % r = 0) := by
  decide +kernel

/-- The ways n is two primes added, the smaller ahead. -/
def pairsAddingTo (n : Nat) : List (Nat × Nat) :=
  ((List.range (n / 2 + 1)).filter fun p => decide (Prime p ∧ Prime (n - p))).map fun p => (p, n - p)

/-- **15 · 100 is two primes added in six ways, 3 with 97 to 47 with 53, and in no other.** -/
theorem name_15_forty_seven_with_fifty_three_make_a_hundred :
    pairsAddingTo 100 = [(3, 97), (11, 89), (17, 83), (29, 71), (41, 59), (47, 53)] := by
  decide +kernel

/-- **16 · 53 is crossed at (2, 7) alone: two spirals.** -/
theorem name_16_fifty_three_crossed_at_two_seven :
    Prime 53 ∧ 2 * 2 + 7 * 7 = 53 ∧ (∀ a b, 0 < a → a < b → a * a + b * b = 53 → a = 2 ∧ b = 7) :=
  ⟨by decide, rfl, crossed_alone 53 2 7 (by decide +kernel)⟩

/-- **17 · 59 arrives at 30,031, the between after the scale 30,030 of the primes to 13: a prime
past the scale's primes, and 30,031, 59 × 509, not a prime.** -/
theorem name_17_fifty_nine_arrives_at_the_between_after_30030 :
    2 * 3 * 5 * 7 * 11 * 13 = 30030 ∧ 30030 + 1 = 59 * 509 ∧ Prime 59 ∧ Prime 509 ∧ 13 < 59 ∧
    ¬ Prime 30031 := by
  refine ⟨rfl, rfl, by decide, by decide +kernel, by decide, fun h => h.2 59 (by decide) (by decide) rfl⟩

/-! ## The axioms a theorem rests on, theorem by theorem -/
#print axioms the_seventeen_named
#print axioms name_1_two_the_one_even_prime
#print axioms name_2_three_the_one_triple_two_apart
#print axioms name_3_five_the_least_prime_crossed_at_a_pair
#print axioms name_4_seven_the_between_after_six
#print axioms name_5_eleven_arrives_at_the_between_before_210
#print axioms name_6_thirteen_crossed_at_two_three
#print axioms name_7_seventeen_one_past_a_square
#print axioms name_8_nineteen_the_third_twins
#print axioms name_9_twenty_three_the_earliest_gap_of_six
#print axioms name_10_twenty_nine_around_the_scale_thirty
#print axioms name_11_thirty_one_the_between_after_thirty
#print axioms name_12_thirty_seven_one_past_a_square
#print axioms name_13_forty_one_euler_s
#print axioms name_14_forty_three_the_route_by_one_line_closes
#print axioms name_15_forty_seven_with_fifty_three_make_a_hundred
#print axioms name_16_fifty_three_crossed_at_two_seven
#print axioms name_17_fifty_nine_arrives_at_the_between_after_30030
