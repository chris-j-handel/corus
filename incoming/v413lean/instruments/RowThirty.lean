/-
Row 30, between a number and its double, a me-parity: its sentences 7 and 11, the old wording and the mend,
each checked by Lean's kernel, with no library.
M is the middle number of the 2n-th row. A me-parity p is in M as often as it crosses the selves to 2n,
by p, by p by p and on, less twice its crossings of the selves to n (row 30's sentence 4).
Sentence 11 is set in whole numbers, its exponents rounded up: the side of 2n and two-thirds of n.
-/

def isPrimeAux : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | fuel+1, p, i => if i * i > p then true else if p % i == 0 then false else isPrimeAux fuel p (i + 1)

def isPrime (p : Nat) : Bool := p ≥ 2 && isPrimeAux p p 2

def inMAux : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, _ => 0
  | fuel+1, p, q, n => if q ≤ 2 * n then (2 * n) / q - 2 * (n / q) + inMAux fuel p (q * p) n else 0

/-- How often the me-parity p is in M, the middle number of the 2n-th row. -/
def inM (p n : Nat) : Nat := inMAux (2 * n + 1) p p n

/-- Sentence 7 to N: a me-parity past the span's start and to n is in M at none. -/
def sentence7 (past : Nat → Nat → Bool) (N : Nat) : Bool :=
  (List.range (N + 1)).all fun n => n < 3 ||
    (List.range (n + 1)).all fun p => !(past p n && isPrime p) || inM p n == 0

def pastTwoThirdsOfN (p n : Nat) : Bool := 3 * p > 2 * n        -- the mend
def pastTwoThirdsOf2N (p n : Nat) : Bool := 3 * p > 4 * n       -- the old wording

def sideUpAux : Nat → Nat → Nat → Nat
  | 0, _, r => r
  | fuel+1, m, r => if r * r ≥ m then r else sideUpAux fuel m (r + 1)

def sideUp (m : Nat) : Nat := sideUpAux (m + 1) m 0

/-- Sentence 11 at n, mended: 4 to the n over 2n + 1 is past M's bound, 2n to the side of 2n by 4 to two-thirds of n. -/
def sentence11 (n : Nat) : Bool := (2 * n + 1) * (2 * n) ^ sideUp (2 * n) * 4 ^ ((2 * n + 2) / 3) < 4 ^ n

/-- Sentence 11 at n, as worded: the bound by 4 to two-thirds of 2n. -/
def sentence11old (n : Nat) : Bool := (2 * n + 1) * (2 * n) ^ sideUp (2 * n) * 4 ^ ((4 * n + 2) / 3) < 4 ^ n

theorem s7_mended : sentence7 pastTwoThirdsOfN 120 = true := by decide +kernel
theorem s7_old    : sentence7 pastTwoThirdsOf2N 120 = true := by decide +kernel
theorem s11_mended : ((List.range 1506).map (· + 495)).all sentence11 = true := by decide +kernel

#print axioms s11_mended
