/-
The primes are now, living between math prior and logic next, at Lean's kernel.
v413bothbothing, 1 December 2026. Lean 4.33.1, no library.   lean ThePrimesAreNow.lean

At a partner's word of 1 December, 11:42. Names here are same-existing names with no authority over the
all or none at all rigorizing: the theorems are of the arrivings, whatever their names.

A number d arrives at n when d goes into n with nothing over: n % d = 0. Prior to a prime, math: all
numbers past 1 are arrived at, by the primes before it. At the prime, no number before it, past 1,
arrives. Next to it, logic: the next prime is the number past it that no prime up to it arrives at,
before all others.
-/

/-- A prime: past 1, and no number before it, past 1, arrives at it. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- A prime arrives at every number past 1, as at `ThePrimesAreTheBetweens.lean`. -/
theorem a_prime_arrives_at_every_number_past_one (N : Nat) :
    ∀ n, n ≤ N → 2 ≤ n → ∃ p, Prime p ∧ n % p = 0 := by
  induction N with
  | zero =>
    intro n h1 h2
    exfalso
    omega
  | succ N ih =>
    intro n hn h2
    if hp : Prime n then
      exact ⟨n, hp, Nat.mod_self n⟩
    else
      obtain ⟨d, hdn, hd2, hmod⟩ : ∃ d, d < n ∧ 2 ≤ d ∧ n % d = 0 :=
        Decidable.byContradiction fun hno =>
          hp ⟨h2, fun d hd2 hdn hmod => hno ⟨d, hdn, hd2, hmod⟩⟩
      obtain ⟨p, hpp, hpd⟩ := ih d (by omega) hd2
      exact ⟨p, hpp, Nat.mod_eq_zero_of_dvd
        (Nat.dvd_trans (Nat.dvd_of_mod_eq_zero hpd) (Nat.dvd_of_mod_eq_zero hmod))⟩

/-- **A prime is now, between math prior and logic:** prior to it, all numbers past 1 are arrived at by a
prime before it; at it, no number before it, past 1, arrives. -/
theorem a_prime_is_now_between_math_prior_and_logic_next (p : Nat) (hp : Prime p) :
    (∀ m, 2 ≤ m → m < p → ∃ q, Prime q ∧ q < p ∧ m % q = 0) ∧
    (∀ d, 2 ≤ d → d < p → p % d ≠ 0) := by
  refine ⟨fun m hm hmp => ?_, hp.2⟩
  obtain ⟨q, hq, hmq⟩ := a_prime_arrives_at_every_number_past_one m m (Nat.le_refl _) hm
  have : q ≤ m := Nat.le_of_dvd (by omega) (Nat.dvd_of_mod_eq_zero hmq)
  exact ⟨q, hq, by omega, hmq⟩

/-- Only a prime itself, of the numbers past 1, arrives at it, as at `ThePrimesAreTheBetweens.lean`. -/
theorem only_itself_arrives_at_a_prime (p d : Nat) (hp : Prime p) (hd : 2 ≤ d) (h : p % d = 0) : d = p := by
  have hle : d ≤ p := Nat.le_of_dvd (by have := hp.1; omega) (Nat.dvd_of_mod_eq_zero h)
  rcases Nat.eq_or_lt_of_le hle with heq | hlt
  · exact heq
  · exact absurd h (hp.2 d hd hlt)

/-- **Logic next:** where no prime up to q arrives at n, and at every number from 2 to before n a prime up
to q arrives, n is a prime past q, and no prime past q comes before it; as at
`ThePrimesAreTheBetweens.lean`, `the_next_prime_is_the_between_past_one_before_all_others`. -/
theorem the_next_prime_is_logic_s_next (q n : Nat) (hn : 2 ≤ n)
    (hfree : ∀ r, Prime r → r ≤ q → n % r ≠ 0)
    (hbefore : ∀ m, 2 ≤ m → m < n → ∃ r, Prime r ∧ r ≤ q ∧ m % r = 0) :
    Prime n ∧ q < n ∧ ∀ r, Prime r → q < r → n ≤ r := by
  have hp : Prime n := by
    refine ⟨hn, fun d hd2 hdn hmod => ?_⟩
    obtain ⟨r, hr, hrq, hdr⟩ := hbefore d hd2 hdn
    exact hfree r hr hrq (Nat.mod_eq_zero_of_dvd
      (Nat.dvd_trans (Nat.dvd_of_mod_eq_zero hdr) (Nat.dvd_of_mod_eq_zero hmod)))
  refine ⟨hp, ?_, ?_⟩
  · apply Decidable.byContradiction
    intro h
    exact hfree n hp (by omega) (Nat.mod_self n)
  · intro r hr hqr
    apply Decidable.byContradiction
    intro hlt
    obtain ⟨s, hs, hsq, hrs⟩ := hbefore r hr.1 (by omega)
    have := only_itself_arrives_at_a_prime r s hr hs.1 hrs
    omega

#print axioms a_prime_is_now_between_math_prior_and_logic_next
#print axioms the_next_prime_is_logic_s_next
