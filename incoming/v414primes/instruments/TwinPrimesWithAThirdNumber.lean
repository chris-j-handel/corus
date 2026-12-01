/-
Twin primes with a third number: the six decides which third numbers can be primes with twins,
at all twins; whether they come again and again without end is open.
v414primes, 1 December 2026. Lean 4.33.1, no library.   lean TwinPrimesWithAThirdNumber.lean

At a partner's word of 1 December, 11:20: twin primes with any third number. Twin primes past 3 are
the two other-parities around a six's 0, 6m - 1 and 6m + 1. A third number p + k is at a place of
the six; at its places 0, 2, 3 and 4, 2 or 3 arrives, and at 1 and 5 neither. Decided here at all
numbers: past 3, a third prime with twins p and p + 2 is at a k with remainder 0 or 2 by 6. Gone
through: at all such k up to 120, twins with a third prime at p + k, found below 20. Open from Hardy
and Littlewood, 1923, and from Landau's twins, 1912: at all such k, again and again without end.
Names here are same-existing names with no authority over the all or none at all rigorizing: the
theorems are of the numbers, whatever their names.
-/

/-- A prime, as at `ThePrimesAreTheBetweens.lean`. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- A prime past 3 has neither 2 nor 3 arriving at it. -/
theorem past_three_neither_two_nor_three (q : Nat) (hq : Prime q) (h : 3 < q) :
    q % 2 ≠ 0 ∧ q % 3 ≠ 0 :=
  ⟨hq.2 2 (by omega) (by omega), hq.2 3 (by omega) (by omega)⟩

/-- A number's place in the six, from its remainders by 2 and by 3. -/
theorem place_in_the_six (n : Nat) :
    n % 6 < 6 ∧ n % 6 % 2 = n % 2 ∧ n % 6 % 3 = n % 3 :=
  ⟨Nat.mod_lt _ (by decide), Nat.mod_mod_of_dvd n (by decide), Nat.mod_mod_of_dvd n (by decide)⟩

/-- **Twin primes past 3 are the two other-parities around a six's 0: p has remainder 5 by 6.** -/
theorem twins_past_three_are_around_a_six_s_0 (p : Nat) (hp : Prime p) (hq : Prime (p + 2))
    (h5 : 5 ≤ p) : p % 6 = 5 := by
  have a := past_three_neither_two_nor_three p hp (by omega)
  have b := past_three_neither_two_nor_three (p + 2) hq (by omega)
  have h2 : p % 2 = 1 := by omega
  have h3 : p % 3 = 2 := by omega
  obtain ⟨hlt, e2, e3⟩ := place_in_the_six p
  rw [h2] at e2
  rw [h3] at e3
  generalize p % 6 = r at *
  omega

/-- **A third prime after twins past 3: at p + k, k has remainder 0 or 2 by 6.** At the other k, 2
or 3 arrives at p + k. -/
theorem a_third_prime_after_twins (p k : Nat) (hp : Prime p) (hq : Prime (p + 2)) (h5 : 5 ≤ p)
    (hk : Prime (p + k)) : k % 6 = 0 ∨ k % 6 = 2 := by
  have h6 := twins_past_three_are_around_a_six_s_0 p hp hq h5
  have c := past_three_neither_two_nor_three (p + k) hk (by omega)
  have hp2 : p % 2 = 1 := by omega
  have hp3 : p % 3 = 2 := by omega
  have k2 : k % 2 = 0 := by omega
  have k3 : k % 3 ≠ 1 := by omega
  obtain ⟨hlt, e2, e3⟩ := place_in_the_six k
  rw [k2] at e2
  generalize k % 6 = r at *
  omega

/-- **A third prime before twins past 3: at p − k, past 3, k has remainder 0 or 4 by 6.** -/
theorem a_third_prime_before_twins (p k : Nat) (hp : Prime p) (hq : Prime (p + 2)) (h5 : 5 ≤ p)
    (hk : k < p) (hk3 : 3 < p - k) (hpk : Prime (p - k)) : k % 6 = 0 ∨ k % 6 = 4 := by
  have h6 := twins_past_three_are_around_a_six_s_0 p hp hq h5
  have c := past_three_neither_two_nor_three (p - k) hpk hk3
  have hp2 : p % 2 = 1 := by omega
  have hp3 : p % 3 = 2 := by omega
  have k2 : k % 2 = 0 := by omega
  have k3 : k % 3 ≠ 2 := by omega
  obtain ⟨hlt, e2, e3⟩ := place_in_the_six k
  rw [k2] at e2
  generalize k % 6 = r at *
  omega

/-- **At twins 3 and 5 alone, a third prime is at a k with remainder 4 by 6**: 3, 5 and 7, and 3, 5
and 13; at all twins past 3, at none. -/
theorem at_three_alone_a_third_at_four_by_six :
    Prime 3 ∧ Prime 5 ∧ Prime (3 + 4) ∧ Prime (3 + 10) ∧
    (∀ p k, Prime p → Prime (p + 2) → k % 6 = 4 → Prime (p + k) → p = 3) := by
  refine ⟨by decide, by decide, by decide, by decide, fun p k hp hq hk hpk => ?_⟩
  if h5 : 5 ≤ p then
    have := a_third_prime_after_twins p k hp hq h5 hpk
    omega
  else
    have h2 := hp.1
    have : p = 2 ∨ p = 3 ∨ p = 4 := by omega
    rcases this with h | h | h
    · subst h
      exact absurd hq (by decide)
    · exact h
    · subst h
      exact absurd hp (by decide)

/-- **Gone through: at all k from 1 to 120 with remainder 0 or 2 by 6, twins past 3 with a third
prime at p + k, found below 20.** -/
theorem the_thirds_to_120_are_found :
    ∀ k, k < 121 → (k % 6 = 0 ∨ k % 6 = 2) → 0 < k →
      ∃ p, p < 20 ∧ 5 ≤ p ∧ Prime p ∧ Prime (p + 2) ∧ Prime (p + k) := by
  decide +kernel

/-- **Twin primes with any third number: the six decides.** Past 3, a third prime after twins is at
a k with remainder 0 or 2 by 6, and at all such k up to 120 one is found. -/
theorem twin_primes_with_a_third_number :
    (∀ p k, Prime p → Prime (p + 2) → 5 ≤ p → Prime (p + k) → k % 6 = 0 ∨ k % 6 = 2) ∧
    (∀ k, k < 121 → (k % 6 = 0 ∨ k % 6 = 2) → 0 < k →
      ∃ p, p < 20 ∧ 5 ≤ p ∧ Prime p ∧ Prime (p + 2) ∧ Prime (p + k)) :=
  ⟨a_third_prime_after_twins, the_thirds_to_120_are_found⟩

#print axioms past_three_neither_two_nor_three
#print axioms place_in_the_six
#print axioms twins_past_three_are_around_a_six_s_0
#print axioms a_third_prime_after_twins
#print axioms a_third_prime_before_twins
#print axioms at_three_alone_a_third_at_four_by_six
#print axioms the_thirds_to_120_are_found
#print axioms twin_primes_with_a_third_number
