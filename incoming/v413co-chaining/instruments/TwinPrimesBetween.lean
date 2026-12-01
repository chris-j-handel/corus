/-- A prime: two or more, its only divisors one and itself. -/
def Prime' (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, d ∣ n → d = 1 ∨ d = n

/-- The number between two twin primes past 3 is a multiple of six. -/
theorem between_twin_primes (p : Nat) (hp : Prime' p) (hq : Prime' (p + 2)) (h3 : 3 < p) :
    6 ∣ p + 1 := by
  have h2 : p % 2 ≠ 0 := by
    intro h; rcases hp.2 2 (Nat.dvd_of_mod_eq_zero h) with h | h <;> omega
  have h3a : p % 3 ≠ 0 := by
    intro h; rcases hp.2 3 (Nat.dvd_of_mod_eq_zero h) with h | h <;> omega
  have h3b : (p + 2) % 3 ≠ 0 := by
    intro h; rcases hq.2 3 (Nat.dvd_of_mod_eq_zero h) with h | h <;> omega
  have key : ∀ r, r < 6 → r % 2 ≠ 0 → r % 3 ≠ 0 → (r + 2) % 3 ≠ 0 → (r + 1) % 6 = 0 := by
    decide
  have m2 : p % 6 % 2 = p % 2 := Nat.mod_mod_of_dvd p (by decide)
  have m3 : p % 6 % 3 = p % 3 := Nat.mod_mod_of_dvd p (by decide)
  have m3b : (p % 6 + 2) % 3 = (p + 2) % 3 := by
    rw [Nat.add_mod, m3, ← Nat.add_mod]
  have m6 : (p % 6 + 1) % 6 = (p + 1) % 6 := by
    rw [Nat.add_mod p 1 6]
  apply Nat.dvd_of_mod_eq_zero
  rw [← m6]
  exact key _ (Nat.mod_lt _ (by decide)) (by rw [m2]; exact h2) (by rw [m3]; exact h3a)
    (by rw [m3b]; exact h3b)

#print axioms between_twin_primes

/-- Five consecutive numbers around a twin crossing past 5, p − 1 to p + 3: one of the three
not prime, p − 1, p + 1 or p + 3, is a multiple of five. -/
theorem five_around_twin_crossing (p : Nat) (hp : Prime' p) (hq : Prime' (p + 2)) (h5 : 5 < p) :
    5 ∣ p - 1 ∨ 5 ∣ p + 1 ∨ 5 ∣ p + 3 := by
  have a : p % 5 ≠ 0 := by
    intro h; rcases hp.2 5 (Nat.dvd_of_mod_eq_zero h) with h | h <;> omega
  have b : (p + 2) % 5 ≠ 0 := by
    intro h; rcases hq.2 5 (Nat.dvd_of_mod_eq_zero h) with h | h <;> omega
  have key : ∀ r, r < 5 → r ≠ 0 → (r + 2) % 5 ≠ 0 → r = 1 ∨ r = 4 ∨ r = 2 := by decide
  have m : (p % 5 + 2) % 5 = (p + 2) % 5 := by rw [Nat.add_mod p 2 5]
  rcases key (p % 5) (Nat.mod_lt _ (by decide)) a (by rw [m]; exact b) with h | h | h
  · exact Or.inl (Nat.dvd_of_mod_eq_zero (by omega))
  · exact Or.inr (Or.inl (Nat.dvd_of_mod_eq_zero (by omega)))
  · exact Or.inr (Or.inr (Nat.dvd_of_mod_eq_zero (by omega)))

#print axioms five_around_twin_crossing
