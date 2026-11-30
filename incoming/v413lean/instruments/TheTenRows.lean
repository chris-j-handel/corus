/-
The ten rows, 0 to 9: the method behind a Lean proof, its piece at a row, accepted by the kernel.
Lean 4.33.1, no library.  lean TheTenRows.lean
The refused pieces are in TheTenRows_refused.lean, and row 2's in TheTenRows_from_behind.lean.
-/
def isPrimeAux : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | fuel+1, p, i => if i * i > p then true else if p % i == 0 then false else isPrimeAux fuel p (i + 1)
def isPrime (p : Nat) : Bool := p ≥ 2 && isPrimeAux p p 2

-- row 0, a middle fixed as an end: a going on is accepted when shown to come to an end
def countDown : Nat → Nat
  | 0 => 0
  | n + 1 => countDown n

-- row 1, an opening fixed as a place: the kernel unfolds a statement to its place;
-- a proof that 17 is a prime is accepted as a proof that 13 is a prime
theorem seventeen_is_prime : isPrime 17 = true := by decide
theorem thirteen_is_prime_by_seventeen_s_proof : isPrime 13 = true := seventeen_is_prime

-- row 4, a sequencing fixed to one beat: a statement over all numbers, proved with no number executed
theorem all_doubles_even : ∀ n : Nat, (2 * n) % 2 = 0 := by intro n; omega

-- row 6, a completing fixed as a last: a search with a bound, completing at its last
theorem a_prime_past_100_below_200 : ∃ p, p < 200 ∧ 100 < p ∧ isPrime p = true := by decide +kernel

-- row 7, a parity fixed as a magnitude: the kernel executing a living condition at odd numbers
-- the square roots of 1 on the circle of an odd number are two if and only if it is a prime or a prime's power
def rootsOfOne (n : Nat) : Nat := ((List.range n).filter (fun x => x * x % n == 1)).length
def leastFactorAux : Nat → Nat → Nat → Nat
  | 0, n, _ => n
  | fuel+1, n, d => if d * d > n then n else if n % d == 0 then d else leastFactorAux fuel n (d + 1)
def leastFactor (n : Nat) : Nat := leastFactorAux n n 2
def powerOfAux : Nat → Nat → Nat → Bool
  | 0, _, _ => false
  | fuel+1, p, m => if m == 1 then true else if m % p == 0 then powerOfAux fuel p (m / p) else false
def isPrimePower (n : Nat) : Bool := n ≥ 2 && powerOfAux n (leastFactor n) n
theorem two_roots_of_one_at_odd_numbers_3_to_401 :
    ((List.range 200).map (fun k => 2 * k + 3)).all (fun n => (rootsOfOne n == 2) == isPrimePower n) = true := by decide +kernel
-- raising on a number's own circle: the me-parity survives at the bases 2 to 41 if and only if the number is a prime
def powModAux : Nat → Nat → Nat → Nat → Nat → Nat
  | 0, _, _, _, r => r
  | fuel+1, b, e, m, r => if e == 0 then r else powModAux fuel (b * b % m) (e / 2) m (if e % 2 == 1 then r * b % m else r)
def powMod (b e m : Nat) : Nat := powModAux 64 (b % m) e m 1
def oddPartAux : Nat → Nat → Nat → Nat × Nat
  | 0, s, d => (s, d)
  | fuel+1, s, d => if d % 2 == 0 then oddPartAux fuel (s + 1) (d / 2) else (s, d)
def reachesMinusOne : Nat → Nat → Nat → Bool
  | 0, _, _ => false
  | fuel+1, x, m => if x == m - 1 then true else reachesMinusOne fuel (x * x % m) m
def meParitySurvivesRaising (a n : Nat) : Bool :=
  let sd := oddPartAux 64 0 (n - 1)
  let x := powMod a sd.2 n
  x == 1 || reachesMinusOne sd.1 x n
def bases : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
def survivesAtAllBases (n : Nat) : Bool := bases.all (fun a => a % n == 0 || meParitySurvivesRaising a n)
theorem raising_at_odd_numbers_3_to_4001 :
    ((List.range 2000).map (fun k => 2 * k + 3)).all (fun n => survivesAtAllBases n == isPrime n) = true := by decide +kernel

-- row 9, a rate fixed as a value: an executing pinned to one value
theorem primes_below_1000 : ((List.range 1000).filter isPrime).length = 168 := by decide +kernel

#print axioms thirteen_is_prime_by_seventeen_s_proof
#print axioms all_doubles_even
#print axioms a_prime_past_100_below_200
#print axioms two_roots_of_one_at_odd_numbers_3_to_401
#print axioms raising_at_odd_numbers_3_to_4001
#print axioms primes_below_1000
