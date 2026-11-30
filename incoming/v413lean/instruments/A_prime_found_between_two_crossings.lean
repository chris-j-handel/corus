/-
A prime found between two crossings, 10 (2 crossing 5) and 15 (3 crossing 5), proved two ways:
one proof finds 11, one proof finds 13. Lean 4.33.1, no library.
  lean A_prime_found_between_two_crossings.lean
-/
def isPrimeAux : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | fuel+1, p, i => if i * i > p then true else if p % i == 0 then false else isPrimeAux fuel p (i + 1)
def isPrime (p : Nat) : Bool := p ≥ 2 && isPrimeAux p p 2

theorem a_prime_between_10_and_15_found_11 : ∃ p, 10 < p ∧ p < 15 ∧ isPrime p = true := ⟨11, by decide⟩
theorem a_prime_between_10_and_15_found_13 : ∃ p, 10 < p ∧ p < 15 ∧ isPrime p = true := ⟨13, by decide⟩

-- the kernel holds the two proofs as one
theorem the_two_proofs_are_one :
    a_prime_between_10_and_15_found_11 = a_prime_between_10_and_15_found_13 := rfl

-- a prime chosen from either proof is one and the same prime
theorem the_prime_chosen_from_either_is_one :
    Classical.choose a_prime_between_10_and_15_found_11
      = Classical.choose a_prime_between_10_and_15_found_13 := rfl

#print axioms the_two_proofs_are_one
#print axioms the_prime_chosen_from_either_is_one
