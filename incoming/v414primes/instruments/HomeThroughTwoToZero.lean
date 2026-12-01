/-!
# Home from any prime crossing, through 2 to 0

*Home.* A step home: the larger of a pair less the smaller. From any prime crossing `(a, b)`, the
walk home passes `(1, 1)`, the crossing of 2, and arrives at `(0, 1)`, at 0: at all primes crossed
at a pair. Two primes' walks home converge into one at `(1, 1)`, and on into 0. In the field's
words the step is a step to a parent in the Calkin-Wilf tree, rooted at 1 (Calkin and Wilf, 2000):
all positive fractions are in it, once apiece.

*Out to the crossing at the middle, and folding home.* Euclid's walk from `p` and a square root of
-1 below the middle of `p`: its turns are the same forward and backward, and at the middle of its
turns it is at `p`'s crossing. The walk goes out to the crossing at the middle, and its turns after
the middle are the turns before it, turned back: gone through at the kernel at all primes with remainder 1 by 4 below 1000; at all
primes, the field's: Hermite and Serret, 1848; Smith, 1855, by palindromic continuants.

Core Lean 4 alone, no library; `#print axioms` shows no `Classical.choice`.
-/

/-- A prime: past 1, and no number before it, past 1, arrives at it. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-! ## Home: the larger less the smaller -/

/-- **The walk home**, its fuel ahead of its pair: the larger of the pair less the smaller, a step
at a time, stopping at a pair with a 0. -/
def home : Nat → Nat → Nat → Nat × Nat
  | 0, x, y => (x, y)
  | f + 1, x, y =>
    if x = 0 ∨ y = 0 then (x, y) else if x < y then home f x (y - x) else home f (x - y) y

/-- **Whether the walk home passes `(1, 1)`**, the crossing of 2. -/
def passesTwo : Nat → Nat → Nat → Bool
  | 0, x, y => decide (x = 1 ∧ y = 1)
  | f + 1, x, y =>
    if x = 1 ∧ y = 1 then true
    else if x = 0 ∨ y = 0 then false
    else if x < y then passesTwo f x (y - x) else passesTwo f (x - y) y

/-- **The path home**, the pairs it passes, one by one. -/
def pathHome : Nat → Nat → Nat → List (Nat × Nat)
  | 0, x, y => [(x, y)]
  | f + 1, x, y =>
    if x = 0 ∨ y = 0 then [(x, y)]
    else (x, y) :: (if x < y then pathHome f x (y - x) else pathHome f (x - y) y)

theorem home_from_zero (f y : Nat) : home f 0 y = (0, y) := by
  cases f with
  | zero => rfl
  | succ f =>
    simp only [home]
    rw [if_pos (Or.inl trivial)]

/-- **The walk home arrives** at `(0, gcd x y)`, in at most `x + y - 1` steps. -/
theorem home_arrives (f : Nat) : ∀ x y, 0 < x → 0 < y → x + y ≤ f + 1 →
    home f x y = (0, Nat.gcd x y) := by
  induction f with
  | zero =>
    intro x y hx hy h
    exact absurd h (by omega)
  | succ f ih =>
    intro x y hx hy h
    have h0 : ¬ (x = 0 ∨ y = 0) := fun e => e.elim (fun e => by omega) (fun e => by omega)
    simp only [home]
    rw [if_neg h0]
    by_cases hlt : x < y
    · rw [if_pos hlt, ih x (y - x) hx (by omega) (by omega),
        Nat.gcd_sub_self_right (Nat.le_of_lt hlt)]
    · rw [if_neg hlt]
      by_cases heq : x = y
      · subst heq
        rw [Nat.sub_self, home_from_zero, Nat.gcd_self]
      · rw [ih (x - y) y (by omega) hy (by omega), Nat.gcd_sub_self_left (by omega)]

/-- **At a pair with greatest common divisor 1, the walk home passes `(1, 1)`.** -/
theorem passes_two_at_gcd_one (f : Nat) : ∀ x y, 0 < x → 0 < y → x + y ≤ f + 1 →
    Nat.gcd x y = 1 → passesTwo f x y = true := by
  induction f with
  | zero =>
    intro x y hx hy h
    exact absurd h (by omega)
  | succ f ih =>
    intro x y hx hy h hg
    simp only [passesTwo]
    by_cases h11 : x = 1 ∧ y = 1
    · rw [if_pos h11]
    · have h0 : ¬ (x = 0 ∨ y = 0) := fun e => e.elim (fun e => by omega) (fun e => by omega)
      rw [if_neg h11, if_neg h0]
      by_cases hlt : x < y
      · rw [if_pos hlt]
        apply ih x (y - x) hx (by omega) (by omega)
        rw [Nat.gcd_sub_self_right (Nat.le_of_lt hlt)]
        exact hg
      · rw [if_neg hlt]
        by_cases heq : x = y
        · subst heq
          rw [Nat.gcd_self] at hg
          exact absurd ⟨hg, hg⟩ h11
        · apply ih (x - y) y (by omega) hy (by omega)
          rw [Nat.gcd_sub_self_left (by omega)]
          exact hg

/-- **A prime crossing has greatest common divisor 1**: a number arriving at both arrives at the
prime, and it is below the prime. -/
theorem a_prime_crossing_has_gcd_one (p a b : Nat) (hp : Prime p) (ha : 0 < a) (hab : a < b)
    (h : a * a + b * b = p) : Nat.gcd a b = 1 := by
  have g1 : Nat.gcd a b ∣ a := Nat.gcd_dvd_left a b
  have g2 : Nat.gcd a b ∣ b := Nat.gcd_dvd_right a b
  have gp : Nat.gcd a b ∣ p := by
    rw [← h]
    exact Nat.dvd_add (Nat.dvd_mul_right_of_dvd g1 a) (Nat.dvd_mul_right_of_dvd g2 b)
  have hpos : 0 < Nat.gcd a b := Nat.gcd_pos_of_pos_left b ha
  have hle : Nat.gcd a b ≤ a := Nat.le_of_dvd ha g1
  have hap : a < p := by
    have h1 : a ≤ a * a := Nat.le_mul_self a
    have h2 : 0 < b * b := Nat.mul_pos (by omega) (by omega)
    omega
  have hmod : p % Nat.gcd a b = 0 := Nat.mod_eq_zero_of_dvd gp
  by_cases h2 : 2 ≤ Nat.gcd a b
  · exact absurd hmod (hp.2 _ h2 (by omega))
  · omega

/-- **From any prime crossing, home through 2 to 0.** At all primes crossed at a pair `0 < a < b`,
the walk home, the larger less the smaller, passes `(1, 1)`, the crossing of 2, and arrives at
`(0, 1)`, at 0. -/
theorem from_any_prime_crossing_home_through_two_to_zero (p a b : Nat) (hp : Prime p)
    (ha : 0 < a) (hab : a < b) (h : a * a + b * b = p) :
    passesTwo (a + b) a b = true ∧ home (a + b) a b = (0, 1) := by
  have hg := a_prime_crossing_has_gcd_one p a b hp ha hab h
  refine ⟨passes_two_at_gcd_one (a + b) a b ha (by omega) (by omega) hg, ?_⟩
  rw [home_arrives (a + b) a b ha (by omega) (by omega), hg]

/-- **Two primes converge into one, and on into 2 and 0.** Two primes crossed at pairs: both walks
home pass `(1, 1)`, the crossing of 2, and both arrive at `(0, 1)`. -/
theorem two_primes_converge_into_two_and_zero (p q a b c d : Nat) (hp : Prime p) (hq : Prime q)
    (ha : 0 < a) (hab : a < b) (h1 : a * a + b * b = p)
    (hc : 0 < c) (hcd : c < d) (h2 : c * c + d * d = q) :
    passesTwo (a + b) a b = true ∧ passesTwo (c + d) c d = true ∧
      home (a + b) a b = (0, 1) ∧ home (c + d) c d = (0, 1) := by
  have e1 := from_any_prime_crossing_home_through_two_to_zero p a b hp ha hab h1
  have e2 := from_any_prime_crossing_home_through_two_to_zero q c d hq hc hcd h2
  exact ⟨e1.1, e2.1, e1.2, e2.2⟩

/-- **At 5, 13, 41 and 65's twin crossings, the paths home**, pair by pair. -/
theorem the_paths_home_at_five_thirteen_forty_one :
    pathHome 3 1 2 = [(1, 2), (1, 1), (0, 1)] ∧
      pathHome 5 2 3 = [(2, 3), (2, 1), (1, 1), (0, 1)] ∧
      pathHome 9 4 5 = [(4, 5), (4, 1), (3, 1), (2, 1), (1, 1), (0, 1)] ∧
      pathHome 11 4 7 = [(4, 7), (4, 3), (1, 3), (1, 2), (1, 1), (0, 1)] ∧
      pathHome 9 1 8 = [(1, 8), (1, 7), (1, 6), (1, 5), (1, 4), (1, 3), (1, 2), (1, 1), (0, 1)] := by
  decide +kernel

/-- The crossing of a thirty-digit prime at remainder 1 by 4, by a Miller-Rabin test, from the
trip back from the far side. -/
def aFar : Nat := 348833843866391
def bFar : Nat := 422273548038944
/-- The other prime's crossing. -/
def cFar : Nat := 546417337468777
def dFar : Nat := 633583533019548

/-- **At the far side's two primes, the walks home converge into one at `(2, 1)`, and on into 2
and 0**: 1,078 steps from the one crossing and 138 from the other; from step 1,076 and step 136
the two paths are one path, `(2, 1)`, `(1, 1)`, `(0, 1)`. -/
theorem the_far_side_s_two_primes_converge_into_one :
    passesTwo (aFar + bFar) aFar bFar = true ∧ passesTwo (cFar + dFar) cFar dFar = true ∧
      home (aFar + bFar) aFar bFar = (0, 1) ∧ home (cFar + dFar) cFar dFar = (0, 1) ∧
      (pathHome (aFar + bFar) aFar bFar).length = 1079 ∧
      (pathHome (cFar + dFar) cFar dFar).length = 139 ∧
      (pathHome (aFar + bFar) aFar bFar).drop 1076 = [(2, 1), (1, 1), (0, 1)] ∧
      (pathHome (cFar + dFar) cFar dFar).drop 136 = [(2, 1), (1, 1), (0, 1)] ∧
      (pathHome (aFar + bFar) aFar bFar).getD 1075 (0, 0) ≠
        (pathHome (cFar + dFar) cFar dFar).getD 135 (0, 0) := by
  decide +kernel

/-! ## Out to the crossing at the middle, and folding home -/

/-- A quick check of a prime: no number from `d` on, up to the square root of `n`, arrives at
`n`, gone through, fuel steps at most. -/
def noFactorFrom (n : Nat) : Nat → Nat → Bool
  | _, 0 => true
  | d, fuel + 1 => if n < d * d then true else (n % d != 0) && noFactorFrom n (d + 1) fuel

def primeB (n : Nat) : Bool := decide (2 ≤ n) && noFactorFrom n 2 n

theorem noFactorFrom_of_prime (n : Nat) (hn : Prime n) :
    ∀ fuel d, 2 ≤ d → noFactorFrom n d fuel = true
  | 0, _, _ => rfl
  | fuel + 1, d, hd => by
    unfold noFactorFrom
    if h : n < d * d then
      rw [if_pos h]
    else
      rw [if_neg h]
      have hdn : d < n := by
        have : d * 2 ≤ d * d := Nat.mul_le_mul_left d hd
        omega
      have hmod : n % d ≠ 0 := hn.2 d hd hdn
      rw [Bool.and_eq_true]
      exact ⟨bne_iff_ne.mpr hmod, noFactorFrom_of_prime n hn fuel (d + 1) (by omega)⟩

/-- **At all primes, the quick check says prime.** -/
theorem primeB_of_prime (n : Nat) (h : Prime n) : primeB n = true := by
  unfold primeB
  rw [Bool.and_eq_true]
  exact ⟨decide_eq_true h.1, noFactorFrom_of_prime n h n 2 (Nat.le_refl 2)⟩

/-- A power by squaring, its remainder by `m` made small at a step, fuel ahead. -/
def powMod (m : Nat) : Nat → Nat → Nat → Nat
  | 0, _, _ => 1 % m
  | f + 1, b, e =>
    if e = 0 then 1 % m
    else
      let h := powMod m f (b * b % m) (e / 2)
      if e % 2 = 1 then h * b % m else h

/-- From `c` on, the least `c` whose power `(p - 1) / 4` squares to -1 by `p`, brought below the
middle of `p`. -/
def findRoot (p : Nat) : Nat → Nat → Nat
  | 0, _ => 0
  | f + 1, c =>
    let u := powMod p 64 c ((p - 1) / 4)
    if u * u % p = p - 1 then (if 2 * u < p then u else p - u) else findRoot p f (c + 1)

/-- A square root of -1 by `p`, below the middle of `p`. -/
def rootOfMinusOne (p : Nat) : Nat := findRoot p p 2

/-- The turns of Euclid's walk: the quotients, one at a step. -/
def turnsBack : Nat → Nat → Nat → List Nat
  | 0, _, _ => []
  | f + 1, x, y => if y = 0 then [] else (x / y) :: turnsBack f y (x % y)

/-- The remainders of Euclid's walk, from `x` and `y` down to 0. -/
def remsBack : Nat → Nat → Nat → List Nat
  | 0, x, _ => [x]
  | f + 1, x, y => if y = 0 then [x, 0] else x :: remsBack f y (x % y)

/-- The pair of remainders at the middle of the walk's turns. -/
def atTheMiddle (p u : Nat) : Nat × Nat :=
  ((remsBack (2 * p) p u).getD ((turnsBack (2 * p) p u).length / 2) 0,
   (remsBack (2 * p) p u).getD ((turnsBack (2 * p) p u).length / 2 + 1) 0)

/-- Out to the crossing at the middle, and folding home: the root below the middle squares to -1;
the turns are the same forward and backward, an even number of them; and at their middle the walk
is at a crossing of `p`. -/
def outToTheCrossingAtTheMiddle (p : Nat) : Bool :=
  decide (0 < rootOfMinusOne p ∧ 2 * rootOfMinusOne p < p ∧
    rootOfMinusOne p * rootOfMinusOne p % p = p - 1 ∧
    (turnsBack (2 * p) p (rootOfMinusOne p)).reverse = turnsBack (2 * p) p (rootOfMinusOne p) ∧
    (turnsBack (2 * p) p (rootOfMinusOne p)).length % 2 = 0 ∧
    0 < (atTheMiddle p (rootOfMinusOne p)).2 ∧ (atTheMiddle p (rootOfMinusOne p)).2 < (atTheMiddle p (rootOfMinusOne p)).1 ∧
    (atTheMiddle p (rootOfMinusOne p)).2 * (atTheMiddle p (rootOfMinusOne p)).2 +
      (atTheMiddle p (rootOfMinusOne p)).1 * (atTheMiddle p (rootOfMinusOne p)).1 = p)

theorem out_to_the_crossing_at_the_middle_by_the_quick_check :
    ∀ p, p < 1000 → primeB p = true → p % 4 = 1 → outToTheCrossingAtTheMiddle p = true := by
  decide +kernel

/-- **Out to the crossing at the middle, and folding home**, at all primes with remainder 1 by 4
below 1000: Euclid's walk from `p` and a square root of -1 below the middle of `p` turns the same
forward and backward, and at the middle of its turns it is at `p`'s crossing. -/
theorem out_to_the_crossing_at_the_middle_and_folding_home_below_1000 :
    ∀ p, p < 1000 → Prime p → p % 4 = 1 → outToTheCrossingAtTheMiddle p = true :=
  fun p hp hpr h4 => out_to_the_crossing_at_the_middle_by_the_quick_check p hp (primeB_of_prime p hpr) h4

/-- **At 41**: the root of -1 below the middle is 9; Euclid's walk from 41 and 9 passes 41, 9, 5,
4, 1, 0 with turns 4, 1, 1, 4; after two turns it is at `(5, 4)`, 41's crossing, and the two turns
after it are the two before it turned back. -/
theorem out_to_the_crossing_at_the_middle_at_forty_one :
    rootOfMinusOne 41 = 9 ∧ remsBack 82 41 9 = [41, 9, 5, 4, 1, 0] ∧
      turnsBack 82 41 9 = [4, 1, 1, 4] ∧ atTheMiddle 41 9 = (5, 4) ∧ 4 * 4 + 5 * 5 = 41 := by
  decide +kernel

#print axioms home_arrives
#print axioms passes_two_at_gcd_one
#print axioms a_prime_crossing_has_gcd_one
#print axioms from_any_prime_crossing_home_through_two_to_zero
#print axioms two_primes_converge_into_two_and_zero
#print axioms the_paths_home_at_five_thirteen_forty_one
#print axioms the_far_side_s_two_primes_converge_into_one
#print axioms primeB_of_prime
#print axioms out_to_the_crossing_at_the_middle_by_the_quick_check
#print axioms out_to_the_crossing_at_the_middle_and_folding_home_below_1000
#print axioms out_to_the_crossing_at_the_middle_at_forty_one
