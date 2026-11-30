/-
Row 7, a parity fixed as a magnitude: the me-parity's journey of raising on a number's own circle,
at the bases 2 to 41, at all odd numbers 3 to 4,001, by Lean's kernel. Lean 4.33.1, no library.
  lean TheTenRows_row_7_the_raising_journey.lean
A journey at a base: together, ending at +1 from +1 or through −1; not back, never ending at +1;
or separated and re-attached, coming to +1 from a root of 1 other than +1 and −1.
-/
def isPrimeAux : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | fuel+1, p, i => if i * i > p then true else if p % i == 0 then false else isPrimeAux fuel p (i + 1)
def isPrime (p : Nat) : Bool := p ≥ 2 && isPrimeAux p p 2
def powModAux : Nat → Nat → Nat → Nat → Nat → Nat
  | 0, _, _, _, r => r
  | fuel+1, b, e, m, r => if e == 0 then r else powModAux fuel (b * b % m) (e / 2) m (if e % 2 == 1 then r * b % m else r)
def powMod (b e m : Nat) : Nat := powModAux 64 (b % m) e m 1
def oddPartAux : Nat → Nat → Nat → Nat × Nat
  | 0, s, d => (s, d)
  | fuel+1, s, d => if d % 2 == 0 then oddPartAux fuel (s + 1) (d / 2) else (s, d)
-- 0 together, 1 not back, 2 separated and re-attached
def walk : Nat → Nat → Nat → Nat
  | 0, _, _ => 1
  | fuel+1, x, n => if x == n - 1 then 0 else (if x * x % n == 1 then 2 else walk fuel (x * x % n) n)
def journey (a n : Nat) : Nat :=
  let sd := oddPartAux 64 0 (n - 1)
  let x := powMod a sd.2 n
  if x == 1 then 0 else walk sd.1 x n
def bases : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
def kinds (n : Nat) : List Nat := (bases.filter (fun a => a % n != 0)).map (fun a => journey a n)
def odds : List Nat := (List.range 2000).map (fun k => 2 * k + 3)
theorem at_primes_together_at_all_bases :
    (odds.filter isPrime).all (fun n => (kinds n).all (· == 0)) = true := by decide +kernel
theorem crossings_separated_and_re_attached_at_a_base :
    ((odds.filter (fun n => !isPrime n)).filter (fun n => (kinds n).contains 2)).length = 97 := by decide +kernel
theorem crossings_not_back_at_all_failing_bases :
    ((odds.filter (fun n => !isPrime n)).filter (fun n => !(kinds n).contains 2 && (kinds n).contains 1)).length = 1353 := by decide +kernel
theorem crossings_together_at_all_bases :
    ((odds.filter (fun n => !isPrime n)).filter (fun n => (kinds n).all (· == 0))).length = 0 := by decide +kernel
#print axioms at_primes_together_at_all_bases
#print axioms crossings_separated_and_re_attached_at_a_base
#print axioms crossings_not_back_at_all_failing_bases
#print axioms crossings_together_at_all_bases
