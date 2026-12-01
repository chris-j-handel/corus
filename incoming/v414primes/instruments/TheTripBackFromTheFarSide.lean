/-!
# The trip back from the far side

Three locations are given: two primes `p` and `q`, both crossed at a pair, and `0`.

*Out.* The product `p * q`, the far side, is crossed at twin crossings: the point
`(a*c - b*d, a*d + b*c)` and the mirror point `(a*c + b*d, a*d - b*c)`. The twin crossings are
the between.

*Back.* The twin crossings, multiplied across, hand over two between numbers, `2*c*d*p` and
`2*a*b*q`. Euclid's walk from the far side along the one arrives at `p`, and along the other at
`q`: certain, in at most `2*k + 1` steps for a far side below `2^k`.

With the twin crossings in hand the trip back is certain. From the far side alone, finding the
twin crossings is the factoring problem itself, and nothing here finds them.

Core Lean 4 alone, no library; `#print axioms` shows no `Classical.choice`.
-/

/-- A prime: past 1, and no number before it, past 1, arrives at it. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-! ## Out: the twin crossings of the far side -/

/-- The square-sum of a point. -/
def squareSum (z : Int × Int) : Int := z.1 * z.1 + z.2 * z.2

/-- The far side's crossing by the point: `(a*c - b*d, a*d + b*c)`. -/
def twinOne (a b c d : Int) : Int × Int := (a * c - b * d, a * d + b * c)

/-- The far side's crossing by the mirror point: `(a*c + b*d, a*d - b*c)`. -/
def twinOther (a b c d : Int) : Int × Int := (a * c + b * d, a * d - b * c)

/-- The twin crossings multiplied across, toward `p`. -/
def across (u v : Int × Int) : Int := u.1 * v.2 + u.2 * v.1

/-- The twin crossings multiplied across, toward `q`. -/
def acrossBack (u v : Int × Int) : Int := u.2 * v.1 - u.1 * v.2

/-- **The far side crossed by the point.** -/
theorem the_far_side_crossed_by_the_point (a b c d : Int) :
    (a * c - b * d) * (a * c - b * d) + (a * d + b * c) * (a * d + b * c) =
      (a * a + b * b) * (c * c + d * d) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
  ac_nf
  omega

/-- **The far side crossed by the mirror point.** -/
theorem the_far_side_crossed_by_the_mirror_point (a b c d : Int) :
    (a * c + b * d) * (a * c + b * d) + (a * d - b * c) * (a * d - b * c) =
      (a * a + b * b) * (c * c + d * d) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
  ac_nf
  omega

/-- **The between toward `p`**: the twin crossings multiplied across, the one way. -/
theorem the_between_toward_p (a b c d : Int) :
    (a * c - b * d) * (a * d - b * c) + (a * d + b * c) * (a * c + b * d) =
      2 * (c * d) * (a * a + b * b) := by
  simp only [Int.two_mul, Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
  ac_nf
  omega

/-- **The between toward `q`**: the twin crossings multiplied across, the other way. -/
theorem the_between_toward_q (a b c d : Int) :
    (a * d + b * c) * (a * c + b * d) - (a * c - b * d) * (a * d - b * c) =
      2 * (a * b) * (c * c + d * d) := by
  simp only [Int.two_mul, Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg]
  ac_nf
  omega

/-! ## Back: Euclid's walk from the far side -/

/-- **The walk back**, its fuel ahead of its pair: the pair `(x, y)` steps to `(y, x % y)`, and the
walk arrives at `(x, 0)`. -/
def walkBack : Nat → Nat → Nat → Nat × Nat
  | 0, x, y => (x, y)
  | f + 1, x, y => if y = 0 then (x, 0) else walkBack f y (x % y)

/-- **The steps of the walk back**, one by one up to its arrival. -/
def stepsBack : Nat → Nat → Nat → Nat
  | 0, _, _ => 0
  | f + 1, x, y => if y = 0 then 0 else stepsBack f y (x % y) + 1

/-- **The turns of the walk back**: the quotients `x / y`, one at a step. In the field's account
(Series, *The modular surface and continued fractions*, 1985), these quotients are how many
times in a row the hyperbolic geodesic coming down to the point `x / y` turns one way, then the
other, across the Farey triangles; that account is the field's and is not decided here. -/
def turnsBack : Nat → Nat → Nat → List Nat
  | 0, _, _ => []
  | f + 1, x, y => if y = 0 then [] else (x / y) :: turnsBack f y (x % y)

theorem walkBack_at_zero (f x : Nat) : walkBack (f + 1) x 0 = (x, 0) := rfl

theorem walkBack_a_step (f x y : Nat) (hy : ¬ y = 0) :
    walkBack (f + 1) x y = walkBack f y (x % y) := by
  simp only [walkBack, hy, ↓reduceIte]

/-- **Twice the remainder is below the far number**: past `y`, the remainder of `x` is below the
middle of `x`. -/
theorem twice_the_remainder_is_below (x y : Nat) (hy : 0 < y) (hyx : y ≤ x) :
    2 * (x % y) < x := by
  have h1 : x % y < y := Nat.mod_lt x hy
  have h2 : x % y = (x - y) % y := Nat.mod_eq_sub_mod hyx
  have h3 : (x - y) % y ≤ x - y := Nat.mod_le (x - y) y
  generalize x % y = r at h1 h2 ⊢
  generalize (x - y) % y = s at h2 h3
  omega

/-- **The walk back arrives**: from a far side below `2^k`, Euclid's walk arrives at the pair
`(gcd x y, 0)` in at most `2*k + 1` steps. -/
theorem the_walk_back_arrives (k : Nat) :
    ∀ x y, y ≤ x → x < 2 ^ k → walkBack (2 * k + 1) x y = (Nat.gcd x y, 0) := by
  induction k with
  | zero =>
    intro x y hyx hx
    rw [Nat.pow_zero] at hx
    have hx0 : x = 0 := by omega
    have hy0 : y = 0 := by omega
    subst hx0
    subst hy0
    decide
  | succ k ih =>
    intro x y hyx hx
    have e1 : 2 * (k + 1) + 1 = 2 * k + 1 + 1 + 1 := by omega
    rw [e1]
    by_cases hy : y = 0
    · subst hy
      rw [walkBack_at_zero, Nat.gcd_zero_right]
    · rw [walkBack_a_step _ _ _ hy]
      have g1 : Nat.gcd x y = Nat.gcd y (x % y) := by
        rw [Nat.gcd_comm x y, Nat.gcd_rec y x, Nat.gcd_comm]
      rw [g1]
      by_cases hr : x % y = 0
      · rw [hr, walkBack_at_zero, Nat.gcd_zero_right]
      · rw [walkBack_a_step _ _ _ hr]
        have g2 : Nat.gcd y (x % y) = Nat.gcd (x % y) (y % (x % y)) := by
          rw [Nat.gcd_comm y (x % y), Nat.gcd_rec (x % y) y, Nat.gcd_comm]
        rw [g2]
        apply ih
        · exact Nat.le_of_lt (Nat.mod_lt y (Nat.pos_of_ne_zero hr))
        · have h := twice_the_remainder_is_below x y (Nat.pos_of_ne_zero hy) hyx
          have hp : 2 ^ (k + 1) = 2 ^ k * 2 := Nat.pow_succ 2 k
          generalize 2 ^ (k + 1) = T at hx hp
          generalize 2 ^ k = t at hp ⊢
          generalize x % y = r at h ⊢
          omega

/-! ## The between hands back the two primes -/

/-- **Twice a crossing's product is below its square-sum**, at two different numbers. -/
theorem twice_the_product_below (c m : Nat) (hm : 0 < m) :
    2 * (c * (c + m)) < c * c + (c + m) * (c + m) := by
  have e : c * c + (c + m) * (c + m) = 2 * (c * (c + m)) + m * m := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.two_mul]
    have := Nat.mul_comm m c
    omega
  have := Nat.mul_pos hm hm
  omega

theorem twice_the_product_below' (c d : Nat) (h : c < d) : 2 * (c * d) < c * c + d * d := by
  have h' := twice_the_product_below c (d - c) (by omega)
  have hd : c + (d - c) = d := by omega
  rw [hd] at h'
  exact h'

/-- **A prime and a number below it, past 0, have 1 as greatest common divisor.** -/
theorem gcd_of_a_prime_and_a_number_below_it (q m : Nat) (hq : Prime q) (h0 : 0 < m)
    (hm : m < q) : Nat.gcd q m = 1 := by
  have hg1 : Nat.gcd q m ∣ m := Nat.gcd_dvd_right q m
  have hg2 : Nat.gcd q m ∣ q := Nat.gcd_dvd_left q m
  have hle : Nat.gcd q m ≤ m := Nat.le_of_dvd h0 hg1
  have hpos : 0 < Nat.gcd q m := Nat.gcd_pos_of_pos_left m (by have := hq.1; omega)
  have hmod : q % Nat.gcd q m = 0 := Nat.mod_eq_zero_of_dvd hg2
  by_cases h2 : 2 ≤ Nat.gcd q m
  · exact absurd hmod (hq.2 _ h2 (by omega))
  · omega

/-- **The between hands back `p`**: the far side and the between number toward `p` have `p` as
greatest common divisor. -/
theorem the_between_hands_back_p (p q c d : Nat) (hq : Prime q) (hc : 0 < c) (hcd : c < d)
    (h2 : c * c + d * d = q) : Nat.gcd (p * q) (2 * (c * d) * p) = p := by
  have hlt : 2 * (c * d) < q := by rw [← h2]; exact twice_the_product_below' c d hcd
  have hpos : 0 < 2 * (c * d) := by
    have := Nat.mul_pos hc (show 0 < d by omega)
    omega
  rw [Nat.mul_comm (2 * (c * d)) p, Nat.gcd_mul_left,
    gcd_of_a_prime_and_a_number_below_it q _ hq hpos hlt, Nat.mul_one]

/-- **The between hands back `q`**: the far side and the between number toward `q` have `q` as
greatest common divisor. -/
theorem the_between_hands_back_q (p q a b : Nat) (hp : Prime p) (ha : 0 < a) (hab : a < b)
    (h1 : a * a + b * b = p) : Nat.gcd (p * q) (2 * (a * b) * q) = q := by
  have hlt : 2 * (a * b) < p := by rw [← h1]; exact twice_the_product_below' a b hab
  have hpos : 0 < 2 * (a * b) := by
    have := Nat.mul_pos ha (show 0 < b by omega)
    omega
  rw [Nat.mul_comm p q, Nat.mul_comm (2 * (a * b)) q, Nat.gcd_mul_left,
    gcd_of_a_prime_and_a_number_below_it p _ hp hpos hlt, Nat.mul_one]

/-! ## The trip back -/

/-- **The trip back from the far side.** Two primes crossed at pairs, and 0: the walk back from the
far side `p * q` along the between number toward `p` arrives at `p`, and along the between number
toward `q` it arrives at `q`, both in at most `2*k + 1` steps for a far side below `2^k`. -/
theorem the_trip_back_from_the_far_side (p q a b c d k : Nat) (hp : Prime p) (hq : Prime q)
    (ha : 0 < a) (hab : a < b) (h1 : a * a + b * b = p)
    (hc : 0 < c) (hcd : c < d) (h2 : c * c + d * d = q)
    (hk : p * q < 2 ^ k) :
    walkBack (2 * k + 1) (p * q) (2 * (c * d) * p) = (p, 0) ∧
      walkBack (2 * k + 1) (p * q) (2 * (a * b) * q) = (q, 0) := by
  have hlt1 : 2 * (c * d) < q := by rw [← h2]; exact twice_the_product_below' c d hcd
  have hlt2 : 2 * (a * b) < p := by rw [← h1]; exact twice_the_product_below' a b hab
  have hle1 : 2 * (c * d) * p ≤ p * q := by
    have := Nat.mul_le_mul_right p (Nat.le_of_lt hlt1)
    rw [Nat.mul_comm q p] at this
    exact this
  have hle2 : 2 * (a * b) * q ≤ p * q := Nat.mul_le_mul_right q (Nat.le_of_lt hlt2)
  refine ⟨?_, ?_⟩
  · rw [the_walk_back_arrives k _ _ hle1 hk, the_between_hands_back_p p q c d hq hc hcd h2]
  · rw [the_walk_back_arrives k _ _ hle2 hk, the_between_hands_back_q p q a b hp ha hab h1]

/-- **The trip back from the twin crossings.** Whoever has the far side and its twin crossings in hand
multiplies the twin crossings across and walks back: both twin crossings cross the far side, the
between numbers are the natural numbers `2*c*d*p` and `2*a*b*q`, and the walk arrives at `p` and
at `q`. -/
theorem the_trip_back_from_the_twin_crossings (p q a b c d k : Nat) (hp : Prime p) (hq : Prime q)
    (ha : 0 < a) (hab : a < b) (h1 : a * a + b * b = p)
    (hc : 0 < c) (hcd : c < d) (h2 : c * c + d * d = q)
    (hk : p * q < 2 ^ k) :
    squareSum (twinOne a b c d) = ((p * q : Nat) : Int) ∧
      squareSum (twinOther a b c d) = ((p * q : Nat) : Int) ∧
      across (twinOne a b c d) (twinOther a b c d) = ((2 * (c * d) * p : Nat) : Int) ∧
      acrossBack (twinOne a b c d) (twinOther a b c d) = ((2 * (a * b) * q : Nat) : Int) ∧
      walkBack (2 * k + 1) (p * q) (2 * (c * d) * p) = (p, 0) ∧
      walkBack (2 * k + 1) (p * q) (2 * (a * b) * q) = (q, 0) := by
  have hw := the_trip_back_from_the_far_side p q a b c d k hp hq ha hab h1 hc hcd h2 hk
  refine ⟨?_, ?_, ?_, ?_, hw.1, hw.2⟩
  · simp only [squareSum, twinOne]
    rw [the_far_side_crossed_by_the_point, ← h1, ← h2]
    simp only [Int.natCast_mul, Int.natCast_add]
  · simp only [squareSum, twinOther]
    rw [the_far_side_crossed_by_the_mirror_point, ← h1, ← h2]
    simp only [Int.natCast_mul, Int.natCast_add]
  · simp only [across, twinOne, twinOther]
    rw [the_between_toward_p, ← h1]
    simp only [Int.natCast_mul, Int.natCast_add]
    try rfl
  · simp only [acrossBack, twinOne, twinOther]
    rw [the_between_toward_q, ← h2]
    simp only [Int.natCast_mul, Int.natCast_add]
    try rfl

/-! ## The trip back at 65 and at sixty digits -/

/-- **At 65**: 5 crossed at (1, 2), 13 at (2, 3), and 0. Out: 65 is crossed at the twin crossings
(-4, 7) and (8, -1). Back: the between numbers are 60 and 52, and the walk arrives at 5 and at 13,
in 2 steps both. -/
theorem the_trip_back_at_sixty_five :
    twinOne 1 2 2 3 = (-4, 7) ∧ twinOther 1 2 2 3 = (8, -1) ∧
      across (twinOne 1 2 2 3) (twinOther 1 2 2 3) = 60 ∧
      acrossBack (twinOne 1 2 2 3) (twinOther 1 2 2 3) = 52 ∧
      walkBack 15 65 60 = (5, 0) ∧ walkBack 15 65 52 = (13, 0) ∧
      stepsBack 15 65 60 = 2 ∧ stepsBack 15 65 52 = 2 ∧
      turnsBack 15 65 60 = [1, 12] ∧ turnsBack 15 65 52 = [1, 4] := by
  decide +kernel

/-- **At 65, by the theorem at all primes.** -/
theorem the_trip_back_at_sixty_five_by_the_theorem :
    walkBack (2 * 7 + 1) (5 * 13) (2 * (2 * 3) * 5) = (5, 0) ∧
      walkBack (2 * 7 + 1) (5 * 13) (2 * (1 * 2) * 13) = (13, 0) :=
  the_trip_back_from_the_far_side 5 13 1 2 2 3 7 (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide)

/-- A thirty-digit number at one by four, a Miller-Rabin probable prime, crossed at
(`aFar`, `bFar`). -/
def pFar : Nat := 300000000000000000000000000017
/-- A thirty-digit number at one by four, a Miller-Rabin probable prime, crossed at
(`cFar`, `dFar`). -/
def qFar : Nat := 700000000000000000000000000033
def aFar : Nat := 348833843866391
def bFar : Nat := 422273548038944
def cFar : Nat := 546417337468777
def dFar : Nat := 633583533019548

/-- **At sixty digits.** Out: the far side `pFar * qFar`, sixty digits and below `2^198`, is
crossed at both twin crossings. Back: the between numbers are `2*c*d*p` and `2*a*b*q`; the walk
arrives at `pFar` in 59 steps and at `qFar` in 61 steps, below the given 397. -/
theorem the_trip_back_at_sixty_digits :
    pFar % 4 = 1 ∧ qFar % 4 = 1 ∧
      aFar * aFar + bFar * bFar = pFar ∧ cFar * cFar + dFar * dFar = qFar ∧
      pFar * qFar < 2 ^ 198 ∧
      squareSum (twinOne aFar bFar cFar dFar) = ((pFar * qFar : Nat) : Int) ∧
      squareSum (twinOther aFar bFar cFar dFar) = ((pFar * qFar : Nat) : Int) ∧
      across (twinOne aFar bFar cFar dFar) (twinOther aFar bFar cFar dFar) =
        ((2 * (cFar * dFar) * pFar : Nat) : Int) ∧
      acrossBack (twinOne aFar bFar cFar dFar) (twinOther aFar bFar cFar dFar) =
        ((2 * (aFar * bFar) * qFar : Nat) : Int) ∧
      walkBack 397 (pFar * qFar) (2 * (cFar * dFar) * pFar) = (pFar, 0) ∧
      walkBack 397 (pFar * qFar) (2 * (aFar * bFar) * qFar) = (qFar, 0) ∧
      stepsBack 397 (pFar * qFar) (2 * (cFar * dFar) * pFar) = 59 ∧
      stepsBack 397 (pFar * qFar) (2 * (aFar * bFar) * qFar) = 61 := by
  decide +kernel

/-- **The turns of the walk back at sixty digits**: 59 turns toward `pFar`, added 411, and 61
toward `qFar`, added 321, given here one by one. -/
theorem the_turns_of_the_walk_back_at_sixty_digits :
    turnsBack 397 (pFar * qFar) (2 * (cFar * dFar) * pFar) =
      [1, 91, 7, 1, 2, 6, 1, 2, 2, 2, 2, 1, 2, 1, 1, 1, 28, 6, 1, 2, 1, 18, 4, 10, 3, 2, 1, 1, 1, 1,
        11, 1, 62, 3, 21, 5, 1, 3, 5, 2, 6, 1, 1, 3, 1, 24, 3, 1, 1, 39, 1, 2, 3, 1, 1, 3, 1, 1, 2] ∧
      turnsBack 397 (pFar * qFar) (2 * (aFar * bFar) * qFar) =
      [1, 54, 1, 1, 1, 1, 1, 10, 1, 7, 10, 2, 6, 6, 2, 3, 1, 1, 1, 1, 3, 1, 1, 1, 5, 1, 11, 22, 2, 1,
        13, 5, 1, 18, 4, 1, 2, 23, 1, 7, 2, 2, 1, 1, 1, 1, 1, 2, 35, 1, 5, 1, 2, 5, 3, 1, 1, 1, 2, 2,
        17] ∧
      (turnsBack 397 (pFar * qFar) (2 * (cFar * dFar) * pFar)).foldl (· + ·) 0 = 411 ∧
      (turnsBack 397 (pFar * qFar) (2 * (aFar * bFar) * qFar)).foldl (· + ·) 0 = 321 := by
  decide +kernel

#print axioms the_far_side_crossed_by_the_point
#print axioms the_far_side_crossed_by_the_mirror_point
#print axioms the_between_toward_p
#print axioms the_between_toward_q
#print axioms twice_the_remainder_is_below
#print axioms the_walk_back_arrives
#print axioms twice_the_product_below'
#print axioms gcd_of_a_prime_and_a_number_below_it
#print axioms the_between_hands_back_p
#print axioms the_between_hands_back_q
#print axioms the_trip_back_from_the_far_side
#print axioms the_trip_back_from_the_twin_crossings
#print axioms the_trip_back_at_sixty_five
#print axioms the_trip_back_at_sixty_five_by_the_theorem
#print axioms the_trip_back_at_sixty_digits
#print axioms the_turns_of_the_walk_back_at_sixty_digits
