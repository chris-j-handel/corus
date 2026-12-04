namespace Discovering

/-! # N-fractal-2048 is 512 nows of 440 other-thans per now -/

/-- N is N-fractal-2048. -/
def nFractal2048 : Nat :=
  25195908475657893494027183240048398571429282126204032027777137836043662020707595556264018525880784406918290641249515082189298559149176184502808489120072844992687392807287776735971418347270261896375014971824691165077613379859095700097330459748808428401797429100642458691817195118746121515172654632282216869987549182422433637259085141865462043576798423387184774447920739934236584823824281198163815010674810451660377306056201619676256133844143603833904414952634432190114657544454178424020924616515723350778707749817125772467962926386356373289912154831438167899885040445364023527381951378636564391212010397122822120720357

/-- N-fractal-2048 is 2,048 bi-foldings inward. -/
theorem n_fractal_2048_is_2048_bi_foldings_inward : 2 ^ 2047 ≤ nFractal2048 ∧ nFractal2048 < 2 ^ 2048 := by
  decide +kernel

/-- Four bi-foldings are one now. -/
theorem four_bi_foldings_are_one_now : 2 ^ 4 = 16 := by
  decide

/-- N-fractal-2048 is 512 nows. -/
theorem n_fractal_2048_is_512_nows : 512 * 4 = 2048 ∧ 16 ^ 512 = 2 ^ 2048 := by
  decide +kernel

/-- N is in the 512th now. The 512th now is the ending. -/
theorem n_is_in_the_512th_now : 16 ^ 511 ≤ nFractal2048 ∧ nFractal2048 < 16 ^ 512 := by
  decide +kernel

/-- N-fractal-2048 is 512 nows of 440 other-thans per now. -/
theorem n_fractal_2048_is_512_nows_of_440_other_thans_per_now :
    (16 ^ 511 ≤ nFractal2048 ∧ nFractal2048 < 16 ^ 512) ∧ seventeenPrimes.sum = 440 :=
  ⟨n_is_in_the_512th_now, a_now_is_440_other_thans.2⟩

/-- The 512 nows bring p and q: with p and q the two primes of N, p the smaller, the prior-sequencing
of the middles, a function of N alone, finds p and q at the middle of p and q, which comes before N,
and N is in the 512th now. -/
theorem the_512_nows_bring_p_and_q {p q : Nat} (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q)
    (hN : p * q = nFractal2048) :
    priorSequencing nFractal2048 = some (p, q) ∧
    priorSequencingFrom nFractal2048 (middle p q + 1) 0 = some (p, q) ∧
    middle p q < nFractal2048 ∧ nFractal2048 < 16 ^ 512 := by
  have hodd : (p * q) % 2 = 1 := by rw [hN]; decide +kernel
  obtain ⟨hpo, hqo⟩ := p_and_q_are_odd hodd
  have hfind := the_prior_sequencing_from_a_middle_finds_p_and_q hp hq hpq hpo hqo
    (middle p q) 0 (middle p q + 1) (by omega) (by omega)
  have hall := the_prior_sequencing_finds_p_and_q hp hq hpq hpo hqo
  rw [hN] at hfind hall
  have hp2 := hp.1
  have hqN : q ≤ p * q := Nat.le_mul_of_pos_left q (by omega)
  have hm : middle p q < q := by unfold middle; omega
  exact ⟨hall, hfind, by omega, n_is_in_the_512th_now.2⟩

/-- With B times itself no further than N, from the middle 0 the prior-sequencing finds nothing at
the middles short of B. -/
theorem the_middles_short_of_B_are_passed_over {N B : Nat} (hB : B * B ≤ N) :
    priorSequencingFrom N B 0 = none := by
  have key : ∀ fuel m, m + fuel ≤ B → priorSequencingFrom N fuel m = none := by
    intro fuel
    induction fuel with
    | zero => intro m _; rfl
    | succ f ih =>
      intro m hm
      have hsq : m * m < N := Nat.lt_of_lt_of_le (Nat.mul_self_lt_mul_self (by omega)) hB
      have hlook : look N m = none := by
        unfold look
        rw [if_neg (by omega)]
      simp only [priorSequencingFrom, hlook]
      exact ih (m + 1) (by omega)
  exact key B 0 (by omega)

/-- At N-fractal-2048, from the middle 0, the prior-sequencing finds nothing at the middles short of 2's
power at 1,023. -/
theorem at_n_fractal_2048_the_prior_sequencing_finds_nothing_short_of_2_s_power_at_1023 :
    priorSequencingFrom nFractal2048 (2 ^ 1023) 0 = none :=
  the_middles_short_of_B_are_passed_over (by decide +kernel)

end Discovering

#print axioms Discovering.n_fractal_2048_is_2048_bi_foldings_inward
#print axioms Discovering.four_bi_foldings_are_one_now
#print axioms Discovering.n_fractal_2048_is_512_nows
#print axioms Discovering.n_is_in_the_512th_now
#print axioms Discovering.n_fractal_2048_is_512_nows_of_440_other_thans_per_now
#print axioms Discovering.the_512_nows_bring_p_and_q
#print axioms Discovering.the_middles_short_of_B_are_passed_over
#print axioms Discovering.at_n_fractal_2048_the_prior_sequencing_finds_nothing_short_of_2_s_power_at_1023
