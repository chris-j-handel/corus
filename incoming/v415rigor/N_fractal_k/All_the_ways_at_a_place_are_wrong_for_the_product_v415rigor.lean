/-!
# All the ways at a place are wrong for the product

v415 rigor, at the partner's word of 14:37:
*Why the product can't form in this wiring do the inversions on all the wrong possible ways*

With the places apart (R27), what a place has at 17 and 9 is a way of putting p's digit and q's
digit at that place together. Whatever the way, the same way at all places: any of the sixteen ways
of two digits to one, all of them inversions of one another, or any way at all of two numbers to one,
it is wrong for N = p × q at N's highest place or at the place above it. At both places p and q
have 0, and N has 1 at the one and 0 at the other: a way turns 0 and 0 into one digit, never into
1 and 0 at once.

Lean 4.33.1, core alone.
-/

/-- A place's digit of n, 0 or 1; the places go up from the lowest, place 0. -/
def digitAt (n k : Nat) : Nat := n / 2 ^ k % 2

/-- At N's highest place and at the place above it, p and q both have 0; N has 1, then 0. -/
theorem p_and_q_have_0_at_N_s_highest_place_and_above (p q : Nat) (hp : 2 ≤ p) (hq : 2 ≤ q) :
    digitAt p (p * q).log2 = 0 ∧ digitAt q (p * q).log2 = 0 ∧
    digitAt p ((p * q).log2 + 1) = 0 ∧ digitAt q ((p * q).log2 + 1) = 0 ∧
    digitAt (p * q) (p * q).log2 = 1 ∧ digitAt (p * q) ((p * q).log2 + 1) = 0 := by
  have h4 : 2 * 2 ≤ p * q := Nat.mul_le_mul hp hq
  have hN : p * q ≠ 0 := by omega
  have h1 : 2 ^ (p * q).log2 ≤ p * q := Nat.log2_self_le hN
  have h2 : p * q < 2 ^ ((p * q).log2 + 1) := Nat.lt_log2_self
  have hp2 : p * 2 ≤ p * q := Nat.mul_le_mul_left p hq
  have hq2 : 2 * q ≤ p * q := Nat.mul_le_mul_right q hp
  generalize (p * q).log2 = t at h1 h2 ⊢
  generalize p * q = N at h1 h2 hp2 hq2 ⊢
  have h3 : 2 ^ (t + 1) = 2 ^ t * 2 := Nat.pow_succ 2 t
  have hpos : 0 < 2 ^ t := Nat.two_pow_pos t
  have hpt : p < 2 ^ t := by omega
  have hqt : q < 2 ^ t := by omega
  unfold digitAt
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [Nat.div_eq_of_lt hpt]
  · rw [Nat.div_eq_of_lt hqt]
  · rw [Nat.div_eq_of_lt (by omega : p < 2 ^ (t + 1))]
  · rw [Nat.div_eq_of_lt (by omega : q < 2 ^ (t + 1))]
  · have hlo : 1 ≤ N / 2 ^ t := (Nat.le_div_iff_mul_le hpos).2 (by omega)
    have hhi : N / 2 ^ t < 2 := (Nat.div_lt_iff_lt_mul hpos).2 (by omega)
    have h : N / 2 ^ t = 1 := by omega
    rw [h]
  · rw [Nat.div_eq_of_lt h2]

/-- Any way of putting p's digit and q's digit together, the same at all places, is wrong for
    N = p × q at N's highest place or at the place above it. -/
theorem all_the_ways_at_a_place_are_wrong_for_the_product (p q : Nat) (hp : 2 ≤ p) (hq : 2 ≤ q)
    (way : Nat → Nat → Nat) :
    way (digitAt p (p * q).log2) (digitAt q (p * q).log2) ≠ digitAt (p * q) (p * q).log2 ∨
    way (digitAt p ((p * q).log2 + 1)) (digitAt q ((p * q).log2 + 1)) ≠
      digitAt (p * q) ((p * q).log2 + 1) := by
  obtain ⟨a, b, c, d, e, f⟩ := p_and_q_have_0_at_N_s_highest_place_and_above p q hp hq
  rw [a, b, c, d, e, f]
  by_cases h : way 0 0 = 1
  · exact Or.inr (by rw [h]; decide)
  · exact Or.inl h

/-- No way at a place has all of N's places. -/
theorem no_way_at_a_place_has_all_of_N_s_places (p q : Nat) (hp : 2 ≤ p) (hq : 2 ≤ q)
    (way : Nat → Nat → Nat) : ∃ k, way (digitAt p k) (digitAt q k) ≠ digitAt (p * q) k := by
  rcases all_the_ways_at_a_place_are_wrong_for_the_product p q hp hq way with h | h
  · exact ⟨_, h⟩
  · exact ⟨_, h⟩

/-- The sixteen ways of two digits to one, by their digits for (0,0) (0,1) (1,0) (1,1). -/
def sixteen (t a b : Nat) : Nat := t / 2 ^ (3 - (2 * a + b)) % 2

/-- All sixteen ways, for all p and q of 2 or more: none has all of N's places. -/
theorem none_of_the_sixteen_ways_has_all_of_N_s_places (p q : Nat) (hp : 2 ≤ p) (hq : 2 ≤ q)
    (t : Nat) (_ : t < 16) : ∃ k, sixteen t (digitAt p k) (digitAt q k) ≠ digitAt (p * q) k :=
  no_way_at_a_place_has_all_of_N_s_places p q hp hq (sixteen t)

/-- 15 = 3 × 5: N's highest place is place 3, and 3 and 5 have 0 at places 3 and 4. -/
example : digitAt 3 3 = 0 ∧ digitAt 5 3 = 0 ∧ digitAt 15 3 = 1 ∧
    digitAt 3 4 = 0 ∧ digitAt 5 4 = 0 ∧ digitAt 15 4 = 0 := by decide

#print axioms all_the_ways_at_a_place_are_wrong_for_the_product
#print axioms none_of_the_sixteen_ways_has_all_of_N_s_places
