namespace Discovering

/-- The self at 1 on p's spiral and 0 on q's, and the self at 0 on p's spiral and 1 on q's, add up
to N with 1 added: the gathering is their middle. -/
theorem the_selves_at_1_and_0_add_up_to_N_with_1_added {p q a b : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (ha : a < p * q) (hb : b < p * q)
    (ha1 : a % p = 1) (ha0 : a % q = 0) (hb0 : b % p = 0) (hb1 : b % q = 1) :
    a + b = p * q + 1 ∧ middle a b = middle 1 (p * q) := by
  have hapos : 1 ≤ a := by
    rcases Nat.eq_zero_or_pos a with h | h
    · rw [h, Nat.zero_mod] at ha1
      omega
    · exact h
  have hbpos : 1 ≤ b := by
    rcases Nat.eq_zero_or_pos b with h | h
    · rw [h, Nat.zero_mod] at hb1
      omega
    · exact h
  have hsp : (a + b) % p = 1 % p := by
    rw [Nat.add_mod, ha1, hb0, Nat.add_zero]
  have hsq : (a + b) % q = 1 % q := by
    rw [Nat.add_mod, ha0, hb1, Nat.zero_add]
  have h0p : (a + b - 1) % p = 0 := Nat.sub_mod_eq_zero_of_mod_eq hsp
  have h0q : (a + b - 1) % q = 0 := Nat.sub_mod_eq_zero_of_mod_eq hsq
  have hsum : a + b = p * q + 1 := by
    rcases Nat.lt_or_ge (a + b - 1) (p * q) with hlt | hge
    · have h0 := no_two_selves_of_N_have_the_same_self_on_p_s_spiral_and_on_q_s_spiral hp hq hpq hlt
        (show 0 < p * q by omega) (by rw [h0p, Nat.zero_mod]) (by rw [h0q, Nat.zero_mod])
      omega
    · have hlt' : a + b - 1 - p * q < p * q := by omega
      have h1p : (a + b - 1 - p * q) % p = 0 % p := by
        rw [Nat.zero_mod]
        exact Nat.sub_mod_eq_zero_of_mod_eq (by rw [h0p, Nat.mul_mod_right])
      have h1q : (a + b - 1 - p * q) % q = 0 % q := by
        rw [Nat.zero_mod]
        exact Nat.sub_mod_eq_zero_of_mod_eq (by rw [h0q, Nat.mul_mod_left])
      have h0 := no_two_selves_of_N_have_the_same_self_on_p_s_spiral_and_on_q_s_spiral hp hq hpq hlt'
        (show 0 < p * q by omega) h1p h1q
      omega
  refine ⟨hsum, ?_⟩
  unfold middle
  omega

/-- At 15, the selves at 1 and 0 are 10 and 6, and their middle is 8, the gathering; at 161, they
are 92 and 70, and their middle is 81. -/
theorem at_15_and_161_the_selves_at_1_and_0 :
    10 % 3 = 1 ∧ 10 % 5 = 0 ∧ 6 % 3 = 0 ∧ 6 % 5 = 1 ∧ 10 + 6 = 15 + 1 ∧
    middle 10 6 = 8 ∧ middle 1 15 = 8 ∧
    92 % 7 = 1 ∧ 92 % 23 = 0 ∧ 70 % 7 = 0 ∧ 70 % 23 = 1 ∧ 92 + 70 = 161 + 1 ∧
    middle 92 70 = 81 ∧ middle 1 161 = 81 := by decide

/-- On a prime's spiral, a times-itself at 1 is the times-itself of a numbering at 1 or at the prime
less 1. -/
theorem a_times_itself_at_1_on_a_prime_s_spiral {p x : Nat} (hp : IsPrime p) :
    x * x % p = 1 ↔ x % p = 1 ∨ x % p = p - 1 := by
  have hp2 := hp.1
  constructor
  · intro h
    have hx0 : 1 ≤ x := by
      rcases Nat.eq_zero_or_pos x with h0 | h0
      · rw [h0] at h
        simp at h
      · exact h0
    have hd : p ∣ (x - 1) * (x + 1) := by
      have hsq : (x - 1) * (x + 1) = x * x - 1 := by
        obtain ⟨y, rfl⟩ : ∃ y, x = y + 1 := ⟨x - 1, by omega⟩
        simp only [Nat.add_sub_cancel]
        grind
      rw [hsq]
      exact Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq (by
        rw [h, Nat.mod_eq_of_lt (by omega)]))
    rcases a_product_at_0_on_a_prime_s_spiral hp hd with h1 | h1
    · left
      obtain ⟨c, hc⟩ := h1
      rw [show x = p * c + 1 by omega, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega)]
    · right
      obtain ⟨c, hc⟩ := h1
      have hc1 : 1 ≤ c := by
        rcases Nat.eq_zero_or_pos c with h0 | h0
        · rw [h0, Nat.mul_zero] at hc
          omega
        · exact h0
      have e : p * (c - 1) = p * c - p := Nat.mul_sub_one p c
      have hpc : p ≤ p * c := Nat.le_mul_of_pos_right p hc1
      have hx : x = p * (c - 1) + (p - 1) := by
        rw [e]
        omega
      rw [hx, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega)]
  · rintro (h | h)
    · rw [Nat.mul_mod, h, Nat.one_mul, Nat.mod_eq_of_lt (by omega)]
    · rw [Nat.mul_mod, h]
      obtain ⟨r, rfl⟩ : ∃ r, p = r + 2 := ⟨p - 2, by omega⟩
      have e : (r + 2 - 1) * (r + 2 - 1) = (r + 2) * r + 1 := by
        rw [show r + 2 - 1 = r + 1 by omega]
        grind
      rw [e, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega)]

/-- At N = p × q, a self's times itself is at 1 on N's spiral if and only if the self is at 1 or
at the prime less 1 on p's spiral, and at 1 or at the prime less 1 on q's: four selves, 1, N less
1, and the two whose selves on the two spirals differ. -/
theorem the_four_selves_whose_times_itself_is_at_1 {p q x : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) :
    x * x % (p * q) = 1 ↔ (x % p = 1 ∨ x % p = p - 1) ∧ (x % q = 1 ∨ x % q = q - 1) := by
  have hp2 := hp.1
  have hq2 := hq.1
  have hN1 : 1 < p * q := by
    have : 2 * 2 ≤ p * q := Nat.mul_le_mul hp2 hq2
    omega
  rw [← a_times_itself_at_1_on_a_prime_s_spiral hp, ← a_times_itself_at_1_on_a_prime_s_spiral hq]
  constructor
  · intro h
    constructor
    · rw [← Nat.mod_mul_right_mod (x * x) p q, h, Nat.mod_eq_of_lt (by omega)]
    · rw [← Nat.mod_mul_left_mod (x * x) p q, h, Nat.mod_eq_of_lt (by omega)]
  · rintro ⟨h1, h2⟩
    apply no_two_selves_of_N_have_the_same_self_on_p_s_spiral_and_on_q_s_spiral hp hq hpq (Nat.mod_lt _ (by omega)) hN1
    · rw [Nat.mod_mul_right_mod, h1, Nat.mod_eq_of_lt (by omega)]
    · rw [Nat.mod_mul_left_mod, h2, Nat.mod_eq_of_lt (by omega)]

/-- At 15, 3 × 5, the four selves whose times itself is at 1 on 15's spiral are 1, 4, 11 and 14;
the selves at 1 and 0 are 10 and 6, and 4, at 1 on 3's spiral and at 4 on 5's, with 1 added is 5,
twice 10 on 15's spiral. At 3,027, 3 × 1,009, they are 1, 1,010, 2,017 and 3,026; the selves at 1
and 0 are 1,009 and 2,019, and 2,017, at 1 on 3's spiral and at 1,008 on 1,009's, with 1 added is
2,018, twice 1,009. -/
theorem at_15_and_3027_the_four_selves :
    (List.range 15).filter (fun x => x * x % 15 = 1) = [1, 4, 11, 14] ∧
    4 % 3 = 1 ∧ 4 % 5 = 4 ∧ (10 + 10) % 15 = 4 + 1 ∧
    (List.range 3027).filter (fun x => x * x % 3027 = 1) = [1, 1010, 2017, 3026] ∧
    1009 % 3 = 1 ∧ 1009 % 1009 = 0 ∧ 2019 % 3 = 0 ∧ 2019 % 1009 = 1 ∧
    2017 % 3 = 1 ∧ 2017 % 1009 = 1008 ∧ 1009 + 1009 = 2017 + 1 := by
  decide +kernel

end Discovering

#print axioms Discovering.the_selves_at_1_and_0_add_up_to_N_with_1_added
#print axioms Discovering.at_15_and_161_the_selves_at_1_and_0
#print axioms Discovering.a_times_itself_at_1_on_a_prime_s_spiral
#print axioms Discovering.the_four_selves_whose_times_itself_is_at_1
#print axioms Discovering.at_15_and_3027_the_four_selves