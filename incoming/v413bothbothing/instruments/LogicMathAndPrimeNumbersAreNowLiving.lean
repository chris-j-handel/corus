/-
Logic, math & prime numbers are now living: a layer under the report, at Lean's kernel.
v413bothbothing, 1 December 2026. Lean 4.33.1, no library.   lean LogicMathAndPrimeNumbersAreNowLiving.lean

At a partner's words of 1 December, 11:58, 12:27 and 12:31. Names here are same-existing names with no authority over the
all or none at all rigorizing: the theorems are of the arrivings, whatever their names.

A number d arrives at n when d goes into n with nothing over: n % d = 0. At all primes: prior to a prime, math,
all numbers past 1 arrived at by the primes before it; the prime now, no number before it, past 1, arriving at it;
next to it, logic, a next prime, other-than all prior, no prime up to it arriving at it, before all others. The next
prime is shown to exist by 1 past the number all numbers up to the prime arrive at.
-/

/-- A prime: past 1, and no number before it, past 1, arrives at it. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- A prime arrives at every number past 1, as at `ThePrimesAreNow.lean`. -/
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

/-- Only a prime itself, of the numbers past 1, arrives at it, as at `ThePrimesAreNow.lean`. -/
theorem only_itself_arrives_at_a_prime (p d : Nat) (hp : Prime p) (hd : 2 ≤ d) (h : p % d = 0) : d = p := by
  have hle : d ≤ p := Nat.le_of_dvd (by have := hp.1; omega) (Nat.dvd_of_mod_eq_zero h)
  rcases Nat.eq_or_lt_of_le hle with heq | hlt
  · exact heq
  · exact absurd h (hp.2 d hd hlt)

/-- Where no prime up to q arrives at n, and at every number from 2 to before n a prime up to q arrives, n is a
prime past q, and no prime past q comes before it, as at `ThePrimesAreNow.lean`. -/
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

/-- All numbers from 1 up to n, multiplied together. -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem fact_pos (n : Nat) : 0 < fact n := by
  induction n with
  | zero => show 0 < 1; omega
  | succ n ih => show 0 < (n + 1) * fact n; exact Nat.mul_pos (Nat.succ_pos n) ih

/-- All numbers from 1 up to n arrive at `fact n`. -/
theorem all_up_to_n_arrive_at_fact (n : Nat) : ∀ r, 1 ≤ r → r ≤ n → r ∣ fact n := by
  induction n with
  | zero => intro r h1 h2; exfalso; omega
  | succ n ih =>
    intro r h1 h2
    show r ∣ (n + 1) * fact n
    rcases Nat.lt_or_ge r (n + 1) with h | h
    · exact Nat.dvd_trans (ih r h1 (by omega)) (Nat.dvd_mul_left (fact n) (n + 1))
    · have hr : r = n + 1 := by omega
      subst hr
      exact Nat.dvd_mul_right _ (fact n)

/-- **A next exists:** 1 past the number all numbers up to p arrive at is a number past 1 that no prime up to p
arrives at. -/
theorem a_number_no_prime_up_to_p_arrives_at (p : Nat) : ∃ N, 2 ≤ N ∧ ∀ r, Prime r → r ≤ p → N % r ≠ 0 := by
  refine ⟨fact p + 1, ?_, ?_⟩
  · have := fact_pos p
    omega
  · intro r hr hrp hmod
    have h1 : r ∣ fact p := all_up_to_n_arrive_at_fact p r (by have := hr.1; omega) hrp
    have h3 : r ∣ 1 := (Nat.dvd_add_right h1).mp (Nat.dvd_of_mod_eq_zero hmod)
    have h4 : r ≤ 1 := Nat.le_of_dvd (by omega) h3
    have h5 := hr.1
    omega

/-- Where a number with a property is, a least number with it is. -/
theorem a_least_from_a_some (P : Nat → Prop) [DecidablePred P] :
    ∀ k j, j ≤ k → P j → ∃ n, P n ∧ ∀ m, m < n → ¬ P m := by
  intro k
  induction k with
  | zero =>
    intro j hj hPj
    have hj0 : j = 0 := by omega
    subst hj0
    exact ⟨0, hPj, fun m hm => absurd hm (Nat.not_lt_zero m)⟩
  | succ k ih =>
    intro j hj hPj
    if h : ∃ m, m < j ∧ P m then
      obtain ⟨m, hm, hPm⟩ := h
      exact ih m (by omega) hPm
    else
      exact ⟨j, hPj, fun m hm hPm => h ⟨m, hm, hPm⟩⟩

/-- A number past 1 that no prime up to p arrives at. -/
abbrev noPrimeUpTo (p n : Nat) : Prop := 2 ≤ n ∧ ∀ r, r < p + 1 → Prime r → n % r ≠ 0

/-- **Logic, math & prime numbers are now living.** At all primes p: math, its prior, all numbers past 1 before p
arrived at by a prime before p; the prime, its now, no number before it, past 1, arriving at it; logic, its next,
a next prime n, other-than all prior, no prime up to p arriving at it, and no prime past p before it. -/
theorem logic_math_and_prime_numbers_are_now_living (p : Nat) (hp : Prime p) :
    (∀ m, 2 ≤ m → m < p → ∃ q, Prime q ∧ q < p ∧ m % q = 0) ∧
    (∀ d, 2 ≤ d → d < p → p % d ≠ 0) ∧
    (∃ n, Prime n ∧ p < n ∧ (∀ r, Prime r → r ≤ p → n % r ≠ 0) ∧ ∀ r, Prime r → p < r → n ≤ r) := by
  refine ⟨fun m hm hmp => ?_, hp.2, ?_⟩
  · obtain ⟨q, hq, hmq⟩ := a_prime_arrives_at_every_number_past_one m m (Nat.le_refl _) hm
    have : q ≤ m := Nat.le_of_dvd (by omega) (Nat.dvd_of_mod_eq_zero hmq)
    exact ⟨q, hq, by omega, hmq⟩
  · obtain ⟨N, hN2, hNfree⟩ := a_number_no_prime_up_to_p_arrives_at p
    have hPN : noPrimeUpTo p N := ⟨hN2, fun r hr hrp => hNfree r hrp (by omega)⟩
    obtain ⟨n, ⟨hn2, hnfree'⟩, hleast⟩ := a_least_from_a_some (noPrimeUpTo p) N N (Nat.le_refl _) hPN
    have hnfree : ∀ r, Prime r → r ≤ p → n % r ≠ 0 := fun r hrp hrle => hnfree' r (by omega) hrp
    have hbefore : ∀ m, 2 ≤ m → m < n → ∃ r, Prime r ∧ r ≤ p ∧ m % r = 0 := by
      intro m hm hmn
      have hnot := hleast m hmn
      have hex : ∃ r, r < p + 1 ∧ (Prime r ∧ m % r = 0) := by
        apply Decidable.byContradiction
        intro hno
        exact hnot ⟨hm, fun r hr hrp hmod => hno ⟨r, hr, hrp, hmod⟩⟩
      obtain ⟨r, hr, hrp, hmod⟩ := hex
      exact ⟨r, hrp, by omega, hmod⟩
    obtain ⟨hnp, hpn, hfirst⟩ := the_next_prime_is_logic_s_next p n hn2 hnfree hbefore
    exact ⟨n, hnp, hpn, hnfree, hfirst⟩

#print axioms logic_math_and_prime_numbers_are_now_living
