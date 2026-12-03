/-!
# The comparing of N's string with two's alternating, its static part

v415 rigor, for the one plan from 12:15 and the work surface *Exploring N-fractal-k*: the comparing's
static part in Lean, as v415 captain2 laid it: one-to-one, and on spiral 3, the comparing's
other-thans carry N's self on 3.

A string of places, its lowest place at the start: `List Bool`, `true` for 1. Two's alternating,
…0101, its 1 at N's lowest place: `alternatingFrom true n`. The comparing: place by place, 0 alike
and 1 other-than. Its other-thans: its places at 1.

Lean 4.33.1, its core library alone. A theorem's name is its sentence's words.
-/

namespace Comparing

/-- The numbering of a string, its lowest place at the start. -/
def numberingOf : List Bool → Nat
  | [] => 0
  | b :: rest => (if b then 1 else 0) + 2 * numberingOf rest

/-- n places of two's alternating, starting with b at the lowest place. -/
def alternatingFrom : Bool → Nat → List Bool
  | _, 0 => []
  | b, n + 1 => b :: alternatingFrom (!b) n

/-- The comparing: place by place, 0 alike and 1 other-than. -/
def comparing (s a : List Bool) : List Bool := List.zipWith (fun x y => x != y) s a

/-- The places at 1. -/
def onesOf : List Bool → Nat
  | [] => 0
  | b :: rest => (if b then 1 else 0) + onesOf rest

theorem the_alternating_has_as_many_places_as_asked (b : Bool) (n : Nat) :
    (alternatingFrom b n).length = n := by
  induction n generalizing b with
  | zero => rfl
  | succ n ih => simp [alternatingFrom, ih]

/-! ## One-to-one -/

/-- Compared twice with the same string, a string of its length is itself again. -/
theorem compared_twice_a_string_is_itself_again :
    ∀ (s a : List Bool), s.length = a.length → comparing (comparing s a) a = s
  | [], [], _ => rfl
  | x :: s, y :: a, h => by
    have h' : s.length = a.length := by simpa using h
    have ih := compared_twice_a_string_is_itself_again s a h'
    simp only [comparing, List.zipWith_cons_cons] at ih ⊢
    rw [ih]
    cases x <;> cases y <;> rfl

/-- The comparing with two's alternating is N again, one-to-one: two strings of its length with the
same comparing are one string. -/
theorem the_comparing_with_two_s_alternating_is_one_to_one {n : Nat} {s₁ s₂ : List Bool}
    (h₁ : s₁.length = n) (h₂ : s₂.length = n)
    (h : comparing s₁ (alternatingFrom true n) = comparing s₂ (alternatingFrom true n)) :
    s₁ = s₂ := by
  have e₁ := compared_twice_a_string_is_itself_again s₁ (alternatingFrom true n)
    (by rw [h₁, the_alternating_has_as_many_places_as_asked])
  have e₂ := compared_twice_a_string_is_itself_again s₂ (alternatingFrom true n)
    (by rw [h₂, the_alternating_has_as_many_places_as_asked])
  rw [← e₁, ← e₂, h]

/-- Two N's comparings are other-than at the places their strings are other-than, and at no other
places. -/
theorem two_comparings_are_other_than_at_their_strings_other_thans :
    ∀ (s₁ s₂ a : List Bool), s₁.length = a.length → s₂.length = a.length →
      comparing (comparing s₁ a) (comparing s₂ a) = comparing s₁ s₂
  | [], [], [], _, _ => rfl
  | x₁ :: s₁, x₂ :: s₂, y :: a, h₁, h₂ => by
    have ih := two_comparings_are_other_than_at_their_strings_other_thans s₁ s₂ a
      (by simpa using h₁) (by simpa using h₂)
    simp only [comparing, List.zipWith_cons_cons] at ih ⊢
    rw [ih]
    cases x₁ <;> cases x₂ <;> cases y <;> rfl
  | [], [], _ :: _, h₁, _ => by simp at h₁
  | _ :: _, _ :: _, [], h₁, _ => by simp at h₁
  | [], _ :: _, _, h₁, h₂ => by
    rw [List.length_nil] at h₁
    rw [List.length_cons] at h₂
    omega
  | _ :: _, [], _, h₁, h₂ => by
    rw [List.length_cons] at h₁
    rw [List.length_nil] at h₂
    omega

/-! ## On spiral 3 -/

/-- On spiral 3, 2 is 3 less 1: the comparing's other-thans with N's string, with N added, are at
the self on 3 of the alternating's places at 1, from either start. -/
theorem on_spiral_3_the_other_thans_with_N_are_at_the_alternating_s_self :
    ∀ (s : List Bool),
      (onesOf (comparing s (alternatingFrom true s.length)) + numberingOf s) % 3 =
          onesOf (alternatingFrom true s.length) % 3 ∧
      (onesOf (comparing s (alternatingFrom false s.length)) + 2 * numberingOf s) % 3 =
          onesOf (alternatingFrom false s.length) % 3
  | [] => by simp [comparing, alternatingFrom, onesOf, numberingOf]
  | x :: s => by
    obtain ⟨ih₁, ih₂⟩ := on_spiral_3_the_other_thans_with_N_are_at_the_alternating_s_self s
    simp only [List.length_cons, alternatingFrom, comparing, List.zipWith_cons_cons, onesOf,
      numberingOf, Bool.not_true, Bool.not_false] at ih₁ ih₂ ⊢
    cases x <;> simp at ih₁ ih₂ ⊢ <;> omega

/-- The comparing's other-thans carry N's self on 3: with n places, N's self on 3 is the
alternating's places at 1, less the other-thans, on spiral 3. -/
theorem on_spiral_3_the_comparing_s_other_thans_carry_N_s_self {n : Nat} {s : List Bool}
    (h : s.length = n) :
    (onesOf (comparing s (alternatingFrom true n)) + numberingOf s) % 3 =
      onesOf (alternatingFrom true n) % 3 := by
  subst h
  exact (on_spiral_3_the_other_thans_with_N_are_at_the_alternating_s_self s).1

/-- On spiral 3 the other-thans follow N's self on 3 alone: two strings of n places with N at the
same self on 3 have their other-thans at the same self on 3. -/
theorem on_spiral_3_the_other_thans_follow_N_s_self_on_3_alone {n : Nat} {s₁ s₂ : List Bool}
    (h₁ : s₁.length = n) (h₂ : s₂.length = n) (h : numberingOf s₁ % 3 = numberingOf s₂ % 3) :
    onesOf (comparing s₁ (alternatingFrom true n)) % 3 =
      onesOf (comparing s₂ (alternatingFrom true n)) % 3 := by
  have e₁ := on_spiral_3_the_comparing_s_other_thans_carry_N_s_self h₁
  have e₂ := on_spiral_3_the_comparing_s_other_thans_carry_N_s_self h₂
  omega

/-- A prime is two or more, at 0 on its own spiral and 1's alone. -/
def IsPrime (p : Nat) : Prop := 2 ≤ p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

/-- For p and q prime past 3, N = p × q is at 1 on spiral 3 if p and q are alike on 3, and only if
they are; else N is at 2 on it. -/
theorem for_p_and_q_past_3_N_is_at_1_on_3_if_they_are_alike_on_3 {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hp3 : 3 < p) (hq3 : 3 < q) :
    ((p * q) % 3 = 1 ↔ p % 3 = q % 3) ∧ (p * q) % 3 ≠ 0 := by
  have h3 : ∀ r, IsPrime r → 3 < r → r % 3 = 1 ∨ r % 3 = 2 := by
    intro r hr hr3
    have : r % 3 ≠ 0 := by
      intro h0
      rcases hr.2 3 (Nat.dvd_of_mod_eq_zero h0) with h | h <;> omega
    omega
  rw [Nat.mul_mod]
  rcases h3 p hp hp3 with hp' | hp' <;> rcases h3 q hq hq3 with hq' | hq' <;>
    simp [hp', hq']

/-! ## At the low strings -/

/-- n places of N, its lowest place at the start. -/
def placesOf : Nat → Nat → List Bool
  | 0, _ => []
  | n + 1, N => (N % 2 == 1) :: placesOf n (N / 2)

/-- At 35, 77, 143, 161 and 187, eight places apiece: the strings are the N, the alternating has 4
places at 1, and the other-thans with N are at 1 on spiral 3; 187 = 11 × 17 alone has 11 and 17
alike on 3, at 2, and N at 1 on 3. -/
theorem at_the_low_strings_of_eight_places :
    (∀ N ∈ [35, 77, 143, 161, 187], numberingOf (placesOf 8 N) = N ∧
      (onesOf (comparing (placesOf 8 N) (alternatingFrom true 8)) + N) % 3 = 1) ∧
    onesOf (alternatingFrom true 8) = 4 ∧
    (35 % 3, 77 % 3, 143 % 3, 161 % 3, 187 % 3) = (2, 2, 2, 2, 1) ∧
    (5 % 3, 7 % 3, 11 % 3, 13 % 3, 17 % 3, 23 % 3) = (2, 1, 2, 1, 2, 2) := by
  decide +kernel

end Comparing

#print axioms Comparing.the_alternating_has_as_many_places_as_asked
#print axioms Comparing.compared_twice_a_string_is_itself_again
#print axioms Comparing.the_comparing_with_two_s_alternating_is_one_to_one
#print axioms Comparing.two_comparings_are_other_than_at_their_strings_other_thans
#print axioms Comparing.on_spiral_3_the_other_thans_with_N_are_at_the_alternating_s_self
#print axioms Comparing.on_spiral_3_the_comparing_s_other_thans_carry_N_s_self
#print axioms Comparing.on_spiral_3_the_other_thans_follow_N_s_self_on_3_alone
#print axioms Comparing.for_p_and_q_past_3_N_is_at_1_on_3_if_they_are_alike_on_3
#print axioms Comparing.at_the_low_strings_of_eight_places
