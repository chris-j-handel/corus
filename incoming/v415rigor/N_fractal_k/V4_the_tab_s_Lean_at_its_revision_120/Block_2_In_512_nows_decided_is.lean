namespace Discovering

namespace In512Nows

/-! # In 512 nows decided is

From the Prior-existings, the report's with them, to 512 nows decided is: after the report's code
and the Lean above, with p and q prime, p less than q, N = p × q, N odd, and q at most 1,024
bi-foldings inward. -/

/-! ## Now-existings

A start's powers, as in the Lean of a start's powers in Suggestions incoming: 2's power at N with 1
added is at the place of its power at p + q round N. -/

/-- The numberings of a list, multiplied together. -/
def timesAll (l : List Nat) : Nat := l.foldr (· * ·) 1

/-- Two lists of the same numberings in another order multiply to the same. -/
theorem timesAll_perm {l₁ l₂ : List Nat} (h : l₁.Perm l₂) : timesAll l₁ = timesAll l₂ := by
  induction h with
  | nil => rfl
  | cons x _ ih =>
    show x * timesAll _ = x * timesAll _
    rw [ih]
  | swap x y l =>
    show y * (x * timesAll l) = x * (y * timesAll l)
    exact Nat.mul_left_comm y x (timesAll l)
  | trans _ _ ih1 ih2 => exact ih1.trans ih2

/-- A list of different numberings, all among another list's numberings and no fewer, has all of
that list's numberings. -/
theorem all_in_by_length {l₁ l₂ : List Nat} (h1 : l₁.Nodup) (hsub : l₁ ⊆ l₂)
    (hlen : l₂.length ≤ l₁.length) : l₂ ⊆ l₁ := by
  intro x hx
  apply Classical.byContradiction
  intro hxl
  have hsub' : l₁ ⊆ l₂.erase x := by
    intro y hy
    have hyx : y ≠ x := fun h => hxl (h ▸ hy)
    exact (List.mem_erase_of_ne hyx).2 (hsub hy)
  have h2 := List.Nodup.length_le_of_subset h1 hsub'
  rw [List.length_erase_of_mem hx] at h2
  have h3 : 0 < l₂.length := List.length_pos_of_mem hx
  omega

/-- A start with nothing in common with p puts two different places short of p at two
different places on p's spiral. -/
theorem a_start_puts_places_apart {p a x y : Nat} (hp : IsPrime p) (ha : a % p ≠ 0)
    (hx : x < p) (hy : y < p) (h : a * x % p = a * y % p) : x = y := by
  have key : ∀ x y, x ≤ y → y < p → a * x % p = a * y % p → x = y := by
    intro x y hxy hy h
    have hd : p ∣ a * (y - x) := by
      rw [Nat.mul_sub]
      exact Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq h.symm)
    rcases a_product_at_0_on_a_prime_s_spiral hp hd with h1 | h1
    · exact absurd (Nat.mod_eq_zero_of_dvd h1) ha
    · have := Nat.eq_zero_of_dvd_of_lt h1 (by omega)
      omega
  rcases Nat.le_total x y with hxy | hxy
  · exact key x y hxy hy h
  · exact (key y x hxy hx h.symm).symm

/-- A start with nothing in common with p puts no place from 1 to p less 1 at 0 on p's spiral. -/
theorem a_start_puts_no_place_at_0 {p a k : Nat} (hp : IsPrime p) (ha : a % p ≠ 0)
    (hk0 : 0 < k) (hk : k < p) : a * k % p ≠ 0 := by
  intro h
  rcases a_product_at_0_on_a_prime_s_spiral hp (Nat.dvd_of_mod_eq_zero h) with h1 | h1
  · exact ha (Nat.mod_eq_zero_of_dvd h1)
  · have := Nat.le_of_dvd hk0 h1
    omega

/-- Places from 1 to p less 1, multiplied together, are not at 0 on p's spiral. -/
theorem places_multiplied_are_not_at_0 {p : Nat} (hp : IsPrime p) :
    ∀ l : List Nat, (∀ k ∈ l, 0 < k ∧ k < p) → timesAll l % p ≠ 0 := by
  intro l
  induction l with
  | nil =>
    intro _
    show 1 % p ≠ 0
    rw [Nat.mod_eq_of_lt (by have := hp.1; omega)]
    omega
  | cons k t ih =>
    intro hl h
    rcases a_product_at_0_on_a_prime_s_spiral hp
        (Nat.dvd_of_mod_eq_zero (show (k * timesAll t) % p = 0 from h)) with h1 | h1
    · have hk := hl k List.mem_cons_self
      have := Nat.le_of_dvd hk.1 h1
      omega
    · exact ih (fun j hj => hl j (List.mem_cons_of_mem _ hj)) (Nat.mod_eq_zero_of_dvd h1)

/-- The start times a list's numberings, multiplied together, is the start's power at the
list's length times the list multiplied together. -/
theorem timesAll_start (a : Nat) (l : List Nat) :
    timesAll (l.map (fun k => a * k)) = a ^ l.length * timesAll l := by
  induction l with
  | nil => simp [timesAll]
  | cons k t ih =>
    show a * k * timesAll (t.map (fun k => a * k)) = a ^ (t.length + 1) * (k * timesAll t)
    rw [ih, Nat.pow_succ]
    ac_rfl

/-- A list multiplied together is at the same place on p's spiral as its places on p's spiral
multiplied together. -/
theorem timesAll_on_a_spiral (p : Nat) (l : List Nat) :
    timesAll (l.map (· % p)) % p = timesAll l % p := by
  induction l with
  | nil => rfl
  | cons k t ih =>
    show (k % p * timesAll (t.map (· % p))) % p = (k * timesAll t) % p
    rw [Nat.mul_mod (k % p), Nat.mod_mod, ih, ← Nat.mul_mod]

/-- A start with nothing in common with a prime p has its power at the p less 1 now at 1 on p's
spiral. -/
theorem a_start_s_power_at_p_less_1_is_at_1_on_p_s_spiral {p a : Nat} (hp : IsPrime p)
    (ha : a % p ≠ 0) : a ^ (p - 1) % p = 1 := by
  have hp2 := hp.1
  have hp0 : 0 < p := by omega
  have hL : (List.range' 1 (p - 1)).Nodup := List.nodup_range'
  have hmemL : ∀ k, k ∈ List.range' 1 (p - 1) ↔ 0 < k ∧ k < p := by
    intro k
    rw [List.mem_range'_1]
    constructor <;> intro h <;> omega
  have hM : ((List.range' 1 (p - 1)).map (fun k => a * k % p)).Nodup := by
    apply different_numberings_stay_different hL
    intro x hx y hy hxy
    exact a_start_puts_places_apart hp ha ((hmemL x).1 hx).2 ((hmemL y).1 hy).2 hxy
  have hML : (List.range' 1 (p - 1)).map (fun k => a * k % p) ⊆ List.range' 1 (p - 1) := by
    intro m hm
    rcases List.mem_map.1 hm with ⟨k, hk, rfl⟩
    have hk' := (hmemL k).1 hk
    rw [hmemL]
    exact ⟨Nat.pos_of_ne_zero (a_start_puts_no_place_at_0 hp ha hk'.1 hk'.2), Nat.mod_lt _ hp0⟩
  have hLM := all_in_by_length hM hML (by simp)
  have hperm : ((List.range' 1 (p - 1)).map (fun k => a * k % p)).Perm (List.range' 1 (p - 1)) :=
    (List.perm_ext_iff_of_nodup hM hL).2 (fun x => ⟨fun h => hML h, fun h => hLM h⟩)
  have hprod : (a ^ (p - 1) * timesAll (List.range' 1 (p - 1))) % p
      = timesAll (List.range' 1 (p - 1)) % p := by
    have e1 : (List.range' 1 (p - 1)).map (fun k => a * k % p)
        = ((List.range' 1 (p - 1)).map (fun k => a * k)).map (· % p) := by
      rw [List.map_map]
      rfl
    have h1 := timesAll_on_a_spiral p ((List.range' 1 (p - 1)).map (fun k => a * k))
    rw [← e1, timesAll_perm hperm, timesAll_start, List.length_range'] at h1
    exact h1.symm
  have hP := places_multiplied_are_not_at_0 hp (List.range' 1 (p - 1)) (fun k hk => (hmemL k).1 hk)
  have hpos : 1 ≤ a ^ (p - 1) :=
    Nat.pow_pos (Nat.pos_of_ne_zero (fun h => ha (by rw [h, Nat.zero_mod])))
  have hd : p ∣ (a ^ (p - 1) - 1) * timesAll (List.range' 1 (p - 1)) := by
    rw [Nat.sub_mul, Nat.one_mul]
    exact Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hprod)
  rcases a_product_at_0_on_a_prime_s_spiral hp hd with h1 | h1
  · obtain ⟨c, hc⟩ := h1
    have : a ^ (p - 1) = p * c + 1 := by omega
    rw [this, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega : 1 < p)]
  · exact absurd (Nat.mod_eq_zero_of_dvd h1) hP

/-- A start with nothing in common with N has its power at the now of p less 1 times q less 1
at 1 on N's spiral. -/
theorem a_start_s_power_at_p_less_1_times_q_less_1_is_at_1_on_N_s_spiral {p q a : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hap : a % p ≠ 0) (haq : a % q ≠ 0) :
    a ^ ((p - 1) * (q - 1)) % (p * q) = 1 := by
  have hp2 := hp.1
  have hq2 := hq.1
  have h1p : a ^ ((p - 1) * (q - 1)) % p = 1 := by
    rw [Nat.pow_mul, Nat.pow_mod, a_start_s_power_at_p_less_1_is_at_1_on_p_s_spiral hp hap,
      Nat.one_pow, Nat.mod_eq_of_lt (by omega : 1 < p)]
  have h1q : a ^ ((p - 1) * (q - 1)) % q = 1 := by
    rw [Nat.mul_comm (p - 1) (q - 1), Nat.pow_mul, Nat.pow_mod,
      a_start_s_power_at_p_less_1_is_at_1_on_p_s_spiral hq haq, Nat.one_pow,
      Nat.mod_eq_of_lt (by omega : 1 < q)]
  have hN : 1 < p * q := by
    have : 2 * 2 ≤ p * q := Nat.mul_le_mul hp2 hq2
    omega
  apply no_two_selves_of_N_have_the_same_self_on_p_s_spiral_and_on_q_s_spiral hp hq hpq (Nat.mod_lt _ (by omega)) hN
  · rw [Nat.mod_mul_right_mod, h1p, Nat.mod_eq_of_lt (by omega : 1 < p)]
  · rw [Nat.mod_mul_left_mod, h1q, Nat.mod_eq_of_lt (by omega : 1 < q)]

/-- N with 1 added is p less 1 times q less 1, with p + q added. -/
theorem N_with_1_added_is_p_less_1_times_q_less_1_with_p_plus_q_added {p q : Nat}
    (hp : 1 ≤ p) (hq : 1 ≤ q) : p * q + 1 = (p - 1) * (q - 1) + (p + q) := by
  obtain ⟨p', rfl⟩ : ∃ p', p = p' + 1 := ⟨p - 1, by omega⟩
  obtain ⟨q', rfl⟩ : ∃ q', q = q' + 1 := ⟨q - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  grind

/-- A start's power at N with 1 added is at the same place on N's spiral as its power at
p + q. -/
theorem a_start_s_power_at_N_with_1_added_is_its_power_at_p_plus_q {p q a : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hap : a % p ≠ 0) (haq : a % q ≠ 0) :
    a ^ (p * q + 1) % (p * q) = a ^ (p + q) % (p * q) := by
  rw [N_with_1_added_is_p_less_1_times_q_less_1_with_p_plus_q_added (by have := hp.1; omega)
      (by have := hq.1; omega), Nat.pow_add a ((p - 1) * (q - 1)) (p + q),
    Nat.mul_mod (a ^ ((p - 1) * (q - 1))) (a ^ (p + q)) (p * q),
    a_start_s_power_at_p_less_1_times_q_less_1_is_at_1_on_N_s_spiral hp hq hpq hap haq,
    Nat.one_mul, Nat.mod_mod]

/-! ### Bi-foldings bothbothed, to 512 nows -/

/-- The numberings k bi-foldings **bothbothed** come to from 0: at a bi-folding a numbering goes to
twice itself and to twice itself with 1 added, both together. -/
def bothbothed : Nat → List Nat
  | 0 => [0]
  | k + 1 => (bothbothed k).flatMap (fun e => [2 * e, 2 * e + 1])

/-- In k bi-foldings bothbothed from 0, the numberings come to are all the numberings short of 2's
power at k. -/
theorem the_bothbothed_numberings (k e : Nat) : e ∈ bothbothed k ↔ e < 2 ^ k := by
  induction k generalizing e with
  | zero =>
    simp only [bothbothed, List.mem_cons, List.mem_nil_iff, or_false, Nat.pow_zero]
    omega
  | succ k ih =>
    simp only [bothbothed, List.mem_flatMap, List.mem_cons, List.mem_nil_iff, or_false, ih,
      Nat.pow_succ]
    constructor
    · intro ⟨d, hd, h⟩
      omega
    · intro he
      exact ⟨e / 2, by omega, by omega⟩

/-- A self's **bi-folding** round N, with the start a: its times-itself, and its times-itself with
the start, both together. -/
def biFolding (N a x : Nat) : List Nat := [x * x % N, x * x * a % N]

/-- The selves k bi-foldings bothbothed come to round N from the self 1, with the start a. -/
def bothbothedSelves (N a : Nat) : Nat → List Nat
  | 0 => [1 % N]
  | k + 1 => (bothbothedSelves N a k).flatMap (biFolding N a)

/-- The selves k bi-foldings bothbothed come to are the start's powers at the numberings they come
to, round N. -/
theorem the_bothbothed_selves_are_the_start_s_powers (N a k : Nat) :
    bothbothedSelves N a k = (bothbothed k).map (fun e => a ^ e % N) := by
  induction k with
  | zero => simp [bothbothedSelves, bothbothed]
  | succ k ih =>
    rw [bothbothedSelves, ih, bothbothed, List.flatMap_map, List.map_flatMap]
    congr 1
    funext e
    have h1 : a ^ e % N * (a ^ e % N) % N = a ^ (2 * e) % N := by
      rw [← Nat.mul_mod, ← Nat.pow_add, Nat.two_mul]
    have h2 : a ^ e % N * (a ^ e % N) * a % N = a ^ (2 * e + 1) % N := by
      rw [Nat.mul_mod, h1, ← Nat.mul_mod, Nat.pow_succ]
    simp only [biFolding, List.map_cons, List.map_nil, h1, h2]

/-- Twice the gathering is at 1 round an odd N. -/
theorem twice_the_gathering_is_at_1 {N : Nat} (hN : N % 2 = 1) (hN1 : 1 < N) :
    (2 * middle 1 N) % N = 1 := by
  have h : 2 * middle 1 N = N + 1 := by
    unfold middle
    omega
  rw [h, Nat.add_mod_left]
  exact Nat.mod_eq_of_lt hN1

/-- 2's power and the gathering's power at one numbering, multiplied, are at 1 round an odd N. -/
theorem two_s_power_times_the_gathering_s_is_at_1 {N : Nat} (hN : N % 2 = 1) (hN1 : 1 < N)
    (t : Nat) : (2 ^ t * middle 1 N ^ t) % N = 1 := by
  rw [← Nat.mul_pow, Nat.pow_mod, twice_the_gathering_is_at_1 hN hN1, Nat.one_pow,
    Nat.mod_eq_of_lt hN1]

/-- With i and 2's power at k times j added the middle of p and q, the next one at i, times
itself, and the prior one at j, the one at the N + 1 now times the gathering's power at 2's power
at k + 1 times j, are at one self round N. -/
theorem the_next_one_times_itself_and_the_prior_one_at_one_self {p q k i j : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hN : (p * q) % 2 = 1)
    (hij : i + 2 ^ k * j = middle p q) :
    (2 ^ i * 2 ^ i) % (p * q) =
      (2 ^ (p * q + 1) * middle 1 (p * q) ^ (2 ^ (k + 1) * j)) % (p * q) := by
  have hp2 := hp.1
  have hq2 := hq.1
  obtain ⟨hpo, hqo⟩ := p_and_q_are_odd hN
  have h2p : 2 % p ≠ 0 := by
    rw [Nat.mod_eq_of_lt (by omega : 2 < p)]
    omega
  have h2q : 2 % q ≠ 0 := by
    rw [Nat.mod_eq_of_lt (by omega : 2 < q)]
    omega
  have hN1 : 1 < p * q := by
    have : 2 * 2 ≤ p * q := Nat.mul_le_mul hp2 hq2
    omega
  have ht : 2 ^ (k + 1) * j = 2 * (2 ^ k * j) := by
    rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2, Nat.mul_assoc]
  have hsplit : p + q = i + i + 2 ^ (k + 1) * j := by
    have h2 : 2 * middle p q = p + q := by
      unfold middle
      omega
    rw [ht]
    omega
  have hpower := a_start_s_power_at_N_with_1_added_is_its_power_at_p_plus_q hp hq hpq h2p h2q
  have hone := two_s_power_times_the_gathering_s_is_at_1 hN hN1 (2 ^ (k + 1) * j)
  generalize 2 ^ (k + 1) * j = t at hsplit hone ⊢
  generalize middle 1 (p * q) = g at hone ⊢
  rw [← Nat.pow_add, Nat.mul_mod, hpower, ← Nat.mul_mod, hsplit, Nat.pow_add 2 (i + i) t,
    Nat.mul_assoc, Nat.mul_mod (2 ^ (i + i)), hone, Nat.mul_one, Nat.mod_mod]

/-- With the middle of p and q short of 2's power at k times itself, in k bi-foldings bothbothed a
side, the next one comes to a numbering i and the prior one to a numbering j with the next one at
i, times itself, and the prior one at j at one self; i with 2's power at k times j added is the
middle of p and q, and the look there **decides is**: p and q. -/
theorem in_k_bi_foldings_a_side_decided_is {p q k : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (hN : (p * q) % 2 = 1) (hk : middle p q < 2 ^ k * 2 ^ k) :
    ∃ i ∈ bothbothed k, ∃ j ∈ bothbothed k,
      (2 ^ i * 2 ^ i) % (p * q) =
        (2 ^ (p * q + 1) * middle 1 (p * q) ^ (2 ^ (k + 1) * j)) % (p * q) ∧
      look (p * q) (i + 2 ^ k * j) = some (p, q) := by
  obtain ⟨hpo, hqo⟩ := p_and_q_are_odd hN
  have hpos : 0 < 2 ^ k := Nat.two_pow_pos k
  refine ⟨middle p q % 2 ^ k, (the_bothbothed_numberings k _).2 (Nat.mod_lt _ hpos),
    middle p q / 2 ^ k, (the_bothbothed_numberings k _).2 (Nat.div_lt_of_lt_mul hk), ?_, ?_⟩
  · exact the_next_one_times_itself_and_the_prior_one_at_one_self hp hq hpq hN
      (Nat.mod_add_div _ _)
  · rw [Nat.mod_add_div]
    exact the_look_at_the_middle_of_p_and_q hpq hpo hqo

/-- At 161, the middle 15 is short of 4 times 4: in 2 bi-foldings bothbothed a side, the next
ones at 0 to 3 and the prior ones at 0 to 3 are at one self at 3 and 3 alone, 3 with 4 times 3
added is 15, and the look decides is: 7 and 23. -/
theorem at_161_in_2_bi_foldings_a_side_decided_is :
    (bothbothed 2).flatMap (fun i => ((bothbothed 2).filter (fun j =>
        (2 ^ i * 2 ^ i) % 161 == (2 ^ 162 * middle 1 161 ^ (2 ^ 3 * j)) % 161)).map
          (fun j => (i, j))) = [(3, 3)] ∧
    look 161 (3 + 4 * 3) = some (7, 23) := by
  decide +kernel

/-- At 3,599, the middle 60 is short of 8 times 8: in 3 bi-foldings bothbothed a side, the next
ones at 0 to 7 and the prior ones at 0 to 7 are at one self at 4 and 7 alone, 4 with 8 times 7
added is 60, and the look decides is: 59 and 61. -/
theorem at_3599_in_3_bi_foldings_a_side_decided_is :
    (bothbothed 3).flatMap (fun i => ((bothbothed 3).filter (fun j =>
        (2 ^ i * 2 ^ i) % 3599 == (2 ^ 3600 * middle 1 3599 ^ (2 ^ 4 * j)) % 3599)).map
          (fun j => (i, j))) = [(4, 7)] ∧
    look 3599 (4 + 8 * 7) = some (59, 61) := by
  decide +kernel

/-- 512 bi-foldings a side, 1,024 bi-foldings, are 256 nows of four bi-foldings, before the 512th
now, the ending. -/
theorem the_1024_bi_foldings_are_256_nows : 512 + 512 = 256 * 4 ∧ 256 < 512 := by
  decide

/-- **N-fractal-2048 in 512 nows, decided is.** With q at most 1,024 bi-foldings inward, the middle of p
and q is short of 2's power at 512 times itself. In 512 bi-foldings bothbothed a side, 256 nows,
the next one comes to a numbering i and the prior one to a numbering j with the next one at i,
times itself, and the prior one at j at one self, and the look at i with 2's power at 512 times j
added decides is: p and q. -/
theorem n_fractal_2048_in_512_nows_decided_is {p q : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p < q) (hN : p * q = nFractal2048) (hq1024 : q < 2 ^ 1024) :
    ∃ i ∈ bothbothed 512, ∃ j ∈ bothbothed 512,
      (2 ^ i * 2 ^ i) % nFractal2048 =
        (2 ^ (nFractal2048 + 1) * middle 1 nFractal2048 ^ (2 ^ 513 * j)) % nFractal2048 ∧
      look nFractal2048 (i + 2 ^ 512 * j) = some (p, q) := by
  have hodd : (p * q) % 2 = 1 := by
    rw [hN]
    decide
  have hm : middle p q < 2 ^ 512 * 2 ^ 512 := by
    have h1 : middle p q < q := by
      unfold middle
      omega
    have h2 : (2 : Nat) ^ 1024 = 2 ^ 512 * 2 ^ 512 := by
      decide +kernel
    rw [← h2]
    exact Nat.lt_trans h1 hq1024
  have h := in_k_bi_foldings_a_side_decided_is (k := 512) hp hq hpq hodd hm
  rw [hN, show (512 + 1 : Nat) = 513 from rfl] at h
  exact h

end In512Nows

end Discovering

#print axioms Discovering.In512Nows.a_start_s_power_at_N_with_1_added_is_its_power_at_p_plus_q
#print axioms Discovering.In512Nows.the_bothbothed_numberings
#print axioms Discovering.In512Nows.the_bothbothed_selves_are_the_start_s_powers
#print axioms Discovering.In512Nows.two_s_power_times_the_gathering_s_is_at_1
#print axioms Discovering.In512Nows.the_next_one_times_itself_and_the_prior_one_at_one_self
#print axioms Discovering.In512Nows.in_k_bi_foldings_a_side_decided_is
#print axioms Discovering.In512Nows.at_161_in_2_bi_foldings_a_side_decided_is
#print axioms Discovering.In512Nows.at_3599_in_3_bi_foldings_a_side_decided_is
#print axioms Discovering.In512Nows.the_1024_bi_foldings_are_256_nows
#print axioms Discovering.In512Nows.n_fractal_2048_in_512_nows_decided_is
