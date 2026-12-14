/-!
# Same-existings
for *Discovering Two Primes from their Product*, Natural Intelligence is living at corus.me

Lean 4 and its own library alone. The sentences of the Now-existings are theorems here or
namings, checked by Lean's kernel. v415rigor: a theorem's name is its sentence's words, and its
statement says what its sentence says, no more and no less.
-/

namespace Discovering

/-- A **prior-sequencing** on a spiral of k selves: a self's next, the next of its last self being 0. -/
def nextOnSpiral (k x : Nat) : Nat := if x + 1 = k then 0 else x + 1

/-- A numbering's **self on a spiral**: that spiral's prior-sequencing from 0 at that numbering. -/
def selfOnSpiral (k : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => nextOnSpiral k (selfOnSpiral k n)

/-- A numbering's self on k's spiral is Lean's `n % k`. -/
theorem a_numbering_s_self_on_a_spiral (k n : Nat) : selfOnSpiral k n = n % k := by
  induction n with
  | zero => simp [selfOnSpiral]
  | succ n ih =>
    show nextOnSpiral k (selfOnSpiral k n) = (n + 1) % k
    rw [ih]
    unfold nextOnSpiral
    rcases Nat.eq_zero_or_pos k with hk | hk
    · subst hk
      simp
    · rw [← Nat.mod_add_mod n k 1]
      split
      · rename_i h
        rw [h, Nat.mod_self]
      · rename_i h
        have := Nat.mod_lt n hk
        rw [Nat.mod_eq_of_lt (show n % k + 1 < k by omega)]

/-- A numbering at 0 on k's spiral is Lean's `k ∣ n`. -/
theorem at_0_on_a_spiral (k n : Nat) : selfOnSpiral k n = 0 ↔ k ∣ n := by
  rw [a_numbering_s_self_on_a_spiral]
  exact ⟨fun h => Nat.dvd_of_mod_eq_zero h, fun h => Nat.mod_eq_zero_of_dvd h⟩

/-- A numbering's spiral is its own number of selves: a numbering s short of k is at the self s,
and k is at 0. -/
theorem a_numbering_s_spiral_is_its_own_number_of_selves (k : Nat) :
    (∀ s, s < k → selfOnSpiral k s = s) ∧ selfOnSpiral k k = 0 := by
  refine ⟨fun s hs => ?_, ?_⟩
  · rw [a_numbering_s_self_on_a_spiral, Nat.mod_eq_of_lt hs]
  · rw [a_numbering_s_self_on_a_spiral, Nat.mod_self]

/-- A **prime**: two or more, at 0 on its own spiral and 1's alone, by Lean's `∣`. -/
def IsPrime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, d ∣ n → d = 1 ∨ d = n

/-- A prime is two or more, at 0 on its own spiral and 1's alone: the naming `IsPrime`. -/
theorem a_prime_is_at_0_on_its_own_spiral_and_1_s_alone (n : Nat) :
    IsPrime n ↔ 2 ≤ n ∧ ∀ k, selfOnSpiral k n = 0 ↔ k = 1 ∨ k = n := by
  constructor
  · rintro ⟨h2, hd⟩
    refine ⟨h2, fun k => ⟨fun h0 => hd k ((at_0_on_a_spiral k n).1 h0), ?_⟩⟩
    rintro (h | h)
    · rw [h, a_numbering_s_self_on_a_spiral, Nat.mod_one]
    · rw [h, a_numbering_s_self_on_a_spiral, Nat.mod_self]
  · rintro ⟨h2, hk⟩
    exact ⟨h2, fun d hd => (hk d).1 ((at_0_on_a_spiral d n).2 hd)⟩

/-- At 161, 7 × 23: 161 is at 0 on 7's spiral and on 23's, and at 2 on 3's; 7 is at 0 on 7's
spiral. -/
theorem at_161_the_selves_on_the_spirals :
    selfOnSpiral 7 161 = 0 ∧ selfOnSpiral 23 161 = 0 ∧ selfOnSpiral 3 161 = 2 ∧
    selfOnSpiral 7 7 = 0 := by
  decide +kernel

/-- The **middle** of two numberings: with itself added, the two added, for an even sum. -/
def middle (a b : Nat) : Nat := (a + b) / 2

/-- The **reach** from a to b: with itself added, b less a, for an even b less a. -/
def reach (a b : Nat) : Nat := (b - a) / 2

/-! ## Prior-existings: p and q prime, p less than q, N = p × q, N odd. -/

/-- N is odd: p and q are odd. -/
theorem p_and_q_are_odd {p q : Nat} (hN : (p * q) % 2 = 1) : p % 2 = 1 ∧ q % 2 = 1 := by
  rw [Nat.mul_mod] at hN
  rcases Nat.mod_two_eq_zero_or_one p with hp | hp <;>
  rcases Nat.mod_two_eq_zero_or_one q with hq | hq <;>
  simp_all

/-! ## Now-existings -/

/-- No two selves of N have the same self on p's spiral and the same self on q's spiral. -/
theorem no_two_selves_of_N_have_the_same_self_on_p_s_spiral_and_on_q_s_spiral {p q a b : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q)
    (ha : a < p * q) (hb : b < p * q) (h1 : a % p = b % p) (h2 : a % q = b % q) : a = b := by
  have hcop : Nat.gcd p q = 1 := by
    rcases hp.2 _ (Nat.gcd_dvd_left p q) with h | h
    · exact h
    · exfalso
      have hpq' : p ∣ q := h ▸ Nat.gcd_dvd_right p q
      rcases hq.2 p hpq' with h' | h'
      · have := hp.1; omega
      · omega
  have key : ∀ x y, x ≤ y → y < p * q → x % p = y % p → x % q = y % q → x = y := by
    intro x y hxy hy hxp hxq
    have dp : p ∣ y - x := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hxp.symm)
    have dq : q ∣ y - x := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hxq.symm)
    have dpq : p * q ∣ y - x := Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop dp dq
    have : y - x = 0 := Nat.eq_zero_of_dvd_of_lt dpq (by omega)
    omega
  rcases Nat.le_total a b with h | h
  · exact key a b h hb h1 h2
  · exact (key b a h ha h1.symm h2.symm).symm

/-- All the numberings short of n are in a list of different numberings, all short of n and n or
more of them. -/
theorem all_short_of_n_are_in {n : Nat} {l : List Nat} (hn : l.Nodup)
    (hb : ∀ x ∈ l, x < n) (hl : n ≤ l.length) : ∀ k, k < n → k ∈ l := by
  intro k hk
  apply Classical.byContradiction
  intro hkl
  have hsub : l ⊆ (List.range n).erase k := by
    intro x hx
    have hxk : x ≠ k := fun h => hkl (h ▸ hx)
    exact (List.mem_erase_of_ne hxk).2 (List.mem_range.2 (hb x hx))
  have h1 := List.Nodup.length_le_of_subset hn hsub
  rw [List.length_erase_of_mem (List.mem_range.2 hk), List.length_range] at h1
  omega

/-- Different numberings stay different under a map that puts no two of them at one numbering. -/
theorem different_numberings_stay_different {f : Nat → Nat} {l : List Nat} (hn : l.Nodup)
    (hi : ∀ x ∈ l, ∀ y ∈ l, f x = f y → x = y) : (l.map f).Nodup := by
  induction l with
  | nil => exact List.nodup_nil
  | cons a t ih =>
    rw [List.nodup_cons] at hn
    rw [List.map_cons, List.nodup_cons]
    refine ⟨fun hm => ?_, ih hn.2 (fun x hx y hy h =>
      hi x (List.mem_cons_of_mem _ hx) y (List.mem_cons_of_mem _ hy) h)⟩
    rcases List.mem_map.1 hm with ⟨b, hb, hfb⟩
    have hba := hi b (List.mem_cons_of_mem _ hb) a List.mem_cons_self hfb
    exact hn.1 (hba ▸ hb)

/-- Two selves as one numbering: from u + v × q, with u short of q, u and v again. -/
theorem two_selves_as_one_numbering {q u v w z : Nat} (hu : u < q) (hw : w < q)
    (h : u + v * q = w + z * q) : u = w ∧ v = z := by
  have hq : 0 < q := by omega
  constructor
  · have h1 := congrArg (· % q) h
    simp only [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hu, Nat.mod_eq_of_lt hw] at h1
    exact h1
  · have h2 := congrArg (· / q) h
    simp only [Nat.add_mul_div_right _ _ hq, Nat.div_eq_of_lt hu, Nat.div_eq_of_lt hw,
      Nat.zero_add] at h2
    exact h2

/-- Any self on p's spiral with any self on q's spiral is one self of N. -/
theorem any_self_on_p_s_spiral_with_any_self_on_q_s_spiral_is_one_self_of_N {p q x y : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (hx : x < p) (hy : y < q) : ∃ a, a < p * q ∧ a % p = x ∧ a % q = y := by
  have hp0 : 0 < p := by have := hp.1; omega
  have hq0 : 0 < q := by have := hq.1; omega
  have hbound : ∀ u v, u < q → v < p → u + v * q < p * q := by
    intro u v hu hv
    have h := Nat.mul_le_mul_right q (show v + 1 ≤ p from hv)
    rw [Nat.add_mul, Nat.one_mul] at h
    omega
  have hnodup : ((List.range (p * q)).map (fun a => a % q + a % p * q)).Nodup := by
    apply different_numberings_stay_different List.nodup_range
    intro a ha b hb hab
    rw [List.mem_range] at ha hb
    obtain ⟨h1, h2⟩ := two_selves_as_one_numbering (Nat.mod_lt a hq0) (Nat.mod_lt b hq0) hab
    exact no_two_selves_of_N_have_the_same_self_on_p_s_spiral_and_on_q_s_spiral hp hq hpq ha hb h2 h1
  have hlt : ∀ k ∈ (List.range (p * q)).map (fun a => a % q + a % p * q), k < p * q := by
    intro k hk
    rcases List.mem_map.1 hk with ⟨a, _, rfl⟩
    exact hbound _ _ (Nat.mod_lt a hq0) (Nat.mod_lt a hp0)
  have hlen : p * q ≤ ((List.range (p * q)).map (fun a => a % q + a % p * q)).length := by
    simp
  have hk := all_short_of_n_are_in hnodup hlt hlen (y + x * q) (hbound y x hy hx)
  rcases List.mem_map.1 hk with ⟨a, ha, hga⟩
  obtain ⟨h1, h2⟩ := two_selves_as_one_numbering (Nat.mod_lt a hq0) hy hga
  exact ⟨a, List.mem_range.1 ha, h2, h1⟩

/-! ## R22: the three together, on N bi-folded, 2 × p × q selves -/

/-- 2 and an odd numbering are together at 0 on 1's spiral alone. -/
theorem two_and_an_odd_numbering_are_together_at_0_on_1_s_spiral_alone {n : Nat}
    (hn : n % 2 = 1) : ∀ k, k ∣ 2 → k ∣ n → k = 1 := by
  intro k h2 hk
  have hle : k ≤ 2 := Nat.le_of_dvd (by decide) h2
  have hk0 : k ≠ 0 := by
    rintro rfl
    have := Nat.eq_zero_of_zero_dvd h2
    omega
  rcases (show k = 1 ∨ k = 2 by omega) with h | h
  · exact h
  · subst h
    have := Nat.mod_eq_zero_of_dvd hk
    omega

/-- On N bi-folded, 2 × p × q selves, no two selves have the same place in two's alternating, the
same self on p's spiral and the same self on q's. -/
theorem no_two_selves_of_N_bi_folded_have_the_same_place_in_two_s_alternating_and_selves_on_p_s_and_q_s_spirals
    {p q a b : Nat} (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hN : (p * q) % 2 = 1)
    (ha : a < 2 * (p * q)) (hb : b < 2 * (p * q))
    (h0 : a % 2 = b % 2) (h1 : a % p = b % p) (h2 : a % q = b % q) : a = b := by
  have hcop : Nat.gcd p q = 1 := by
    rcases hp.2 _ (Nat.gcd_dvd_left p q) with h | h
    · exact h
    · exfalso
      have hpq' : p ∣ q := h ▸ Nat.gcd_dvd_right p q
      rcases hq.2 p hpq' with h' | h'
      · have := hp.1; omega
      · omega
  have hcop2 : Nat.gcd 2 (p * q) = 1 :=
    two_and_an_odd_numbering_are_together_at_0_on_1_s_spiral_alone hN _
      (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right _ _)
  have key : ∀ x y, x ≤ y → y < 2 * (p * q) → x % 2 = y % 2 → x % p = y % p →
      x % q = y % q → x = y := by
    intro x y hxy hy hx2 hxp hxq
    have d2 : 2 ∣ y - x := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hx2.symm)
    have dp : p ∣ y - x := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hxp.symm)
    have dq : q ∣ y - x := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hxq.symm)
    have dpq : p * q ∣ y - x := Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop dp dq
    have d2pq : 2 * (p * q) ∣ y - x := Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop2 d2 dpq
    have : y - x = 0 := Nat.eq_zero_of_dvd_of_lt d2pq (by omega)
    omega
  rcases Nat.le_total a b with h | h
  · exact key a b h hb h0 h1 h2
  · exact (key b a h ha h0.symm h1.symm h2.symm).symm

/-- On N bi-folded, 2 × p × q selves, a place in two's alternating, a self on p's spiral and one
on q's are one self. -/
theorem a_place_in_two_s_alternating_a_self_on_p_s_spiral_and_one_on_q_s_are_one_self_of_N_bi_folded
    {p q x y z : Nat} (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hN : (p * q) % 2 = 1)
    (hx : x < 2) (hy : y < p) (hz : z < q) :
    ∃ a, a < 2 * (p * q) ∧ a % 2 = x ∧ a % p = y ∧ a % q = z := by
  obtain ⟨c, hc, hcp, hcq⟩ :=
    any_self_on_p_s_spiral_with_any_self_on_q_s_spiral_is_one_self_of_N hp hq hpq hy hz
  by_cases h : c % 2 = x
  · exact ⟨c, by omega, h, hcp, hcq⟩
  · refine ⟨c + p * q, by omega, by omega, ?_, ?_⟩
    · rw [Nat.add_mul_mod_self_left]
      exact hcp
    · rw [Nat.add_mul_mod_self_right]
      exact hcq

/-- R22, the three together: on N bi-folded, 2 × p × q selves, a place in two's alternating, a
self on p's spiral and one on q's are one self, and no other self has all three the same. -/
theorem the_three_together_on_N_bi_folded {p q x y z : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (hN : (p * q) % 2 = 1) (hx : x < 2) (hy : y < p) (hz : z < q) :
    ∃ a, (a < 2 * (p * q) ∧ a % 2 = x ∧ a % p = y ∧ a % q = z) ∧
      ∀ b, b < 2 * (p * q) → b % 2 = x → b % p = y → b % q = z → b = a := by
  obtain ⟨a, ha, h0, h1, h2⟩ :=
    a_place_in_two_s_alternating_a_self_on_p_s_spiral_and_one_on_q_s_are_one_self_of_N_bi_folded hp hq hpq hN
      hx hy hz
  exact ⟨a, ⟨ha, h0, h1, h2⟩, fun b hb b0 b1 b2 =>
    no_two_selves_of_N_bi_folded_have_the_same_place_in_two_s_alternating_and_selves_on_p_s_and_q_s_spirals hp hq hpq hN
      hb ha (b0.trans h0.symm) (b1.trans h1.symm) (b2.trans h2.symm)⟩

/-- At 15, the three of A19 are 2, 3 and 5: on 30 selves, no two selves have all three the same,
and any three are one self. -/
theorem at_15_the_three_together_on_30_selves :
    (∀ a, a < 30 → ∀ b, b < 30 → a % 2 = b % 2 → a % 3 = b % 3 → a % 5 = b % 5 → a = b) ∧
    (∀ x, x < 2 → ∀ y, y < 3 → ∀ z, z < 5 →
      ∃ a, a < 30 ∧ a % 2 = x ∧ a % 3 = y ∧ a % 5 = z) := by
  refine ⟨?_, ?_⟩ <;> decide +kernel

/-- p other-than q is a Prior-existing of R22: at 3 × 3, on 18 selves, 0 and 6 have all three
the same. -/
theorem at_3_times_3_two_selves_have_all_three_the_same :
    0 % 2 = 6 % 2 ∧ 0 % 3 = 6 % 3 ∧ (0 : Nat) ≠ 6 ∧ 6 < 2 * (3 * 3) := by
  decide

/-- N odd is a Prior-existing of R22: at 2 × 3, on 12 selves, 0 and 6 have all three the
same. -/
theorem at_2_times_3_two_selves_have_all_three_the_same :
    0 % 2 = 6 % 2 ∧ 0 % 3 = 6 % 3 ∧ (0 : Nat) ≠ 6 ∧ 6 < 2 * (2 * 3) := by
  decide

/-- R22 rests on less than primes: at 2 × 5 × 9, 9 not prime, on 90 selves, no two selves have
all three the same, and any three are one self. -/
theorem at_2_times_5_times_9_the_three_together_on_90_selves :
    ¬ IsPrime 9 ∧
    (∀ a, a < 90 → ∀ b, b < 90 → a % 2 = b % 2 → a % 5 = b % 5 → a % 9 = b % 9 → a = b) ∧
    (∀ x, x < 2 → ∀ y, y < 5 → ∀ z, z < 9 →
      ∃ a, a < 90 ∧ a % 2 = x ∧ a % 5 = y ∧ a % 9 = z) := by
  refine ⟨?_, ?_, ?_⟩
  · rintro ⟨_, h⟩
    rcases h 3 ⟨3, rfl⟩ with h3 | h3 <;> omega
  · decide +kernel
  · decide +kernel

/-- p and q are odd: p + q and q less p are even. -/
theorem p_plus_q_and_q_less_p_are_even {p q : Nat}
    (hp : p % 2 = 1) (hq : q % 2 = 1) (hpq : p < q) :
    (p + q) % 2 = 0 ∧ (q - p) % 2 = 0 := by
  omega

/-- Two spirals **coupling along**: a's selves, then b's selves after them, after the last self,
the self at the opening again: a spiral of a + b selves. A self is its spiral's tag, 0 or 1, with its
self on that spiral. -/
def couplingAlong (a b : Nat) : List (Nat × Nat) :=
  (List.range a).map (fun s => (0, s)) ++ (List.range b).map (fun s => (1, s))

/-- p's spiral and q's spiral coupling along are p + q selves, no two the same, an even spiral. -/
theorem p_s_spiral_and_q_s_spiral_coupling_along_are_p_plus_q_selves_an_even_spiral {p q : Nat}
    (hp : p % 2 = 1) (hq : q % 2 = 1) :
    (couplingAlong p q).length = p + q ∧ (couplingAlong p q).Nodup ∧ (p + q) % 2 = 0 := by
  refine ⟨by simp [couplingAlong], ?_, by omega⟩
  unfold couplingAlong
  rw [List.nodup_append]
  refine ⟨List.Pairwise.map _ (fun a b h e => h (by simpa using e)) List.nodup_range,
    List.Pairwise.map _ (fun a b h e => h (by simpa using e)) List.nodup_range, ?_⟩
  intro x hx y hy hxy
  rw [List.mem_map] at hx hy
  obtain ⟨a, _, rfl⟩ := hx
  obtain ⟨b, _, rfl⟩ := hy
  simp at hxy

/-- p is the middle less the reach, and q is the middle with the reach added. -/
theorem p_and_q_from_the_middle_and_the_reach {p q : Nat}
    (hp : p % 2 = 1) (hq : q % 2 = 1) (hpq : p < q) :
    p = middle p q - reach p q ∧ q = middle p q + reach p q := by
  unfold middle reach
  omega

/-- N is the middle times itself less the reach times itself:
the middle times itself is N with the reach times itself added. -/
theorem the_middle_times_itself_is_N_with_the_reach_times_itself_added {p q : Nat}
    (hp : p % 2 = 1) (hq : q % 2 = 1) (hpq : p < q) :
    middle p q * middle p q = p * q + reach p q * reach p q := by
  obtain ⟨d, hd⟩ : ∃ d, q = p + 2 * d := ⟨(q - p) / 2, by omega⟩
  have hm : middle p q = p + d := by unfold middle; omega
  have hr : reach p q = d := by unfold reach; omega
  rw [hm, hr, hd]
  grind

/-- With a product at 0 on a prime's spiral, one of its two is at 0 on it. -/
theorem a_product_at_0_on_a_prime_s_spiral {p a b : Nat} (hp : IsPrime p) (h : p ∣ a * b) :
    p ∣ a ∨ p ∣ b := by
  by_cases ha : p ∣ a
  · exact Or.inl ha
  · right
    have hg : Nat.gcd p a = 1 := by
      rcases hp.2 _ (Nat.gcd_dvd_left p a) with h1 | h1
      · exact h1
      · exfalso
        exact ha (h1 ▸ Nat.gcd_dvd_right p a)
    exact Nat.Coprime.dvd_of_dvd_mul_left hg h

/-- p × q is a smaller times a larger in two ways alone: 1 times p × q, and p times q. -/
theorem p_times_q_two_ways_alone {p q a b : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (hab : a ≤ b) (h : a * b = p * q) :
    (a = 1 ∧ b = p * q) ∨ (a = p ∧ b = q) := by
  have hp2 := hp.1
  have hq2 := hq.1
  have hpd : p ∣ a * b := ⟨q, h⟩
  rcases a_product_at_0_on_a_prime_s_spiral hp hpd with ⟨k, hk⟩ | ⟨k, hk⟩
  · -- a = p × k: k × b = q
    have hkb : k * b = q := by
      apply Nat.eq_of_mul_eq_mul_left (show 0 < p by omega)
      rw [← Nat.mul_assoc, ← hk, h]
    rcases hq.2 k ⟨b, hkb.symm⟩ with hk1 | hkq
    · right
      rw [hk1, Nat.mul_one] at hk
      rw [hk1, Nat.one_mul] at hkb
      exact ⟨hk, hkb⟩
    · exfalso
      rw [hkq] at hkb
      have hb : b = 1 := by
        apply Nat.eq_of_mul_eq_mul_left (show 0 < q by omega)
        rw [hkb, Nat.mul_one]
      have : 2 * 2 ≤ p * q := Nat.mul_le_mul hp2 hq2
      rw [hk, hkq] at hab
      omega
  · -- b = p × k: a × k = q
    have hak : a * k = q := by
      apply Nat.eq_of_mul_eq_mul_left (show 0 < p by omega)
      rw [← h, hk]
      grind
    rcases hq.2 a ⟨k, hak.symm⟩ with ha1 | haq
    · left
      refine ⟨ha1, ?_⟩
      rw [ha1, Nat.one_mul] at hak
      rw [hk, hak]
    · have hk1 : k = 1 := by
        apply Nat.eq_of_mul_eq_mul_left (show 0 < q by omega)
        rw [← haq, hak, haq, Nat.mul_one]
      rw [hk1, Nat.mul_one] at hk
      right
      constructor <;> omega

/-- Only two middles have their times itself N with a times-itself added:
the middle of p and q, and the gathering, the middle of 1 and N. -/
theorem only_two_middles {p q m r : Nat} (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q)
    (h : m * m = p * q + r * r) :
    (m - r = p ∧ m + r = q) ∨ (m - r = 1 ∧ m + r = p * q) := by
  have hrm : r ≤ m := by
    apply Nat.le_of_not_lt
    intro hc
    have : m * m < r * r := Nat.mul_self_lt_mul_self hc
    omega
  obtain ⟨a, ha⟩ : ∃ a, m = r + a := ⟨m - r, by omega⟩
  have hsplit : a * (a + 2 * r) = p * q := by
    rw [ha] at h
    grind
  rcases p_times_q_two_ways_alone hp hq hpq (by omega : a ≤ a + 2 * r) hsplit with
    ⟨h1, h2⟩ | ⟨h1, h2⟩
  · right
    constructor <;> omega
  · left
    constructor <;> omega

/-- With N odd, the walk from 0 at the gathering less 1 is beside the walk
from N at the gathering. -/
theorem the_walks_from_0_and_from_N_are_beside_at_the_gathering {N : Nat} (hN : N % 2 = 1) :
    middle 1 N = (N - 1) / 2 + 1 ∧ N - (N - 1) / 2 = middle 1 N := by
  unfold middle
  omega

/-- The gathering's times itself is N with the reach of 1 and N times itself added. -/
theorem the_gathering_s_times_itself {N : Nat} (hN : N % 2 = 1) :
    middle 1 N * middle 1 N = N + reach 1 N * reach 1 N := by
  obtain ⟨k, hk⟩ : ∃ k, N = 2 * k + 1 := ⟨N / 2, by omega⟩
  have hm : middle 1 N = k + 1 := by unfold middle; omega
  have hr : reach 1 N = k := by unfold reach; omega
  rw [hm, hr, hk]
  grind

/-- The middle of p and q comes before the gathering, the middle of 1 and N. -/
theorem the_middle_of_p_and_q_comes_before_the_gathering {p q : Nat}
    (hp : IsPrime p) (hpq : p < q) (hpo : p % 2 = 1) (hqo : q % 2 = 1) :
    middle p q < middle 1 (p * q) := by
  have hp3 : 3 ≤ p := by have := hp.1; omega
  have hq3 : 3 ≤ q := by omega
  have : 3 * q ≤ p * q := Nat.mul_le_mul_right q hp3
  unfold middle
  omega

/-- The least middle whose times itself is N with a times-itself added is the middle of p and q:
it has it, and no smaller middle has it. -/
theorem the_least_such_middle_is_the_middle_of_p_and_q {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hpo : p % 2 = 1) (hqo : q % 2 = 1) :
    (middle p q * middle p q = p * q + reach p q * reach p q) ∧
    ∀ m r, m * m = p * q + r * r → middle p q ≤ m := by
  refine ⟨the_middle_times_itself_is_N_with_the_reach_times_itself_added hpo hqo hpq,
    fun m r h => ?_⟩
  rcases only_two_middles hp hq hpq h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · unfold middle
    omega
  · have hg := the_middle_of_p_and_q_comes_before_the_gathering hp hpq hpo hqo
    unfold middle at hg ⊢
    omega

/-- A middle whose times itself is short of N is passed over. -/
theorem a_middle_short_of_N_is_passed_over {N m : Nat} (h : m * m < N) :
    ¬ ∃ r, m * m = N + r * r := by
  rintro ⟨r, hr⟩
  omega

/-- From N alone: the least middle whose times itself is N with r times r added, less r, is p, and
with r added, q. -/
theorem the_least_such_middle_and_its_reach_are_p_and_q {p q m r : Nat}
    (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (hpo : p % 2 = 1) (hqo : q % 2 = 1) (h : m * m = p * q + r * r)
    (hleast : ∀ m' r', m' * m' = p * q + r' * r' → m ≤ m') :
    m - r = p ∧ m + r = q := by
  have h6 := the_middle_times_itself_is_N_with_the_reach_times_itself_added hpo hqo hpq
  have hle := hleast _ _ h6
  rcases only_two_middles hp hq hpq h with h1 | ⟨h1, h2⟩
  · exact h1
  · exfalso
    have hg := the_middle_of_p_and_q_comes_before_the_gathering hp hpq hpo hqo
    unfold middle at hg hle
    omega

/-- A middle's **now**: the middle with itself added, the two numberings it is the middle of
added. -/
def nowOf (m : Nat) : Nat := m + m

/-- Middle after middle, the walk's nows step by 2, an odd now between two middles' nows. -/
theorem middle_after_middle_the_nows_step_by_2_an_odd_now_between (m : Nat) :
    nowOf (m + 1) = nowOf m + 2 ∧ (nowOf m + 1) % 2 = 1 := by
  unfold nowOf
  omega

/-- The middles are at the even nows: a now is even if it is a middle's now, and only
if it is. -/
theorem the_middles_are_at_the_even_nows (n : Nat) : n % 2 = 0 ↔ ∃ m, nowOf m = n := by
  constructor
  · intro h
    exact ⟨n / 2, by unfold nowOf; omega⟩
  · rintro ⟨m, rfl⟩
    unfold nowOf
    omega

/-- The middle of p and q is at the p + q now. -/
theorem the_middle_of_p_and_q_is_at_the_p_plus_q_now {p q : Nat}
    (hp : p % 2 = 1) (hq : q % 2 = 1) : nowOf (middle p q) = p + q := by
  unfold nowOf middle
  omega

/-- The seventeen primes, 2 to 59. -/
def seventeenPrimes : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]

/-- The **selves of the seventeen spirals**: the self s of k's spiral, k among the seventeen and
s short of k. -/
def selvesOfTheSeventeen : List (Nat × Nat) :=
  seventeenPrimes.flatMap fun k => (List.range k).map fun s => (k, s)

/-- The seventeen spirals are 440 selves, no two the same. -/
theorem the_seventeen_spirals_are_440_selves :
    selvesOfTheSeventeen.length = 440 ∧ selvesOfTheSeventeen.Nodup := by
  decide +kernel

/-- The sixteen odd primes, 3 to 59. -/
def sixteenOddPrimes : List Nat := [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]

/-- The 440 selves are two's alternating's 2 selves and the sixteen odd primes' 438 selves. -/
theorem the_440_selves_are_two_s_alternating_s_2_and_the_sixteen_odd_primes_438 :
    seventeenPrimes = 2 :: sixteenOddPrimes ∧
    (selvesOfTheSeventeen.filter fun ks => ks.1 == 2).length = 2 ∧
    (selvesOfTheSeventeen.filter fun ks => ks.1 != 2).length = 438 := by
  decide +kernel

/-- 438 is (16 + 57) × 2 × 3, and 59 less 2 is 57: arithmetic alone, needed by no theorem. -/
theorem four_hundred_thirty_eight_is_16_plus_57_times_2_times_3 :
    438 = (16 + 57) * 2 * 3 ∧ 59 - 2 = 57 := by
  decide

/-- A numbering two or more, at 0 on no spiral from 2's to that of one short of it, is prime. -/
theorem prime_by_its_check {n : Nat} (h2 : 2 ≤ n) (h : ∀ d, d < n → 2 ≤ d → n % d ≠ 0) :
    IsPrime n := by
  refine ⟨h2, fun d hd => ?_⟩
  have hdn : d ≤ n := Nat.le_of_dvd (by omega) hd
  rcases Nat.lt_or_ge d 2 with hd2 | hd2
  · rcases Nat.lt_or_ge d 1 with hd1 | hd1
    · have : d = 0 := by omega
      rw [this] at hd
      have := Nat.eq_zero_of_zero_dvd hd
      omega
    · left; omega
  · rcases Nat.lt_or_ge d n with hdn' | hdn'
    · exact absurd (Nat.mod_eq_zero_of_dvd hd) (h d hdn' hd2)
    · right; omega

/-- The seventeen are prime, and they are the primes short of 60. -/
theorem the_seventeen_are_the_primes_short_of_60 :
    (∀ n ∈ seventeenPrimes, IsPrime n) ∧
    (∀ n, n < 60 → n ∉ seventeenPrimes → ¬ IsPrime n) := by
  constructor
  · have hc : ∀ n ∈ seventeenPrimes, 2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0 := by decide
    intro n hn
    exact prime_by_its_check (hc n hn).1 (hc n hn).2
  · have hw : ∀ n, n < 60 → n ∉ seventeenPrimes →
        n < 2 ∨ ∃ d, d < n ∧ 2 ≤ d ∧ n % d = 0 := by decide
    intro n hn hnot hpr
    rcases hw n hn hnot with h | ⟨d, hd, hd2, hmod⟩
    · have := hpr.1; omega
    · rcases hpr.2 d (Nat.dvd_of_mod_eq_zero hmod) with h | h <;> omega

/-- The seventeen primes are the primes from 2 to 59: 2 the least, 59 the most, none between
missing. -/
theorem the_seventeen_primes_are_the_primes_from_2_to_59 :
    seventeenPrimes.min? = some 2 ∧ seventeenPrimes.max? = some 59 ∧
    (∀ n ∈ seventeenPrimes, IsPrime n) ∧
    (∀ n, 2 ≤ n → n ≤ 59 → IsPrime n → n ∈ seventeenPrimes) := by
  refine ⟨by decide, by decide, the_seventeen_are_the_primes_short_of_60.1, ?_⟩
  intro n _ hn hp
  apply Classical.byContradiction
  intro hnot
  exact the_seventeen_are_the_primes_short_of_60.2 n (by omega) hnot hp

/-- At a middle, its self on a spiral decides the self of its times itself on that spiral. -/
theorem a_middle_s_self_decides_its_times_itself_s_self (m k : Nat) :
    (m * m) % k = ((m % k) * (m % k)) % k :=
  Nat.mul_mod m m k

/-- With a middle's times itself N with r times r added, its self on k's spiral is that of N with
r's self on it times itself added. -/
theorem a_times_itself_on_all_spirals {N m r : Nat} (h : m * m = N + r * r) (k : Nat) :
    (m * m) % k = (N + (r % k) * (r % k)) % k := by
  rw [h, Nat.add_mod, Nat.mul_mod r r k, ← Nat.add_mod]

/-- A times-itself is at the self of a times-itself on all spirals, as the current version's
line 62 says it: n times n is at the self of the times-itself of n's self. -/
theorem a_times_itself_is_at_the_self_of_a_times_itself_on_all_spirals (n k : Nat) (hk : 0 < k) :
    ∃ s, s < k ∧ (n * n) % k = (s * s) % k :=
  ⟨n % k, Nat.mod_lt n hk, Nat.mul_mod n n k⟩

/-- The spirals pass over a middle whose times itself is not at the self of N with a times-itself
added on some spiral. -/
theorem the_spirals_pass_over {N m k : Nat} (hk : 0 < k)
    (h : ∀ s, s < k → (m * m) % k ≠ (N + s * s) % k) : ¬ ∃ r, m * m = N + r * r := by
  rintro ⟨r, hr⟩
  exact h (r % k) (Nat.mod_lt r hk) (a_times_itself_on_all_spirals hr k)

/-- A spiral's **open selves** for N: its selves m with m times itself at the self of N with a
times-itself added on it. -/
def openSelves (N k : Nat) : Nat :=
  ((List.range k).filter
    (fun m => (List.range k).any (fun s => (m * m) % k == (N + s * s) % k))).length

/-- With N at 0 on a spiral, all its selves are open, p's spiral and q's among them: a middle's
times itself is at the self of N with the middle's self times itself added. -/
theorem all_selves_are_open_with_N_at_0 {N p : Nat} (h : N % p = 0) (m : Nat) :
    (m * m) % p = (N + (m % p) * (m % p)) % p := by
  rw [Nat.add_mod, h, Nat.zero_add, Nat.mod_mod, ← Nat.mul_mod]

/-- Whether the self m of k's spiral is open at N: m times itself is at the self of N with a
times-itself added on k's spiral. -/
def isOpenSelf (N k m : Nat) : Bool :=
  (List.range k).any (fun s => (m * m) % k == (N + s * s) % k)

/-- A spiral's open selves are its selves that are open at N: N alone opens them. -/
theorem the_open_selves_are_the_selves_open_at_N (N k : Nat) :
    openSelves N k = ((List.range k).filter (fun m => isOpenSelf N k m)).length := rfl

/-- At a middle, the walk is at one self of a spiral, the middle's self on it, and
that self decides whether the middle is open on that spiral. -/
theorem the_middle_s_self_decides (N k m : Nat) :
    isOpenSelf N k m = isOpenSelf N k (m % k) := by
  unfold isOpenSelf
  rw [Nat.mul_mod m m k]

/-- The spirals pass over a middle with one of its selves shut. -/
theorem the_spirals_pass_over_a_middle_at_a_shut_self {N k m : Nat} (hk : 0 < k)
    (h : isOpenSelf N k m = false) : ¬ ∃ r, m * m = N + r * r := by
  apply the_spirals_pass_over hk
  intro s hs heq
  have ho : isOpenSelf N k m = true := by
    unfold isOpenSelf
    exact List.any_eq_true.mpr ⟨s, List.mem_range.mpr hs, beq_iff_eq.mpr heq⟩
  rw [ho] at h
  exact absurd h (by decide)

/-- A middle whose times itself is N with a times-itself added is open on all spirals, the middle of
p and q among them. -/
theorem a_middle_with_a_times_itself_is_open_on_all_spirals {N m r : Nat}
    (h : m * m = N + r * r) (k : Nat) (hk : 0 < k) : isOpenSelf N k m = true := by
  unfold isOpenSelf
  exact List.any_eq_true.mpr
    ⟨r % k, List.mem_range.mpr (Nat.mod_lt r hk),
      beq_iff_eq.mpr (a_times_itself_on_all_spirals h k)⟩

/-- Whether n is the self of a times-itself on k's spiral: some s from 0 to k less 1 has s times
itself at n on k's spiral. -/
def isTimesItselfOn (n k : Nat) : Bool := (List.range k).any (fun s => s * s % k == n)

/-- A spiral's open selves for N are its open selves for N's self on it. -/
theorem the_open_selves_are_those_of_N_s_self (N k : Nat) :
    openSelves N k = openSelves (N % k) k := by
  unfold openSelves
  simp only [Nat.mod_add_mod]

/-- N's self on a spiral decides which of its selves are open: a self is open for N if it is
open for N's self on that spiral, and only if it is. -/
theorem n_s_self_on_a_spiral_decides_its_open_selves (N k m : Nat) :
    isOpenSelf N k m = isOpenSelf (N % k) k m := by
  unfold isOpenSelf
  simp only [Nat.mod_add_mod]

/-- 3's spiral at all selves of N, worked by the kernel. -/
theorem spiral_3_at_all_selves : ∀ n, n < 3 →
    openSelves n 3 = if n = 0 then 3
      else if isTimesItselfOn n 3 then (3 + 1) / 2 else (3 - 1) / 2 := by
  decide +kernel

/-- 5's spiral at all selves of N, worked by the kernel. -/
theorem spiral_5_at_all_selves : ∀ n, n < 5 →
    openSelves n 5 = if n = 0 then 5
      else if isTimesItselfOn n 5 then (5 + 1) / 2 else (5 - 1) / 2 := by
  decide +kernel

/-- 7's spiral at all selves of N, worked by the kernel. -/
theorem spiral_7_at_all_selves : ∀ n, n < 7 →
    openSelves n 7 = if n = 0 then 7
      else if isTimesItselfOn n 7 then (7 + 1) / 2 else (7 - 1) / 2 := by
  decide +kernel

/-- 11's spiral at all selves of N, worked by the kernel. -/
theorem spiral_11_at_all_selves : ∀ n, n < 11 →
    openSelves n 11 = if n = 0 then 11
      else if isTimesItselfOn n 11 then (11 + 1) / 2 else (11 - 1) / 2 := by
  decide +kernel

/-- 13's spiral at all selves of N, worked by the kernel. -/
theorem spiral_13_at_all_selves : ∀ n, n < 13 →
    openSelves n 13 = if n = 0 then 13
      else if isTimesItselfOn n 13 then (13 + 1) / 2 else (13 - 1) / 2 := by
  decide +kernel

/-- 17's spiral at all selves of N, worked by the kernel. -/
theorem spiral_17_at_all_selves : ∀ n, n < 17 →
    openSelves n 17 = if n = 0 then 17
      else if isTimesItselfOn n 17 then (17 + 1) / 2 else (17 - 1) / 2 := by
  decide +kernel

/-- 19's spiral at all selves of N, worked by the kernel. -/
theorem spiral_19_at_all_selves : ∀ n, n < 19 →
    openSelves n 19 = if n = 0 then 19
      else if isTimesItselfOn n 19 then (19 + 1) / 2 else (19 - 1) / 2 := by
  decide +kernel

/-- 23's spiral at all selves of N, worked by the kernel. -/
theorem spiral_23_at_all_selves : ∀ n, n < 23 →
    openSelves n 23 = if n = 0 then 23
      else if isTimesItselfOn n 23 then (23 + 1) / 2 else (23 - 1) / 2 := by
  decide +kernel

/-- 29's spiral at all selves of N, worked by the kernel. -/
theorem spiral_29_at_all_selves : ∀ n, n < 29 →
    openSelves n 29 = if n = 0 then 29
      else if isTimesItselfOn n 29 then (29 + 1) / 2 else (29 - 1) / 2 := by
  decide +kernel

/-- 31's spiral at all selves of N, worked by the kernel. -/
theorem spiral_31_at_all_selves : ∀ n, n < 31 →
    openSelves n 31 = if n = 0 then 31
      else if isTimesItselfOn n 31 then (31 + 1) / 2 else (31 - 1) / 2 := by
  decide +kernel

/-- 37's spiral at all selves of N, worked by the kernel. -/
theorem spiral_37_at_all_selves : ∀ n, n < 37 →
    openSelves n 37 = if n = 0 then 37
      else if isTimesItselfOn n 37 then (37 + 1) / 2 else (37 - 1) / 2 := by
  decide +kernel

/-- 41's spiral at all selves of N, worked by the kernel. -/
theorem spiral_41_at_all_selves : ∀ n, n < 41 →
    openSelves n 41 = if n = 0 then 41
      else if isTimesItselfOn n 41 then (41 + 1) / 2 else (41 - 1) / 2 := by
  decide +kernel

/-- 43's spiral at all selves of N, worked by the kernel. -/
theorem spiral_43_at_all_selves : ∀ n, n < 43 →
    openSelves n 43 = if n = 0 then 43
      else if isTimesItselfOn n 43 then (43 + 1) / 2 else (43 - 1) / 2 := by
  decide +kernel

/-- 47's spiral at all selves of N, worked by the kernel. -/
theorem spiral_47_at_all_selves : ∀ n, n < 47 →
    openSelves n 47 = if n = 0 then 47
      else if isTimesItselfOn n 47 then (47 + 1) / 2 else (47 - 1) / 2 := by
  decide +kernel

/-- 53's spiral at all selves of N, worked by the kernel. -/
theorem spiral_53_at_all_selves : ∀ n, n < 53 →
    openSelves n 53 = if n = 0 then 53
      else if isTimesItselfOn n 53 then (53 + 1) / 2 else (53 - 1) / 2 := by
  decide +kernel

/-- 59's spiral at all selves of N, worked by the kernel. -/
theorem spiral_59_at_all_selves : ∀ n, n < 59 →
    openSelves n 59 = if n = 0 then 59
      else if isTimesItselfOn n 59 then (59 + 1) / 2 else (59 - 1) / 2 := by
  decide +kernel

/-- The seventeen spirals at all selves of N, worked by the kernel one spiral at a time, all or
none: an odd spiral of k selves has all k open at 0, the middle of 1 and k open at the self of a
times-itself, and the reach of 1 and k at an other self; two's alternating at 1 has both its selves open.
-/
theorem the_seventeen_spirals_at_all_selves_of_N :
    (∀ k ∈ sixteenOddPrimes, ∀ n, n < k →
      openSelves n k = if n = 0 then k
        else if isTimesItselfOn n k then (k + 1) / 2 else (k - 1) / 2) ∧
    openSelves 1 2 = 2 := by
  refine ⟨fun k hk => ?_, by decide⟩
  simp only [sixteenOddPrimes, List.mem_cons, List.not_mem_nil, or_false] at hk
  rcases hk with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact spiral_3_at_all_selves
  · exact spiral_5_at_all_selves
  · exact spiral_7_at_all_selves
  · exact spiral_11_at_all_selves
  · exact spiral_13_at_all_selves
  · exact spiral_17_at_all_selves
  · exact spiral_19_at_all_selves
  · exact spiral_23_at_all_selves
  · exact spiral_29_at_all_selves
  · exact spiral_31_at_all_selves
  · exact spiral_37_at_all_selves
  · exact spiral_41_at_all_selves
  · exact spiral_43_at_all_selves
  · exact spiral_47_at_all_selves
  · exact spiral_53_at_all_selves
  · exact spiral_59_at_all_selves

/-- An odd spiral's open selves for N: its k selves with N at 0 on it; the middle of 1 and k with N
at the self of a times-itself on it; the reach of 1 and k at an other self. -/
theorem an_odd_spiral_s_open_selves {N k : Nat} (hk : k ∈ sixteenOddPrimes) :
    openSelves N k = if N % k = 0 then k
      else if isTimesItselfOn (N % k) k then (k + 1) / 2 else (k - 1) / 2 := by
  have hk0 : 0 < k := by
    have h : ∀ k ∈ sixteenOddPrimes, 0 < k := by decide
    exact h k hk
  rw [the_open_selves_are_those_of_N_s_self]
  exact the_seventeen_spirals_at_all_selves_of_N.1 k hk (N % k) (Nat.mod_lt N hk0)

/-- The spirals of the sixteen odd primes open at all their selves are those with N at 0 on them. -/
theorem an_odd_spiral_is_all_open_with_N_at_0_on_it {N k : Nat}
    (hk : k ∈ sixteenOddPrimes) : openSelves N k = k ↔ N % k = 0 := by
  have hk3 : 3 ≤ k := by
    have h : ∀ k ∈ sixteenOddPrimes, 3 ≤ k := by decide
    exact h k hk
  rw [an_odd_spiral_s_open_selves hk]
  by_cases h : N % k = 0
  · rw [if_pos h]
    exact ⟨fun _ => h, fun _ => rfl⟩
  · rw [if_neg h]
    constructor
    · intro h2
      exfalso
      split at h2 <;> omega
    · intro h2
      exact absurd h2 h

/-- Two's alternating is open at both its selves with N odd. -/
theorem two_s_alternating_is_all_open {N : Nat} (hN : N % 2 = 1) : openSelves N 2 = 2 := by
  rw [the_open_selves_are_those_of_N_s_self, hN]
  exact the_seventeen_spirals_at_all_selves_of_N.2

/-- At N = p × q, of the seventeen, those open at all their selves are two's alternating and the
spirals of p and q. -/
theorem the_all_open_are_two_s_alternating_and_p_s_and_q_s_spirals {p q k : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpo : p % 2 = 1) (hqo : q % 2 = 1) (hk : k ∈ seventeenPrimes) :
    openSelves (p * q) k = k ↔ (k = 2 ∨ k = p ∨ k = q) := by
  have hN : p * q % 2 = 1 := by rw [Nat.mul_mod, hpo, hqo]
  have hkp : IsPrime k := the_seventeen_are_the_primes_short_of_60.1 k hk
  have hsplit : seventeenPrimes = 2 :: sixteenOddPrimes := rfl
  rw [hsplit, List.mem_cons] at hk
  rcases hk with h2 | hk
  · subst h2
    exact ⟨fun _ => Or.inl rfl, fun _ => two_s_alternating_is_all_open hN⟩
  · have hk3 : 3 ≤ k := by
      have h : ∀ k ∈ sixteenOddPrimes, 3 ≤ k := by decide
      exact h k hk
    rw [an_odd_spiral_is_all_open_with_N_at_0_on_it hk]
    constructor
    · intro hm
      rcases a_product_at_0_on_a_prime_s_spiral hkp (Nat.dvd_of_mod_eq_zero hm) with h | h
      · rcases hp.2 k h with h1 | h1
        · omega
        · exact Or.inr (Or.inl h1)
      · rcases hq.2 k h with h1 | h1
        · omega
        · exact Or.inr (Or.inr h1)
    · rintro (h | h | h)
      · omega
      · rw [h]; exact Nat.mod_eq_zero_of_dvd (Nat.dvd_mul_right p q)
      · rw [h]; exact Nat.mod_eq_zero_of_dvd (Nat.dvd_mul_left q p)

/-- At 15, 161, 3,599, 3,027 and 15,997, of the seventeen, those open at all their selves are two's
alternating with 3's and 5's; with 7's and 23's; with 59's; with 3's; with 17's. -/
theorem the_all_open_spirals_at_five_N :
    seventeenPrimes.filter (fun k => openSelves 15 k == k) = [2, 3, 5] ∧
    seventeenPrimes.filter (fun k => openSelves 161 k == k) = [2, 7, 23] ∧
    seventeenPrimes.filter (fun k => openSelves 3599 k == k) = [2, 59] ∧
    seventeenPrimes.filter (fun k => openSelves 3027 k == k) = [2, 3] ∧
    seventeenPrimes.filter (fun k => openSelves 15997 k == k) = [2, 17] := by
  decide +kernel

/-! ## The walk of the middles, from N alone -/

/-- Whether t is a times-itself, among the times-itselfs of the numberings 0 to b. -/
def timesItselfOf (t b : Nat) : Option Nat :=
  (List.range (b + 1)).find? (fun r => r * r == t)

/-- The look at a middle m: with m times itself reaching N and, less N, the times-itself of r, the
look finds m less r and m with r added. -/
def look (N m : Nat) : Option (Nat × Nat) :=
  if N ≤ m * m then (timesItselfOf (m * m - N) m).map (fun r => (m - r, m + r)) else none

/-- The walk of the middles from the middle m, for at most `fuel` middles, middle after
middle. -/
def walkOfTheMiddlesFrom (N : Nat) : Nat → Nat → Option (Nat × Nat)
  | 0, _ => none
  | fuel + 1, m =>
    match look N m with
    | some pq => some pq
    | none => walkOfTheMiddlesFrom N fuel (m + 1)

/-- The walk of the middles, from N alone: from the middle 0, middle after
middle, N + 1 middles at most. -/
def walkOfTheMiddles (N : Nat) : Option (Nat × Nat) := walkOfTheMiddlesFrom N (N + 1) 0

/-- At a middle, the look finds a pair only with that middle times itself N with a times-itself
added. -/
theorem the_look_finds_a_times_itself_alone {N m : Nat} {pq : Nat × Nat} (h : look N m = some pq) :
    ∃ r, m * m = N + r * r ∧ pq = (m - r, m + r) := by
  unfold look at h
  split at h
  · rename_i hN
    cases hf : timesItselfOf (m * m - N) m with
    | none => rw [hf] at h; simp at h
    | some r =>
      rw [hf] at h
      simp at h
      have hr := List.find?_some hf
      simp at hr
      exact ⟨r, by omega, h.symm⟩
  · simp at h

/-- Before the middle of p and q the look finds nothing. -/
theorem the_look_before_the_middle_of_p_and_q {p q m : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q)
    (hpo : p % 2 = 1) (hqo : q % 2 = 1) (hm : m < middle p q) : look (p * q) m = none := by
  cases h : look (p * q) m with
  | none => rfl
  | some pq =>
    obtain ⟨r, hr, -⟩ := the_look_finds_a_times_itself_alone h
    have := (the_least_such_middle_is_the_middle_of_p_and_q hp hq hpq hpo hqo).2 _ _ hr
    omega

/-- At the middle of p and q the look finds p and q. -/
theorem the_look_at_the_middle_of_p_and_q {p q : Nat}
    (hpq : p < q) (hpo : p % 2 = 1) (hqo : q % 2 = 1) :
    look (p * q) (middle p q) = some (p, q) := by
  have h6 := the_middle_times_itself_is_N_with_the_reach_times_itself_added hpo hqo hpq
  have hpqr := p_and_q_from_the_middle_and_the_reach hpo hqo hpq
  have hrm : reach p q ≤ middle p q := by unfold reach middle; omega
  have hfind : timesItselfOf (middle p q * middle p q - p * q) (middle p q) = some (reach p q) := by
    unfold timesItselfOf
    cases hf : (List.range (middle p q + 1)).find? (fun r => r * r == middle p q * middle p q - p * q) with
    | none =>
      exfalso
      have := (List.find?_eq_none.mp hf) (reach p q) (List.mem_range.mpr (by omega))
      simp at this
      omega
    | some x =>
      have hx := List.find?_some hf
      simp at hx
      have : x * x = reach p q * reach p q := by omega
      rw [Nat.mul_self_inj.mp this]
  unfold look
  rw [if_pos (by omega), hfind]
  simp
  constructor
  · exact hpqr.1.symm
  · exact hpqr.2.symm

/-- From a middle m no later than the middle of p and q, with fuel enough, the walk
finds p and q. -/
theorem the_walk_from_a_middle_finds_p_and_q {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q)
    (hpo : p % 2 = 1) (hqo : q % 2 = 1) :
    ∀ k m fuel, m + k = middle p q → k < fuel →
      walkOfTheMiddlesFrom (p * q) fuel m = some (p, q) := by
  intro k
  induction k with
  | zero =>
    intro m fuel hm hf
    obtain ⟨f, rfl⟩ : ∃ f, fuel = f + 1 := ⟨fuel - 1, by omega⟩
    have : m = middle p q := by omega
    subst this
    simp only [walkOfTheMiddlesFrom, the_look_at_the_middle_of_p_and_q hpq hpo hqo]
  | succ k ih =>
    intro m fuel hm hf
    obtain ⟨f, rfl⟩ : ∃ f, fuel = f + 1 := ⟨fuel - 1, by omega⟩
    have hb := the_look_before_the_middle_of_p_and_q hp hq hpq hpo hqo
      (show m < middle p q by omega)
    simp only [walkOfTheMiddlesFrom, hb]
    exact ih (m + 1) f (by omega) (by omega)

/-- The walk of the middles is from N alone, and at N = p × q it finds p and q.
-/
theorem the_walk_of_the_middles_finds_p_and_q {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q)
    (hpo : p % 2 = 1) (hqo : q % 2 = 1) : walkOfTheMiddles (p * q) = some (p, q) := by
  have hp3 : 3 ≤ p := by have := hp.1; omega
  have hle : middle p q ≤ p * q := by
    have : 3 * q ≤ p * q := Nat.mul_le_mul_right q hp3
    unfold middle; omega
  exact the_walk_from_a_middle_finds_p_and_q hp hq hpq hpo hqo (middle p q) 0
    (p * q + 1)
    (by omega) (by omega)

/-- With fuel short of the middle of p and q, from a middle before it, the walk finds
nothing. -/
theorem the_walk_finds_nothing_before_the_middle_of_p_and_q {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hpo : p % 2 = 1) (hqo : q % 2 = 1) :
    ∀ fuel m, m + fuel ≤ middle p q → walkOfTheMiddlesFrom (p * q) fuel m = none := by
  intro fuel
  induction fuel with
  | zero => intro m _; rfl
  | succ f ih =>
    intro m hm
    have hb := the_look_before_the_middle_of_p_and_q hp hq hpq hpo hqo
      (show m < middle p q by omega)
    simp only [walkOfTheMiddlesFrom, hb]
    exact ih (m + 1) (by omega)

/-- **Discovering two primes from their product.** With p and q prime, p less than q, N = p × q
and N odd, the walk of the middles, from N alone, finds p and q. -/
theorem discovering_two_primes_from_their_product {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hN : (p * q) % 2 = 1) :
    walkOfTheMiddles (p * q) = some (p, q) :=
  the_walk_of_the_middles_finds_p_and_q hp hq hpq (p_and_q_are_odd hN).1 (p_and_q_are_odd hN).2

/-- From the middle 0, the walk finds p and q at its look number middle of p and q with 1 added,
and finds nothing with one look fewer. -/
theorem the_walk_finds_p_and_q_at_the_middle_of_p_and_q_with_1_added_looks {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hpo : p % 2 = 1) (hqo : q % 2 = 1) :
    walkOfTheMiddlesFrom (p * q) (middle p q) 0 = none ∧
    walkOfTheMiddlesFrom (p * q) (middle p q + 1) 0 = some (p, q) :=
  ⟨the_walk_finds_nothing_before_the_middle_of_p_and_q hp hq hpq hpo hqo (middle p q) 0
      (by omega),
    the_walk_from_a_middle_finds_p_and_q hp hq hpq hpo hqo (middle p q) 0 (middle p q + 1)
      (by omega) (by omega)⟩

/-- The middle of p and q times itself is N at least: the walk needs more looks than the square
root of N. -/
theorem the_middle_of_p_and_q_times_itself_is_N_at_least {p q : Nat}
    (hpo : p % 2 = 1) (hqo : q % 2 = 1) (hpq : p < q) :
    p * q ≤ middle p q * middle p q := by
  have := the_middle_times_itself_is_N_with_the_reach_times_itself_added hpo hqo hpq
  omega

/-- The seventeen spirals at a middle m: whether its self on all seventeen is open at N. -/
def openOnAllSeventeen (N m : Nat) : Bool :=
  seventeenPrimes.all (fun k => isOpenSelf N k m)

/-- The look at a middle with the spirals before it: a middle a spiral shuts is passed over, and at
a middle open on all seventeen the look is as before. -/
def lookWithSpirals (N m : Nat) : Option (Nat × Nat) :=
  if openOnAllSeventeen N m then look N m else none

/-- The spirals pass over no middle at which the look finds a times-itself: at a middle, the look
with the spirals finds what the look finds. -/
theorem the_look_with_the_spirals_is_the_look (N m : Nat) :
    lookWithSpirals N m = look N m := by
  unfold lookWithSpirals
  split
  · rfl
  · rename_i hshut
    cases h : look N m with
    | none => rfl
    | some pq =>
      exfalso
      apply hshut
      obtain ⟨r, hr, -⟩ := the_look_finds_a_times_itself_alone h
      unfold openOnAllSeventeen
      rw [List.all_eq_true]
      intro k hk
      exact a_middle_with_a_times_itself_is_open_on_all_spirals hr k
        (by have := (the_seventeen_are_the_primes_short_of_60.1 k hk).1; omega)

/-- The walk with the spirals, from the middle m, for at most `fuel` middles. -/
def walkWithTheSpiralsFrom (N : Nat) : Nat → Nat → Option (Nat × Nat)
  | 0, _ => none
  | fuel + 1, m =>
    match lookWithSpirals N m with
    | some pq => some pq
    | none => walkWithTheSpiralsFrom N fuel (m + 1)

/-- The walk with the spirals, from N alone. -/
def walkWithTheSpirals (N : Nat) : Option (Nat × Nat) :=
  walkWithTheSpiralsFrom N (N + 1) 0

/-- From any middle and with any fuel, the walk with the spirals finds what the walk finds: with
the spirals, the middles the walk reaches and the pair it finds stay the same. -/
theorem the_walk_with_the_spirals_is_the_walk_from_any_middle_with_any_fuel (N fuel m : Nat) :
    walkWithTheSpiralsFrom N fuel m = walkOfTheMiddlesFrom N fuel m := by
  induction fuel generalizing m with
  | zero => rfl
  | succ f ih =>
    simp only [walkWithTheSpiralsFrom, walkOfTheMiddlesFrom,
      the_look_with_the_spirals_is_the_look]
    cases look N m with
    | none => exact ih (m + 1)
    | some pq => rfl

/-- The walk with the spirals finds what the walk finds, at all N: at N = p
× q, p and q. -/
theorem the_walk_with_the_spirals_is_the_walk (N : Nat) :
    walkWithTheSpirals N = walkOfTheMiddles N :=
  the_walk_with_the_spirals_is_the_walk_from_any_middle_with_any_fuel N (N + 1) 0

/-- The walk at the report's five N. -/
theorem the_walk_at_five_N :
    walkOfTheMiddles 15 = some (3, 5) ∧ walkOfTheMiddles 161 = some (7, 23) ∧
    walkOfTheMiddles 3599 = some (59, 61) ∧
    walkOfTheMiddles 3027 = some (3, 1009) ∧ walkOfTheMiddles 15997 = some (17, 941) := by
  decide +kernel

/-! ## The walk at the edges of its hypotheses -/

/-- At a middle whose times itself is N with r times r added, the look finds the middle less r
and the middle with r added. -/
theorem the_look_at_a_middle_finds_its_reach {N m r : Nat} (h : m * m = N + r * r) :
    look N m = some (m - r, m + r) := by
  have hrm : r ≤ m := by
    apply Nat.le_of_not_lt
    intro hc
    have : m * m < r * r := Nat.mul_self_lt_mul_self hc
    omega
  have hfind : timesItselfOf (m * m - N) m = some r := by
    unfold timesItselfOf
    cases hf : (List.range (m + 1)).find? (fun x => x * x == m * m - N) with
    | none =>
      exfalso
      have := (List.find?_eq_none.mp hf) r (List.mem_range.mpr (by omega))
      simp at this
      omega
    | some x =>
      have hx := List.find?_some hf
      simp at hx
      have : x * x = r * r := by omega
      rw [Nat.mul_self_inj.mp this]
  unfold look
  rw [if_pos (by omega), hfind]
  rfl

/-- The walk finds what the look finds at the least middle at which the look finds anything. -/
theorem the_walk_finds_the_least_find {N M : Nat} {pq : Nat × Nat}
    (hbefore : ∀ m, m < M → look N m = none) (hat : look N M = some pq) :
    ∀ k m fuel, m + k = M → k < fuel → walkOfTheMiddlesFrom N fuel m = some pq := by
  intro k
  induction k with
  | zero =>
    intro m fuel hm hf
    obtain ⟨f, rfl⟩ : ∃ f, fuel = f + 1 := ⟨fuel - 1, by omega⟩
    have : m = M := by omega
    subst this
    simp only [walkOfTheMiddlesFrom, hat]
  | succ k ih =>
    intro m fuel hm hf
    obtain ⟨f, rfl⟩ : ∃ f, fuel = f + 1 := ⟨fuel - 1, by omega⟩
    have hb := hbefore m (by omega)
    simp only [walkOfTheMiddlesFrom, hb]
    exact ih (m + 1) f (by omega) (by omega)

/-- At N = p × p, the walk finds p and p. -/
theorem the_walk_finds_p_and_p_at_p_times_p {p : Nat} (hp : IsPrime p) :
    walkOfTheMiddles (p * p) = some (p, p) := by
  have hp2 := hp.1
  have hbefore : ∀ m, m < p → look (p * p) m = none := by
    intro m hm
    have : m * m < p * p := Nat.mul_self_lt_mul_self hm
    unfold look
    rw [if_neg (by omega)]
  have hat : look (p * p) p = some (p, p) := by
    have := the_look_at_a_middle_finds_its_reach (N := p * p) (m := p) (r := 0) (by omega)
    simpa using this
  exact the_walk_finds_the_least_find hbefore hat p 0 (p * p + 1) (by omega)
    (by have : p ≤ p * p := Nat.le_mul_self p; omega)

/-- A times-itself is at 0 or 1 on 4's spiral. -/
theorem a_times_itself_is_at_0_or_1_on_4_s_spiral (m : Nat) : m * m % 4 = 0 ∨ m * m % 4 = 1 := by
  obtain h | h | h | h : m % 4 = 0 ∨ m % 4 = 1 ∨ m % 4 = 2 ∨ m % 4 = 3 := by omega
  all_goals simp [Nat.mul_mod, h]

/-- At an N at 2 on 4's spiral, no middle's times itself is N with a times-itself added. -/
theorem no_middle_at_N_at_2_on_4_s_spiral {N m r : Nat} (hN : N % 4 = 2) : m * m ≠ N + r * r := by
  intro h
  have h1 := a_times_itself_is_at_0_or_1_on_4_s_spiral m
  have h2 := a_times_itself_is_at_0_or_1_on_4_s_spiral r
  have h3 : (m * m) % 4 = (N + r * r) % 4 := by rw [h]
  omega

/-- At N = 2 × q, q odd, the walk finds nothing. -/
theorem the_walk_finds_nothing_at_2_times_an_odd_q {q : Nat} (hq : q % 2 = 1) :
    walkOfTheMiddles (2 * q) = none := by
  have hN : (2 * q) % 4 = 2 := by omega
  have key : ∀ fuel m, walkOfTheMiddlesFrom (2 * q) fuel m = none := by
    intro fuel
    induction fuel with
    | zero => intro m; rfl
    | succ f ih =>
      intro m
      have hl : look (2 * q) m = none := by
        cases h : look (2 * q) m with
        | none => rfl
        | some pq =>
          obtain ⟨r, hr, -⟩ := the_look_finds_a_times_itself_alone h
          exact absurd hr (no_middle_at_N_at_2_on_4_s_spiral hN)
      simp only [walkOfTheMiddlesFrom, hl]
      exact ih (m + 1)
  exact key (2 * q + 1) 0

/-- At a prime N, a middle whose times itself is N with r times r added is the gathering: the
middle less r is 1, and the middle with r added is N. -/
theorem at_a_prime_N_the_one_middle_is_the_gathering {N m r : Nat} (hN : IsPrime N)
    (h : m * m = N + r * r) : m - r = 1 ∧ m + r = N := by
  have hrm : r ≤ m := by
    apply Nat.le_of_not_lt
    intro hc
    have : m * m < r * r := Nat.mul_self_lt_mul_self hc
    omega
  obtain ⟨a, ha⟩ : ∃ a, m = r + a := ⟨m - r, by omega⟩
  have hsplit : a * (a + 2 * r) = N := by
    rw [ha] at h
    grind
  rcases hN.2 a ⟨a + 2 * r, hsplit.symm⟩ with h1 | h1
  · subst h1
    constructor <;> omega
  · exfalso
    have h2 := hN.1
    rw [h1] at hsplit
    have h3 : N * (N + 2 * r) = N * 1 := by rw [hsplit, Nat.mul_one]
    have := Nat.eq_of_mul_eq_mul_left (by omega) h3
    omega

/-- At an odd prime N, the walk finds 1 and N, at the gathering. -/
theorem the_walk_finds_1_and_N_at_an_odd_prime_N {N : Nat} (hN : IsPrime N) (hodd : N % 2 = 1) :
    walkOfTheMiddles N = some (1, N) := by
  have hN2 := hN.1
  have hg := the_gathering_s_times_itself hodd
  have hbefore : ∀ m, m < middle 1 N → look N m = none := by
    intro m hm
    cases h : look N m with
    | none => rfl
    | some pq =>
      obtain ⟨r, hr, -⟩ := the_look_finds_a_times_itself_alone h
      have := at_a_prime_N_the_one_middle_is_the_gathering hN hr
      unfold middle at hm
      omega
  have hat : look N (middle 1 N) = some (1, N) := by
    have e1 : middle 1 N - reach 1 N = 1 := by unfold middle reach; omega
    have e2 : middle 1 N + reach 1 N = N := by unfold middle reach; omega
    rw [the_look_at_a_middle_finds_its_reach hg, e1, e2]
  exact the_walk_finds_the_least_find hbefore hat (middle 1 N) 0 (N + 1) (by omega)
    (by unfold middle; omega)

/-- If the walk finds a pair, the pair is the look's at the least middle at which the look finds
anything, from the middle the walk starts at. -/
theorem the_walk_s_find_is_the_least_find {N fuel m : Nat} {y : Nat × Nat}
    (h : walkOfTheMiddlesFrom N fuel m = some y) :
    ∃ M, m ≤ M ∧ look N M = some y ∧ ∀ j, m ≤ j → j < M → look N j = none := by
  induction fuel generalizing m with
  | zero => simp [walkOfTheMiddlesFrom] at h
  | succ f ih =>
    cases hl : look N m with
    | some x =>
      simp only [walkOfTheMiddlesFrom, hl] at h
      have hxy : x = y := Option.some.inj h
      subst hxy
      exact ⟨m, Nat.le_refl m, hl, fun j hj1 hj2 => absurd hj2 (by omega)⟩
    | none =>
      simp only [walkOfTheMiddlesFrom, hl] at h
      obtain ⟨M, hM1, hM2, hM3⟩ := ih h
      refine ⟨M, by omega, hM2, fun j hj1 hj2 => ?_⟩
      rcases Nat.eq_or_lt_of_le hj1 with hj | hj
      · subst hj
        exact hl
      · exact hM3 j (by omega) hj2

/-- If the walk finds a and b, a times b is N, and a is at most b. -/
theorem the_walk_s_pair_times_itself_is_N {N a b : Nat}
    (hw : walkOfTheMiddles N = some (a, b)) : a * b = N ∧ a ≤ b := by
  obtain ⟨M, -, hM, -⟩ := the_walk_s_find_is_the_least_find hw
  obtain ⟨r, hr, hpair⟩ := the_look_finds_a_times_itself_alone hM
  have ha : a = M - r := (Prod.mk.inj hpair).1
  have hb : b = M + r := (Prod.mk.inj hpair).2
  have hrm : r ≤ M := by
    apply Nat.le_of_not_lt
    intro hc
    have : M * M < r * r := Nat.mul_self_lt_mul_self hc
    omega
  obtain ⟨c, hc⟩ : ∃ c, M = r + c := ⟨M - r, by omega⟩
  have hsplit : c * (c + 2 * r) = N := by
    rw [hc] at hr
    grind
  refine ⟨?_, by omega⟩
  rw [ha, hb, hc]
  have e1 : r + c - r = c := by omega
  have e2 : r + c + r = c + 2 * r := by omega
  rw [e1, e2, hsplit]

/-- The middle and the reach of two odd numberings a and b, a at most b: the middle times itself
is a times b with the reach times itself added. -/
theorem a_pair_s_middle_times_itself {a b : Nat} (ha : a % 2 = 1) (hb : b % 2 = 1) (hab : a ≤ b) :
    middle a b * middle a b = a * b + reach a b * reach a b := by
  obtain ⟨d, hd⟩ : ∃ d, b = a + 2 * d := ⟨(b - a) / 2, by omega⟩
  have hm : middle a b = a + d := by unfold middle; omega
  have hr : reach a b = d := by unfold reach; omega
  rw [hm, hr, hd]
  grind

/-- At N = a × b, a at least 2 and at most b, both odd, the walk does not find 1 and N: it finds a
pair at the middle of a and b or before, short of the gathering. -/
theorem no_gathering_find_at_a_two_factor_product {N a b : Nat} (hab_eq : a * b = N)
    (ha2 : 2 ≤ a) (hab : a ≤ b) (ha : a % 2 = 1) (hb : b % 2 = 1)
    (hw : walkOfTheMiddles N = some (1, N)) : False := by
  have hmid := a_pair_s_middle_times_itself ha hb hab
  rw [hab_eq] at hmid
  have hlook := the_look_at_a_middle_finds_its_reach hmid
  obtain ⟨M, -, hM, hbefore⟩ := the_walk_s_find_is_the_least_find hw
  have hMle : M ≤ middle a b := by
    apply Nat.le_of_not_lt
    intro hlt
    have := hbefore (middle a b) (Nat.zero_le _) hlt
    rw [hlook] at this
    simp at this
  obtain ⟨r, hr, hpair⟩ := the_look_finds_a_times_itself_alone hM
  have e1 : 1 = M - r := (Prod.mk.inj hpair).1
  have e2 : N = M + r := (Prod.mk.inj hpair).2
  have h2b : 2 * b ≤ a * b := Nat.mul_le_mul_right b ha2
  unfold middle at hMle
  omega

/-- At an odd N above 1, the walk finds 1 and N if N is prime, and only if N is prime. -/
theorem the_walk_finds_1_and_N_at_an_odd_prime_and_only_at_an_odd_prime {N : Nat} (hodd : N % 2 = 1) (h1 : 1 < N) :
    walkOfTheMiddles N = some (1, N) ↔ IsPrime N := by
  constructor
  · intro hw
    refine ⟨by omega, fun d hd => ?_⟩
    apply Classical.byContradiction
    intro hne
    obtain ⟨e, he⟩ := hd
    have hodd' := p_and_q_are_odd (p := d) (q := e) (by rw [← he]; exact hodd)
    have hd0 : d ≠ 0 := by
      rintro rfl
      simp at he
      omega
    have he0 : e ≠ 0 := by
      rintro rfl
      simp at he
      omega
    have hd1 : d ≠ 1 := fun h => hne (Or.inl h)
    have he1 : e ≠ 1 := by
      rintro rfl
      rw [Nat.mul_one] at he
      exact hne (Or.inr he.symm)
    rcases Nat.le_total d e with hde | hde
    · exact no_gathering_find_at_a_two_factor_product he.symm (by omega) hde hodd'.1 hodd'.2 hw
    · exact no_gathering_find_at_a_two_factor_product (by rw [Nat.mul_comm]; exact he.symm)
        (by omega) hde hodd'.2 hodd'.1 hw
  · intro hp
    exact the_walk_finds_1_and_N_at_an_odd_prime_N hp hodd

/-- **Two primes from their product, all or none.** At an odd N, a and b are primes, a at most b,
with a times b equal to N, if the walk at N finds a and b with a above 1, the walk at a finds 1
and a, and the walk at b finds 1 and b, and only with those three finds. -/
theorem two_primes_from_their_product_all_or_none {N a b : Nat} (hodd : N % 2 = 1) :
    (IsPrime a ∧ IsPrime b ∧ a ≤ b ∧ a * b = N) ↔
    (walkOfTheMiddles N = some (a, b) ∧ 1 < a ∧
      walkOfTheMiddles a = some (1, a) ∧ walkOfTheMiddles b = some (1, b)) := by
  constructor
  · rintro ⟨hpa, hpb, hab, rfl⟩
    have hoddab := p_and_q_are_odd hodd
    have ha2 := hpa.1
    refine ⟨?_, by omega, the_walk_finds_1_and_N_at_an_odd_prime_N hpa hoddab.1,
      the_walk_finds_1_and_N_at_an_odd_prime_N hpb hoddab.2⟩
    rcases Nat.eq_or_lt_of_le hab with h | h
    · subst h
      exact the_walk_finds_p_and_p_at_p_times_p hpa
    · exact the_walk_of_the_middles_finds_p_and_q hpa hpb h hoddab.1 hoddab.2
  · rintro ⟨hw, ha1, hwa, hwb⟩
    obtain ⟨hab_eq, hab⟩ := the_walk_s_pair_times_itself_is_N hw
    have hoddab := p_and_q_are_odd (p := a) (q := b) (by rw [hab_eq]; exact hodd)
    refine ⟨(the_walk_finds_1_and_N_at_an_odd_prime_and_only_at_an_odd_prime hoddab.1 ha1).1 hwa,
      (the_walk_finds_1_and_N_at_an_odd_prime_and_only_at_an_odd_prime hoddab.2 (by omega)).1 hwb, hab, hab_eq⟩

/-! ## At the five N -/

/-- At 15, the middle 4: 16 is 15 with 1 × 1 added; p is 3 and q is 5. -/
theorem at_15 : 4 * 4 = 15 + 1 * 1 ∧ 4 - 1 = 3 ∧ 4 + 1 = 5 ∧ 3 * 5 = 15 := by decide

/-- At 161, the middles 13 and 14 times themselves are 161 with 8 and with 35 added, neither a
times-itself; the middle 15 times itself is 161 with 64, 8 × 8, added; p is 7 and q is 23. -/
theorem at_161 :
    13 * 13 = 161 + 8 ∧ 14 * 14 = 161 + 35 ∧ (∀ r, 8 ≠ r * r ∧ 35 ≠ r * r) ∧
    15 * 15 = 161 + 8 * 8 ∧ 15 - 8 = 7 ∧ 15 + 8 = 23 ∧ 7 * 23 = 161 := by
  refine ⟨by decide, by decide, fun r => ?_, by decide, by decide, by decide, by decide⟩
  rcases Nat.lt_or_ge r 15 with h | h
  · have hs : ∀ r, r < 15 → 8 ≠ r * r ∧ 35 ≠ r * r := by decide
    exact hs r h
  · have : 15 * 15 ≤ r * r := Nat.mul_le_mul h h
    omega

/-- At 3,599, the middle 60 times itself is 3,599 with 1 × 1 added; p is 59 and q is 61. -/
theorem at_3599 : 60 * 60 = 3599 + 1 * 1 ∧ 60 - 1 = 59 ∧ 60 + 1 = 61 ∧ 59 * 61 = 3599 := by
  decide

/-- At 3,027, the middle 506 times itself is 3,027 with 253,009, 503 × 503, added; p is 3 and q is
1,009. -/
theorem at_3027 :
    506 * 506 = 3027 + 503 * 503 ∧ 503 * 503 = 253009 ∧ 506 - 503 = 3 ∧ 506 + 503 = 1009 ∧
    3 * 1009 = 3027 := by decide

/-- 61 is prime. -/
theorem prime_61 : IsPrime 61 :=
  prime_by_its_check (by decide) (by decide)

/-- 941 is prime. -/
theorem prime_941 : IsPrime 941 :=
  prime_by_its_check (by decide) (by decide +kernel)

/-- 1,009 is prime. -/
theorem prime_1009 : IsPrime 1009 :=
  prime_by_its_check (by decide) (by decide +kernel)

/-- A prime of the seventeen. -/
theorem prime_of_the_seventeen {n : Nat} (h : n ∈ seventeenPrimes) : IsPrime n :=
  the_seventeen_are_the_primes_short_of_60.1 n h

/-- At 15,997, 17 × 941, the middle 446 is open on all seventeen spirals, and its times itself
is not N with a times-itself added; the middle 479 is: p is 17 and q is 941. -/
theorem at_15997 :
    (∀ k ∈ seventeenPrimes, ∃ s, s < k ∧ (446 * 446) % k = (15997 + s * s) % k) ∧
    (∀ r, 446 * 446 ≠ 15997 + r * r) ∧
    479 * 479 = 15997 + 462 * 462 ∧ 479 - 462 = 17 ∧ 479 + 462 = 941 ∧ 17 * 941 = 15997 := by
  refine ⟨by decide +kernel, fun r => ?_, by decide, by decide, by decide, by decide⟩
  rcases Nat.lt_or_ge r 447 with h | h
  · have hs : ∀ r, r < 447 → 446 * 446 ≠ 15997 + r * r := by decide +kernel
    exact hs r h
  · have : 447 * 447 ≤ r * r := Nat.mul_le_mul h h
    omega

/-- The least middle whose times itself is N with a times-itself added is the middle of p and q at
15, 161, 3,599, 3,027 and 15,997: 4, 15, 60, 506 and 479. -/
theorem the_least_such_middle_at_five_N :
    middle 3 5 = 4 ∧ (∀ m r, m * m = 3 * 5 + r * r → 4 ≤ m) ∧
    middle 7 23 = 15 ∧ (∀ m r, m * m = 7 * 23 + r * r → 15 ≤ m) ∧
    middle 59 61 = 60 ∧ (∀ m r, m * m = 59 * 61 + r * r → 60 ≤ m) ∧
    middle 3 1009 = 506 ∧ (∀ m r, m * m = 3 * 1009 + r * r → 506 ≤ m) ∧
    middle 17 941 = 479 ∧ (∀ m r, m * m = 17 * 941 + r * r → 479 ≤ m) := by
  refine ⟨by decide, ?_, by decide, ?_, by decide, ?_, by decide, ?_, by decide, ?_⟩
  · exact (the_least_such_middle_is_the_middle_of_p_and_q
      (prime_of_the_seventeen (by decide)) (prime_of_the_seventeen (by decide))
      (by decide) (by decide) (by decide)).2
  · exact (the_least_such_middle_is_the_middle_of_p_and_q
      (prime_of_the_seventeen (by decide)) (prime_of_the_seventeen (by decide))
      (by decide) (by decide) (by decide)).2
  · exact (the_least_such_middle_is_the_middle_of_p_and_q
      (prime_of_the_seventeen (by decide)) prime_61 (by decide) (by decide) (by decide)).2
  · exact (the_least_such_middle_is_the_middle_of_p_and_q
      (prime_of_the_seventeen (by decide)) prime_1009 (by decide) (by decide) (by decide)).2
  · exact (the_least_such_middle_is_the_middle_of_p_and_q
      (prime_of_the_seventeen (by decide)) prime_941 (by decide) (by decide) (by decide)).2

/-! ## At 11,041 -/

/-- At 11,041, N is at 0 on no odd spiral of the seventeen. The middle 121 times itself is 11,041
with 60 × 60 added: p is 61 and q is 181. -/
theorem at_11041 :
    (sixteenOddPrimes.all fun k => 11041 % k != 0) = true ∧
    121 * 121 = 11041 + 60 * 60 ∧ 121 - 60 = 61 ∧ 121 + 60 = 181 ∧ 61 * 181 = 11041 ∧
    walkOfTheMiddles 11041 = some (61, 181) := by
  decide +kernel

end Discovering

#print axioms Discovering.a_numbering_s_self_on_a_spiral
#print axioms Discovering.at_0_on_a_spiral
#print axioms Discovering.a_numbering_s_spiral_is_its_own_number_of_selves
#print axioms Discovering.a_prime_is_at_0_on_its_own_spiral_and_1_s_alone
#print axioms Discovering.at_161_the_selves_on_the_spirals
#print axioms Discovering.p_and_q_are_odd
#print axioms Discovering.no_two_selves_of_N_have_the_same_self_on_p_s_spiral_and_on_q_s_spiral
#print axioms Discovering.all_short_of_n_are_in
#print axioms Discovering.different_numberings_stay_different
#print axioms Discovering.two_selves_as_one_numbering
#print axioms Discovering.any_self_on_p_s_spiral_with_any_self_on_q_s_spiral_is_one_self_of_N
#print axioms Discovering.p_plus_q_and_q_less_p_are_even
#print axioms Discovering.p_s_spiral_and_q_s_spiral_coupling_along_are_p_plus_q_selves_an_even_spiral
#print axioms Discovering.p_and_q_from_the_middle_and_the_reach
#print axioms Discovering.the_middle_times_itself_is_N_with_the_reach_times_itself_added
#print axioms Discovering.a_product_at_0_on_a_prime_s_spiral
#print axioms Discovering.p_times_q_two_ways_alone
#print axioms Discovering.only_two_middles
#print axioms Discovering.the_walks_from_0_and_from_N_are_beside_at_the_gathering
#print axioms Discovering.the_gathering_s_times_itself
#print axioms Discovering.the_middle_of_p_and_q_comes_before_the_gathering
#print axioms Discovering.the_least_such_middle_is_the_middle_of_p_and_q
#print axioms Discovering.a_middle_short_of_N_is_passed_over
#print axioms Discovering.the_least_such_middle_and_its_reach_are_p_and_q
#print axioms Discovering.middle_after_middle_the_nows_step_by_2_an_odd_now_between
#print axioms Discovering.the_middles_are_at_the_even_nows
#print axioms Discovering.the_middle_of_p_and_q_is_at_the_p_plus_q_now
#print axioms Discovering.the_seventeen_spirals_are_440_selves
#print axioms Discovering.the_440_selves_are_two_s_alternating_s_2_and_the_sixteen_odd_primes_438
#print axioms Discovering.four_hundred_thirty_eight_is_16_plus_57_times_2_times_3
#print axioms Discovering.prime_by_its_check
#print axioms Discovering.the_seventeen_are_the_primes_short_of_60
#print axioms Discovering.the_seventeen_primes_are_the_primes_from_2_to_59
#print axioms Discovering.a_middle_s_self_decides_its_times_itself_s_self
#print axioms Discovering.a_times_itself_on_all_spirals
#print axioms Discovering.a_times_itself_is_at_the_self_of_a_times_itself_on_all_spirals
#print axioms Discovering.the_spirals_pass_over
#print axioms Discovering.all_selves_are_open_with_N_at_0
#print axioms Discovering.the_open_selves_are_the_selves_open_at_N
#print axioms Discovering.the_middle_s_self_decides
#print axioms Discovering.the_spirals_pass_over_a_middle_at_a_shut_self
#print axioms Discovering.a_middle_with_a_times_itself_is_open_on_all_spirals
#print axioms Discovering.the_open_selves_are_those_of_N_s_self
#print axioms Discovering.n_s_self_on_a_spiral_decides_its_open_selves
#print axioms Discovering.spiral_3_at_all_selves
#print axioms Discovering.spiral_5_at_all_selves
#print axioms Discovering.spiral_7_at_all_selves
#print axioms Discovering.spiral_11_at_all_selves
#print axioms Discovering.spiral_13_at_all_selves
#print axioms Discovering.spiral_17_at_all_selves
#print axioms Discovering.spiral_19_at_all_selves
#print axioms Discovering.spiral_23_at_all_selves
#print axioms Discovering.spiral_29_at_all_selves
#print axioms Discovering.spiral_31_at_all_selves
#print axioms Discovering.spiral_37_at_all_selves
#print axioms Discovering.spiral_41_at_all_selves
#print axioms Discovering.spiral_43_at_all_selves
#print axioms Discovering.spiral_47_at_all_selves
#print axioms Discovering.spiral_53_at_all_selves
#print axioms Discovering.spiral_59_at_all_selves
#print axioms Discovering.the_seventeen_spirals_at_all_selves_of_N
#print axioms Discovering.an_odd_spiral_s_open_selves
#print axioms Discovering.an_odd_spiral_is_all_open_with_N_at_0_on_it
#print axioms Discovering.two_s_alternating_is_all_open
#print axioms Discovering.the_all_open_are_two_s_alternating_and_p_s_and_q_s_spirals
#print axioms Discovering.the_all_open_spirals_at_five_N
#print axioms Discovering.the_look_finds_a_times_itself_alone
#print axioms Discovering.the_look_before_the_middle_of_p_and_q
#print axioms Discovering.the_look_at_the_middle_of_p_and_q
#print axioms Discovering.the_walk_from_a_middle_finds_p_and_q
#print axioms Discovering.the_walk_of_the_middles_finds_p_and_q
#print axioms Discovering.the_walk_finds_nothing_before_the_middle_of_p_and_q
#print axioms Discovering.discovering_two_primes_from_their_product
#print axioms Discovering.the_walk_finds_p_and_q_at_the_middle_of_p_and_q_with_1_added_looks
#print axioms Discovering.the_middle_of_p_and_q_times_itself_is_N_at_least
#print axioms Discovering.the_look_with_the_spirals_is_the_look
#print axioms Discovering.the_walk_with_the_spirals_is_the_walk_from_any_middle_with_any_fuel
#print axioms Discovering.the_walk_with_the_spirals_is_the_walk
#print axioms Discovering.the_walk_at_five_N
#print axioms Discovering.the_look_at_a_middle_finds_its_reach
#print axioms Discovering.the_walk_finds_the_least_find
#print axioms Discovering.the_walk_finds_p_and_p_at_p_times_p
#print axioms Discovering.a_times_itself_is_at_0_or_1_on_4_s_spiral
#print axioms Discovering.no_middle_at_N_at_2_on_4_s_spiral
#print axioms Discovering.the_walk_finds_nothing_at_2_times_an_odd_q
#print axioms Discovering.at_a_prime_N_the_one_middle_is_the_gathering
#print axioms Discovering.the_walk_finds_1_and_N_at_an_odd_prime_N
#print axioms Discovering.the_walk_s_find_is_the_least_find
#print axioms Discovering.the_walk_s_pair_times_itself_is_N
#print axioms Discovering.a_pair_s_middle_times_itself
#print axioms Discovering.no_gathering_find_at_a_two_factor_product
#print axioms Discovering.the_walk_finds_1_and_N_at_an_odd_prime_and_only_at_an_odd_prime
#print axioms Discovering.two_primes_from_their_product_all_or_none
#print axioms Discovering.at_15
#print axioms Discovering.at_161
#print axioms Discovering.at_3599
#print axioms Discovering.at_3027
#print axioms Discovering.prime_61
#print axioms Discovering.prime_941
#print axioms Discovering.prime_1009
#print axioms Discovering.prime_of_the_seventeen
#print axioms Discovering.at_15997
#print axioms Discovering.the_least_such_middle_at_five_N
#print axioms Discovering.at_11041
#print axioms Discovering.two_and_an_odd_numbering_are_together_at_0_on_1_s_spiral_alone
#print axioms Discovering.no_two_selves_of_N_bi_folded_have_the_same_place_in_two_s_alternating_and_selves_on_p_s_and_q_s_spirals
#print axioms Discovering.a_place_in_two_s_alternating_a_self_on_p_s_spiral_and_one_on_q_s_are_one_self_of_N_bi_folded
#print axioms Discovering.the_three_together_on_N_bi_folded
#print axioms Discovering.at_15_the_three_together_on_30_selves
#print axioms Discovering.at_3_times_3_two_selves_have_all_three_the_same
#print axioms Discovering.at_2_times_3_two_selves_have_all_three_the_same
#print axioms Discovering.at_2_times_5_times_9_the_three_together_on_90_selves
