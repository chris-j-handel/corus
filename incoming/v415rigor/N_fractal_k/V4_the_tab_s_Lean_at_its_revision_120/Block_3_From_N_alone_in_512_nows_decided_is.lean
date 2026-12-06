namespace Discovering

namespace In512Nows

/-! # From N alone, in 512 nows decided is

From the report's Prior-existings alone, with no given of q's bi-foldings: the middle of p and q is
short of N, and N is short of 2's power at 1,024 times itself, so 1,024 bi-foldings bothbothed a
side, 2,048 bi-foldings, 512 nows, decide; and the deciding is a function of N alone. After the
report's code and the two Lean blocks above. -/

/-- From N alone, the deciding of k bi-foldings bothbothed a side: of the numberings i and j the
next side and the prior side come to, a pair where the next one at i, times itself, and the prior
one at j are at one self, and where the look at i with 2's power at k times j added finds a pair
other than 1 and N. -/
def bothbothedDeciding (N k : Nat) : Option (Nat × Nat) :=
  ((bothbothed k).flatMap (fun i => (bothbothed k).map (fun j => (i, j)))).findSome? (fun ij =>
    if (2 ^ ij.1 * 2 ^ ij.1) % N = (2 ^ (N + 1) * middle 1 N ^ (2 ^ (k + 1) * ij.2)) % N then
      (look N (ij.1 + 2 ^ k * ij.2)).filter (fun ab => 1 < ab.1)
    else none)

/-- A list's find is x, where one of the list finds x and every one finding finds x. -/
theorem the_find_is_the_one_found {α β : Type} (l : List α) (f : α → Option β) (x : β)
    (hsome : ∃ y ∈ l, f y = some x) (hall : ∀ y ∈ l, ∀ z, f y = some z → z = x) :
    l.findSome? f = some x := by
  induction l with
  | nil =>
    obtain ⟨y, hy, _⟩ := hsome
    cases hy
  | cons a t ih =>
    cases hfa : f a with
    | some z =>
      have hz := hall a List.mem_cons_self z hfa
      simp only [List.findSome?_cons, hfa, hz]
    | none =>
      simp only [List.findSome?_cons, hfa]
      apply ih
      · obtain ⟨y, hy, hfy⟩ := hsome
        rcases List.mem_cons.1 hy with hya | hy'
        · rw [hya, hfa] at hfy
          cases hfy
        · exact ⟨y, hy', hfy⟩
      · intro y hy z hz
        exact hall y (List.mem_cons_of_mem _ hy) z hz

/-- A pair the look finds at N = p × q, other than 1 and N, is p and q. -/
theorem a_pair_other_than_1_and_N_is_p_and_q {p q m a b : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (h : look (p * q) m = some (a, b)) (ha : 1 < a) : a = p ∧ b = q := by
  obtain ⟨r, hr, hab⟩ := the_look_finds_a_times_itself_alone h
  simp only [Prod.mk.injEq] at hab
  obtain ⟨rfl, rfl⟩ := hab
  have hrm : r ≤ m := by
    by_cases h' : r ≤ m
    · exact h'
    · have : m * m < r * r := Nat.mul_self_lt_mul_self (by omega)
      omega
  have hprod : (m - r) * (m + r) = p * q := by
    rw [Nat.mul_comm, ← Nat.mul_self_sub_mul_self_eq]
    omega
  rcases p_times_q_two_ways_alone hp hq hpq (by omega) hprod with ⟨h1, -⟩ | ⟨h1, h2⟩
  · omega
  · exact ⟨h1, h2⟩

/-- At N = p × q, with the middle of p and q short of 2's power at k times itself, the deciding of
k bi-foldings bothbothed a side, from N alone, is p and q. -/
theorem the_bothbothed_deciding_is_p_and_q {p q k : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (hN : (p * q) % 2 = 1) (hk : middle p q < 2 ^ k * 2 ^ k) :
    bothbothedDeciding (p * q) k = some (p, q) := by
  obtain ⟨hpo, hqo⟩ := p_and_q_are_odd hN
  have hp2 := hp.1
  unfold bothbothedDeciding
  apply the_find_is_the_one_found
  · refine ⟨(middle p q % 2 ^ k, middle p q / 2 ^ k), ?_, ?_⟩
    · rw [List.mem_flatMap]
      refine ⟨middle p q % 2 ^ k,
        (the_bothbothed_numberings k _).2 (Nat.mod_lt _ (Nat.two_pow_pos k)), ?_⟩
      rw [List.mem_map]
      exact ⟨middle p q / 2 ^ k, (the_bothbothed_numberings k _).2 (Nat.div_lt_of_lt_mul hk), rfl⟩
    · rw [if_pos (the_next_one_times_itself_and_the_prior_one_at_one_self hp hq hpq hN
        (Nat.mod_add_div _ _)), Nat.mod_add_div, the_look_at_the_middle_of_p_and_q hpq hpo hqo]
      simp only [Option.filter]
      rw [if_pos (by simp; omega)]
  · intro ij _ z hz
    split at hz
    · cases hl : look (p * q) (ij.1 + 2 ^ k * ij.2) with
      | none =>
        rw [hl] at hz
        simp [Option.filter] at hz
      | some ab =>
        rw [hl] at hz
        simp only [Option.filter] at hz
        split at hz
        · rename_i hab
          simp only [Option.some.injEq] at hz
          subst hz
          have h1 : 1 < ab.1 := by simpa using hab
          obtain ⟨a, b⟩ := ab
          obtain ⟨rfl, rfl⟩ := a_pair_other_than_1_and_N_is_p_and_q hp hq hpq hl h1
          rfl
        · cases hz
    · cases hz

/-- At 161, the deciding of 2 bi-foldings bothbothed a side, and of 4, where the gathering's pair 1
and 161 comes too and is passed over, from 161 alone, is 7 and 23. -/
theorem at_161_the_bothbothed_deciding_is_7_and_23 :
    bothbothedDeciding 161 2 = some (7, 23) ∧ bothbothedDeciding 161 4 = some (7, 23) := by
  decide +kernel

/-- At 3,599, the deciding of 3 bi-foldings bothbothed a side, from 3,599 alone, is 59 and 61. -/
theorem at_3599_the_bothbothed_deciding_is_59_and_61 :
    bothbothedDeciding 3599 3 = some (59, 61) := by
  decide +kernel

/-- **At N-fractal-2048, from N alone, in 512 nows decided is.** From the report's Prior-existings alone,
the middle of p and q is short of N, and N is short of 2's power at 1,024 times itself: the deciding
of 1,024 bi-foldings bothbothed a side, 2,048 bi-foldings, 512 nows of four, from N alone, is p and
q. -/
theorem n_fractal_2048_from_N_alone_in_512_nows_decided_is {p q : Nat} (hp : IsPrime p)
    (hq : IsPrime q) (hpq : p < q) (hN : p * q = nFractal2048) :
    bothbothedDeciding nFractal2048 1024 = some (p, q) ∧ 1024 + 1024 = 512 * 4 := by
  have hodd : (p * q) % 2 = 1 := by
    rw [hN]
    decide
  have hm : middle p q < 2 ^ 1024 * 2 ^ 1024 := by
    have hp2 := hp.1
    have h1 : middle p q < q := by
      unfold middle
      omega
    have hqN : q ≤ p * q := Nat.le_mul_of_pos_left q (by omega)
    have h2 : (2 : Nat) ^ 2048 = 2 ^ 1024 * 2 ^ 1024 := by
      decide +kernel
    have h3 := n_fractal_2048_is_2048_bi_foldings_inward.2
    rw [← hN] at h3
    rw [← h2]
    exact Nat.lt_of_lt_of_le h1 (Nat.le_trans hqN (Nat.le_of_lt h3))
  refine ⟨?_, by decide⟩
  have h := the_bothbothed_deciding_is_p_and_q (k := 1024) hp hq hpq hodd hm
  rw [hN] at h
  exact h

end In512Nows

end Discovering

#print axioms Discovering.In512Nows.the_find_is_the_one_found
#print axioms Discovering.In512Nows.a_pair_other_than_1_and_N_is_p_and_q
#print axioms Discovering.In512Nows.the_bothbothed_deciding_is_p_and_q
#print axioms Discovering.In512Nows.at_161_the_bothbothed_deciding_is_7_and_23
#print axioms Discovering.In512Nows.at_3599_the_bothbothed_deciding_is_59_and_61
#print axioms Discovering.In512Nows.n_fractal_2048_from_N_alone_in_512_nows_decided_is
