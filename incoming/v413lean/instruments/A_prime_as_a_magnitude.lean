/-
The field's prime, a magnitude: a natural number past 1 with no divisor between 1 and itself.
Checked by Lean's kernel, with no library. Executed with Lean 4.33.1: lean A_prime_as_a_magnitude.lean
-/

def isPrimeAux : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | fuel+1, p, i => if i * i > p then true else if p % i == 0 then false else isPrimeAux fuel p (i + 1)

def isPrime (p : Nat) : Bool := p ≥ 2 && isPrimeAux p p 2

theorem thirteen_is_prime : isPrime 13 = true := by decide +kernel
#print axioms thirteen_is_prime

theorem fifteen_is_prime : isPrime 15 = true := by decide +kernel
