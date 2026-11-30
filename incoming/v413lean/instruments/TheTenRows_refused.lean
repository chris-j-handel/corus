/-
The ten rows, 0 to 9: the method behind a Lean proof, its piece at a row, refused.
Lean 4.33.1, no library.  lean TheTenRows_refused.lean
-/
def isPrimeAux : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | fuel+1, p, i => if i * i > p then true else if p % i == 0 then false else isPrimeAux fuel p (i + 1)
def isPrime (p : Nat) : Bool := p ≥ 2 && isPrimeAux p p 2

-- row 0, a middle fixed as an end: a going on with no end is refused
def goOn (n : Nat) : Nat := goOn (n + 1)

-- row 1, an opening fixed as a place: a proof that 15 is not a prime, as a proof that 13 is a prime, is refused
theorem fifteen_is_not_prime : isPrime 15 = false := by decide
theorem thirteen_is_prime_by_fifteen_s_proof : isPrime 13 = true := fifteen_is_not_prime

-- row 3, a two-way fixed to one side: refused, and carried on with a stand-in
theorem fifteen_is_prime : isPrime 15 = true := by decide
theorem fifteen_is_prime_and_so_on : isPrime 15 = true ∧ True := ⟨fifteen_is_prime, trivial⟩
#print axioms fifteen_is_prime
#print axioms fifteen_is_prime_and_so_on

-- row 5, a between fixed as a cut: a name given a second reference is refused
def isPrime (p : Nat) : Bool := p ≥ 3

-- row 6, a completing fixed as a last: a search with no bound is refused
theorem a_prime_past_100 : ∃ p, 100 < p ∧ isPrime p = true := by decide
