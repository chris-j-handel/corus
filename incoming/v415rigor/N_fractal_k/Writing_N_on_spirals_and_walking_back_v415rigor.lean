/-!
# Writing N on spirals, and walking back

v415 rigor, for the one work surface *Exploring N-fractal-k*, in *N-fractal-k: Fractal Prime
Numberings Transmissioning*: the writing and the walk back in Lean, for any spirals multiplying past
N, as v415 captain2 laid it open at the exchange.

A spiral of s selves: a numbering's self on it is the numbering at s, `n % s`. N written on
spirals: the spirals, with N's self on them, in order. The walk back: from spirals with a self on
them, one numbering short of the spirals multiplied, the spirals walked one at a time. Spirals
together at 0 on 1's spiral alone, two by two: no two of them are together at 0 on a spiral other
than 1's, `Nat.gcd a b = 1`.

Lean 4.33.1, its core library alone. A theorem's name is its sentence's words.
-/

namespace WritingN

/-- The spirals multiplied. -/
def multiplied : List Nat → Nat
  | [] => 1
  | s :: rest => s * multiplied rest

/-- N written on the spirals: the spirals, with N's self on them, in order. -/
def writtenOn (spirals : List Nat) (N : Nat) : List (Nat × Nat) :=
  spirals.map (fun s => (s, N % s))

/-- Spirals together at 0 on 1's spiral alone, two by two. -/
abbrev TogetherAt0On1sSpiralAlone (spirals : List Nat) : Prop :=
  spirals.Pairwise (fun a b => Nat.gcd a b = 1)

/-- One step of the walk back: from x, with M the spirals walked multiplied, to x with M added t
times, the least t short of s with r as its self on the spiral s. -/
def stepBack (x M s r : Nat) : Nat :=
  match (List.range s).find? (fun t => (x + t * M) % s == r) with
  | some t => x + t * M
  | none => x

/-- The walk back from x, with M the spirals walked multiplied, over spirals with a self on them. -/
def walkFrom : List (Nat × Nat) → Nat → Nat → Nat
  | [], x, _ => x
  | (s, r) :: rest, x, M => walkFrom rest (stepBack x M s r) (M * s)

/-- The walk back: from spirals with a self on them, starting at 0, with no spiral walked. -/
def walkBack (written : List (Nat × Nat)) : Nat := walkFrom written 0 1

/-! ## A walk short of s, never at the same self twice, comes to all selves short of s -/

theorem a_walk_short_of_s_never_at_the_same_self_twice_comes_to_all {s : Nat} (f : Nat → Nat)
    (hlt : ∀ t, t < s → f t < s)
    (hone : ∀ t₁ t₂, t₁ < s → t₂ < s → f t₁ = f t₂ → t₁ = t₂) :
    ∀ r, r < s → ∃ t, t < s ∧ f t = r := by
  intro r hr
  have hnd : ((List.range s).map f).Nodup := by
    unfold List.Nodup
    rw [List.pairwise_map]
    exact List.nodup_range.imp_of_mem (fun ha hb hab hf =>
      hab (hone _ _ (List.mem_range.1 ha) (List.mem_range.1 hb) hf))
  refine Classical.byContradiction (fun hno => ?_)
  have hnot : r ∉ (List.range s).map f := by
    intro hm
    obtain ⟨t, ht, hft⟩ := List.mem_map.1 hm
    exact hno ⟨t, List.mem_range.1 ht, hft⟩
  have hnd' : (r :: (List.range s).map f).Nodup := List.nodup_cons.2 ⟨hnot, hnd⟩
  have hsub : (r :: (List.range s).map f) ⊆ List.range s := by
    intro y hy
    rcases List.mem_cons.1 hy with h | h
    · exact h ▸ List.mem_range.2 hr
    · obtain ⟨t, ht, hft⟩ := List.mem_map.1 h
      exact hft ▸ List.mem_range.2 (hlt t (List.mem_range.1 ht))
  have := hnd'.length_le_of_subset hsub
  simp at this
  omega

/-! ## The step back -/

/-- With M and s together at 0 on 1's spiral alone, the step back comes to r on the spiral s, with M
added fewer than s times. -/
theorem the_step_back_comes_to_its_self {x M s r : Nat} (hcop : Nat.gcd M s = 1) (hr : r < s) :
    ∃ t, t < s ∧ stepBack x M s r = x + t * M ∧ (x + t * M) % s = r := by
  have hs : 0 < s := by omega
  have hc : Nat.Coprime s M := by
    unfold Nat.Coprime
    rw [Nat.gcd_comm]
    exact hcop
  have hall := a_walk_short_of_s_never_at_the_same_self_twice_comes_to_all
    (s := s) (fun t => (x + t * M) % s) (fun t _ => Nat.mod_lt _ hs)
    (by
      intro t₁ t₂ h₁ h₂ h
      have key : ∀ a b, a ≤ b → b < s → (x + a * M) % s = (x + b * M) % s → a = b := by
        intro a b hab hb hmod
        have hd : s ∣ (x + b * M) - (x + a * M) :=
          Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hmod.symm)
        have he : (x + b * M) - (x + a * M) = (b - a) * M := by
          rw [Nat.sub_mul]
          omega
        rw [he] at hd
        have hd' : s ∣ b - a := Nat.Coprime.dvd_of_dvd_mul_right hc hd
        have : b - a = 0 := Nat.eq_zero_of_dvd_of_lt hd' (by omega)
        omega
      rcases Nat.le_total t₁ t₂ with h' | h'
      · exact key t₁ t₂ h' h₂ h
      · exact (key t₂ t₁ h' h₁ h.symm).symm)
  obtain ⟨t, ht, hft⟩ := hall r hr
  have hsome : ((List.range s).find? (fun t => (x + t * M) % s == r)).isSome := by
    rw [List.find?_isSome]
    exact ⟨t, List.mem_range.2 ht, by simp [hft]⟩
  obtain ⟨t', ht'⟩ := Option.isSome_iff_exists.1 hsome
  refine ⟨t', List.mem_range.1 (List.mem_of_find?_eq_some ht'), ?_, ?_⟩
  · simp [stepBack, ht']
  · have := List.find?_some ht'
    simpa using this

/-! ## The walk back -/

/-- From x short of M, the walk over spirals with a self on them comes to x with M added some
times, short of M with the spirals multiplied, and at the self on all its spirals. -/
theorem the_walk_from_x_comes_to_the_selves {written : List (Nat × Nat)} :
    ∀ (x M : Nat), x < M →
    (∀ p ∈ written, p.2 < p.1) →
    TogetherAt0On1sSpiralAlone (written.map Prod.fst) →
    (∀ p ∈ written, Nat.gcd M p.1 = 1) →
    ∃ k, walkFrom written x M = x + k * M ∧
      walkFrom written x M < M * multiplied (written.map Prod.fst) ∧
      ∀ p ∈ written, walkFrom written x M % p.1 = p.2 := by
  induction written with
  | nil =>
    intro x M hx _ _ _
    refine ⟨0, by simp [walkFrom], ?_, by simp⟩
    simp [walkFrom, multiplied]
    exact hx
  | cons p rest ih =>
    obtain ⟨s, r⟩ := p
    intro x M hx hself htog hM
    have hr : r < s := hself (s, r) (by simp)
    have hcop : Nat.gcd M s = 1 := hM (s, r) (by simp)
    obtain ⟨t, ht, hstep, hmod⟩ := the_step_back_comes_to_its_self (x := x) hcop hr
    have hps := List.pairwise_cons.1 (by simpa using htog :
      List.Pairwise (fun a b => Nat.gcd a b = 1) (s :: rest.map Prod.fst))
    have hy : x + t * M < M * s := by
      have h1 : t * M + M ≤ s * M := by
        have := Nat.mul_le_mul_right M (show t + 1 ≤ s by omega)
        simpa [Nat.add_mul] using this
      rw [Nat.mul_comm M s]
      omega
    obtain ⟨k, hk, hlt, hsel⟩ := ih (x + t * M) (M * s) hy
      (fun q hq => hself q (List.mem_cons_of_mem _ hq))
      hps.2
      (fun q hq => by
        have h1 : Nat.Coprime M q.1 := hM q (List.mem_cons_of_mem _ hq)
        have h2 : Nat.Coprime s q.1 := hps.1 q.1 (List.mem_map_of_mem hq)
        exact Nat.coprime_mul_iff_left.2 ⟨h1, h2⟩)
    have hwalk : walkFrom ((s, r) :: rest) x M = walkFrom rest (x + t * M) (M * s) := by
      simp [walkFrom, hstep]
    refine ⟨t + k * s, ?_, ?_, ?_⟩
    · rw [hwalk, hk]
      have e : (t + k * s) * M = t * M + k * (M * s) := by
        rw [Nat.add_mul, Nat.mul_assoc, Nat.mul_comm s M]
      rw [e, Nat.add_assoc]
    · rw [hwalk]
      simp only [List.map_cons, multiplied]
      rw [← Nat.mul_assoc]
      exact hlt
    · intro q hq
      rw [hwalk]
      rcases List.mem_cons.1 hq with hq | hq
      · subst hq
        rw [hk]
        have e : x + t * M + k * (M * s) = x + t * M + (k * M) * s := by
          rw [Nat.mul_assoc]
        rw [e, Nat.add_mul_mod_self_right]
        exact hmod
      · exact hsel q hq

/-- The walk back over spirals together at 0 on 1's spiral alone, two by two, with a self short of
its spiral on all of them, comes to a numbering short of the spirals multiplied, at those selves. -/
theorem the_walk_back_comes_to_a_numbering_with_those_selves {written : List (Nat × Nat)}
    (hself : ∀ p ∈ written, p.2 < p.1)
    (htog : TogetherAt0On1sSpiralAlone (written.map Prod.fst)) :
    walkBack written < multiplied (written.map Prod.fst) ∧
      ∀ p ∈ written, walkBack written % p.1 = p.2 := by
  obtain ⟨_, _, hlt, hsel⟩ := the_walk_from_x_comes_to_the_selves (written := written) 0 1
    (by decide) hself htog (fun p _ => Nat.gcd_one_left p.1)
  exact ⟨by simpa [walkBack] using hlt, hsel⟩

/-! ## Writing is one-to-one short of the spirals multiplied -/

theorem the_spirals_multiplied_are_at_0_on_a_spiral_of_them :
    ∀ {spirals : List Nat} {s : Nat}, s ∈ spirals → s ∣ multiplied spirals
  | s' :: rest, s, h => by
    rcases List.mem_cons.1 h with h | h
    · subst h
      exact Nat.dvd_mul_right _ _
    · exact Nat.dvd_trans (the_spirals_multiplied_are_at_0_on_a_spiral_of_them h)
        (Nat.dvd_mul_left _ _)

theorem a_spiral_together_at_0_with_all_on_1s_spiral_alone_is_with_them_multiplied {s : Nat} :
    ∀ {rest : List Nat}, (∀ t ∈ rest, Nat.gcd s t = 1) → Nat.gcd s (multiplied rest) = 1
  | [], _ => by simp [multiplied]
  | t :: rest, h => by
    have h1 : Nat.Coprime s t := h t (by simp)
    have h2 : Nat.Coprime s (multiplied rest) :=
      a_spiral_together_at_0_with_all_on_1s_spiral_alone_is_with_them_multiplied
        (fun u hu => h u (List.mem_cons_of_mem _ hu))
    exact Nat.Coprime.mul_right h1 h2

theorem a_numbering_at_0_on_all_the_spirals_is_at_0_on_them_multiplied :
    ∀ {spirals : List Nat} {d : Nat},
    TogetherAt0On1sSpiralAlone spirals → (∀ s ∈ spirals, s ∣ d) → multiplied spirals ∣ d
  | [], d, _, _ => by simp [multiplied]
  | s :: rest, d, htog, h => by
    have hp := List.pairwise_cons.1 htog
    have h1 : s ∣ d := h s (by simp)
    have h2 : multiplied rest ∣ d :=
      a_numbering_at_0_on_all_the_spirals_is_at_0_on_them_multiplied hp.2
        (fun t ht => h t (List.mem_cons_of_mem _ ht))
    have hc : Nat.Coprime s (multiplied rest) :=
      a_spiral_together_at_0_with_all_on_1s_spiral_alone_is_with_them_multiplied hp.1
    exact Nat.Coprime.mul_dvd_of_dvd_of_dvd hc h1 h2

/-- Short of the spirals multiplied, two numberings with the same self on all the spirals are one
numbering. -/
theorem two_numberings_short_of_the_spirals_multiplied_with_the_same_selves_are_one
    {spirals : List Nat} (htog : TogetherAt0On1sSpiralAlone spirals) {a b : Nat}
    (ha : a < multiplied spirals) (hb : b < multiplied spirals)
    (h : ∀ s ∈ spirals, a % s = b % s) : a = b := by
  have key : ∀ x y, x ≤ y → y < multiplied spirals → (∀ s ∈ spirals, x % s = y % s) → x = y := by
    intro x y hxy hy hxs
    have hd : multiplied spirals ∣ y - x :=
      a_numbering_at_0_on_all_the_spirals_is_at_0_on_them_multiplied htog
        (fun s hs => Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq (hxs s hs).symm))
    have : y - x = 0 := Nat.eq_zero_of_dvd_of_lt hd (by omega)
    omega
  rcases Nat.le_total a b with hab | hab
  · exact key a b hab hb h
  · exact (key b a hab ha (fun s hs => (h s hs).symm)).symm

/-! ## Writing N and walking back comes to N -/

theorem the_spirals_multiplied_past_0_are_all_past_0 :
    ∀ {spirals : List Nat}, 0 < multiplied spirals → ∀ s ∈ spirals, 0 < s
  | [], _ => by simp
  | s :: rest, h => by
    intro t ht
    simp only [multiplied] at h
    have hs : 0 < s := Nat.pos_of_ne_zero (fun h0 => by simp [h0] at h)
    have hr : 0 < multiplied rest := Nat.pos_of_ne_zero (fun h0 => by simp [h0] at h)
    rcases List.mem_cons.1 ht with ht | ht
    · subst ht
      exact hs
    · exact the_spirals_multiplied_past_0_are_all_past_0 hr t ht

/-- For any spirals together at 0 on 1's spiral alone, two by two, multiplying past N: N written on
them and walked back comes to N. -/
theorem writing_N_and_walking_back_comes_to_N {spirals : List Nat}
    (htog : TogetherAt0On1sSpiralAlone spirals) {N : Nat} (hN : N < multiplied spirals) :
    walkBack (writtenOn spirals N) = N := by
  have hpos := the_spirals_multiplied_past_0_are_all_past_0 (by omega : 0 < multiplied spirals)
  have hfst : (writtenOn spirals N).map Prod.fst = spirals := by
    simp [writtenOn, Function.comp_def]
  have hself : ∀ p ∈ writtenOn spirals N, p.2 < p.1 := by
    intro p hp
    obtain ⟨s, hs, hps⟩ := List.mem_map.1 hp
    rw [← hps]
    exact Nat.mod_lt N (hpos s hs)
  obtain ⟨hlt, hsel⟩ := the_walk_back_comes_to_a_numbering_with_those_selves hself
    (by rw [hfst]; exact htog)
  rw [hfst] at hlt
  apply two_numberings_short_of_the_spirals_multiplied_with_the_same_selves_are_one htog hlt hN
  intro s hs
  exact hsel (s, N % s) (List.mem_map.2 ⟨s, hs, rfl⟩)

/-- N and N with the spirals multiplied added have the same self on all the spirals. -/
theorem N_and_N_with_the_spirals_multiplied_added_have_the_same_selves {spirals : List Nat}
    (N : Nat) : ∀ s ∈ spirals, (N + multiplied spirals) % s = N % s := by
  intro s hs
  obtain ⟨c, hc⟩ := the_spirals_multiplied_are_at_0_on_a_spiral_of_them hs
  rw [hc, Nat.add_mul_mod_self_left]

/-! ## Writing N is not yet finding p and q -/

/-- On a prime spiral s, a self a of p other than 0 has one self b of q, and one alone, with a times
b at N's self n on s. With N not at 0 on s, the self 0 of p has none: s less 1 pairs are open. -/
theorem on_a_prime_spiral_a_self_of_p_other_than_0_has_one_self_of_q {s n a : Nat}
    (hs : 2 ≤ s ∧ ∀ d, d ∣ s → d = 1 ∨ d = s) (hn : n < s) (ha0 : 0 < a) (has : a < s) :
    ∃ b, b < s ∧ (a * b) % s = n ∧ ∀ b', b' < s → (a * b') % s = n → b' = b := by
  have hs0 : 0 < s := by omega
  have hc : Nat.Coprime s a := by
    unfold Nat.Coprime
    rcases hs.2 (Nat.gcd s a) (Nat.gcd_dvd_left s a) with h | h
    · exact h
    · exfalso
      have hsa : s ∣ a := h ▸ Nat.gcd_dvd_right s a
      have := Nat.le_of_dvd ha0 hsa
      omega
  have hone : ∀ b₁ b₂, b₁ < s → b₂ < s → (a * b₁) % s = (a * b₂) % s → b₁ = b₂ := by
    have key : ∀ b₁ b₂, b₁ ≤ b₂ → b₂ < s → (a * b₁) % s = (a * b₂) % s → b₁ = b₂ := by
      intro b₁ b₂ hle hb₂ hmod
      have hd : s ∣ a * b₂ - a * b₁ :=
        Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hmod.symm)
      rw [← Nat.mul_sub] at hd
      have hd' : s ∣ b₂ - b₁ := Nat.Coprime.dvd_of_dvd_mul_left hc hd
      have : b₂ - b₁ = 0 := Nat.eq_zero_of_dvd_of_lt hd' (by omega)
      omega
    intro b₁ b₂ h₁ h₂ h
    rcases Nat.le_total b₁ b₂ with h' | h'
    · exact key b₁ b₂ h' h₂ h
    · exact (key b₂ b₁ h' h₁ h.symm).symm
  obtain ⟨b, hb, hab⟩ := a_walk_short_of_s_never_at_the_same_self_twice_comes_to_all
    (s := s) (fun b => (a * b) % s) (fun b _ => Nat.mod_lt _ hs0) hone n hn
  exact ⟨b, hb, hab, fun b' hb' h' => hone b' b hb' hb (h'.trans hab.symm)⟩

/-- On any spiral, the self 0 of p with any self of q is at 0: with N not at 0 on s, it is no pair. -/
theorem the_self_0_of_p_with_any_self_of_q_is_at_0 (s b : Nat) : (0 * b) % s = 0 := by
  simp

/-! ## The seventeen spirals, and 142 -/

/-- The seventeen primes, 2 to 59. -/
def seventeen : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]

theorem the_seventeen_spirals_are_440_other_thans_together_at_0_on_1s_spiral_alone :
    seventeen.sum = 440 ∧ TogetherAt0On1sSpiralAlone seventeen := by
  decide +kernel

/-- The seventeen spirals multiplied are 1,922,760,350,154,212,639,070: past 2's power at 70, and
short of 2's power at 71. -/
theorem the_seventeen_multiplied_are_short_of_2_s_power_at_71 :
    multiplied seventeen = 1922760350154212639070 ∧ 2 ^ 70 ≤ multiplied seventeen ∧
      multiplied seventeen < 2 ^ 71 := by
  decide +kernel

/-- The seventeen spirals write all N of 70 bi-foldings, and walking back comes to N. -/
theorem the_seventeen_spirals_write_all_N_of_70_bi_foldings_and_walk_back {N : Nat}
    (hN : N < 2 ^ 70) : walkBack (writtenOn seventeen N) = N :=
  writing_N_and_walking_back_comes_to_N
    the_seventeen_spirals_are_440_other_thans_together_at_0_on_1s_spiral_alone.2
    (Nat.lt_of_lt_of_le hN the_seventeen_multiplied_are_short_of_2_s_power_at_71.2.1)

/-- 010001110 is 142. Written on 2, 3, 5 and 7, its selves are 0, 1, 2 and 2, and the walk back
comes to 142. -/
theorem at_142_written_on_2_3_5_and_7_and_walked_back :
    0b010001110 = 142 ∧ writtenOn [2, 3, 5, 7] 142 = [(2, 0), (3, 1), (5, 2), (7, 2)] ∧
      walkBack [(2, 0), (3, 1), (5, 2), (7, 2)] = 142 := by
  decide +kernel

/-- Short of 2 × 3 × 5 × 7, 210, 142 is the one numbering with the selves 0, 1, 2 and 2 on 2, 3, 5
and 7. -/
theorem at_142_one_numbering_short_of_210 {b : Nat} (hb : b < 210)
    (h : ∀ s ∈ [2, 3, 5, 7], b % s = 142 % s) : b = 142 :=
  two_numberings_short_of_the_spirals_multiplied_with_the_same_selves_are_one (by decide)
    (by simpa [multiplied] using hb) (by decide) h

end WritingN

#print axioms WritingN.a_walk_short_of_s_never_at_the_same_self_twice_comes_to_all
#print axioms WritingN.the_step_back_comes_to_its_self
#print axioms WritingN.the_walk_from_x_comes_to_the_selves
#print axioms WritingN.the_walk_back_comes_to_a_numbering_with_those_selves
#print axioms WritingN.the_spirals_multiplied_are_at_0_on_a_spiral_of_them
#print axioms WritingN.a_spiral_together_at_0_with_all_on_1s_spiral_alone_is_with_them_multiplied
#print axioms WritingN.a_numbering_at_0_on_all_the_spirals_is_at_0_on_them_multiplied
#print axioms WritingN.two_numberings_short_of_the_spirals_multiplied_with_the_same_selves_are_one
#print axioms WritingN.the_spirals_multiplied_past_0_are_all_past_0
#print axioms WritingN.writing_N_and_walking_back_comes_to_N
#print axioms WritingN.N_and_N_with_the_spirals_multiplied_added_have_the_same_selves
#print axioms WritingN.on_a_prime_spiral_a_self_of_p_other_than_0_has_one_self_of_q
#print axioms WritingN.the_self_0_of_p_with_any_self_of_q_is_at_0
#print axioms WritingN.the_seventeen_spirals_are_440_other_thans_together_at_0_on_1s_spiral_alone
#print axioms WritingN.the_seventeen_multiplied_are_short_of_2_s_power_at_71
#print axioms WritingN.the_seventeen_spirals_write_all_N_of_70_bi_foldings_and_walk_back
#print axioms WritingN.at_142_written_on_2_3_5_and_7_and_walked_back
#print axioms WritingN.at_142_one_numbering_short_of_210
