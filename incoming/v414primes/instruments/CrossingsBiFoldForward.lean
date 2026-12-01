/-
Crossings bi-fold forward: at a next prime with remainder 1 by 4, a crossing becomes two, by the
next prime's point or by its mirror point; the crossings double, prime by prime, into the next.
v414primes, 1 December 2026. Lean 4.33.1, no library.   lean CrossingsBiFoldForward.lean

At a partner's word of 1 December, 12:21: the most fascinating thing to show of bi-folding prime
crossings forward, aiming into next universes. A crossing of p is a point (a, b) with a * a + b * b
= p, and its mirror point (a, -b): two spirals turning other ways, the report's 10.21 to 10.23. Two
points' product turns and stretches one by the other, 10.11, and its square-sum is the square-sums
multiplied. Forward, a crossing of p times the next prime q's point, or times q's mirror point, is a
crossing of p * q: two of them, and two different pairs. Prime by prime, the crossings double: 1, 2,
4, 8, 16 and 32 at 5, 65, 1,105, 32,045, 1,185,665 and 48,612,265. At the same prime, the fold is
a right triangle with whole sides and the prime itself, turned nowhere: a crossing turned by itself
is (b × b − a × a, 2 × a × b), its square-sum p × p.

The field's prior: Jacobi, 1829, finds how many crossings all numbers have, by their divisors. Names here
are same-existing names with no authority over the all or none at all rigorizing: the theorems are
of the numbers, whatever their names. No theorem here rests on Classical.choice.
-/

/-- A prime, as at `ThePrimesAreTheBetweens.lean`. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-! ## 1. Forward, the product of two crossings, and with the mirror point -/

/-- A point, as at `RightSpiralingPrimeCrossings.lean`: two numbers. -/
abbrev Point := Int × Int

/-- The mirror point: (a, b) to (a, -b). -/
def mirror (z : Point) : Point := (z.1, -z.2)

/-- A point's square-sum: a * a + b * b. -/
def squareSum (z : Point) : Int := z.1 * z.1 + z.2 * z.2

/-- Two points' product, the one turning and stretching the other: (a, b) and (c, d) give
(ac - bd, ad + bc). -/
def product (z w : Point) : Point := (z.1 * w.1 - z.2 * w.2, z.1 * w.2 + z.2 * w.1)

/-- **Forward, a product's square-sum is the square-sums multiplied.** -/
theorem the_product_multiplies_the_square_sums (z w : Point) :
    squareSum (product z w) = squareSum z * squareSum w := by
  obtain ⟨a, b⟩ := z
  obtain ⟨c, d⟩ := w
  show (a * c - b * d) * (a * c - b * d) + (a * d + b * c) * (a * d + b * c) =
    (a * a + b * b) * (c * c + d * d)
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
  ac_nf
  omega

/-- **The mirror point and its point have one square-sum.** -/
theorem the_mirror_keeps_the_square_sum (w : Point) : squareSum (mirror w) = squareSum w := by
  show w.1 * w.1 + (-w.2) * (-w.2) = w.1 * w.1 + w.2 * w.2
  rw [Int.neg_mul_neg]

/-- **Forward with the mirror point too: the same square-sum, the square-sums multiplied.** -/
theorem the_product_with_the_mirror_too (z w : Point) :
    squareSum (product z (mirror w)) = squareSum z * squareSum w := by
  rw [the_product_multiplies_the_square_sums, the_mirror_keeps_the_square_sum]

/-! ## 2. The two forward crossings, as pairs, at all crossings 0 < a < b and 0 < c < d -/

theorem two_eq (k : Nat) : 2 * k = k + k := by omega

/-- One forward crossing, by the point: (bd - ac, ad + bc), its square-sum the two
square-sums multiplied. With a < b and c < d, ac is below bd. -/
theorem the_forward_crossing_by_the_point (a b c d : Nat) (hab : a < b) (hcd : c < d) :
    a * c < b * d ∧
    (b * d - a * c) * (b * d - a * c) + (a * d + b * c) * (a * d + b * c) =
      (a * a + b * b) * (c * c + d * d) := by
  have hlt : a * c < b * d := by
    rcases Nat.eq_zero_or_pos c with h0 | hc
    · subst h0
      rw [Nat.mul_zero]
      exact Nat.mul_pos (by omega) (by omega)
    · exact Nat.mul_lt_mul_of_lt_of_lt hab hcd
  refine ⟨hlt, ?_⟩
  obtain ⟨e, he⟩ : ∃ e, b * d = a * c + e := ⟨b * d - a * c, by omega⟩
  have h1 : b * d - a * c = e := by omega
  rw [h1]
  -- (bd - ac)^2 + (ad + bc)^2 = (a^2 + b^2)(c^2 + d^2), with bd = ac + e
  have k1 : (a * a + b * b) * (c * c + d * d) =
      (a * c) * (a * c) + (b * d) * (b * d) + (a * d) * (a * d) + (b * c) * (b * c) := by
    simp only [Nat.add_mul, Nat.mul_add]
    ac_nf
  have k2 : (a * d + b * c) * (a * d + b * c) =
      (a * d) * (a * d) + (b * c) * (b * c) + 2 * ((a * c) * (b * d)) := by
    simp only [two_eq, Nat.add_mul, Nat.mul_add]
    ac_nf
  rw [k1, k2, he]
  simp only [two_eq, Nat.add_mul, Nat.mul_add]
  ac_nf

/-- The other forward crossing, by the mirror point: (ac + bd, the distance of ad and bc), its
square-sum the two square-sums multiplied. -/
theorem the_forward_crossing_by_the_mirror_point (a b c d : Nat) :
    (a * c + b * d) * (a * c + b * d) +
      (a * d - b * c + (b * c - a * d)) * (a * d - b * c + (b * c - a * d)) =
      (a * a + b * b) * (c * c + d * d) := by
  have k1 : (a * a + b * b) * (c * c + d * d) =
      (a * c) * (a * c) + (b * d) * (b * d) + (a * d) * (a * d) + (b * c) * (b * c) := by
    simp only [Nat.add_mul, Nat.mul_add]
    ac_nf
  have k3 : (a * c + b * d) * (a * c + b * d) =
      (a * c) * (a * c) + (b * d) * (b * d) + 2 * ((a * d) * (b * c)) := by
    simp only [two_eq, Nat.add_mul, Nat.mul_add]
    ac_nf
  rw [k1, k3]
  rcases Nat.le_total (b * c) (a * d) with h | h
  · obtain ⟨e, he⟩ : ∃ e, a * d = b * c + e := ⟨a * d - b * c, by omega⟩
    have h1 : a * d - b * c + (b * c - a * d) = e := by omega
    rw [h1, he]
    simp only [two_eq, Nat.add_mul, Nat.mul_add]
    ac_nf
  · obtain ⟨e, he⟩ : ∃ e, b * c = a * d + e := ⟨b * c - a * d, by omega⟩
    have h1 : a * d - b * c + (b * c - a * d) = e := by omega
    rw [h1, he]
    simp only [two_eq, Nat.add_mul, Nat.mul_add]
    ac_nf

/-- **The two forward crossings are two different pairs**, at all crossings 0 < a < b and
0 < c < d: as pairs, in either order, they differ. -/
theorem the_two_forward_crossings_differ (a b c d : Nat) (ha : 0 < a) (hab : a < b)
    (hc : 0 < c) (hcd : c < d) :
    (b * d - a * c, a * d + b * c) ≠ (a * c + b * d, a * d - b * c + (b * c - a * d)) ∧
    (b * d - a * c, a * d + b * c) ≠ (a * d - b * c + (b * c - a * d), a * c + b * d) := by
  have hlt := (the_forward_crossing_by_the_point a b c d hab hcd).1
  have hac : 0 < a * c := Nat.mul_pos ha hc
  constructor
  · intro h
    have := congrArg Prod.fst h
    simp only at this
    omega
  · intro h
    have h2 := congrArg Prod.snd h
    simp only at h2
    -- ad + bc = ac + bd forces a = b or c = d
    obtain ⟨e, rfl⟩ : ∃ e, b = a + e := ⟨b - a, by omega⟩
    obtain ⟨f, rfl⟩ : ∃ f, d = c + f := ⟨d - c, by omega⟩
    have he : 0 < e := by omega
    have hf : 0 < f := by omega
    have hef : 0 < e * f := Nat.mul_pos he hf
    have k : a * (c + f) + (a + e) * c + e * f = a * c + (a + e) * (c + f) := by
      simp only [Nat.add_mul, Nat.mul_add]
      ac_nf
    omega

/-! ## 3. At two different primes with remainder 1 by 4, the mirror crossing is a pair too -/

/-- Only a prime itself, of the numbers past 1, arrives at it; as at `ThePrimesAreTheBetweens.lean`. -/
theorem only_itself_arrives_at_a_prime (p d : Nat) (hp : Prime p) (hd : 2 ≤ d) (h : p % d = 0) :
    d = p := by
  have hle : d ≤ p := Nat.le_of_dvd (by have := hp.1; omega) (Nat.dvd_of_mod_eq_zero h)
  rcases Nat.eq_or_lt_of_le hle with heq | hlt
  · exact heq
  · exact absurd h (hp.2 d hd hlt)

/-- Euclid's: a prime arriving at a product arrives at a factor; as at
`ThePrimesAreTheBetweens.lean`. -/
theorem a_prime_arriving_at_a_product (p a b : Nat) (hp : Prime p) (h : (a * b) % p = 0) :
    a % p = 0 ∨ b % p = 0 := by
  if ha : a % p = 0 then
    exact Or.inl ha
  else
    right
    have hcop : Nat.Coprime p a := by
      show Nat.gcd p a = 1
      have g1 : Nat.gcd p a ∣ p := Nat.gcd_dvd_left p a
      have g2 : Nat.gcd p a ∣ a := Nat.gcd_dvd_right p a
      have gpos : 0 < Nat.gcd p a := Nat.gcd_pos_of_pos_left a (by have := hp.1; omega)
      if hg : Nat.gcd p a < 2 then
        omega
      else
        have := only_itself_arrives_at_a_prime p (Nat.gcd p a) hp (by omega)
          (Nat.mod_eq_zero_of_dvd g1)
        rw [this] at g2
        exact absurd (Nat.mod_eq_zero_of_dvd g2) ha
    exact Nat.mod_eq_zero_of_dvd (Nat.Coprime.dvd_of_dvd_mul_left hcop (Nat.dvd_of_mod_eq_zero h))

/-- **At two different primes, ad and bc differ**: the crossing by the mirror point is a pair
with both its numbers past 0. -/
theorem at_two_different_primes_ad_and_bc_differ (p q a b c d : Nat) (hp : Prime p) (hq : Prime q)
    (hpq : p ≠ q) (ha : 0 < a) (h1 : a * a + b * b = p) (h2 : c * c + d * d = q) :
    a * d ≠ b * c := by
  intro e
  -- p d d = q b b
  have key : p * (d * d) = q * (b * b) := by
    rw [← h1, ← h2]
    have e2 : (a * d) * (a * d) = (b * c) * (b * c) := by rw [e]
    have l : (a * a + b * b) * (d * d) = (a * d) * (a * d) + (b * d) * (b * d) := by
      simp only [Nat.add_mul]
      ac_nf
    have r : (c * c + d * d) * (b * b) = (b * c) * (b * c) + (b * d) * (b * d) := by
      simp only [Nat.add_mul]
      ac_nf
    rw [l, r, e2]
  have hdiv : (q * (b * b)) % p = 0 := by
    rw [← key]
    exact Nat.mul_mod_right p _
  rcases a_prime_arriving_at_a_product p q (b * b) hp hdiv with hq0 | hb0
  · exact hpq (only_itself_arrives_at_a_prime q p hq hp.1 hq0)
  · rcases a_prime_arriving_at_a_product p b b hp hb0 with hb | hb
    all_goals
      have hpb : p ≤ b := Nat.le_of_dvd (by
          rcases Nat.eq_zero_or_pos b with h0 | h0
          · subst h0
            have : a * a = p := by rw [← h1]; simp
            have hp2 := hp.1
            have : 1 ≤ a * a := Nat.mul_le_mul ha ha
            exfalso
            -- p = a * a with a past 1 is no prime, and a = 1 gives p = 1
            rcases Nat.lt_or_ge a 2 with ha2 | ha2
            · have : a = 1 := by omega
              subst this
              omega
            · apply hp.2 a ha2 (by
                have : a * 2 ≤ a * a := Nat.mul_le_mul_left a ha2
                omega)
              rw [← ‹a * a = p›]
              exact Nat.mul_mod_right a a
          · exact h0) (Nat.dvd_of_mod_eq_zero hb)
      have : p * p ≤ b * b := Nat.mul_le_mul hpb hpb
      have : 1 ≤ a * a := Nat.mul_le_mul ha ha
      have : 2 ≤ p := hp.1
      have : p * 2 ≤ p * p := Nat.mul_le_mul_left p this
      omega

/-! ## 4. Gone through at the kernel: the crossings double, prime by prime -/

/-- A crossing found by its square root: if s * s ≤ m < (s + 1) * (s + 1) and b * b = m, then b
is s. -/
theorem the_root_is_one (m s b : Nat) (hs1 : s * s ≤ m) (hs2 : m < (s + 1) * (s + 1))
    (hb : b * b = m) : b = s := by
  have h1 : s ≤ b := Nat.mul_self_le_mul_self_iff.mp (by omega)
  have h2 : b < s + 1 := Nat.mul_self_lt_mul_self_iff.mp (by omega)
  omega

/-- A crossing's pair, its second number the root. -/
theorem crossing_by_its_root (n a : Nat) (L : List (Nat × Nat)) (b : Nat)
    (hbs : b = Nat.sqrt (n - a * a)) (h : L.contains (a, Nat.sqrt (n - a * a)) = true) :
    L.contains (a, b) = true := by
  rw [hbs]
  exact h

/-- The crossings of n gone through by a, its root found by the kernel and checked: if the check
is true, all crossings at pairs 0 < a < b of n are in the list. -/
theorem crossings_all_in (n A : Nat) (L : List (Nat × Nat)) (hA : n < 2 * (A * A))
    (hcheck : ∀ a, a < A →
      Nat.sqrt (n - a * a) * Nat.sqrt (n - a * a) ≤ n - a * a ∧
      n - a * a < (Nat.sqrt (n - a * a) + 1) * (Nat.sqrt (n - a * a) + 1) ∧
      ((0 < a ∧ a < Nat.sqrt (n - a * a) ∧
        Nat.sqrt (n - a * a) * Nat.sqrt (n - a * a) = n - a * a) →
        L.contains (a, Nat.sqrt (n - a * a)) = true)) :
    ∀ a b, 0 < a → a < b → a * a + b * b = n → L.contains (a, b) = true := by
  intro a b ha hab h
  have haA : a < A := by
    apply Decidable.byContradiction
    intro hge
    have : A * A ≤ a * a := Nat.mul_le_mul (by omega) (by omega)
    have : a * a ≤ b * b := Nat.mul_le_mul (by omega) (by omega)
    omega
  have hb : b * b = n - a * a := by omega
  have hbs : b = Nat.sqrt (n - a * a) :=
    the_root_is_one (n - a * a) (Nat.sqrt (n - a * a)) b (hcheck a haA).1 (hcheck a haA).2.1 hb
  have hlt : a < Nat.sqrt (n - a * a) := by rw [← hbs]; exact hab
  have heq : Nat.sqrt (n - a * a) * Nat.sqrt (n - a * a) = n - a * a := by rw [← hbs]; exact hb
  exact crossing_by_its_root n a L b hbs ((hcheck a haA).2.2 ⟨ha, hlt, heq⟩)

def crossings5 : List (Nat × Nat) := [(1, 2)]
def crossings65 : List (Nat × Nat) := [(1, 8), (4, 7)]
def crossings1105 : List (Nat × Nat) := [(4, 33), (9, 32), (12, 31), (23, 24)]
def crossings32045 : List (Nat × Nat) :=
  [(2, 179), (19, 178), (46, 173), (67, 166), (74, 163), (86, 157), (109, 142), (122, 131)]
def crossings1185665 : List (Nat × Nat) :=
  [(64, 1087), (103, 1084), (167, 1076), (191, 1072), (236, 1063), (281, 1052), (292, 1049),
   (359, 1028), (449, 992), (512, 961), (568, 929), (601, 908), (607, 904), (664, 863),
   (673, 856), (743, 796)]

def crossings48612265 : List (Nat × Nat) :=
  [(59, 6972), (132, 6971), (531, 6952), (581, 6948), (627, 6944), (876, 6917), (1008, 6899),
   (1284, 6853), (1588, 6789), (1659, 6772), (1723, 6756), (2092, 6651), (2136, 6637),
   (2317, 6576), (2373, 6556), (2736, 6413), (2757, 6404), (2803, 6384), (3072, 6259),
   (3164, 6213), (3333, 6124), (3469, 6048), (3704, 5907), (3821, 5832), (4028, 5691),
   (4077, 5656), (4136, 5613), (4371, 5432), (4596, 5243), (4668, 5179), (4712, 5139),
   (4851, 5008)]

/-- The listed pairs are crossings at pairs 0 < a < b, all different. -/
def allCrossings (n : Nat) (L : List (Nat × Nat)) : Bool :=
  L.all (fun t => decide (0 < t.1 ∧ t.1 < t.2 ∧ t.1 * t.1 + t.2 * t.2 = n))

set_option maxRecDepth 20000 in
/-- **The crossings double, prime by prime**: 5 = 5 is crossed at 1 pair; 65 = 5 × 13 at 2;
1,105 = 5 × 13 × 17 at 4; 32,045 = 5 × 13 × 17 × 29 at 8; 1,185,665 = 5 × 13 × 17 × 29 × 37 at 16;
48,612,265 = 5 × 13 × 17 × 29 × 37 × 41 at 32: these pairs, all crossings, all different, and no
other. -/
theorem the_crossings_double_prime_by_prime :
    5 * 13 = 65 ∧ 65 * 17 = 1105 ∧ 1105 * 29 = 32045 ∧ 32045 * 37 = 1185665 ∧
    1185665 * 41 = 48612265 ∧
    Prime 5 ∧ Prime 13 ∧ Prime 17 ∧ Prime 29 ∧ Prime 37 ∧ Prime 41 ∧
    crossings5.length = 1 ∧ crossings65.length = 2 ∧ crossings1105.length = 4 ∧
    crossings32045.length = 8 ∧ crossings1185665.length = 16 ∧ crossings48612265.length = 32 ∧
    allCrossings 5 crossings5 = true ∧ allCrossings 65 crossings65 = true ∧
    allCrossings 1105 crossings1105 = true ∧ allCrossings 32045 crossings32045 = true ∧
    allCrossings 1185665 crossings1185665 = true ∧
    allCrossings 48612265 crossings48612265 = true ∧
    crossings48612265.Nodup ∧ crossings1185665.Nodup ∧ crossings32045.Nodup ∧ crossings1105.Nodup ∧ crossings65.Nodup ∧
    (∀ a b, 0 < a → a < b → a * a + b * b = 5 → crossings5.contains (a, b) = true) ∧
    (∀ a b, 0 < a → a < b → a * a + b * b = 65 → crossings65.contains (a, b) = true) ∧
    (∀ a b, 0 < a → a < b → a * a + b * b = 1105 → crossings1105.contains (a, b) = true) ∧
    (∀ a b, 0 < a → a < b → a * a + b * b = 32045 → crossings32045.contains (a, b) = true) ∧
    (∀ a b, 0 < a → a < b → a * a + b * b = 1185665 →
      crossings1185665.contains (a, b) = true) ∧
    (∀ a b, 0 < a → a < b → a * a + b * b = 48612265 →
      crossings48612265.contains (a, b) = true) := by
  refine ⟨rfl, rfl, rfl, rfl, rfl, by decide, by decide, by decide, by decide, by decide,
    by decide, rfl, rfl, rfl, rfl, rfl, rfl, by decide +kernel, by decide +kernel,
    by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel,
    ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact crossings_all_in 5 2 crossings5 (by decide) (by decide +kernel)
  · exact crossings_all_in 65 6 crossings65 (by decide) (by decide +kernel)
  · exact crossings_all_in 1105 24 crossings1105 (by decide) (by decide +kernel)
  · exact crossings_all_in 32045 127 crossings32045 (by decide) (by decide +kernel)
  · exact crossings_all_in 1185665 770 crossings1185665 (by decide) (by decide +kernel)
  · exact crossings_all_in 48612265 4931 crossings48612265 (by decide) (by decide +kernel)

/-! ## 5. A crossing turned by itself: a right triangle -/

theorem four_eq (k : Nat) : 4 * k = k + k + k + k := by omega

/-- **Turned by itself, a crossing (a, b) of p is (b × b − a × a, 2 × a × b), its square-sum p × p:
a right triangle with whole sides, p its longest side.** -/
theorem a_crossing_turned_by_itself (a b : Nat) (ha : 0 < a) (hab : a < b) :
    0 < b * b - a * a ∧ 0 < 2 * a * b ∧
    (b * b - a * a) * (b * b - a * a) + (2 * a * b) * (2 * a * b) =
      (a * a + b * b) * (a * a + b * b) := by
  have hlt : a * a < b * b := Nat.mul_self_lt_mul_self hab
  obtain ⟨s, hs⟩ : ∃ s, b * b = a * a + s := ⟨b * b - a * a, by omega⟩
  have h1 : b * b - a * a = s := by omega
  refine ⟨by omega, Nat.mul_pos (Nat.mul_pos (by decide) ha) (by omega), ?_⟩
  rw [h1]
  have e : (2 * a * b) * (2 * a * b) = 4 * ((a * a) * (b * b)) := by
    simp only [four_eq, two_eq, Nat.add_mul, Nat.mul_add]
    ac_nf
  rw [e, hs]
  simp only [four_eq, Nat.add_mul, Nat.mul_add]
  ac_nf

/-- No right triangle with whole sides below p has p as its longest side. -/
def NoTriangleBelow (p : Nat) : Prop :=
  ∀ x, x < p → ∀ y, y < p → (0 < x ∧ 0 < y) → x * x + y * y ≠ p * p

set_option synthInstance.maxSize 8192 in
set_option synthInstance.maxHeartbeats 1000000 in
/-- **At the primes with remainder 3 by 4 to 59, gone through.** -/
theorem no_triangle_below_at_three_by_four_to_59 :
    NoTriangleBelow 3 ∧ NoTriangleBelow 7 ∧ NoTriangleBelow 11 ∧ NoTriangleBelow 19 ∧
    NoTriangleBelow 23 ∧ NoTriangleBelow 31 ∧ NoTriangleBelow 43 ∧ NoTriangleBelow 47 ∧
    NoTriangleBelow 59 := by
  unfold NoTriangleBelow
  decide +kernel

/-- **At the primes with remainder 3 by 4 to 59, no right triangle with whole sides has the prime
as its longest side**: a side of a right triangle is below its longest side, the going through
whole. -/
theorem no_right_triangle_at_three_by_four_to_59 (p x y : Nat) (hn : NoTriangleBelow p)
    (hx : 0 < x) (hy : 0 < y) : x * x + y * y ≠ p * p := by
  intro h
  have hyy : 0 < y * y := Nat.mul_pos hy hy
  have hxx : 0 < x * x := Nat.mul_pos hx hx
  have hxp : x < p := Nat.mul_self_lt_mul_self_iff.mp (by omega)
  have hyp : y < p := Nat.mul_self_lt_mul_self_iff.mp (by omega)
  exact hn x hxp y hyp ⟨hx, hy⟩ h

/-! ## The axioms a theorem rests on, theorem by theorem -/
#print axioms the_product_multiplies_the_square_sums
#print axioms the_product_with_the_mirror_too
#print axioms the_forward_crossing_by_the_point
#print axioms the_forward_crossing_by_the_mirror_point
#print axioms the_two_forward_crossings_differ
#print axioms at_two_different_primes_ad_and_bc_differ
#print axioms crossings_all_in
#print axioms the_crossings_double_prime_by_prime
#print axioms a_crossing_turned_by_itself
#print axioms no_triangle_below_at_three_by_four_to_59
#print axioms no_right_triangle_at_three_by_four_to_59
