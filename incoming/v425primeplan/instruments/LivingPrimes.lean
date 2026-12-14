/-!
# The living numbers

This file uses Lean's own natural numbers and nothing else: no library is imported.

It proves thirteen things.

1. `numbering_unique`: anything that goes from a no-thing by next, where next never comes back
   to no-thing, no two share a next, and nothing is apart, is matched to the natural numbers
   place for place, and in one way only.
2. `living_reaches`: the loops of the living numbers land on every number from 2 on.
3. `living_is_the_least_method` and `least_method_unique`: every set of loops that lands on
   every number from 2 on contains every living number, and the living numbers are the only
   set that both lands on every number and is inside every other such set.
4. `living_iff_left`: a number from 2 on is living exactly when no loop of a living number `p`,
   with `p * p` not past it, lands on it.
5. `living_or_crossing`: each number from 2 on is exactly one of two things, living or a
   crossing `a * b` of two numbers from 2 on.
6. `isLiving_iff`: a procedure that runs, with a finite going at each place and nothing
   brought in, says living exactly where the number is living.
7. `living_past_every_place`: past every place there is a living number.
8. `living_same_in_every_sequencing`: in any sequencing with its own beside and by, a place
   is living exactly when the count that arrives at it is a living number.

9. `method_holds_all`: whatever is true of the living numbers is true of what the method
   leaves, for every property of a set of numbers, found or not yet found.
10. `method_is_the_only_set`: take any collection of properties, all true of the living
    numbers, that includes statement 3. All of it holds of the set the method leaves, and any
    set of which all of it holds together is that set.

11. `exactly_one_method`: there is exactly one method. One set of numbers reaches every
    number from 2 on and lies inside every set that does.
12. `procedures_agree`: any two procedures that say living exactly at the living numbers say
    the same at every number.

13. `the_two_directions`: from no thing there is one direction, next, and no prior; from each
    other place there are two, next and one prior, the place through which it was reached.
    The counting in this file is the next direction counted; the prior direction is the way
    back through the places reached, and no second count of numbers is in it.

"Living" is this file's word for prime.
-/

namespace LivingPrimes

/-! ## The numbering is the only one -/

/-- A sequencing: a no-thing and a next, where next never comes back to no-thing,
no two share a next, and nothing is apart from what is reached by next. -/
structure Sequencing (X : Type) where
  zero : X
  next : X → X
  next_ne_zero : ∀ x, next x ≠ zero
  next_inj : ∀ x y, next x = next y → x = y
  nothing_apart : ∀ P : X → Prop, P zero → (∀ x, P x → P (next x)) → ∀ x, P x

/-- The walk from no-thing: `n` nexts. -/
def walk {X : Type} (S : Sequencing X) : Nat → X
  | 0 => S.zero
  | n + 1 => S.next (walk S n)

/-- Two different counts of nexts never arrive at one place. -/
theorem walk_injective {X : Type} (S : Sequencing X) :
    ∀ m n, walk S m = walk S n → m = n := by
  intro m
  induction m with
  | zero =>
    intro n h
    cases n with
    | zero => rfl
    | succ n =>
      change S.zero = S.next (walk S n) at h
      exact absurd h.symm (S.next_ne_zero _)
  | succ m ih =>
    intro n h
    cases n with
    | zero =>
      change S.next (walk S m) = S.zero at h
      exact absurd h (S.next_ne_zero _)
    | succ n =>
      change S.next (walk S m) = S.next (walk S n) at h
      exact congrArg Nat.succ (ih n (S.next_inj _ _ h))

/-- Every place is arrived at by some count of nexts. -/
theorem walk_surjective {X : Type} (S : Sequencing X) : ∀ x, ∃ n, walk S n = x := by
  apply S.nothing_apart
  · exact ⟨0, rfl⟩
  · intro x hx
    obtain ⟨n, hn⟩ := hx
    exact ⟨n + 1, by change S.next (walk S n) = S.next x; rw [hn]⟩

/-- Any matching that sends 0 to no-thing and next to next is the walk. -/
theorem walk_unique {X : Type} (S : Sequencing X) (f : Nat → X)
    (h0 : f 0 = S.zero) (hs : ∀ n, f (n + 1) = S.next (f n)) : ∀ n, f n = walk S n := by
  intro n
  induction n with
  | zero => exact h0
  | succ n ih =>
    change f (n + 1) = S.next (walk S n)
    rw [hs, ih]

/-- **The numbering is the only one.** Every sequencing is matched to the natural numbers
place for place (no two counts to one place, every place counted), and any other such
matching is the same one. -/
theorem numbering_unique {X : Type} (S : Sequencing X) :
    (∀ m n, walk S m = walk S n → m = n) ∧
    (∀ x, ∃ n, walk S n = x) ∧
    (∀ f : Nat → X, f 0 = S.zero → (∀ n, f (n + 1) = S.next (f n)) → ∀ n, f n = walk S n) :=
  ⟨walk_injective S, walk_surjective S, walk_unique S⟩

/-! ## The living numbers -/

/-- `Living n`: `n` is from 2 on, and nothing goes into it but 1 and itself. -/
def Living (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, d ∣ n → d = 1 ∨ d = n

/-- A number from 2 on that is not living is `a * b` with `2 ≤ a` and `a ≤ b`. -/
theorem not_living_split {n : Nat} (hn : 2 ≤ n) (h : ¬ Living n) :
    ∃ a b, n = a * b ∧ 2 ≤ a ∧ a ≤ b := by
  have h' : ¬ ∀ d, d ∣ n → d = 1 ∨ d = n := fun hall => h ⟨hn, hall⟩
  obtain ⟨d, hd⟩ := Classical.not_forall.mp h'
  obtain ⟨hdn, hne⟩ := Classical.not_imp.mp hd
  have hd1 : d ≠ 1 := fun e => hne (Or.inl e)
  have hdn' : d ≠ n := fun e => hne (Or.inr e)
  obtain ⟨c, hc⟩ := hdn
  have hd0 : d ≠ 0 := by
    intro e
    rw [e, Nat.zero_mul] at hc
    omega
  have hc0 : c ≠ 0 := by
    intro e
    rw [e, Nat.mul_zero] at hc
    omega
  have hc1 : c ≠ 1 := by
    intro e
    rw [e, Nat.mul_one] at hc
    exact hdn' hc.symm
  by_cases hle : d ≤ c
  · exact ⟨d, c, hc, by omega, hle⟩
  · exact ⟨c, d, by rw [hc, Nat.mul_comm], by omega, by omega⟩

/-- Every number from 2 on has a living number going into it. -/
theorem exists_living_dvd : ∀ n, 2 ≤ n → ∃ p, Living p ∧ p ∣ n := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn
    by_cases h : Living n
    · exact ⟨n, h, Nat.dvd_refl n⟩
    · obtain ⟨a, b, hab, ha2, hle⟩ := not_living_split hn h
      have hb2 : 2 ≤ b := Nat.le_trans ha2 hle
      have h2 : a * 2 ≤ a * b := Nat.mul_le_mul_left a hb2
      have halt : a < n := by omega
      obtain ⟨p, hp, hpa⟩ := ih a halt ha2
      exact ⟨p, hp, Nat.dvd_trans hpa ⟨b, hab⟩⟩

/-! ## The only method -/

/-- A set of numbers reaches when each number from 2 on has a member, itself from 2 on,
going into it: its loops land on every number from 2 on. -/
def Reaches (S : Nat → Prop) : Prop := ∀ n, 2 ≤ n → ∃ s, S s ∧ 2 ≤ s ∧ s ∣ n

/-- The loops of the living numbers land on every number from 2 on. -/
theorem living_reaches : Reaches Living := by
  intro n hn
  obtain ⟨p, hp, hpn⟩ := exists_living_dvd n hn
  exact ⟨p, hp, hp.1, hpn⟩

/-- None can be left out: every set that reaches contains every living number. -/
theorem living_in_every_method (S : Nat → Prop) (hS : Reaches S) :
    ∀ p, Living p → S p := by
  intro p hp
  obtain ⟨s, hs, hs2, hsp⟩ := hS p hp.1
  rcases hp.2 s hsp with h1 | h2
  · omega
  · exact h2 ▸ hs

/-- **The living numbers are the least method**: they reach, and they are inside every set
that reaches. -/
theorem living_is_the_least_method :
    Reaches Living ∧ ∀ S : Nat → Prop, Reaches S → ∀ p, Living p → S p :=
  ⟨living_reaches, living_in_every_method⟩

/-- **And it is the only one**: any set that reaches and is inside every set that reaches
is the living numbers, member for member. -/
theorem least_method_unique (S : Nat → Prop) (hS : Reaches S)
    (hleast : ∀ T : Nat → Prop, Reaches T → ∀ s, S s → T s) :
    ∀ n, S n ↔ Living n :=
  fun n => ⟨hleast Living living_reaches n, living_in_every_method S hS n⟩

/-! ## The living are never anywhere other than where the method leaves them -/

/-- **A number from 2 on is living exactly when no loop of a living number `p`,
with `p * p` not past it, lands on it.** -/
theorem living_iff_left (n : Nat) (hn : 2 ≤ n) :
    Living n ↔ ∀ p, Living p → p * p ≤ n → ¬ p ∣ n := by
  constructor
  · intro h p hp hpp hdvd
    have hp2 : 2 ≤ p := hp.1
    have h2p : p * 2 ≤ p * p := Nat.mul_le_mul_left p hp2
    rcases h.2 p hdvd with h1 | h2
    · omega
    · omega
  · intro h
    apply Classical.byContradiction
    intro hnl
    obtain ⟨a, b, hab, ha2, hle⟩ := not_living_split hn hnl
    obtain ⟨p, hp, hpa⟩ := exists_living_dvd a ha2
    have hpa_le : p ≤ a := Nat.le_of_dvd (by omega) hpa
    have h1 : p * p ≤ a * a := Nat.mul_le_mul hpa_le hpa_le
    have h2 : a * a ≤ a * b := Nat.mul_le_mul_left a hle
    have hpp : p * p ≤ n := by rw [hab]; exact Nat.le_trans h1 h2
    exact h p hp hpp (Nat.dvd_trans hpa ⟨b, hab⟩)

/-! ## Living and non-living are entirely apart -/

/-- **Each number from 2 on is exactly one of two things**: living, or a crossing `a * b`
of two numbers from 2 on. It is not both and not neither. -/
theorem living_or_crossing (n : Nat) (hn : 2 ≤ n) :
    (Living n ∧ ¬ ∃ a b, 2 ≤ a ∧ 2 ≤ b ∧ n = a * b) ∨
    (¬ Living n ∧ ∃ a b, 2 ≤ a ∧ 2 ≤ b ∧ n = a * b) := by
  by_cases h : Living n
  · left
    refine ⟨h, ?_⟩
    intro hx
    obtain ⟨a, b, ha, hb, hab⟩ := hx
    have h2 : a * 2 ≤ a * b := Nat.mul_le_mul_left a hb
    rcases h.2 a ⟨b, hab⟩ with h1 | h1
    · omega
    · omega
  · right
    obtain ⟨a, b, hab, ha2, hle⟩ := not_living_split hn h
    exact ⟨h, a, b, ha2, Nat.le_trans ha2 hle, hab⟩

/-! ## The row needs nothing further: the method as a procedure that runs -/

/-- Looks at each `d` below `k` and says whether none of them, from 2 on, goes into `n`. -/
def noneLandsBelow (n : Nat) : Nat → Bool
  | 0 => true
  | k + 1 => noneLandsBelow n k && (decide (k < 2) || decide (n % k ≠ 0))

theorem noneLandsBelow_iff (n : Nat) :
    ∀ k, noneLandsBelow n k = true ↔ ∀ d, d < k → d < 2 ∨ n % d ≠ 0 := by
  intro k
  induction k with
  | zero => simp [noneLandsBelow]
  | succ k ih =>
    simp only [noneLandsBelow, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq, ih]
    constructor
    · intro h d hd
      by_cases hdk : d = k
      · rw [hdk]; exact h.2
      · exact h.1 d (by omega)
    · intro h
      exact ⟨fun d hd => h d (by omega), h k (by omega)⟩

/-- The procedure: a finite going at each place, with nothing brought in. -/
def isLiving (n : Nat) : Bool := decide (2 ≤ n) && noneLandsBelow n n

/-- **The procedure says living exactly where the number is living.** -/
theorem isLiving_iff (n : Nat) : isLiving n = true ↔ Living n := by
  simp only [isLiving, Bool.and_eq_true, decide_eq_true_eq, noneLandsBelow_iff, Living]
  constructor
  · intro h
    refine ⟨h.1, fun d hd => ?_⟩
    have hdle : d ≤ n := Nat.le_of_dvd (by omega) hd
    have hmod : n % d = 0 := Nat.mod_eq_zero_of_dvd hd
    by_cases hdn : d = n
    · exact Or.inr hdn
    · rcases h.2 d (by omega) with h2 | h2
      · have hd0 : d ≠ 0 := by
          intro e
          rw [e] at hd
          have := Nat.eq_zero_of_zero_dvd hd
          omega
        exact Or.inl (by omega)
      · exact absurd hmod h2
  · intro h
    refine ⟨h.1, fun d hd => ?_⟩
    by_cases h2 : d < 2
    · exact Or.inl h2
    · refine Or.inr (fun hmod => ?_)
      have hdvd : d ∣ n := Nat.dvd_of_mod_eq_zero hmod
      rcases h.2 d hdvd with h1 | h1
      · omega
      · omega

/-! ## Living numbers are found past every place -/

/-- All the numbers from 1 to `n`, by each other. -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem fact_pos : ∀ n, 1 ≤ fact n := by
  intro n
  induction n with
  | zero => exact Nat.le_refl 1
  | succ n ih =>
    show 0 < (n + 1) * fact n
    exact Nat.mul_pos (Nat.succ_pos n) ih

theorem dvd_fact : ∀ n d, 1 ≤ d → d ≤ n → d ∣ fact n := by
  intro n
  induction n with
  | zero => intro d h1 h2; omega
  | succ n ih =>
    intro d h1 h2
    by_cases h : d = n + 1
    · rw [h]
      show n + 1 ∣ (n + 1) * fact n
      exact Nat.dvd_mul_right (n + 1) (fact n)
    · have hd : d ∣ fact n := ih d h1 (by omega)
      show d ∣ (n + 1) * fact n
      exact Nat.dvd_trans hd (Nat.dvd_mul_left (fact n) (n + 1))

/-- **Past every place there is a living number.** -/
theorem living_past_every_place (n : Nat) : ∃ p, n < p ∧ Living p := by
  have hf := fact_pos n
  have hN : 2 ≤ fact n + 1 := by omega
  obtain ⟨p, hp, hpN⟩ := exists_living_dvd (fact n + 1) hN
  refine ⟨p, ?_, hp⟩
  apply Classical.byContradiction
  intro hle
  have hp2 : 2 ≤ p := hp.1
  have hpf : p ∣ fact n := dvd_fact n p (by omega) (by omega)
  have hp1 : p ∣ 1 := (Nat.dvd_add_right hpf).mp hpN
  have : p ≤ 1 := Nat.le_of_dvd (by decide) hp1
  omega

/-! ## The run leaves nothing open: the living are the same in every sequencing -/

/-- The natural numbers are a sequencing, so one exists. -/
def natSequencing : Sequencing Nat where
  zero := 0
  next := Nat.succ
  next_ne_zero := Nat.succ_ne_zero
  next_inj := fun _ _ h => Nat.succ.inj h
  nothing_apart := fun P h0 hs x => by
    induction x with
    | zero => exact h0
    | succ x ih => exact hs x ih

/-- A sequencing with beside and by, each given by next alone. -/
structure Arithmetic (X : Type) extends Sequencing X where
  add : X → X → X
  mul : X → X → X
  add_zero : ∀ x, add x zero = x
  add_next : ∀ x y, add x (next y) = next (add x y)
  mul_zero : ∀ x, mul x zero = zero
  mul_next : ∀ x y, mul x (next y) = add (mul x y) x

/-- The natural numbers with their own beside and by are one, so one exists. -/
def natArithmetic : Arithmetic Nat where
  toSequencing := natSequencing
  add := Nat.add
  mul := Nat.mul
  add_zero := fun _ => rfl
  add_next := fun _ _ => rfl
  mul_zero := fun _ => rfl
  mul_next := fun _ _ => rfl

/-- The matching carries beside to beside. -/
theorem walk_add {X : Type} (A : Arithmetic X) (m n : Nat) :
    walk A.toSequencing (m + n)
      = A.add (walk A.toSequencing m) (walk A.toSequencing n) := by
  induction n with
  | zero =>
    show walk A.toSequencing m = A.add (walk A.toSequencing m) A.zero
    rw [A.add_zero]
  | succ n ih =>
    show A.next (walk A.toSequencing (m + n))
      = A.add (walk A.toSequencing m) (A.next (walk A.toSequencing n))
    rw [A.add_next, ih]

/-- The matching carries by to by. -/
theorem walk_mul {X : Type} (A : Arithmetic X) (m n : Nat) :
    walk A.toSequencing (m * n)
      = A.mul (walk A.toSequencing m) (walk A.toSequencing n) := by
  induction n with
  | zero =>
    show A.zero = A.mul (walk A.toSequencing m) A.zero
    rw [A.mul_zero]
  | succ n ih =>
    show walk A.toSequencing (m * n + m)
      = A.mul (walk A.toSequencing m) (A.next (walk A.toSequencing n))
    rw [A.mul_next, walk_add, ih]

/-- Living, said inside any sequencing in its own beside and by. -/
def LivingIn {X : Type} (A : Arithmetic X) (x : X) : Prop :=
  x ≠ A.zero ∧ x ≠ A.next A.zero ∧ ∀ a b, A.mul a b = x → a = A.next A.zero ∨ a = x

/-- **The living are the same in every sequencing**: a place of any sequencing is living
there exactly when the count that arrives at it is a living number. -/
theorem living_same_in_every_sequencing {X : Type} (A : Arithmetic X) (n : Nat) :
    LivingIn A (walk A.toSequencing n) ↔ Living n := by
  have inj := walk_injective A.toSequencing
  have surj := walk_surjective A.toSequencing
  have w0 : walk A.toSequencing 0 = A.zero := rfl
  have w1 : walk A.toSequencing 1 = A.next A.zero := rfl
  constructor
  · intro h
    obtain ⟨h0, h1, hall⟩ := h
    have hn0 : n ≠ 0 := fun e => h0 (by rw [e]; exact w0)
    have hn1 : n ≠ 1 := fun e => h1 (by rw [e]; exact w1)
    refine ⟨by omega, fun d hd => ?_⟩
    obtain ⟨c, hc⟩ := hd
    have hmul : A.mul (walk A.toSequencing d) (walk A.toSequencing c)
        = walk A.toSequencing n := by
      rw [hc, walk_mul]
    rcases hall _ _ hmul with e | e
    · exact Or.inl (inj d 1 (e.trans w1.symm))
    · exact Or.inr (inj d n e)
  · intro h
    obtain ⟨hn, hall⟩ := h
    refine ⟨?_, ?_, ?_⟩
    · intro e
      have := inj n 0 (e.trans w0.symm)
      omega
    · intro e
      have := inj n 1 (e.trans w1.symm)
      omega
    · intro a b hab
      obtain ⟨d, hd⟩ := surj a
      obtain ⟨c, hc⟩ := surj b
      rw [← hd, ← hc, ← walk_mul] at hab
      have hdc : d * c = n := inj _ _ hab
      rcases hall d ⟨c, hdc.symm⟩ with e | e
      · left; rw [← hd, e]; exact w1
      · right; rw [← hd, e]

/-! ## By inversion: all that is true of the living numbers, and the only set it fits -/

/-- The set the procedure leaves is the set of living numbers. -/
theorem method_set_eq : (fun n => isLiving n = true) = Living :=
  funext (fun n => propext (isLiving_iff n))

/-- **Whatever is true of the living numbers is true of what the method leaves.**
This holds for every property of a set of numbers, found or not yet found. -/
theorem method_holds_all (P : (Nat → Prop) → Prop) (h : P Living) :
    P (fun n => isLiving n = true) := by
  have e := method_set_eq
  rw [e]
  exact h

/-- The least-method property of a set: it reaches, and it lies inside every set that reaches. -/
def IsLeastMethod (S : Nat → Prop) : Prop :=
  Reaches S ∧ ∀ T : Nat → Prop, Reaches T → ∀ s, S s → T s

theorem living_isLeastMethod : IsLeastMethod Living :=
  ⟨living_reaches, fun T hT p hp => living_in_every_method T hT p hp⟩

/-- **By inversion.** Take any collection `K` of properties of sets of numbers, all true of
the living numbers, that includes the least-method property. Then all of `K` holds of the
living numbers, and any set of which all of `K` holds together is the living numbers. -/
theorem only_set_for_all_known (K : ((Nat → Prop) → Prop) → Prop)
    (htrue : ∀ P, K P → P Living) (hpin : K IsLeastMethod) :
    (∀ P, K P → P Living) ∧ ∀ S : Nat → Prop, (∀ P, K P → P S) → S = Living := by
  refine ⟨htrue, fun S hS => ?_⟩
  have h := hS IsLeastMethod hpin
  exact funext (fun n => propext (least_method_unique S h.1 h.2 n))

/-- **The same, said of the method.** All of `K` holds of the set the procedure leaves, and
any set of which all of `K` holds together is that set. -/
theorem method_is_the_only_set (K : ((Nat → Prop) → Prop) → Prop)
    (htrue : ∀ P, K P → P Living) (hpin : K IsLeastMethod) :
    (∀ P, K P → P (fun n => isLiving n = true)) ∧
    ∀ S : Nat → Prop, (∀ P, K P → P S) → S = (fun n => isLiving n = true) := by
  have e := method_set_eq
  rw [e]
  exact only_set_for_all_known K htrue hpin

/-! ## There is exactly one method -/

/-- **There is exactly one method.** One set of numbers reaches every number from 2 on and
lies inside every set that does. It exists, and any set that does this is that set. -/
theorem exactly_one_method :
    ∃ S : Nat → Prop, IsLeastMethod S ∧ ∀ T : Nat → Prop, IsLeastMethod T → T = S :=
  ⟨Living, living_isLeastMethod,
    fun T hT => funext (fun n => propext (least_method_unique T hT.1 hT.2 n))⟩

/-- **Any two procedures that carry it out say the same at every number.** -/
theorem procedures_agree (f g : Nat → Bool)
    (hf : ∀ n, f n = true ↔ Living n) (hg : ∀ n, g n = true ↔ Living n) : f = g :=
  funext (fun n => Bool.eq_iff_iff.mpr ((hf n).trans (hg n).symm))

/-! ## Direction: next from no thing, and prior back through the place reached -/

/-- **The two directions.** From no thing there is one direction, next, and no prior. From each
other place there are two: next, and one prior, the one place through which it was reached. -/
theorem the_two_directions {X : Type} (S : Sequencing X) :
    (∀ y, S.next y ≠ S.zero) ∧
    (∀ x, x ≠ S.zero → ∃ y, S.next y = x ∧ ∀ z, S.next z = x → z = y) := by
  refine ⟨S.next_ne_zero, fun x hx => ?_⟩
  obtain ⟨n, hn⟩ := walk_surjective S x
  cases n with
  | zero => exact absurd (hn.symm.trans (show walk S 0 = S.zero from rfl)) hx
  | succ m =>
    refine ⟨walk S m, hn, fun z hz => ?_⟩
    exact S.next_inj z (walk S m) (hz.trans hn.symm)

end LivingPrimes

/-! ## What each theorem rests on -/

#print axioms LivingPrimes.the_two_directions

#print axioms LivingPrimes.exactly_one_method
#print axioms LivingPrimes.procedures_agree

#print axioms LivingPrimes.method_holds_all
#print axioms LivingPrimes.method_is_the_only_set

#print axioms LivingPrimes.living_or_crossing
#print axioms LivingPrimes.isLiving_iff
#print axioms LivingPrimes.living_past_every_place
#print axioms LivingPrimes.living_same_in_every_sequencing

#print axioms LivingPrimes.numbering_unique
#print axioms LivingPrimes.living_is_the_least_method
#print axioms LivingPrimes.least_method_unique
#print axioms LivingPrimes.living_iff_left
