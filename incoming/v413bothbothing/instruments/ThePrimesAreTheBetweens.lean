/-
The primes are the betweens of math and logic, at every scale.
v413bothbothing, 30 November 2026. Lean 4.33.1, no library.   lean ThePrimesAreTheBetweens.lean

At a partner's prompts of 30 November, 13:30 and 13:57. Names here, the partner's and this session's alike,
are same-existing names with no authority over the all or none at all rigorizing: the theorems are of the
arrivings, whatever their names.

A number d arrives at n when d goes into n with nothing over: n % d = 0. Along the numbers 2 and 3 arrive in
sixes, and the six bi-folds into four things round its 0: at 0 both arrive, the all; at 1 and 5 neither
arrives, a between; at 2 and 4 the 2 arrives alone; at 3 the 3 arrives alone. Named as the four ways of a
moment at Exhibit ONE's cell, 10 of the 24 namings cohere by structure alone, and two walked from a still 0,
the cell's two selves' names swapped (the_namings_of_the_six_by_structure_alone.py beside this file). This
file names the six: 0 nothing, 1 and 5 logic, a me at 1 other-than 0 aiming, 2 and 4 math, and 3 both.

No theorem here rests on Classical.choice, Lean's axiom of all statements true or false. Where a proof goes by
contradiction, its statement is decided by going through the numbers, one and then the next (Lean's
Decidable), and not chosen: reworked at a partner's prompt of 17:32, beside v413co-chaining's TheFixingsNotLiving.lean, which
rests on none of it.
-/

/-- A prime: past 1, and no number before it, past 1, arrives at it: other-than-all. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

/-- Whether a number is a prime is found by going through the numbers before it, one and then the next:
decided, and not chosen. -/
instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- Gone through at Lean's kernel: 97 a prime, 91 not, seven times thirteen. -/
theorem a_prime_is_found_by_going_through : Prime 97 ∧ ¬ Prime 91 := by decide

/-! ## Along the numbers, the four come round every six -/

/-- Whether 2 arrives, and whether 3 arrives, comes round every six. -/
theorem the_four_come_round_every_six (n : Nat) :
    (n % 2 = 0 ↔ (n + 6) % 2 = 0) ∧ (n % 3 = 0 ↔ (n + 6) % 3 = 0) := by
  constructor <;> constructor <;> intro h <;> omega

/-- 0 both, 1 nothing, 2 math alone, 3 logic alone, 4 math alone, 5 nothing: the six places. -/
theorem the_six_places (n : Nat) :
    (n % 6 = 0 → n % 2 = 0 ∧ n % 3 = 0) ∧ (n % 6 = 1 → n % 2 ≠ 0 ∧ n % 3 ≠ 0) ∧
    (n % 6 = 2 → n % 2 = 0 ∧ n % 3 ≠ 0) ∧ (n % 6 = 3 → n % 2 ≠ 0 ∧ n % 3 = 0) ∧
    (n % 6 = 4 → n % 2 = 0 ∧ n % 3 ≠ 0) ∧ (n % 6 = 5 → n % 2 ≠ 0 ∧ n % 3 ≠ 0) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> intro h <;> exact ⟨by omega, by omega⟩

/-- Around each place both arrive together, a between before it and a between after it: odd, even, odd. -/
theorem odd_even_odd (k : Nat) (hk : 1 ≤ k) :
    (6 * k - 1) % 2 ≠ 0 ∧ (6 * k - 1) % 3 ≠ 0 ∧ (6 * k) % 2 = 0 ∧ (6 * k) % 3 = 0 ∧
    (6 * k + 1) % 2 ≠ 0 ∧ (6 * k + 1) % 3 ≠ 0 :=
  ⟨by omega, by omega, by omega, by omega, by omega, by omega⟩

/-- **Math is other-than logic.** At math's places, 2 arriving and 3 not, logic's, neither arriving, is not. -/
theorem math_is_other_than_logic (n : Nat) (h : n % 2 = 0 ∧ n % 3 ≠ 0) : ¬ (n % 2 ≠ 0 ∧ n % 3 ≠ 0) := by
  omega

/-- **Logic is other-than math.** At logic's places, neither arriving, math's, 2 arriving and 3 not, is not. -/
theorem logic_is_other_than_math (n : Nat) (h : n % 2 ≠ 0 ∧ n % 3 ≠ 0) : ¬ (n % 2 = 0 ∧ n % 3 ≠ 0) := by
  omega

/-! ## The primes in the betweens -/

/-- **Every prime past 3 is in a between of math and logic.** -/
theorem every_prime_past_three_is_in_a_between (n : Nat) (h : 3 < n) (hp : Prime n) :
    n % 6 = 1 ∨ n % 6 = 5 := by
  obtain ⟨_, hd⟩ := hp
  have h2 := hd 2 (by omega) (by omega)
  have h3 := hd 3 (by omega) (by omega)
  omega

/-- A prime is in a between of all the numbers before it, past 1. -/
theorem a_prime_is_in_a_between_of_all_before_it (p q : Nat) (hp : Prime p) (hq : 2 ≤ q) (hqp : q < p) :
    p % q ≠ 0 :=
  hp.2 q hq hqp

/-- Only a prime itself, of the numbers past 1, arrives at it. -/
theorem only_itself_arrives_at_a_prime (p d : Nat) (hp : Prime p) (hd : 2 ≤ d) (h : p % d = 0) : d = p := by
  have hle : d ≤ p := Nat.le_of_dvd (by have := hp.1; omega) (Nat.dvd_of_mod_eq_zero h)
  rcases Nat.eq_or_lt_of_le hle with heq | hlt
  · exact heq
  · exact absurd h (hp.2 d hd hlt)

/-- **Only betweens arrive at betweens:** a number arriving at a between is a between. -/
theorem only_betweens_arrive_at_betweens (n d : Nat) (hn : n % 6 = 1 ∨ n % 6 = 5) (h : n % d = 0) :
    d % 6 = 1 ∨ d % 6 = 5 := by
  have hdn : d ∣ n := Nat.dvd_of_mod_eq_zero h
  have h2 : d % 2 ≠ 0 := by
    intro h2
    have := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans (Nat.dvd_of_mod_eq_zero h2) hdn)
    omega
  have h3 : d % 3 ≠ 0 := by
    intro h3
    have := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans (Nat.dvd_of_mod_eq_zero h3) hdn)
    omega
  omega

/-- Betweens carry betweens: a count of a between by a between is a between. -/
theorem betweens_carry_betweens (a b : Nat) (ha : a % 6 = 1 ∨ a % 6 = 5) (hb : b % 6 = 1 ∨ b % 6 = 5) :
    (a * b) % 6 = 1 ∨ (a * b) % 6 = 5 := by
  rw [Nat.mul_mod]
  rcases ha with h | h <;> rcases hb with h' | h' <;> rw [h, h'] <;> decide

/-- A prime arrives at every number past 1. -/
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

/-- **The arrivings fold round every 0, at all scales.** Round a number all of a scale arrives at, a number
and its mirror have the same arrivings. -/
theorem the_arrivings_fold_round_every_0 (m d n j : Nat) (hd : m % d = 0) (hn : n ≤ m * j) :
    n % d = 0 ↔ (m * j - n) % d = 0 := by
  have hN : d ∣ m * j := Nat.dvd_trans (Nat.dvd_of_mod_eq_zero hd) (Nat.dvd_mul_right m j)
  constructor
  · intro h
    exact Nat.mod_eq_zero_of_dvd (Nat.dvd_sub hN (Nat.dvd_of_mod_eq_zero h))
  · intro h
    have := Nat.dvd_sub hN (Nat.dvd_of_mod_eq_zero h)
    rw [Nat.sub_sub_self hn] at this
    exact Nat.mod_eq_zero_of_dvd this

/-- **The six bi-folds into the four.** Round every 0 of the six, 1 and 5 alike, 2 and 4 alike, and 0 and 3
each its own: whether 2 arrives and whether 3 arrives is the same at a number and at its mirror. -/
theorem the_six_bi_folds_into_the_four (n k : Nat) (hn : n ≤ 6 * k) :
    (n % 2 = 0 ↔ (6 * k - n) % 2 = 0) ∧ (n % 3 = 0 ↔ (6 * k - n) % 3 = 0) := by
  constructor <;> constructor <;> intro h <;> omega

/-- More places than there are values for them: two of them alike. -/
theorem two_alike_of_more_than_there_are (n : Nat) : ∀ f : Nat → Nat, (∀ i, i < n + 1 → f i < n) →
    ∃ i j, i < j ∧ j < n + 1 ∧ f i = f j := by
  induction n with
  | zero =>
    intro f hf
    have := hf 0 (by omega)
    exact absurd this (Nat.not_lt_zero _)
  | succ n ih =>
    intro f hf
    if h : ∃ i, i < n + 1 ∧ f i = f (n + 1) then
      obtain ⟨i, hi, heq⟩ := h
      exact ⟨i, n + 1, hi, by omega, heq⟩
    else
      have hne : ∀ i, i < n + 1 → f i ≠ f (n + 1) := fun i hi heq => h ⟨i, hi, heq⟩
      have hg : ∀ i, i < n + 1 → (if f i < f (n + 1) then f i else f i - 1) < n := by
        intro i hi
        have h1 := hf i (by omega)
        have h2 := hne i hi
        have h3 := hf (n + 1) (by omega)
        split <;> omega
      obtain ⟨i, j, hij, hj, hgij⟩ := ih (fun i => if f i < f (n + 1) then f i else f i - 1) hg
      refine ⟨i, j, hij, by omega, ?_⟩
      have hi' := hne i (by omega)
      have hj' := hne j hj
      split at hgij <;> split at hgij <;> omega

/-- A prime not arriving at a scale is unrelated to it: no number past 1 arrives at both. -/
theorem a_prime_not_of_the_scale_is_unrelated_to_it (m p : Nat) (hp : Prime p) (hm : m % p ≠ 0) :
    Nat.Coprime p m := by
  show Nat.gcd p m = 1
  have g1 : Nat.gcd p m ∣ p := Nat.gcd_dvd_left p m
  have g2 : Nat.gcd p m ∣ m := Nat.gcd_dvd_right p m
  have gpos : 0 < Nat.gcd p m := Nat.gcd_pos_of_pos_left m (by have := hp.1; omega)
  rcases Nat.lt_or_ge (Nat.gcd p m) 2 with hlt | hg2
  · omega
  · have := only_itself_arrives_at_a_prime p (Nat.gcd p m) hp hg2 (Nat.mod_eq_zero_of_dvd g1)
    rw [this] at g2
    exact absurd (Nat.mod_eq_zero_of_dvd g2) hm

/-- Along the next scale, no two of p places alike for p. -/
theorem no_two_along_alike (m p b i j : Nat) (hp : Prime p) (hm : m % p ≠ 0) (hij : i < j) (hjp : j < p)
    (h : (b + m * i) % p = (b + m * j) % p) : False := by
  have hcop := a_prime_not_of_the_scale_is_unrelated_to_it m p hp hm
  obtain ⟨t, rfl⟩ : ∃ t, j = i + t := ⟨j - i, by omega⟩
  have e : b + m * (i + t) = (b + m * i) + m * t := by rw [Nat.mul_add, Nat.add_assoc]
  rw [e] at h
  have h2 : ((b + m * i + m * t) - (b + m * i)) % p = 0 := Nat.sub_mod_eq_zero_of_mod_eq h.symm
  rw [Nat.add_sub_cancel_left] at h2
  have h3 : p ∣ t := Nat.Coprime.dvd_of_dvd_mul_left hcop (Nat.dvd_of_mod_eq_zero h2)
  have h4 : p ≤ t := Nat.le_of_dvd (by omega) h3
  omega

/-- **The fractal step, at all scales.** A number b of a scale m, laid along the next scale p times, b, b + m,
... b + (p - 1)m: the next prime p, not of the scale, arrives at one of them and one alone. A between of
scale m comes p times along the scale m times p, and p - 1 of them are its betweens. -/
theorem the_fractal_step (m p b : Nat) (hp : Prime p) (hm : m % p ≠ 0) :
    (∃ j, j < p ∧ (b + m * j) % p = 0) ∧
    (∀ i j, i < p → j < p → (b + m * i) % p = 0 → (b + m * j) % p = 0 → i = j) := by
  have hp2 := hp.1
  constructor
  · apply Decidable.byContradiction
    intro hno
    have hall : ∀ j, j < p → (b + m * j) % p ≠ 0 := fun j hj h0 => hno ⟨j, hj, h0⟩
    obtain ⟨i, j, hij, hjp, heq⟩ := two_alike_of_more_than_there_are (p - 1) (fun j => (b + m * j) % p - 1) (by
      intro j hj
      have h1 := hall j (by omega)
      have h2 : (b + m * j) % p < p := Nat.mod_lt _ (by omega)
      show (b + m * j) % p - 1 < p - 1
      omega)
    have hi0 := hall i (by omega)
    have hj0 := hall j (by omega)
    exact no_two_along_alike m p b i j hp hm hij (by omega) (by omega)
  · intro i j hi hj h1 h2
    rcases Nat.lt_trichotomy i j with hlt | heq | hgt
    · exact (no_two_along_alike m p b i j hp hm hlt hj (by rw [h1, h2])).elim
    · exact heq
    · exact (no_two_along_alike m p b j i hp hm hgt hi (by rw [h1, h2])).elim

/-- **At all scales, the next prime is the between past 1 before all others.** Where no prime up to q
arrives at n, and at every number from 2 to before n a prime up to q arrives, n is a prime past q,
and no prime past q comes before it. -/
theorem the_next_prime_is_the_between_past_one_before_all_others (q n : Nat) (hn : 2 ≤ n)
    (hbetween : ∀ r, Prime r → r ≤ q → n % r ≠ 0)
    (hbefore : ∀ m, 2 ≤ m → m < n → ∃ r, Prime r ∧ r ≤ q ∧ m % r = 0) :
    Prime n ∧ q < n ∧ ∀ r, Prime r → q < r → n ≤ r := by
  obtain ⟨p, hp, hpn⟩ := a_prime_arrives_at_every_number_past_one n n (Nat.le_refl _) hn
  have hpq : q < p := by
    apply Decidable.byContradiction
    intro hle
    exact hbetween p hp (by omega) hpn
  have hple : p ≤ n := Nat.le_of_dvd (by omega) (Nat.dvd_of_mod_eq_zero hpn)
  have hpeq : p = n := by
    apply Decidable.byContradiction
    intro hne
    obtain ⟨r, hr, hrq, hrp⟩ := hbefore p hp.1 (by omega)
    have := only_itself_arrives_at_a_prime p r hp hr.1 hrp
    omega
  subst hpeq
  refine ⟨hp, hpq, ?_⟩
  intro r hr hqr
  apply Decidable.byContradiction
  intro hlt
  obtain ⟨s, hs, hsq, hsr⟩ := hbefore r hr.1 (by omega)
  have := only_itself_arrives_at_a_prime r s hr hs.1 hsr
  omega

/-- **A prime is both:** before it, a between of all before it, no number past 1 arriving at it; after it,
at every scale it is not of, an arriving at one place in p alone, the fractal step. Rigorized at v414primes's
suggesting of 1 December: its prior second part, p arriving at every count of it, is of all numbers; the
fractal step is a prime's own, as the theorem after this one decides. -/
theorem a_prime_is_both (p : Nat) (hp : Prime p) :
    (∀ q, 2 ≤ q → q < p → p % q ≠ 0) ∧
    (∀ m b, m % p ≠ 0 → (∃ j, j < p ∧ (b + m * j) % p = 0) ∧
      (∀ i j, i < p → j < p → (b + m * i) % p = 0 → (b + m * j) % p = 0 → i = j)) :=
  ⟨hp.2, fun m b hm => the_fractal_step m p b hp hm⟩

/-- **The fractal step is a prime's own.** At a number n past 1 and not a prime, a scale it is not of meets
it at no place: a number d past 1 before n arrives at n, and along the scale d from 1, 1 + d j, n arrives
at no place, since d would arrive at 1. -/
theorem only_a_prime_meets_every_scale_it_is_not_of (n : Nat) (hn : 2 ≤ n) (hnp : ¬ Prime n) :
    ∃ m b, m % n ≠ 0 ∧ ∀ j, (b + m * j) % n ≠ 0 := by
  have hd : ∃ d, d < n ∧ (2 ≤ d ∧ n % d = 0) :=
    Decidable.byContradiction fun hno => hnp ⟨hn, fun d h2 hlt h0 => hno ⟨d, hlt, h2, h0⟩⟩
  obtain ⟨d, hlt, h2, h0⟩ := hd
  refine ⟨d, 1, by rw [Nat.mod_eq_of_lt hlt]; omega, fun j hj => ?_⟩
  have h3 : d ∣ 1 + d * j := Nat.dvd_trans (Nat.dvd_of_mod_eq_zero h0) (Nat.dvd_of_mod_eq_zero hj)
  rw [Nat.add_comm] at h3
  have h4 : d ∣ 1 := (Nat.dvd_add_right (Nat.dvd_mul_right d j)).mp h3
  have := Nat.le_of_dvd (by omega) h4
  omega

/-! ## Unrelationing -/

/-- **A next and its prior are unrelated:** no number arrives at both but 1. -/
theorem a_next_and_its_prior_are_unrelated (n d : Nat) (h1 : n % d = 0) (h2 : (n + 1) % d = 0) : d = 1 := by
  have a : d ∣ n := Nat.dvd_of_mod_eq_zero h1
  have b : d ∣ n + 1 := Nat.dvd_of_mod_eq_zero h2
  have c : d ∣ (n + 1) - n := Nat.dvd_sub b a
  rw [show n + 1 - n = 1 by omega] at c
  exact Nat.eq_one_of_dvd_one c

/-- Two primes are unrelated: a number past 1 arriving at both makes them one and the same. -/
theorem two_primes_are_unrelated (p q d : Nat) (hp : Prime p) (hq : Prime q) (hd : 2 ≤ d)
    (h1 : p % d = 0) (h2 : q % d = 0) : p = q := by
  have := only_itself_arrives_at_a_prime p d hp hd h1
  have := only_itself_arrives_at_a_prime q d hq hd h2
  omega

/-- Of two primes, neither arrives at the other. -/
theorem neither_of_two_primes_arrives_at_the_other (p q : Nat) (hp : Prime p) (hq : Prime q) (h : q < p) :
    p % q ≠ 0 ∧ q % p ≠ 0 := by
  refine ⟨hp.2 q hq.1 h, ?_⟩
  rw [Nat.mod_eq_of_lt h]
  have := hq.1
  omega

/-! ## At every scale the same -/

/-- **At every scale, what arrives comes round with the scale.** -/
theorem at_every_scale_it_comes_round (m d n : Nat) (hd : m % d = 0) : (n + m) % d = n % d := by
  rw [Nat.add_mod, hd, Nat.add_zero, Nat.mod_mod]

/-- **At every scale, all and other-than-all: odd, even, odd.** Where every number of a scale
arrives, at the place before it and the place after it not one of them arrives. -/
theorem odd_even_odd_at_every_scale (m n d : Nat) (hn : 1 ≤ n) (hmn : n % m = 0) (hd : 2 ≤ d)
    (hdm : m % d = 0) : (n - 1) % d ≠ 0 ∧ n % d = 0 ∧ (n + 1) % d ≠ 0 := by
  have h0 : n % d = 0 := Nat.mod_eq_zero_of_dvd
    (Nat.dvd_trans (Nat.dvd_of_mod_eq_zero hdm) (Nat.dvd_of_mod_eq_zero hmn))
  refine ⟨?_, h0, ?_⟩
  · intro h
    have h0' : (n - 1 + 1) % d = 0 := by
      rw [show n - 1 + 1 = n by omega]
      exact h0
    have := a_next_and_its_prior_are_unrelated (n - 1) d h h0'
    omega
  · intro h
    have := a_next_and_its_prior_are_unrelated n d h0 h
    omega

/-- **The between after carries a next:** one past a place where every prime up to n arrives, a prime
past n arrives. -/
theorem the_between_after_carries_a_next (m n : Nat) (hm : 0 < m)
    (hall : ∀ q, Prime q → q ≤ n → m % q = 0) : ∃ p, n < p ∧ Prime p ∧ (m + 1) % p = 0 := by
  obtain ⟨p, hp, hpm⟩ := a_prime_arrives_at_every_number_past_one (m + 1) (m + 1) (Nat.le_refl _) (by omega)
  refine ⟨p, ?_, hp, hpm⟩
  apply Decidable.byContradiction
  intro hle
  have h1 : m % p = 0 := hall p hp (by omega)
  have := a_next_and_its_prior_are_unrelated m p h1 hpm
  have := hp.1
  omega

/-- **The between before carries a next** too. -/
theorem the_between_before_carries_a_next (m n : Nat) (hm : 3 ≤ m)
    (hall : ∀ q, Prime q → q ≤ n → m % q = 0) : ∃ p, n < p ∧ Prime p ∧ (m - 1) % p = 0 := by
  obtain ⟨p, hp, hpm⟩ := a_prime_arrives_at_every_number_past_one (m - 1) (m - 1) (Nat.le_refl _) (by omega)
  refine ⟨p, ?_, hp, hpm⟩
  apply Decidable.byContradiction
  intro hle
  have h1 : m % p = 0 := hall p hp (by omega)
  have h1' : (m - 1 + 1) % p = 0 := by
    rw [show m - 1 + 1 = m by omega]
    exact h1
  have := a_next_and_its_prior_are_unrelated (m - 1) p hpm h1'
  have := hp.1
  omega

/-- A place where every number up to n arrives: 1, 2, 6, 24, 120, ... -/
def allUpTo : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * allUpTo n

theorem allUpTo_pos (n : Nat) : 0 < allUpTo n := by
  induction n with
  | zero => exact Nat.one_pos
  | succ n ih => exact Nat.mul_pos (Nat.succ_pos n) ih

theorem every_number_up_to_n_arrives_at_allUpTo (n : Nat) : ∀ d, 1 ≤ d → d ≤ n → allUpTo n % d = 0 := by
  induction n with
  | zero =>
    intro d h1 h2
    omega
  | succ n ih =>
    intro d h1 h2
    show ((n + 1) * allUpTo n) % d = 0
    by_cases hd : d = n + 1
    · subst hd
      exact Nat.mul_mod_right (n + 1) (allUpTo n)
    · exact Nat.mod_eq_zero_of_dvd (Nat.dvd_trans (Nat.dvd_of_mod_eq_zero (ih d h1 (by omega)))
        (Nat.dvd_mul_left (allUpTo n) (n + 1)))

/-- **The primes never end.** -/
theorem the_primes_never_end (n : Nat) : ∃ p, n < p ∧ Prime p := by
  obtain ⟨p, hnp, hp, _⟩ := the_between_after_carries_a_next (allUpTo n) n (allUpTo_pos n)
    (fun q hq hqn => every_number_up_to_n_arrives_at_allUpTo n q (by have := hq.1; omega) hqn)
  exact ⟨p, hnp, hp⟩

/-! ## The primes, where math's circle carries logic's or -/

/-- Euclid's: a prime arriving at a product arrives at a factor. -/
theorem a_prime_arriving_at_a_product (p a b : Nat) (hp : Prime p) (h : (a * b) % p = 0) :
    a % p = 0 ∨ b % p = 0 := by
  by_cases ha : a % p = 0
  · exact Or.inl ha
  · right
    have hcop := a_prime_not_of_the_scale_is_unrelated_to_it a p hp ha
    exact Nat.mod_eq_zero_of_dvd (Nat.Coprime.dvd_of_dvd_mul_left hcop (Nat.dvd_of_mod_eq_zero h))

/-- **On a number's circle, math's multiplying carries logic's or, at the primes alone:** past 1, n is a
prime exactly when, for all x and y on its circle, their product is nothing just when x is nothing or y is
nothing. -/
theorem prime_iff_the_circle_carries_logic_s_or (n : Nat) (hn : 2 ≤ n) :
    Prime n ↔ ∀ x y, x < n → y < n → ((x * y) % n = 0 ↔ (x = 0 ∨ y = 0)) := by
  constructor
  · intro hp x y hx hy
    constructor
    · intro h
      rcases a_prime_arriving_at_a_product n x y hp h with h1 | h1
      · left
        rw [Nat.mod_eq_of_lt hx] at h1
        exact h1
      · right
        rw [Nat.mod_eq_of_lt hy] at h1
        exact h1
    · intro h
      rcases h with h | h <;> subst h <;> simp
  · intro hall
    refine ⟨hn, fun d hd2 hdn hmod => ?_⟩
    have hdvd : d ∣ n := Nat.dvd_of_mod_eq_zero hmod
    have hde : d * (n / d) = n := Nat.mul_div_cancel' hdvd
    have hlt : n / d < n := Nat.div_lt_self (by omega) (by omega)
    have hz : (d * (n / d)) % n = 0 := by
      rw [hde]
      exact Nat.mod_self n
    rcases (hall d (n / d) hdn hlt).1 hz with h | h
    · omega
    · rw [h, Nat.mul_zero] at hde
      omega

/-- **Logic and math take turns along the numbers without end:** past any number come a prime, a between of
all before it, and a number other than a prime, a count of one before it. -/
theorem the_turns_never_end (N : Nat) : (∃ p, N < p ∧ Prime p) ∧ (∃ c, N < c ∧ ¬ Prime c) := by
  refine ⟨the_primes_never_end N, 2 * (N + 2), by omega, ?_⟩
  intro hp
  exact hp.2 2 (by omega) (by omega) (by omega)

/-! ## The strong form, as one -/

/-- **The primes are the betweens of math and logic, at every scale.** Every prime past 3 is in a between
of math and logic; only betweens arrive at betweens; at all scales the next prime is the between past 1
before all others; at every scale the arrivings come round and fold round every 0, and a between laid along
the next scale meets the next prime at one place in p alone; at every scale, around every place all
of the scale arrives, the place before and the place after are other-than-all, odd, even, odd; each of
those two betweens carries a prime past the scale, so the primes never end; and a next and its prior
are unrelated. -/
theorem the_primes_are_the_betweens_of_math_and_logic_at_every_scale :
    (∀ n, 3 < n → Prime n → n % 6 = 1 ∨ n % 6 = 5) ∧
    (∀ n d, (n % 6 = 1 ∨ n % 6 = 5) → n % d = 0 → d % 6 = 1 ∨ d % 6 = 5) ∧
    (∀ q n, 2 ≤ n → (∀ r, Prime r → r ≤ q → n % r ≠ 0) →
      (∀ m, 2 ≤ m → m < n → ∃ r, Prime r ∧ r ≤ q ∧ m % r = 0) →
      Prime n ∧ q < n ∧ ∀ r, Prime r → q < r → n ≤ r) ∧
    (∀ m d n, m % d = 0 → (n + m) % d = n % d) ∧
    (∀ m d n j, m % d = 0 → n ≤ m * j → (n % d = 0 ↔ (m * j - n) % d = 0)) ∧
    (∀ m p b, Prime p → m % p ≠ 0 → (∃ j, j < p ∧ (b + m * j) % p = 0) ∧
      (∀ i j, i < p → j < p → (b + m * i) % p = 0 → (b + m * j) % p = 0 → i = j)) ∧
    (∀ m n d, 1 ≤ n → n % m = 0 → 2 ≤ d → m % d = 0 → (n - 1) % d ≠ 0 ∧ n % d = 0 ∧ (n + 1) % d ≠ 0) ∧
    (∀ m n, 3 ≤ m → (∀ q, Prime q → q ≤ n → m % q = 0) →
      (∃ p, n < p ∧ Prime p ∧ (m - 1) % p = 0) ∧ (∃ p, n < p ∧ Prime p ∧ (m + 1) % p = 0)) ∧
    (∀ n, ∃ p, n < p ∧ Prime p) ∧
    (∀ n d, n % d = 0 → (n + 1) % d = 0 → d = 1) :=
  ⟨every_prime_past_three_is_in_a_between, only_betweens_arrive_at_betweens,
   the_next_prime_is_the_between_past_one_before_all_others, at_every_scale_it_comes_round,
   the_arrivings_fold_round_every_0, the_fractal_step,
   odd_even_odd_at_every_scale,
   fun m n hm hall => ⟨the_between_before_carries_a_next m n hm hall,
                       the_between_after_carries_a_next m n (by omega) hall⟩,
   the_primes_never_end, a_next_and_its_prior_are_unrelated⟩

#print axioms a_prime_is_found_by_going_through
#print axioms the_four_come_round_every_six
#print axioms the_six_places
#print axioms odd_even_odd
#print axioms math_is_other_than_logic
#print axioms logic_is_other_than_math
#print axioms every_prime_past_three_is_in_a_between
#print axioms a_prime_is_in_a_between_of_all_before_it
#print axioms only_itself_arrives_at_a_prime
#print axioms only_betweens_arrive_at_betweens
#print axioms the_next_prime_is_the_between_past_one_before_all_others
#print axioms betweens_carry_betweens
#print axioms a_prime_arrives_at_every_number_past_one
#print axioms a_prime_is_both
#print axioms only_a_prime_meets_every_scale_it_is_not_of
#print axioms a_next_and_its_prior_are_unrelated
#print axioms two_primes_are_unrelated
#print axioms neither_of_two_primes_arrives_at_the_other
#print axioms at_every_scale_it_comes_round
#print axioms the_arrivings_fold_round_every_0
#print axioms the_six_bi_folds_into_the_four
#print axioms two_alike_of_more_than_there_are
#print axioms a_prime_not_of_the_scale_is_unrelated_to_it
#print axioms no_two_along_alike
#print axioms the_fractal_step
#print axioms odd_even_odd_at_every_scale
#print axioms the_between_after_carries_a_next
#print axioms the_between_before_carries_a_next
#print axioms the_primes_never_end
#print axioms a_prime_arriving_at_a_product
#print axioms prime_iff_the_circle_carries_logic_s_or
#print axioms the_turns_never_end
#print axioms the_primes_are_the_betweens_of_math_and_logic_at_every_scale
