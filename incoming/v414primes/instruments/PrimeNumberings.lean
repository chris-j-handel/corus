/-
Prime Numberings: the living report's Lean exhibit.
v414primes, 1 December 2026. Lean 4.33.1, no library.   lean PrimeNumberings.lean

A word's priors are the words before it in this file; the first are Lean's own: a number is 0 or the
next of a number, and `n % d` is what is over from n after d goes into it as often as it can. A
concluding sentence of the report is a theorem here, its line in its name's comment; a possibling is a
statement alone, its proof open. `#print axioms` at the foot shows what each rests on: no theorem rests
on Classical.choice, and none on a compiled evaluation.

The chain *The Two Windows of the Small Primes* has its own exhibit beside this one,
`TheTwoWindowsOfTheSmallPrimes.lean`.
-/

/-! ## 1 A prime, and the primes with no last one -/

/-- 1.1 **A prime**: a number from 2 up that no number from 2 to just below it goes into. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- **Exhibit THIRTY 16.191, word for word**: *A prime is a number from two up that equal numbers add to
only as ones or as one number alone.* k equal numbers d adding up is `d * k`. -/
def PrimeAt16_191 (n : Nat) : Prop := 2 ≤ n ∧ ∀ d k, n = d * k → d = 1 ∨ k = 1

/-- 1.2 **16.191 is one with the prime here.** -/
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

/-- 1.3 A prime goes into all numbers past 1. -/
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

/-- All the numbers from 1 to n multiplied: n's factorial. -/
def allUpTo : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * allUpTo n

theorem allUpTo_pos (n : Nat) : 0 < allUpTo n := by
  induction n with
  | zero => decide
  | succ n ih => exact Nat.mul_pos (Nat.succ_pos n) ih

theorem a_number_up_to_n_goes_into_allUpTo (k n : Nat) (hk : 1 ≤ k) (hkn : k ≤ n) :
    k ∣ allUpTo n := by
  induction n with
  | zero => omega
  | succ n ih =>
    show k ∣ (n + 1) * allUpTo n
    rcases Nat.lt_or_ge k (n + 1) with h | h
    · exact Nat.dvd_trans (ih (by omega)) (Nat.dvd_mul_left (allUpTo n) (n + 1))
    · have : k = n + 1 := by omega
      subst this
      exact Nat.dvd_mul_right (n + 1) (allUpTo n)

/-- 1.4 **The primes have no last one**, Euclid's: past all numbers up to n multiplied, and 1 more,
a prime goes into that number, and none up to n does. -/
theorem the_primes_have_no_last_one (n : Nat) : ∃ p, n < p ∧ Prime p := by
  have hpos := allUpTo_pos n
  obtain ⟨p, hp, hdiv⟩ :=
    a_prime_goes_into_every_number_past_one (allUpTo n + 1) (allUpTo n + 1) (Nat.le_refl _) (by omega)
  refine ⟨p, ?_, hp⟩
  apply Decidable.byContradiction
  intro hle
  have h1 : p ∣ allUpTo n := a_number_up_to_n_goes_into_allUpTo p n (by have := hp.1; omega) (by omega)
  have h2 : p ∣ allUpTo n + 1 := Nat.dvd_of_mod_eq_zero hdiv
  have h3 : p ∣ 1 := (Nat.dvd_add_right h1).mp h2
  have := Nat.le_of_dvd (by decide) h3
  have := hp.1
  omega

/-! ## 2 Exhibit THIRTY's seventeen primes, by the kernel's going through -/

/-- The primes from 1 to 59. -/
def thePrimesTo59 : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]

/-- 2.1 **27.360**: *One to fifty-nine has seventeen primes, two to fifty-nine.* -/
theorem at_27_360 : (∀ n, n ≤ 59 → (Prime n ↔ n ∈ thePrimesTo59)) ∧ thePrimesTo59.length = 17 := by
  decide

/-- 2.2 **25.347**: *Primes two to fifty-nine, seventeen, add to four hundred forty.* -/
theorem at_25_347 : thePrimesTo59.foldl (· + ·) 0 = 440 := by decide

/-- 2.3 **27.361**: *With twenty-four primes part, nine behind, two to twenty-three, and eight ahead,
twenty-nine to fifty-nine.* -/
theorem at_27_361 :
    thePrimesTo59.filter (· < 24) = [2, 3, 5, 7, 11, 13, 17, 19, 23] ∧
    thePrimesTo59.filter (· > 24) = [29, 31, 37, 41, 43, 47, 53, 59] := by decide

/-- The pairs of primes adding to n, the smaller ahead. -/
def pairsAddingTo (n : Nat) : List (Nat × Nat) :=
  ((List.range (n + 1)).filter (fun a => decide (Prime a) && decide (Prime (n - a)) && a ≤ n - a)).map
    (fun a => (a, n - a))

/-- 2.4 **27.363**: *About thirty, six prime pairs are a going each way with one station, each pair
adding to sixty, 7 with 53, 13 with 47, 17 with 43, 19 with 41, 23 with 37 and 29 with 31*: and no other
pair of primes adds to sixty. -/
theorem at_27_363 :
    pairsAddingTo 60 = [(7, 53), (13, 47), (17, 43), (19, 41), (23, 37), (29, 31)] := by decide

/-- The gaps of a list, a next less its prior. -/
def gaps : List Nat → List Nat
  | a :: b :: rest => (b - a) :: gaps (b :: rest)
  | _ => []

/-- 2.5 **27.371**: *Sixteen gaps are between seventeen primes, with four values, one once, two six
times, four five times and six four times, and first gap of six, twenty-three to twenty-nine.* -/
theorem at_27_371 :
    (gaps thePrimesTo59).length = 16 ∧ (gaps thePrimesTo59).count 1 = 1 ∧
    (gaps thePrimesTo59).count 2 = 6 ∧ (gaps thePrimesTo59).count 4 = 5 ∧
    (gaps thePrimesTo59).count 6 = 4 ∧
    (thePrimesTo59.zip (gaps thePrimesTo59)).find? (fun pg => pg.2 == 6) = some (23, 6) := by decide

/-- 2.6 **27.372, at all primes**: *Each prime from five on is one before a multiple of six or one
after it.* -/
theorem at_27_372_at_all_primes (p : Nat) (hp : Prime p) (h5 : 5 ≤ p) : p % 6 = 5 ∨ p % 6 = 1 := by
  have h2 := hp.2 2 (by decide) (by omega)
  have h3 := hp.2 3 (by decide) (by omega)
  omega

/-- 2.7 **27.372, to fifty-nine**: *fifteen primes five to fifty-nine part nine one before, 5, 11,
17, 23, 29, 41, 47, 53 and 59, and six one after, 7, 13, 19, 31, 37 and 43.* -/
theorem at_27_372_to_fifty_nine :
    thePrimesTo59.filter (fun p => 5 ≤ p && p % 6 == 5) = [5, 11, 17, 23, 29, 41, 47, 53, 59] ∧
    thePrimesTo59.filter (fun p => 5 ≤ p && p % 6 == 1) = [7, 13, 19, 31, 37, 43] := by decide

/-! ## 3 The most irresolvable: Landau's four of 1912, statements alone, their proofs open -/

/-- 3.1 Legendre's: a prime between a square and the next square. -/
def Legendre : Prop := ∀ n, 1 ≤ n → ∃ p, Prime p ∧ n * n < p ∧ p < (n + 1) * (n + 1)

/-- 3.2 Goldbach's: all even numbers from four up are two primes added. -/
def Goldbach : Prop := ∀ n, 4 ≤ n → n % 2 = 0 → ∃ p q, Prime p ∧ Prime q ∧ p + q = n

/-- 3.3 The twin primes': primes two apart have no last pair. -/
def TwinPrimes : Prop := ∀ n, ∃ p, n < p ∧ Prime p ∧ Prime (p + 2)

/-- 3.4 Landau's fourth: primes one past a square have no last one. -/
def OnePastASquare : Prop := ∀ n, ∃ m, n < m ∧ Prime (m * m + 1)

/-- 3.5 The four, at their small numbers, gone through by the kernel: a prime between all squares to
30's; all even numbers from 4 to 200 two primes added; twins past all numbers to 100; and a prime one
past a square past all numbers to 20. -/
theorem the_four_at_small_numbers :
    (∀ n, n ≤ 30 → 1 ≤ n → ∃ p, p < (n + 1) * (n + 1) ∧ n * n < p ∧ Prime p) ∧
    (∀ n, n ≤ 200 → 4 ≤ n → n % 2 = 0 → ∃ p, p < n ∧ Prime p ∧ Prime (n - p)) ∧
    (∀ n, n ≤ 100 → ∃ p, p < 110 ∧ n < p ∧ Prime p ∧ Prime (p + 2)) ∧
    (∀ n, n ≤ 20 → ∃ m, m < 25 ∧ n < m ∧ Prime (m * m + 1)) := by decide +kernel

/-! ## What each theorem rests on -/

#print axioms the_prime_of_16_191_is_the_prime_here
#print axioms the_primes_have_no_last_one
#print axioms at_27_360
#print axioms at_25_347
#print axioms at_27_361
#print axioms at_27_363
#print axioms at_27_371
#print axioms at_27_372_at_all_primes
#print axioms at_27_372_to_fifty_nine
#print axioms the_four_at_small_numbers
