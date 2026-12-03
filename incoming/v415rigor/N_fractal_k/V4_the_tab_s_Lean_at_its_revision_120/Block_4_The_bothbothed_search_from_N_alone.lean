namespace Discovering

namespace In512Nows

/-! # The bothbothed search, from N alone

After the report's code and the Lean above, with the one name of the suggestion: the pairs of the
two sides, and the search that passes the pairs from N alone. -/

/-- The pairs of a numbering of the next one's side and a numbering of the prior one's side. -/
def bothbothedPairs (k : Nat) : List (Nat × Nat) :=
  (bothbothed k).flatMap (fun i => (bothbothed k).map (fun j => (i, j)))

/-- A pair is a numbering of a side with a numbering of a side. -/
theorem a_pair_is_two_numberings_of_the_sides {k i j : Nat} :
    (i, j) ∈ bothbothedPairs k ↔ i ∈ bothbothed k ∧ j ∈ bothbothed k := by
  simp [bothbothedPairs]

/-- The pairs are 2's power at k times 2's power at k. -/
theorem the_pairs_are_2_s_power_at_k_times_itself (k : Nat) :
    (bothbothedPairs k).length = 2 ^ k * 2 ^ k := by
  have twice : ∀ l : List Nat,
      (l.flatMap (fun e => [2 * e, 2 * e + 1])).length = 2 * l.length := by
    intro l
    induction l with
    | nil => rfl
    | cons e t ih =>
      rw [List.flatMap_cons, List.length_append, ih]
      simp only [List.length_cons, List.length_nil]
      omega
  have side : ∀ n, (bothbothed n).length = 2 ^ n := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [bothbothed, twice, ih, Nat.pow_succ]
      omega
  have h : ∀ l : List Nat,
      (l.flatMap (fun i => (bothbothed k).map (fun j => (i, j)))).length = l.length * 2 ^ k := by
    intro l
    induction l with
    | nil => simp
    | cons i t ih =>
      rw [List.flatMap_cons, List.length_append, ih, List.length_map, side, List.length_cons,
        Nat.add_mul, Nat.one_mul]
      omega
  rw [bothbothedPairs, h, side]

/-- The **bothbothed search**, from N alone: it passes the pairs, and at a pair where the next one
at i, times itself, and the prior one at j are at one self, it takes the look at i with 2's power
at k times j added. -/
def bothbothedSearch (N k : Nat) : Option (Nat × Nat) :=
  (bothbothedPairs k).findSome? (fun ij =>
    if (2 ^ ij.1 * 2 ^ ij.1) % N = (2 ^ (N + 1) * middle 1 N ^ (2 ^ (k + 1) * ij.2)) % N then
      look N (ij.1 + 2 ^ k * ij.2)
    else none)

/-- A passing of a list that finds y at a member, and y alone wherever it finds, finds y. -/
theorem a_passing_with_one_finding_finds_it {α β : Type} {l : List α} {f : α → Option β} {a : α}
    {y : β} (ha : a ∈ l) (hfa : f a = some y) (honly : ∀ b ∈ l, ∀ z, f b = some z → z = y) :
    l.findSome? f = some y := by
  cases h : l.findSome? f with
  | none =>
    rw [List.findSome?_eq_none_iff] at h
    simp [h a ha] at hfa
  | some z =>
    obtain ⟨b, hb, hfb⟩ := List.exists_of_findSome?_eq_some h
    rw [honly b hb z hfb]

/-- Short of the gathering, a look at N = p × q that finds a pair finds p and q. -/
theorem short_of_the_gathering_a_look_finds_p_and_q {p q m : Nat} {x : Nat × Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hm : m < middle 1 (p * q))
    (h : look (p * q) m = some x) : x = (p, q) := by
  obtain ⟨r, hr, rfl⟩ := the_look_finds_a_times_itself_alone h
  rcases only_two_middles hp hq hpq hr with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · rw [h1, h2]
  · unfold middle at hm
    omega

/-- With the middle of p and q short of 2's power at k times itself, and 2's power at k times
itself no further than the gathering, the bothbothed search **decides is**: p and q. -/
theorem the_bothbothed_search_decides_is {p q k : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (hN : (p * q) % 2 = 1) (hk : middle p q < 2 ^ k * 2 ^ k)
    (hg : 2 ^ k * 2 ^ k ≤ middle 1 (p * q)) :
    bothbothedSearch (p * q) k = some (p, q) := by
  obtain ⟨i, hi, j, hj, heq, hlook⟩ := in_k_bi_foldings_a_side_decided_is hp hq hpq hN hk
  unfold bothbothedSearch
  apply a_passing_with_one_finding_finds_it (a_pair_is_two_numberings_of_the_sides.2 ⟨hi, hj⟩)
  · show (if (2 ^ i * 2 ^ i) % (p * q) =
        (2 ^ (p * q + 1) * middle 1 (p * q) ^ (2 ^ (k + 1) * j)) % (p * q) then
        look (p * q) (i + 2 ^ k * j) else none) = some (p, q)
    rw [if_pos heq]
    exact hlook
  · rintro ⟨a, b⟩ hab z hz
    obtain ⟨ha, hb⟩ := a_pair_is_two_numberings_of_the_sides.1 hab
    have ha' := (the_bothbothed_numberings k a).1 ha
    have hb' := (the_bothbothed_numberings k b).1 hb
    change (if (2 ^ a * 2 ^ a) % (p * q) =
        (2 ^ (p * q + 1) * middle 1 (p * q) ^ (2 ^ (k + 1) * b)) % (p * q) then
        look (p * q) (a + 2 ^ k * b) else none) = some z at hz
    split at hz
    · apply short_of_the_gathering_a_look_finds_p_and_q hp hq hpq _ hz
      have h1 : 2 ^ k * b + 2 ^ k ≤ 2 ^ k * 2 ^ k := by
        rw [← Nat.mul_succ]
        exact Nat.mul_le_mul_left _ hb'
      omega
    · simp at hz

/-- At 161, from 161 alone, the bothbothed search at 2 bi-foldings a side decides is: 7 and 23;
its pairs are 16. -/
theorem at_161_the_bothbothed_search_decides_is :
    bothbothedSearch 161 2 = some (7, 23) ∧ (bothbothedPairs 2).length = 16 := by
  decide +kernel

/-- At 3,599, from 3,599 alone, the bothbothed search at 3 bi-foldings a side decides is: 59 and
61; its pairs are 64. -/
theorem at_3599_the_bothbothed_search_decides_is :
    bothbothedSearch 3599 3 = some (59, 61) ∧ (bothbothedPairs 3).length = 64 := by
  decide +kernel

/-- At N-fractal-2048, with q at most 1,024 bi-foldings inward, the bothbothed search at 512 bi-foldings
a side decides is: p and q; its pairs are 2's power at 1,024. -/
theorem at_n_fractal_2048_the_bothbothed_search_decides_is {p q : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (hN : p * q = nFractal2048) (hq1024 : q < 2 ^ 1024) :
    bothbothedSearch nFractal2048 512 = some (p, q) ∧ (bothbothedPairs 512).length = 2 ^ 1024 := by
  have hodd : (p * q) % 2 = 1 := by
    rw [hN]
    decide
  have h2 : (2 : Nat) ^ 1024 = 2 ^ 512 * 2 ^ 512 := by
    decide +kernel
  have hm : middle p q < 2 ^ 512 * 2 ^ 512 := by
    have h1 : middle p q < q := by
      unfold middle
      omega
    rw [← h2]
    exact Nat.lt_trans h1 hq1024
  have hg : 2 ^ 512 * 2 ^ 512 ≤ middle 1 (p * q) := by
    rw [hN]
    decide +kernel
  have h := the_bothbothed_search_decides_is (k := 512) hp hq hpq hodd hm hg
  rw [hN] at h
  exact ⟨h, by rw [the_pairs_are_2_s_power_at_k_times_itself, h2]⟩

/-- 512 nows of 440 other-thans are short of 2's power at 1,024. -/
theorem the_512_nows_of_440_other_thans_are_short_of_the_pairs : 512 * 440 < 2 ^ 1024 := by
  decide +kernel

end In512Nows

end Discovering

#print axioms Discovering.In512Nows.the_pairs_are_2_s_power_at_k_times_itself
#print axioms Discovering.In512Nows.short_of_the_gathering_a_look_finds_p_and_q
#print axioms Discovering.In512Nows.the_bothbothed_search_decides_is
#print axioms Discovering.In512Nows.at_161_the_bothbothed_search_decides_is
#print axioms Discovering.In512Nows.at_3599_the_bothbothed_search_decides_is
#print axioms Discovering.In512Nows.at_n_fractal_2048_the_bothbothed_search_decides_is
#print axioms Discovering.In512Nows.the_512_nows_of_440_other_thans_are_short_of_the_pairs
