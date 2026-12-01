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
