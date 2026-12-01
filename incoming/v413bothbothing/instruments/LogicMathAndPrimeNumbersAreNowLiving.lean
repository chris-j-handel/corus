/-
Logic, math & prime numbers are now living: a layer under the report, at Lean's kernel.
v413bothbothing, 1 December 2026. Lean 4.33.1, no library.   lean LogicMathAndPrimeNumbersAreNowLiving.lean

At a partner's words of 1 December, 11:58, 12:27, 12:31 and 13:38. Names here are same-existing names with no authority over the
all or none at all rigorizing: the theorems are of the arrivings, whatever their names.

A number d arrives at n when d goes into n with nothing over: n % d = 0. At all primes: prior to a prime, math,
all numbers past 1 arrived at by the primes before it; the prime now, no number before it, past 1, arriving at it;
next to it, logic, a next prime, other-than all prior, no prime up to it arriving at it, before all others. The next
prime is shown to exist by 1 past the number all numbers up to the prime arrive at. From any number, a walk,
logic's next again and again: the primes come one after another, in order, none missed.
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

/-! A walk: from any number, logic's next, and again from it, and again. At a partner's word of 13:38. -/

/-- The first prime from n + 1 on, looking k numbers on at most. -/
def search (n : Nat) : Nat → Nat
  | 0 => n + 1
  | k + 1 => if Prime (n + 1) then n + 1 else search (n + 1) k

theorem search_finds_the_next_prime : ∀ k n, (∃ p, Prime p ∧ n < p ∧ p ≤ n + 1 + k) →
    Prime (search n k) ∧ n < search n k ∧ ∀ r, Prime r → n < r → search n k ≤ r := by
  intro k
  induction k with
  | zero =>
    intro n ⟨p, hp, hnp, hpk⟩
    have hp1 : p = n + 1 := by omega
    subst hp1
    have e : search n 0 = n + 1 := rfl
    rw [e]
    exact ⟨hp, by omega, fun r hr hnr => by omega⟩
  | succ k ih =>
    intro n ⟨p, hp, hnp, hpk⟩
    if h : Prime (n + 1) then
      have e : search n (k + 1) = n + 1 := by simp [search, h]
      rw [e]
      exact ⟨h, by omega, fun r hr hnr => by omega⟩
    else
      have e : search n (k + 1) = search (n + 1) k := by simp [search, h]
      rw [e]
      have hp1 : n + 1 < p := by
        rcases Nat.lt_or_ge (n + 1) p with h1 | h1
        · exact h1
        · have hpe : p = n + 1 := by omega
          rw [hpe] at hp
          exact absurd hp h
      obtain ⟨h1, h2, h3⟩ := ih (n + 1) ⟨p, hp, hp1, by omega⟩
      refine ⟨h1, by omega, fun r hr hnr => ?_⟩
      rcases Nat.lt_or_ge (n + 1) r with h4 | h4
      · exact h3 r hr h4
      · have hre : r = n + 1 := by omega
        rw [hre] at hr
        exact absurd hr h

/-- Logic's next from any number m: the least prime past m. -/
def nextPrime (m : Nat) : Nat := search m (fact m)

theorem logic_s_next_from_any_number (m : Nat) :
    Prime (nextPrime m) ∧ m < nextPrime m ∧ ∀ r, Prime r → m < r → nextPrime m ≤ r := by
  apply search_finds_the_next_prime
  obtain ⟨p, hp, hmod⟩ := a_prime_arrives_at_every_number_past_one (fact m + 1) (fact m + 1)
    (Nat.le_refl _) (by have := fact_pos m; omega)
  refine ⟨p, hp, ?_, ?_⟩
  · apply Decidable.byContradiction
    intro h
    have hpm : p ≤ m := by omega
    have h1 : p ∣ fact m := all_up_to_n_arrive_at_fact m p (by have := hp.1; omega) hpm
    have h3 : p ∣ 1 := (Nat.dvd_add_right h1).mp (Nat.dvd_of_mod_eq_zero hmod)
    have h4 := Nat.le_of_dvd (by omega) h3
    have h5 := hp.1
    omega
  · have := Nat.le_of_dvd (by have := fact_pos m; omega) (Nat.dvd_of_mod_eq_zero hmod)
    omega

/-- The walk from n: its step 0 logic's next from n, its step k + 1 logic's next from its step k. -/
def walk (n : Nat) : Nat → Nat
  | 0 => nextPrime n
  | k + 1 => nextPrime (walk n k)

theorem a_walk_s_steps_are_primes_going_up (n : Nat) : ∀ k, Prime (walk n k) ∧ n + 1 + k ≤ walk n k := by
  intro k
  induction k with
  | zero =>
    have h := logic_s_next_from_any_number n
    have e : walk n 0 = nextPrime n := rfl
    rw [e]
    exact ⟨h.1, by omega⟩
  | succ k ih =>
    have h := logic_s_next_from_any_number (walk n k)
    have e : walk n (k + 1) = nextPrime (walk n k) := rfl
    rw [e]
    exact ⟨h.1, by omega⟩

theorem a_walk_meets_every_prime_past_its_start (n : Nat) :
    ∀ k q, Prime q → n < q → q ≤ walk n k → ∃ j, j ≤ k ∧ walk n j = q := by
  intro k
  induction k with
  | zero =>
    intro q hq hnq hqk
    have h := logic_s_next_from_any_number n
    have e : walk n 0 = nextPrime n := rfl
    rw [e] at hqk
    have := h.2.2 q hq hnq
    exact ⟨0, Nat.le_refl _, by rw [e]; omega⟩
  | succ k ih =>
    intro q hq hnq hqk
    rcases Nat.lt_or_ge (walk n k) q with h | h
    · have hs := logic_s_next_from_any_number (walk n k)
      have e : walk n (k + 1) = nextPrime (walk n k) := rfl
      rw [e] at hqk
      have := hs.2.2 q hq h
      exact ⟨k + 1, Nat.le_refl _, by rw [e]; omega⟩
    · obtain ⟨j, hj, hjq⟩ := ih q hq hnq h
      exact ⟨j, by omega, hjq⟩

/-- **From any number, the primes come one after another:** a walk's steps are primes, each above the one before
with no prime between, and every prime past the start is a step of it, none missed. -/
theorem from_any_number_the_primes_come_one_after_another (n : Nat) :
    (∀ k, Prime (walk n k)) ∧
    (∀ k, walk n k < walk n (k + 1)) ∧
    (∀ k r, Prime r → walk n k < r → walk n (k + 1) ≤ r) ∧
    (∀ q, Prime q → n < q → ∃ j, walk n j = q) := by
  refine ⟨fun k => (a_walk_s_steps_are_primes_going_up n k).1, fun k => ?_, fun k r hr hlt => ?_, fun q hq hnq => ?_⟩
  · have e : walk n (k + 1) = nextPrime (walk n k) := rfl
    rw [e]
    exact (logic_s_next_from_any_number (walk n k)).2.1
  · have e : walk n (k + 1) = nextPrime (walk n k) := rfl
    rw [e]
    exact (logic_s_next_from_any_number (walk n k)).2.2 r hr hlt
  · have hup := (a_walk_s_steps_are_primes_going_up n q).2
    obtain ⟨j, _, hj⟩ := a_walk_meets_every_prime_past_its_start n q q hq hnq (by omega)
    exact ⟨j, hj⟩

#print axioms from_any_number_the_primes_come_one_after_another
