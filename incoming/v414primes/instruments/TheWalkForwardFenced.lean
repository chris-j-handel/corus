/-
A walk forward on the crossings, fenced: from 1 + i, a walk on the Gaussian primes with steps no
longer than a bound stays among a few of them, a moat around it.
v414primes, 1 December 2026. Lean 4.33.1, no library.   lean TheWalkForwardFenced.lean

At a partner's words of 1 December, 12:21 and 12:44: aiming forward into next universes, and
exploring on. The Gaussian primes are the crossings, the points (a, b) past the axes whose square-sum
is a prime, and on the two axes the primes with remainder 3 by 4, as the field gives them. Whether a
walk on them with steps no longer than some bound reaches past all bounds is the Gaussian moat
problem, open; computing has found moats around 0 up to width 6. Decided here at the kernel, at
smaller steps: from 1 + i, with steps no longer than the square root of 2, a walk stays among 100
Gaussian primes, its square-sums at most 137; with steps no longer than the square root of 5, among
720, its square-sums at most 2,053. Names here are same-existing names with no authority over the
all or none at all rigorizing: the theorems are of the numbers, whatever their names. No theorem
here rests on Classical.choice.
-/

/-- A prime, as at `ThePrimesAreTheBetweens.lean`. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

/-! ## 1. A quick check of a prime, true at all primes -/

/-- No number from d on, up to the square root of n, arrives at n: gone through, fuel steps at most. -/
def noFactorFrom (n : Nat) : Nat → Nat → Bool
  | _, 0 => true
  | d, fuel + 1 => if n < d * d then true else (n % d != 0) && noFactorFrom n (d + 1) fuel

/-- A quick check of a prime. -/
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

/-! ## 2. The Gaussian primes: the crossings, and the axes' primes with remainder 3 by 4 -/

/-- A Gaussian prime, as the field gives them: a point past the axes whose square-sum is a prime,
a crossing; or on an axis, a prime with remainder 3 by 4. -/
def GaussPrime (z : Int × Int) : Prop :=
  (z.1 ≠ 0 ∧ z.2 ≠ 0 ∧ Prime (z.1.natAbs * z.1.natAbs + z.2.natAbs * z.2.natAbs)) ∨
  (z.1 = 0 ∧ Prime z.2.natAbs ∧ z.2.natAbs % 4 = 3) ∨
  (z.2 = 0 ∧ Prime z.1.natAbs ∧ z.1.natAbs % 4 = 3)

/-- Its quick check. -/
def gpB (z : Int × Int) : Bool :=
  (decide (z.1 ≠ 0) && decide (z.2 ≠ 0) &&
      primeB (z.1.natAbs * z.1.natAbs + z.2.natAbs * z.2.natAbs)) ||
    (decide (z.1 = 0) && primeB z.2.natAbs && decide (z.2.natAbs % 4 = 3)) ||
    (decide (z.2 = 0) && primeB z.1.natAbs && decide (z.1.natAbs % 4 = 3))

/-- **At all Gaussian primes, the quick check is true.** -/
theorem gpB_of_gaussPrime (z : Int × Int) (h : GaussPrime z) : gpB z = true := by
  unfold gpB
  simp only [Bool.or_eq_true, Bool.and_eq_true]
  rcases h with ⟨h1, h2, h3⟩ | ⟨h1, h2, h3⟩ | ⟨h1, h2, h3⟩
  · exact Or.inl (Or.inl ⟨⟨decide_eq_true h1, decide_eq_true h2⟩, primeB_of_prime _ h3⟩)
  · exact Or.inl (Or.inr ⟨⟨decide_eq_true h1, primeB_of_prime _ h2⟩, decide_eq_true h3⟩)
  · exact Or.inr ⟨⟨decide_eq_true h1, primeB_of_prime _ h2⟩, decide_eq_true h3⟩

/-! ## 3. An island, as a grid of bits, and its closing -/

/-- The bit at place i of M. -/
def bitAt (M i : Nat) : Bool := (M >>> i) % 2 == 1

/-- A point is in the island laid as M on the grid from -R to R, W = 2R + 1 places a side. -/
def inIsland (R W M : Nat) (z : Int × Int) : Bool :=
  decide (-(R : Int) ≤ z.1 ∧ z.1 ≤ R ∧ -(R : Int) ≤ z.2 ∧ z.2 ≤ R) &&
    bitAt M ((z.1 + R).toNat * W + (z.2 + R).toNat)

/-- A point's square-sum. -/
def normZ (z : Int × Int) : Int := z.1 * z.1 + z.2 * z.2

/-- **The island is closed**: at all its points, the square-sum is at most Mn, and a Gaussian prime
a step away, the step's square-sum at most K, is in the island too. Gone through at the kernel. -/
def Closed (R W M r K : Nat) (Mn : Int) : Prop :=
  ∀ i, i < W → ∀ j, j < W → bitAt M (i * W + j) = true →
    normZ ((i : Int) - R, (j : Int) - R) ≤ Mn ∧
    ∀ a, a < 2 * r + 1 → ∀ b, b < 2 * r + 1 →
      ((((a : Int) - r) * ((a : Int) - r) + ((b : Int) - r) * ((b : Int) - r) ≤ K) ∧
        gpB ((i : Int) - R + ((a : Int) - r), (j : Int) - R + ((b : Int) - r)) = true) →
      inIsland R W M ((i : Int) - R + ((a : Int) - r), (j : Int) - R + ((b : Int) - r)) = true

/-! ## 4. A walk from 1 + i, fenced by a closed island -/

theorem grid_of_inIsland (R W M : Nat) (hW : W = 2 * R + 1) (z : Int × Int)
    (h : inIsland R W M z = true) :
    (z.1 + R).toNat < W ∧ (z.2 + R).toNat < W ∧
    z = (((z.1 + R).toNat : Int) - R, ((z.2 + R).toNat : Int) - R) ∧
    bitAt M ((z.1 + R).toNat * W + (z.2 + R).toNat) = true := by
  unfold inIsland at h
  rw [Bool.and_eq_true] at h
  obtain ⟨hb, hbit⟩ := h
  have hb' := of_decide_eq_true hb
  obtain ⟨h1, h2, h3, h4⟩ := hb'
  have e1 : (((z.1 + R).toNat : Nat) : Int) = z.1 + R := Int.toNat_of_nonneg (by omega)
  have e2 : (((z.2 + R).toNat : Nat) : Int) = z.2 + R := Int.toNat_of_nonneg (by omega)
  refine ⟨?_, ?_, ?_, hbit⟩
  · have : ((z.1 + R).toNat : Int) < (W : Int) := by rw [e1, hW]; push_cast; omega
    exact Int.ofNat_lt.mp this
  · have : ((z.2 + R).toNat : Int) < (W : Int) := by rw [e2, hW]; push_cast; omega
    exact Int.ofNat_lt.mp this
  · rw [e1, e2]
    obtain ⟨x, y⟩ := z
    simp only [Prod.mk.injEq]
    constructor <;> omega

theorem square_bound (t : Int) (r K : Nat) (hK : K < (r + 1) * (r + 1)) (h : t * t ≤ K) :
    -(r : Int) ≤ t ∧ t ≤ r := by
  have hK' : (K : Int) < ((r : Int) + 1) * ((r : Int) + 1) := by
    have := Int.ofNat_lt.mpr hK
    push_cast at this
    exact this
  constructor
  · apply Decidable.byContradiction
    intro hlt
    have h1 : (r : Int) + 1 ≤ -t := by omega
    have h2 : ((r : Int) + 1) * ((r : Int) + 1) ≤ (-t) * (-t) :=
      Int.mul_le_mul h1 h1 (by omega) (by omega)
    rw [Int.neg_mul_neg] at h2
    omega
  · apply Decidable.byContradiction
    intro hlt
    have h1 : (r : Int) + 1 ≤ t := by omega
    have h2 : ((r : Int) + 1) * ((r : Int) + 1) ≤ t * t :=
      Int.mul_le_mul h1 h1 (by omega) (by omega)
    omega

theorem square_nonneg (t : Int) : 0 ≤ t * t := by
  rcases Int.le_total 0 t with h | h
  · exact Int.mul_nonneg h h
  · have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
    rw [Int.neg_mul_neg] at this
    exact this

/-- **A walk from 1 + i on the Gaussian primes, its steps' square-sums at most K, stays in a
closed island**, and its square-sums at most Mn. -/
theorem the_walk_is_fenced (R W M r K : Nat) (Mn : Int) (hW : W = 2 * R + 1)
    (hK : K < (r + 1) * (r + 1)) (hc : Closed R W M r K Mn) (h11 : inIsland R W M (1, 1) = true)
    (f : Nat → Int × Int) (h0 : f 0 = (1, 1)) (hp : ∀ n, GaussPrime (f n))
    (hs : ∀ n, ((f (n + 1)).1 - (f n).1) * ((f (n + 1)).1 - (f n).1) +
      ((f (n + 1)).2 - (f n).2) * ((f (n + 1)).2 - (f n).2) ≤ K) :
    ∀ n, inIsland R W M (f n) = true ∧ normZ (f n) ≤ Mn := by
  have norm_of : ∀ z, inIsland R W M z = true → normZ z ≤ Mn := by
    intro z hz
    obtain ⟨hi, hj, hz', hbit⟩ := grid_of_inIsland R W M hW z hz
    have := (hc _ hi _ hj hbit).1
    rw [hz']
    exact this
  intro n
  induction n with
  | zero => rw [h0]; exact ⟨h11, norm_of _ h11⟩
  | succ n ih =>
    obtain ⟨hin, _⟩ := ih
    obtain ⟨hi, hj, hz', hbit⟩ := grid_of_inIsland R W M hW (f n) hin
    have hstep := hs n
    have nx := square_nonneg ((f (n + 1)).1 - (f n).1)
    have ny := square_nonneg ((f (n + 1)).2 - (f n).2)
    have bx := square_bound ((f (n + 1)).1 - (f n).1) r K hK (by omega)
    have by' := square_bound ((f (n + 1)).2 - (f n).2) r K hK (by omega)
    have ea : ((((f (n + 1)).1 - (f n).1 + r).toNat : Nat) : Int) = (f (n + 1)).1 - (f n).1 + r :=
      Int.toNat_of_nonneg (by omega)
    have eb : ((((f (n + 1)).2 - (f n).2 + r).toNat : Nat) : Int) = (f (n + 1)).2 - (f n).2 + r :=
      Int.toNat_of_nonneg (by omega)
    have ha : ((f (n + 1)).1 - (f n).1 + r).toNat < 2 * r + 1 := by
      have : (((f (n + 1)).1 - (f n).1 + r).toNat : Int) < ((2 * r + 1 : Nat) : Int) := by
        rw [ea]; push_cast; omega
      exact Int.ofNat_lt.mp this
    have hb : ((f (n + 1)).2 - (f n).2 + r).toNat < 2 * r + 1 := by
      have : (((f (n + 1)).2 - (f n).2 + r).toNat : Int) < ((2 * r + 1 : Nat) : Int) := by
        rw [eb]; push_cast; omega
      exact Int.ofNat_lt.mp this
    have key := (hc _ hi _ hj hbit).2 _ ha _ hb
    rw [ea, eb] at key
    have hz1 : (((f n).1 + R).toNat : Int) - R = (f n).1 := by
      have := congrArg Prod.fst hz'
      simp only at this
      omega
    have hz2 : (((f n).2 + R).toNat : Int) - R = (f n).2 := by
      have := congrArg Prod.snd hz'
      simp only at this
      omega
    rw [hz1, hz2] at key
    have hpt : ((f n).1 + ((f (n + 1)).1 - (f n).1 + r - r),
        (f n).2 + ((f (n + 1)).2 - (f n).2 + r - r)) = f (n + 1) := by
      obtain ⟨u, v⟩ := f (n + 1)
      simp only [Prod.mk.injEq]
      constructor <;> omega
    rw [hpt] at key
    have hsq : ((f (n + 1)).1 - (f n).1 + r - r) * ((f (n + 1)).1 - (f n).1 + r - r) +
        ((f (n + 1)).2 - (f n).2 + r - r) * ((f (n + 1)).2 - (f n).2 + r - r) ≤ K := by
      have e1 : (f (n + 1)).1 - (f n).1 + r - r = (f (n + 1)).1 - (f n).1 := by omega
      have e2 : (f (n + 1)).2 - (f n).2 + r - r = (f (n + 1)).2 - (f n).2 := by omega
      rw [e1, e2]
      exact hstep
    have hin' := key ⟨hsq, gpB_of_gaussPrime _ (hp (n + 1))⟩
    exact ⟨hin', norm_of _ hin'⟩

/-! ## 5. The islands, gone through at the kernel -/

/-- The island of steps no longer than the square root of 2: 100 Gaussian primes, -11 to 11. -/
def island2 : Nat := 6891613691557759862990140266825790858541140986714691532199762265734409316459566478725192967640838887319255889027386598702976309181686273744450570428595863680

/-- The island of steps no longer than the square root of 5: 720 Gaussian primes, -42 to 42. -/
def island5 : Nat := 13029831065383278682057640372487847615735555291960448671567499332691417876867142777708127436981062073509390283358223939553205843604102800933593890539860900285999834640356217057265170245149924062095193122350566143071658644833283539700392538919667510974533352148021375853125283639742606026944087509699327750210579574357947444974606475053556368650001214421525250408971142923826476011208117479275178894864636707794903507161612698469346372362665658770043333372223966448113711845116953246456488298547899746640002214575191607317174347049064848672739645917340725067113202524479411106059741247840847010168609251908773469177765797688489995245166705832296267993420047308372839765902717495729888605850212081486803227484740681849901606127623486039461825406803467387856992909491298495154286224212085710389978578308110394358494664442256551378501047256196012349788832853320728951851324517208999126407410179242568665148550836528791342057441015950676237674195850858440695959116844001637298236973083491477989957781833824220155266994137041266657671564262438197502456156631621212343952753013779768326485542774089031080098550866296847599902058942960229371164839984410362127944377118521463281173320394749796433319138695745910644485664377814050416198406458532976758621386124541740809462282806936100896710571663465273099207449074568345175040733957628219718219276273751851942716650302105907933964965976903083277704573694090914126141137785155356688716211821764390874243630443107810902730214815857324863008245388460246478503728931675778656782378291562183236592768072476070221191144855480579552480258191964288821251014080694771493539683234124481141744163046919402836028680854838354220073161177582760710385697396766633062597768664233296903011380649768638319461276961145905421852570503611873098084647765701536517056583292543064750316133108984837578360056336989557659502479812140874575568340169746982219618422120240061730666085470870638419140679247204475413837885035054728852428776882046742426302159291088617163910957796251622802049202542951466210238596137836203417087430193581823620095491469496745196760279101582834052898611809592892343761058487402686627169328101115320985975450908433288919955537920

set_option synthInstance.maxSize 8192 in
set_option synthInstance.maxHeartbeats 1000000 in
theorem island2_closed : Closed 11 23 island2 1 2 137 := by
  unfold Closed
  decide +kernel

set_option synthInstance.maxSize 8192 in
set_option synthInstance.maxHeartbeats 1000000 in
theorem island5_closed : Closed 42 85 island5 2 5 2053 := by
  unfold Closed
  decide +kernel

/-- **With steps no longer than the square root of 2, a walk from 1 + i on the Gaussian primes
stays among 100 of them, its square-sums at most 137: a moat around them.** -/
theorem fenced_at_root_two (f : Nat → Int × Int) (h0 : f 0 = (1, 1))
    (hp : ∀ n, GaussPrime (f n))
    (hs : ∀ n, ((f (n + 1)).1 - (f n).1) * ((f (n + 1)).1 - (f n).1) +
      ((f (n + 1)).2 - (f n).2) * ((f (n + 1)).2 - (f n).2) ≤ 2) :
    ∀ n, normZ (f n) ≤ 137 := fun n =>
  (the_walk_is_fenced 11 23 island2 1 2 137 rfl (by decide) island2_closed (by decide +kernel)
    f h0 hp hs n).2

/-- **With steps no longer than the square root of 5, a walk from 1 + i on the Gaussian primes
stays among 720 of them, its square-sums at most 2,053: a moat around them.** -/
theorem fenced_at_root_five (f : Nat → Int × Int) (h0 : f 0 = (1, 1))
    (hp : ∀ n, GaussPrime (f n))
    (hs : ∀ n, ((f (n + 1)).1 - (f n).1) * ((f (n + 1)).1 - (f n).1) +
      ((f (n + 1)).2 - (f n).2) * ((f (n + 1)).2 - (f n).2) ≤ 5) :
    ∀ n, normZ (f n) ≤ 2053 := fun n =>
  (the_walk_is_fenced 42 85 island5 2 5 2053 rfl (by decide) island5_closed (by decide +kernel)
    f h0 hp hs n).2

/-! ## The axioms a theorem rests on, theorem by theorem -/
#print axioms primeB_of_prime
#print axioms gpB_of_gaussPrime
#print axioms the_walk_is_fenced
#print axioms island2_closed
#print axioms island5_closed
#print axioms fenced_at_root_two
#print axioms fenced_at_root_five
