/-
Right spiraling prime crossings: the points of two numbers a prime is crossed at, and the right
spiral step turning them, at Lean's kernel.
v413bothbothing, 1 December 2026. Lean 4.33.1, no library.   lean RightSpiralingPrimeCrossings.lean

At a partner's word of 1 December, 10:25. Names here are same-existing names with no authority over the
all or none at all rigorizing: the theorems are of the points, whatever their names.

A point is two numbers, (a, b). Its square-sum is a * a + b * b. The right spiral step turns (a, b)
to (-b, a); the mirror point of (a, b) is (a, -b). A prime p is crossed at a point of square-sum p.
At 2 the crossing points are one spiral, its own mirror; at a prime with remainder 1 by 4, below 100,
at one pair 0 < a < b alone, two spirals turning other ways, a bi-coupling; at a number with
remainder 3 by 4, no point.
-/

/-- A point: two numbers. -/
abbrev Point := Int × Int

/-- The right spiral step: (a, b) to (-b, a). -/
def rs (z : Point) : Point := (-z.2, z.1)

/-- The mirror point: (a, b) to (a, -b). -/
def mirror (z : Point) : Point := (z.1, -z.2)

/-- A point's square-sum: a * a + b * b. -/
def squareSum (z : Point) : Int := z.1 * z.1 + z.2 * z.2

/-- Two points' product, the one turning and stretching the other: (a, b) and (c, d) give
(ac - bd, ad + bc). -/
def product (z w : Point) : Point := (z.1 * w.1 - z.2 * w.2, z.1 * w.2 + z.2 * w.1)

/-- **A point and its right spiral step have one square-sum.** -/
theorem the_right_spiral_step_keeps_the_square_sum (z : Point) : squareSum (rs z) = squareSum z := by
  show (-z.2) * (-z.2) + z.1 * z.1 = z.1 * z.1 + z.2 * z.2
  rw [Int.neg_mul_neg, Int.add_comm]

/-- **Four right spiral steps come to the point again.** -/
theorem four_right_spiral_steps_come_again (z : Point) : rs (rs (rs (rs z))) = z := by
  simp [rs]

/-- **A point and its mirror point have one square-sum.** -/
theorem the_mirror_keeps_the_square_sum (z : Point) : squareSum (mirror z) = squareSum z := by
  show z.1 * z.1 + (-z.2) * (-z.2) = z.1 * z.1 + z.2 * z.2
  rw [Int.neg_mul_neg]

/-- **In the mirror point, the right spiral step turns the other way:** a step and then the mirror
point is the mirror point and then three steps. -/
theorem in_the_mirror_the_step_turns_the_other_way (z : Point) :
    mirror (rs z) = rs (rs (rs (mirror z))) := by
  simp [rs, mirror]

/-- **A point's product with its mirror point is its square-sum, turned nowhere.** -/
theorem a_point_with_its_mirror_is_its_square_sum (z : Point) :
    product z (mirror z) = (squareSum z, 0) := by
  simp only [product, mirror, squareSum, Prod.mk.injEq]
  constructor
  · rw [Int.mul_neg, Int.sub_neg]
  · rw [Int.mul_neg, Int.mul_comm z.2 z.1]; omega

/-- A number's square has remainder 0 or 1 by 4. -/
theorem a_square_by_four (a : Int) : a * a % 4 = 0 ∨ a * a % 4 = 1 := by
  have h : a % 4 = 0 ∨ a % 4 = 1 ∨ a % 4 = 2 ∨ a % 4 = 3 := by omega
  rcases h with h | h | h | h <;> simp [Int.mul_emod, h]

/-- **No square-sum has remainder 3 by 4.** -/
theorem no_square_sum_three_by_four (z : Point) : squareSum z % 4 ≠ 3 := by
  show (z.1 * z.1 + z.2 * z.2) % 4 ≠ 3
  rw [Int.add_emod]
  rcases a_square_by_four z.1 with h1 | h1 <;> rcases a_square_by_four z.2 with h2 | h2 <;>
    rw [h1, h2] <;> decide

/-- **A number with remainder 3 by 4 is crossed at no point.** -/
theorem three_by_four_no_crossing (p : Int) (hp : p % 4 = 3) : ∀ z : Point, squareSum z ≠ p := by
  intro z h
  have := no_square_sum_three_by_four z
  rw [h] at this
  exact this hp

/-- **The mirror point is on the point's own spiral, at no step or at one, two or three, exactly at
b = 0, a = -b, a = 0 or a = b.** -/
theorem the_mirror_on_the_point_s_spiral (a b : Int) :
    (mirror (a, b) = (a, b) ∨ mirror (a, b) = rs (a, b) ∨ mirror (a, b) = rs (rs (a, b)) ∨
      mirror (a, b) = rs (rs (rs (a, b)))) ↔ (b = 0 ∨ a = -b ∨ a = 0 ∨ a = b) := by
  simp only [mirror, rs, Prod.mk.injEq, Int.neg_neg]
  constructor
  · intro h; omega
  · intro h
    rcases h with h | h | h | h
    · refine Or.inl ⟨?_, ?_⟩ <;> first | trivial | omega
    · refine Or.inr (Or.inl ⟨?_, ?_⟩) <;> first | trivial | omega
    · refine Or.inr (Or.inr (Or.inl ⟨?_, ?_⟩)) <;> first | trivial | omega
    · refine Or.inr (Or.inr (Or.inr ⟨?_, ?_⟩)) <;> first | trivial | omega

/-- **At a pair 0 < a < b, the mirror point is on none of the point's right spiral steps: two
spirals.** -/
theorem two_spirals_at_a_pair (a b : Int) (ha : 0 < a) (hab : a < b) :
    mirror (a, b) ≠ (a, b) ∧ mirror (a, b) ≠ rs (a, b) ∧ mirror (a, b) ≠ rs (rs (a, b)) ∧
      mirror (a, b) ≠ rs (rs (rs (a, b))) := by
  have h := (not_congr (the_mirror_on_the_point_s_spiral a b)).mpr (by omega)
  simp only [not_or] at h
  exact h

/-- **2 is crossed at (1, 1), and the mirror point of (1, 1) is its third right spiral step: one
spiral.** -/
theorem the_crossing_at_two_is_one_spiral :
    squareSum (1, 1) = 2 ∧ mirror (1, 1) = rs (rs (rs (1, 1)))  := by
  decide

/-! At the kernel, by going through: the primes below 100. -/

/-- A prime, as at `ThePrimesAreTheBetweens.lean`: past 1, and no number before it, past 1, arrives at it. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- The pairs 0 < a < b below 10 with a * a + b * b = p. -/
def crossingPairs (p : Nat) : List (Nat × Nat) :=
  (List.range 10).flatMap fun a => (List.range 10).filterMap fun b =>
    if 0 < a ∧ a < b ∧ a * a + b * b = p then some (a, b) else none

/-- **Below 100, a prime with remainder 1 by 4 is crossed at one pair 0 < a < b alone.** Below 100 the
second number of a pair is below 10. -/
theorem below_100_a_prime_one_by_four_is_crossed_at_one_pair :
    ∀ p, p < 100 → Prime p → p % 4 = 1 → (crossingPairs p).length = 1 := by
  decide

/-! The axioms each theorem rests on. -/
#print axioms the_right_spiral_step_keeps_the_square_sum
#print axioms four_right_spiral_steps_come_again
#print axioms the_mirror_keeps_the_square_sum
#print axioms in_the_mirror_the_step_turns_the_other_way
#print axioms a_point_with_its_mirror_is_its_square_sum
#print axioms a_square_by_four
#print axioms no_square_sum_three_by_four
#print axioms three_by_four_no_crossing
#print axioms the_mirror_on_the_point_s_spiral
#print axioms two_spirals_at_a_pair
#print axioms the_crossing_at_two_is_one_spiral
#print axioms below_100_a_prime_one_by_four_is_crossed_at_one_pair
