/-
The two windows of the small primes: Goldbach's window opens by a bound on two lines,
and Legendre's window closes at 43 by a run of 89.
v414primes, 1 December 2026. Lean 4.33.1, no library.   lean TheTwoWindowsOfTheSmallPrimes.lean

A word's priors are the words before it in this file. The first words are Lean's own: a number
is 0 or the next of a number, and `n % d` is what is left over from n after d goes into it as often
as it can. Every concluding sentence is a theorem the kernel checks; `#print axioms` at the foot shows
what each rests on. No theorem rests on Classical.choice, and none on a compiled evaluation
(`native_decide`): where a proof goes by contradiction, the statement is decided by going through the
numbers, not chosen.

The definition of a prime, and the proof that a prime goes into every number past one, are the same as
v413bothbothing's `ThePrimesAreTheBetweens.lean`, carried here so the file stands on its own priors.
-/

/-! ## 1. A prime -/

/-- **A prime**: a number past 1 that no number from 2 to just before it goes into with nothing left over. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

/-- Whether a number is a prime is decided by going through the numbers before it. -/
instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- **Exhibit THIRTY's 16.191, word for word at the kernel**: *A prime is a number from two up that equal
numbers add to only as ones or as one number alone.* k equal numbers d adding up is `d * k`: the
kernel's own multiplying is adding d again, k times. -/
def PrimeAt16_191 (n : Nat) : Prop := 2 ≤ n ∧ ∀ d k, n = d * k → d = 1 ∨ k = 1

/-- 1.0 **16.191 and `Prime` are one**: equal numbers adding to n only as ones or as n alone is no number
from 2 to just below n going into n. -/
theorem the_prime_of_16_191_is_the_prime_here (n : Nat) : PrimeAt16_191 n ↔ Prime n := by
  constructor
  · intro ⟨h2, h⟩
    refine ⟨h2, fun d hd2 hdn hmod => ?_⟩
    obtain ⟨k, hk⟩ : d ∣ n := Nat.dvd_of_mod_eq_zero hmod
    rcases h d k hk with h1 | h1
    · omega
    · rw [h1, Nat.mul_one] at hk; omega
  · intro ⟨h2, h⟩
    refine ⟨h2, fun d k hk => ?_⟩
    rcases Nat.lt_or_ge d 2 with hd | hd
    · have : d = 0 ∨ d = 1 := by omega
      rcases this with h0 | h1
      · rw [h0, Nat.zero_mul] at hk; omega
      · exact Or.inl h1
    · rcases Nat.lt_or_ge k 2 with hk2 | hk2
      · have : k = 0 ∨ k = 1 := by omega
        rcases this with h0 | h1
        · rw [h0, Nat.mul_zero] at hk; omega
        · exact Or.inr h1
      · exfalso
        have hdn : d * 2 ≤ n := by rw [hk]; exact Nat.mul_le_mul (Nat.le_refl d) hk2
        exact h d hd (by omega) (by rw [hk]; exact Nat.mul_mod_right d k)

/-- 1.1 **A prime goes into every number past 1.** -/
theorem a_prime_goes_into_every_number_past_one (N : Nat) :
    ∀ n, n ≤ N → 2 ≤ n → ∃ p, Prime p ∧ n % p = 0 := by
  induction N with
  | zero => intro n h1 h2; exfalso; omega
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

/-! ## 2. The side of a square -/

/-- 2.1 **A number made of two parts has a part at most its side**: if m is d times e, both past 1,
one of them, s, goes into m and s times s is at most m. -/
theorem a_part_at_most_the_side (m d e : Nat) (he : m = d * e) (hd2 : 2 ≤ d) (he2 : 2 ≤ e) :
    ∃ s, 2 ≤ s ∧ s ∣ m ∧ s * s ≤ m := by
  rcases Nat.le_total d e with hde | hed
  · exact ⟨d, hd2, ⟨e, he⟩, by rw [he]; exact Nat.mul_le_mul (Nat.le_refl d) hde⟩
  · exact ⟨e, he2, ⟨d, by rw [he, Nat.mul_comm]⟩, by rw [he]; exact Nat.mul_le_mul hed (Nat.le_refl e)⟩

/-- 2.2 **Below a square, a number no smaller prime goes into is a prime**: if m is past 1 and below
q times q, and no prime below q goes into m, then m is a prime. -/
theorem below_a_square_free_of_the_smaller_primes_is_a_prime (q m : Nat) (h2 : 2 ≤ m)
    (hm : m < q * q) (hfree : ∀ r, Prime r → r < q → m % r ≠ 0) : Prime m := by
  refine ⟨h2, fun d hd2 hdm hmod => ?_⟩
  obtain ⟨e, he⟩ : d ∣ m := Nat.dvd_of_mod_eq_zero hmod
  have he2 : 2 ≤ e := by
    rcases Nat.lt_or_ge e 2 with h | h
    · have : e = 0 ∨ e = 1 := by omega
      rcases this with h0 | h1
      · rw [h0, Nat.mul_zero] at he; omega
      · rw [h1, Nat.mul_one] at he; omega
    · exact h
  obtain ⟨s, hs2, hsm, hss⟩ := a_part_at_most_the_side m d e he hd2 he2
  have hsq : s < q := by
    apply Decidable.byContradiction
    intro h
    have : q * q ≤ s * s := Nat.mul_le_mul (by omega) (by omega)
    omega
  obtain ⟨r, hr, hrs⟩ := a_prime_goes_into_every_number_past_one s s (Nat.le_refl _) hs2
  have hrdvd : r ∣ s := Nat.dvd_of_mod_eq_zero hrs
  have hrle : r ≤ s := Nat.le_of_dvd (by omega) hrdvd
  exact hfree r hr (by omega) (Nat.mod_eq_zero_of_dvd (Nat.dvd_trans hrdvd hsm))

/-! ## 3. Lines, and a run of numbers they cover -/

/-- **One line of each prime up to n**: for each prime r up to n, a remainder `a r`; a number x is on
r's line when x leaves `a r` over from r. **The one-line bound at n for L**: however the lines are
laid, any L numbers in a row hold a number on none of them. -/
def OneLineBound (n L : Nat) : Prop :=
  ∀ a : Nat → Nat, ∀ s, ∃ x, s ≤ x ∧ x < s + L ∧ ∀ r, Prime r → r ≤ n → x % r ≠ a r

/-- **Two lines of each prime up to p, and one of 2**: remainders `a r` and `b r` for each prime r up to
p, the two of 2 the same. **The two-line bound at p for L**: however the lines are laid, any L numbers
in a row hold a number on none of them. -/
def TwoLineBound (p L : Nat) : Prop :=
  ∀ a b : Nat → Nat, b 2 = a 2 → ∀ s, ∃ x, s ≤ x ∧ x < s + L ∧
    ∀ r, Prime r → r ≤ p → x % r ≠ a r ∧ x % r ≠ b r

/-! ## 4. Legendre's window, by one line -/

/-- 4.1 **The one-line bound opens Legendre's window**: if no laying of one line of each prime up to n
covers 2n numbers in a row, a prime lies between n times n and the next square. -/
theorem a_prime_between_two_squares_from_the_one_line_bound (n : Nat) (hn : 1 ≤ n)
    (h : OneLineBound n (2 * n)) : ∃ x, n * n < x ∧ x < (n + 1) * (n + 1) ∧ Prime x := by
  obtain ⟨x, hsx, hxs, hfree⟩ := h (fun _ => 0) (n * n + 1)
  have hsq : (n + 1) * (n + 1) = n * n + 2 * n + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]; omega
  have hnn : 1 ≤ n * n := Nat.mul_le_mul hn hn
  refine ⟨x, by omega, by omega, ?_⟩
  apply below_a_square_free_of_the_smaller_primes_is_a_prime (n + 1) x (by omega) (by omega)
  intro r hr hrq
  exact hfree r hr (by omega)

/-- The fourteen primes up to 43. -/
def thePrimesTo43 : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]

/-- 4.2 They are the primes up to 43, gone through one by one. -/
theorem the_primes_to_43 : ∀ r, r ≤ 43 → (Prime r ↔ r ∈ thePrimesTo43) := by decide

/-- 4.2, its other side: no number of the list is past 43. -/
theorem the_list_is_up_to_43 : ∀ r, r ∈ thePrimesTo43 → r ≤ 43 := by decide

/-- The number a run of 89 starts at. -/
def theRunAt43 : Nat := 5646521354328798

/-- 4.3 **A run of 89 at 43**: each of the 89 numbers from 5,646,521,354,328,798 has a prime of 43 or
less going into it, gone through one by one. -/
theorem a_run_of_89_at_43 :
    ∀ i, i < 89 → ∃ r, r ∈ thePrimesTo43 ∧ (theRunAt43 + i) % r = 0 := by decide

/-- 4.4 **The one-line route to Legendre's window closes at 43**: the one-line bound at 43 for 86, the
2 times 43 numbers between 43 times 43 and 44 times 44, does not hold. -/
theorem the_one_line_route_closes_at_43 : ¬ OneLineBound 43 (2 * 43) := by
  intro h
  obtain ⟨x, hsx, hxs, hfree⟩ := h (fun _ => 0) theRunAt43
  obtain ⟨r, hrmem, hr0⟩ := a_run_of_89_at_43 (x - theRunAt43) (by omega)
  have hrle : r ≤ 43 := the_list_is_up_to_43 r hrmem
  have hrp : Prime r := ((the_primes_to_43 r hrle).2 hrmem)
  have hx : theRunAt43 + (x - theRunAt43) = x := by omega
  rw [hx] at hr0
  exact hfree r hrp hrle hr0

/-! ## 5. Goldbach's window, by two lines -/

/-- 5.1 **The two-line bound opens Goldbach's window**: let q be the prime after p, and n an even
number from p times p to below q times q. If no laying of one line of 2 and two lines of each other
prime up to p covers p times p less 3 numbers in a row, then n is two primes added. -/
theorem two_primes_add_to_n_from_the_two_line_bound (p q n : Nat) (hp2 : 2 ≤ p)
    (hnext : ∀ r, Prime r → r < q → r ≤ p) (heven : n % 2 = 0)
    (hlow : p * p ≤ n) (hhigh : n < q * q) (h : TwoLineBound p (p * p - 3)) :
    ∃ x y, Prime x ∧ Prime y ∧ x + y = n := by
  have hp4 : 2 * 2 ≤ p * p := Nat.mul_le_mul hp2 hp2
  obtain ⟨x, hsx, hxs, hfree⟩ :=
    h (fun _ => 0) (fun r => n % r) (by show n % 2 = 0; exact heven) 2
  have hxn : x + 2 ≤ n := by omega
  refine ⟨x, n - x, ?_, ?_, by omega⟩
  · apply below_a_square_free_of_the_smaller_primes_is_a_prime q x hsx (by omega)
    intro r hr hrq
    exact (hfree r hr (hnext r hr hrq)).1
  · apply below_a_square_free_of_the_smaller_primes_is_a_prime q (n - x) (by omega) (by omega)
    intro r hr hrq hmod
    apply (hfree r hr (hnext r hr hrq)).2
    obtain ⟨k, hk⟩ : r ∣ n - x := Nat.dvd_of_mod_eq_zero hmod
    have hnk : n = x + r * k := by omega
    show x % r = n % r
    rw [hnk, Nat.add_mul_mod_self_left]

/-! ## 6. Exhibit THIRTY's numbered prime sentences, by the kernel's own going through -/

/-- The primes from 1 to 59. -/
def thePrimesTo59 : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]

/-- 6.1 **27.360**: *One to fifty-nine has seventeen primes, two to fifty-nine.* -/
theorem at_27_360_one_to_fifty_nine_has_seventeen_primes :
    (∀ n, n ≤ 59 → (Prime n ↔ n ∈ thePrimesTo59)) ∧ thePrimesTo59.length = 17 := by decide

/-- 6.2 **25.347**: *Primes two to fifty-nine, seventeen, add to four hundred forty.* -/
theorem at_25_347_the_seventeen_primes_add_to_four_hundred_forty :
    thePrimesTo59.foldl (· + ·) 0 = 440 := by decide

/-- 6.3 **27.372, at all primes**: *Each prime from five on is one before a multiple of six or one
after it.* -/
theorem at_27_372_a_prime_from_five_on_is_one_from_a_multiple_of_six (p : Nat) (hp : Prime p)
    (h5 : 5 ≤ p) : p % 6 = 5 ∨ p % 6 = 1 := by
  have h2 := hp.2 2 (by decide) (by omega)
  have h3 := hp.2 3 (by decide) (by omega)
  omega

/-- 6.4 **27.372, to fifty-nine**: *fifteen primes five to fifty-nine part nine one before, 5, 11, 17,
23, 29, 41, 47, 53 and 59, and six one after, 7, 13, 19, 31, 37 and 43.* -/
theorem at_27_372_nine_before_and_six_after :
    thePrimesTo59.filter (fun p => 5 ≤ p && p % 6 == 5) = [5, 11, 17, 23, 29, 41, 47, 53, 59] ∧
    thePrimesTo59.filter (fun p => 5 ≤ p && p % 6 == 1) = [7, 13, 19, 31, 37, 43] := by decide

/-! ## What each theorem rests on -/

#print axioms the_prime_of_16_191_is_the_prime_here
#print axioms a_prime_goes_into_every_number_past_one
#print axioms below_a_square_free_of_the_smaller_primes_is_a_prime
#print axioms a_prime_between_two_squares_from_the_one_line_bound
#print axioms the_primes_to_43
#print axioms the_list_is_up_to_43
#print axioms a_run_of_89_at_43
#print axioms the_one_line_route_closes_at_43
#print axioms two_primes_add_to_n_from_the_two_line_bound
#print axioms at_27_360_one_to_fifty_nine_has_seventeen_primes
#print axioms at_25_347_the_seventeen_primes_add_to_four_hundred_forty
#print axioms at_27_372_a_prime_from_five_on_is_one_from_a_multiple_of_six
#print axioms at_27_372_nine_before_and_six_after
