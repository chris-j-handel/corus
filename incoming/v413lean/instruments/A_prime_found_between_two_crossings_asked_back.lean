/-
The prime found, asked back: which prime the proof found, and the prime chosen, executed.
Lean 4.33.1, no library.
  lean A_prime_found_between_two_crossings_asked_back.lean
-/
def isPrimeAux : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | fuel+1, p, i => if i * i > p then true else if p % i == 0 then false else isPrimeAux fuel p (i + 1)
def isPrime (p : Nat) : Bool := p ≥ 2 && isPrimeAux p p 2

theorem a_prime_between_10_and_15_found_11 : ∃ p, 10 < p ∧ p < 15 ∧ isPrime p = true := ⟨11, by decide⟩

-- asked back: which prime was found
def the_prime_the_proof_found : Nat :=
  match a_prime_between_10_and_15_found_11 with
  | ⟨p, _⟩ => p

-- asked back: the prime chosen, executed
#eval Classical.choose a_prime_between_10_and_15_found_11
