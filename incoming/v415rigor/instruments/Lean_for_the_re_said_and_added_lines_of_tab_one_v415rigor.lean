namespace Discovering

/-! # The Lean for the re-said and added lines, v415 rigor

After the report's code: the theorems of the lines v415 rigor's suggestion cards re-say or add, in
the report's own names. The report's code stays as it is. -/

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

/-- A middle's **now**: the middle with itself added, the two numberings it is the middle of
added. -/
def nowOf (m : Nat) : Nat := m + m

/-- Middle after middle, the prior-sequencing's nows step by 2, an odd now between two middles' nows. -/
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

/-- The **selves of the seventeen spirals**: the self s of k's spiral, k among the seventeen and
s short of k. -/
def selvesOfTheSeventeen : List (Nat × Nat) :=
  seventeenPrimes.flatMap fun k => (List.range k).map fun s => (k, s)

/-- The seventeen spirals are 440 selves, no two the same. -/
theorem the_seventeen_spirals_are_440_selves :
    selvesOfTheSeventeen.length = 440 ∧ selvesOfTheSeventeen.Nodup := by
  decide +kernel

/-- The 440 selves are two's alternating's 2 selves and the sixteen odd primes' 438 selves. -/
theorem the_440_selves_are_2_s_spiral_s_2_and_the_sixteen_odd_primes_438 :
    seventeenPrimes = 2 :: sixteenOddPrimes ∧
    (selvesOfTheSeventeen.filter fun ks => ks.1 == 2).length = 2 ∧
    (selvesOfTheSeventeen.filter fun ks => ks.1 != 2).length = 438 := by
  decide +kernel

/-- 438 is (16 + 57) × 2 × 3, and 59 less 2 is 57: arithmetic alone, needed by no theorem. -/
theorem four_hundred_thirty_eight_is_16_plus_57_times_2_times_3 :
    438 = (16 + 57) * 2 * 3 ∧ 59 - 2 = 57 := by
  decide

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

/-- A times-itself is at the self of a times-itself on all spirals, as the current version's
line 62 says it: n times n is at the self of the times-itself of n's self. -/
theorem a_times_itself_is_at_the_self_of_a_times_itself_on_all_spirals (n k : Nat) (hk : 0 < k) :
    ∃ s, s < k ∧ (n * n) % k = (s * s) % k :=
  ⟨n % k, Nat.mod_lt n hk, Nat.mul_mod n n k⟩

theorem n_s_self_on_a_spiral_decides_its_open_selves (N k m : Nat) :
    isOpenSelf N k m = isOpenSelf (N % k) k m := by
  unfold isOpenSelf
  simp only [Nat.mod_add_mod]

/-- **Discovering two primes from their product.** With p and q prime, p less than q, N = p × q
and N odd, the prior-sequencing of the middles, from N alone, finds p and q. -/
theorem discovering_two_primes_from_their_product {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hN : (p * q) % 2 = 1) :
    priorSequencing (p * q) = some (p, q) :=
  the_prior_sequencing_finds_p_and_q hp hq hpq (p_and_q_are_odd hN).1 (p_and_q_are_odd hN).2

/-- From the middle 0, the prior-sequencing finds p and q at its look number middle of p and q with 1 added,
and finds nothing with one look fewer. -/
theorem the_prior_sequencing_finds_p_and_q_at_the_middle_of_p_and_q_with_1_added_looks {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q) (hpo : p % 2 = 1) (hqo : q % 2 = 1) :
    priorSequencingFrom (p * q) (middle p q) 0 = none ∧
    priorSequencingFrom (p * q) (middle p q + 1) 0 = some (p, q) :=
  ⟨the_prior_sequencing_finds_nothing_before_the_middle_of_p_and_q hp hq hpq hpo hqo (middle p q) 0
      (by omega),
    the_prior_sequencing_from_a_middle_finds_p_and_q hp hq hpq hpo hqo (middle p q) 0 (middle p q + 1)
      (by omega) (by omega)⟩

/-- The middle of p and q times itself is N at least: the prior-sequencing needs more looks than the square
root of N. -/
theorem the_middle_of_p_and_q_times_itself_is_N_at_least {p q : Nat}
    (hpo : p % 2 = 1) (hqo : q % 2 = 1) (hpq : p < q) :
    p * q ≤ middle p q * middle p q := by
  have := the_middle_times_itself_is_N_with_the_reach_times_itself_added hpo hqo hpq
  omega

/-- From any middle and with any fuel, the prior-sequencing with the spirals finds what the prior-sequencing finds: with
the spirals, the middles the prior-sequencing reaches and the pair it finds stay the same. -/
theorem the_prior_sequencing_with_the_spirals_is_the_prior_sequencing_from_any_middle_with_any_fuel (N fuel m : Nat) :
    priorSequencingWithSpiralsFrom N fuel m = priorSequencingFrom N fuel m := by
  induction fuel generalizing m with
  | zero => rfl
  | succ f ih =>
    simp only [priorSequencingWithSpiralsFrom, priorSequencingFrom,
      the_look_with_the_spirals_is_the_look]
    cases look N m with
    | none => exact ih (m + 1)
    | some pq => rfl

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

/-- The prior-sequencing finds what the look finds at the least middle at which the look finds anything. -/
theorem the_prior_sequencing_finds_the_least_find {N M : Nat} {pq : Nat × Nat}
    (hbefore : ∀ m, m < M → look N m = none) (hat : look N M = some pq) :
    ∀ k m fuel, m + k = M → k < fuel → priorSequencingFrom N fuel m = some pq := by
  intro k
  induction k with
  | zero =>
    intro m fuel hm hf
    obtain ⟨f, rfl⟩ : ∃ f, fuel = f + 1 := ⟨fuel - 1, by omega⟩
    have : m = M := by omega
    subst this
    simp only [priorSequencingFrom, hat]
  | succ k ih =>
    intro m fuel hm hf
    obtain ⟨f, rfl⟩ : ∃ f, fuel = f + 1 := ⟨fuel - 1, by omega⟩
    have hb := hbefore m (by omega)
    simp only [priorSequencingFrom, hb]
    exact ih (m + 1) f (by omega) (by omega)

/-- At N = p × p, the prior-sequencing finds p and p. -/
theorem the_prior_sequencing_finds_p_and_p_at_p_times_p {p : Nat} (hp : IsPrime p) :
    priorSequencing (p * p) = some (p, p) := by
  have hp2 := hp.1
  have hbefore : ∀ m, m < p → look (p * p) m = none := by
    intro m hm
    have : m * m < p * p := Nat.mul_self_lt_mul_self hm
    unfold look
    rw [if_neg (by omega)]
  have hat : look (p * p) p = some (p, p) := by
    have := the_look_at_a_middle_finds_its_reach (N := p * p) (m := p) (r := 0) (by omega)
    simpa using this
  exact the_prior_sequencing_finds_the_least_find hbefore hat p 0 (p * p + 1) (by omega)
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

/-- At N = 2 × q, q odd, the prior-sequencing finds nothing. -/
theorem the_prior_sequencing_finds_nothing_at_2_times_an_odd_q {q : Nat} (hq : q % 2 = 1) :
    priorSequencing (2 * q) = none := by
  have hN : (2 * q) % 4 = 2 := by omega
  have key : ∀ fuel m, priorSequencingFrom (2 * q) fuel m = none := by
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
      simp only [priorSequencingFrom, hl]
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

/-- At an odd prime N, the prior-sequencing finds 1 and N, at the gathering. -/
theorem the_prior_sequencing_finds_1_and_N_at_an_odd_prime_N {N : Nat} (hN : IsPrime N) (hodd : N % 2 = 1) :
    priorSequencing N = some (1, N) := by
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
  exact the_prior_sequencing_finds_the_least_find hbefore hat (middle 1 N) 0 (N + 1) (by omega)
    (by unfold middle; omega)

/-- If the prior-sequencing finds a pair, the pair is the look's at the least middle at which the look finds
anything, from the middle the prior-sequencing starts at. -/
theorem the_prior_sequencing_s_find_is_the_least_find {N fuel m : Nat} {y : Nat × Nat}
    (h : priorSequencingFrom N fuel m = some y) :
    ∃ M, m ≤ M ∧ look N M = some y ∧ ∀ j, m ≤ j → j < M → look N j = none := by
  induction fuel generalizing m with
  | zero => simp [priorSequencingFrom] at h
  | succ f ih =>
    cases hl : look N m with
    | some x =>
      simp only [priorSequencingFrom, hl] at h
      have hxy : x = y := Option.some.inj h
      subst hxy
      exact ⟨m, Nat.le_refl m, hl, fun j hj1 hj2 => absurd hj2 (by omega)⟩
    | none =>
      simp only [priorSequencingFrom, hl] at h
      obtain ⟨M, hM1, hM2, hM3⟩ := ih h
      refine ⟨M, by omega, hM2, fun j hj1 hj2 => ?_⟩
      rcases Nat.eq_or_lt_of_le hj1 with hj | hj
      · subst hj
        exact hl
      · exact hM3 j (by omega) hj2

/-- If the prior-sequencing finds a and b, a times b is N, and a is at most b. -/
theorem the_prior_sequencing_s_pair_times_itself_is_N {N a b : Nat}
    (hw : priorSequencing N = some (a, b)) : a * b = N ∧ a ≤ b := by
  obtain ⟨M, -, hM, -⟩ := the_prior_sequencing_s_find_is_the_least_find hw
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

/-- At N = a × b, a at least 2 and at most b, both odd, the prior-sequencing does not find 1 and N: it finds a
pair at the middle of a and b or before, short of the gathering. -/
theorem no_gathering_find_at_a_two_factor_product {N a b : Nat} (hab_eq : a * b = N)
    (ha2 : 2 ≤ a) (hab : a ≤ b) (ha : a % 2 = 1) (hb : b % 2 = 1)
    (hw : priorSequencing N = some (1, N)) : False := by
  have hmid := a_pair_s_middle_times_itself ha hb hab
  rw [hab_eq] at hmid
  have hlook := the_look_at_a_middle_finds_its_reach hmid
  obtain ⟨M, -, hM, hbefore⟩ := the_prior_sequencing_s_find_is_the_least_find hw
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

/-- At an odd N above 1, the prior-sequencing finds 1 and N if N is prime, and only if N is prime. -/
theorem the_prior_sequencing_finds_1_and_N_at_an_odd_prime_and_only_at_an_odd_prime {N : Nat} (hodd : N % 2 = 1) (h1 : 1 < N) :
    priorSequencing N = some (1, N) ↔ IsPrime N := by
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
    exact the_prior_sequencing_finds_1_and_N_at_an_odd_prime_N hp hodd

/-- **Two primes from their product, all or none.** At an odd N, a and b are primes, a at most b,
with a times b equal to N, if the prior-sequencing at N finds a and b with a above 1, the prior-sequencing at a finds 1
and a, and the prior-sequencing at b finds 1 and b, and only with those three finds. -/
theorem two_primes_from_their_product_all_or_none {N a b : Nat} (hodd : N % 2 = 1) :
    (IsPrime a ∧ IsPrime b ∧ a ≤ b ∧ a * b = N) ↔
    (priorSequencing N = some (a, b) ∧ 1 < a ∧
      priorSequencing a = some (1, a) ∧ priorSequencing b = some (1, b)) := by
  constructor
  · rintro ⟨hpa, hpb, hab, rfl⟩
    have hoddab := p_and_q_are_odd hodd
    have ha2 := hpa.1
    refine ⟨?_, by omega, the_prior_sequencing_finds_1_and_N_at_an_odd_prime_N hpa hoddab.1,
      the_prior_sequencing_finds_1_and_N_at_an_odd_prime_N hpb hoddab.2⟩
    rcases Nat.eq_or_lt_of_le hab with h | h
    · subst h
      exact the_prior_sequencing_finds_p_and_p_at_p_times_p hpa
    · exact the_prior_sequencing_finds_p_and_q hpa hpb h hoddab.1 hoddab.2
  · rintro ⟨hw, ha1, hwa, hwb⟩
    obtain ⟨hab_eq, hab⟩ := the_prior_sequencing_s_pair_times_itself_is_N hw
    have hoddab := p_and_q_are_odd (p := a) (q := b) (by rw [hab_eq]; exact hodd)
    refine ⟨(the_prior_sequencing_finds_1_and_N_at_an_odd_prime_and_only_at_an_odd_prime hoddab.1 ha1).1 hwa,
      (the_prior_sequencing_finds_1_and_N_at_an_odd_prime_and_only_at_an_odd_prime hoddab.2 (by omega)).1 hwb, hab, hab_eq⟩

/-- Knowing p or q with 0 and N, the other is N's numbering of the one known, and the look at the
middle of p and q finds p and q: one look, in the same method. -/
theorem knowing_p_or_q_with_0_and_N_the_look_finds_the_other {p q : Nat} (hp : IsPrime p)
    (hq : IsPrime q) (hpq : p < q) (hN : (p * q) % 2 = 1) :
    (p * q) / p = q ∧ (p * q) / q = p ∧ look (p * q) (middle p q) = some (p, q) := by
  obtain ⟨hpo, hqo⟩ := p_and_q_are_odd hN
  have hp0 : 0 < p := by have := hp.1; omega
  have hq0 : 0 < q := by have := hq.1; omega
  exact ⟨Nat.mul_div_cancel_left q hp0, Nat.mul_div_cancel p hq0,
    the_look_at_the_middle_of_p_and_q hpq hpo hqo⟩

end Discovering

#print axioms Discovering.two_and_an_odd_numbering_are_together_at_0_on_1_s_spiral_alone
#print axioms Discovering.no_two_selves_of_N_bi_folded_have_the_same_place_in_two_s_alternating_and_selves_on_p_s_and_q_s_spirals
#print axioms Discovering.a_place_in_two_s_alternating_a_self_on_p_s_spiral_and_one_on_q_s_are_one_self_of_N_bi_folded
#print axioms Discovering.the_three_together_on_N_bi_folded
#print axioms Discovering.at_15_the_three_together_on_30_selves
#print axioms Discovering.at_3_times_3_two_selves_have_all_three_the_same
#print axioms Discovering.at_2_times_3_two_selves_have_all_three_the_same
#print axioms Discovering.at_2_times_5_times_9_the_three_together_on_90_selves
#print axioms Discovering.couplingAlong
#print axioms Discovering.p_s_spiral_and_q_s_spiral_coupling_along_are_p_plus_q_selves_an_even_spiral
#print axioms Discovering.nowOf
#print axioms Discovering.middle_after_middle_the_nows_step_by_2_an_odd_now_between
#print axioms Discovering.the_middles_are_at_the_even_nows
#print axioms Discovering.selvesOfTheSeventeen
#print axioms Discovering.the_seventeen_spirals_are_440_selves
#print axioms Discovering.the_440_selves_are_2_s_spiral_s_2_and_the_sixteen_odd_primes_438
#print axioms Discovering.four_hundred_thirty_eight_is_16_plus_57_times_2_times_3
#print axioms Discovering.the_seventeen_primes_are_the_primes_from_2_to_59
#print axioms Discovering.a_times_itself_is_at_the_self_of_a_times_itself_on_all_spirals
#print axioms Discovering.n_s_self_on_a_spiral_decides_its_open_selves
#print axioms Discovering.discovering_two_primes_from_their_product
#print axioms Discovering.the_prior_sequencing_finds_p_and_q_at_the_middle_of_p_and_q_with_1_added_looks
#print axioms Discovering.the_middle_of_p_and_q_times_itself_is_N_at_least
#print axioms Discovering.the_prior_sequencing_with_the_spirals_is_the_prior_sequencing_from_any_middle_with_any_fuel
#print axioms Discovering.the_look_at_a_middle_finds_its_reach
#print axioms Discovering.the_prior_sequencing_finds_the_least_find
#print axioms Discovering.the_prior_sequencing_finds_p_and_p_at_p_times_p
#print axioms Discovering.a_times_itself_is_at_0_or_1_on_4_s_spiral
#print axioms Discovering.no_middle_at_N_at_2_on_4_s_spiral
#print axioms Discovering.the_prior_sequencing_finds_nothing_at_2_times_an_odd_q
#print axioms Discovering.at_a_prime_N_the_one_middle_is_the_gathering
#print axioms Discovering.the_prior_sequencing_finds_1_and_N_at_an_odd_prime_N
#print axioms Discovering.the_prior_sequencing_s_find_is_the_least_find
#print axioms Discovering.the_prior_sequencing_s_pair_times_itself_is_N
#print axioms Discovering.a_pair_s_middle_times_itself
#print axioms Discovering.no_gathering_find_at_a_two_factor_product
#print axioms Discovering.the_prior_sequencing_finds_1_and_N_at_an_odd_prime_and_only_at_an_odd_prime
#print axioms Discovering.two_primes_from_their_product_all_or_none
#print axioms Discovering.knowing_p_or_q_with_0_and_N_the_look_finds_the_other
