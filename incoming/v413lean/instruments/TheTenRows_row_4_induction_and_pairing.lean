/-
Row 4, a sequencing fixed to one beat, at v412pvnp's suggestion for this session's window:
induction, the kernel's stable form, a statement given ahead and its step checked;
and a pairing, a possible with its other-than, an involution with its fixed points, the living form beside it,
executed by the kernel at the numbers named. Lean 4.33.1, no library.  lean TheTenRows_row_4_induction_and_pairing.lean
-/
def isPrimeAux : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | fuel+1, p, i => if i * i > p then true else if p % i == 0 then false else isPrimeAux fuel p (i + 1)
def isPrime (p : Nat) : Bool := p ≥ 2 && isPrimeAux p p 2

-- induction: the statement given ahead, 1 to n added, doubled, is n by n + 1; its step checked, at all numbers
def sumTo : Nat → Nat
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)
theorem one_to_n_by_induction (n : Nat) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    show 2 * (sumTo k + (k + 1)) = (k + 1) * (k + 1 + 1)
    rw [Nat.mul_add, ih]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    omega

-- a pairing: k with its podal n + 1 − k, a pair apiece adding to n + 1, the two runs together twice 1 to n;
-- executed at all n to 200, with no statement given ahead
def runAdded (xs : List Nat) : Nat := xs.foldl (· + ·) 0
theorem one_to_n_by_pairing_at_n_to_200 :
    (List.range 201).all (fun n =>
      ((List.range n).all (fun i => (i + 1) + (n - i) == n + 1)) &&
      (runAdded ((List.range n).map (· + 1)) + runAdded ((List.range n).map (fun i => n - i)) == n * (n + 1))) = true := by
  decide +kernel

-- a prime's pairing: on p's circle a place past 0 pairs with its other-than, the two multiplied 1;
-- +1 and −1 pair with themselves, the me-parity unpaired; all places past 0 multiplied are −1 if and only if p is a prime
def allMultiplied (p : Nat) : Nat := (List.range p).foldl (fun acc x => if x == 0 then acc else acc * x % p) 1
def selfPaired (p : Nat) : Nat := ((List.range p).filter (fun x => x != 0 && x * x % p == 1)).length
theorem a_prime_by_its_pairing_at_3_to_400 :
    ((List.range 398).map (· + 3)).all (fun p => (allMultiplied p == p - 1) == isPrime p) = true := by decide +kernel
theorem the_me_parity_unpaired_at_odd_primes_to_400 :
    (((List.range 398).map (· + 3)).filter isPrime).all (fun p => selfPaired p == 2) = true := by decide +kernel

#print axioms one_to_n_by_induction
#print axioms one_to_n_by_pairing_at_n_to_200
#print axioms a_prime_by_its_pairing_at_3_to_400
#print axioms the_me_parity_unpaired_at_odd_primes_to_400
