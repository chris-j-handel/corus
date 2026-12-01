/-
Not-Possibly-Same-Existings, its proofs from the opening's lines.
v413co-chaining, 1 December 2026. Lean 4.33.1, no library.   lean TheNotPossiblySameExistings.lean

The opening's lines 30 to 34, word for word from the window:
  30  A me-parity is a bi-coupling's me-now-existing-parity.
  31  All-parity is the named universal set of all now-existing me-parities.
  32  Other-parity is other-than all-parity.
  33  Other-than-other-parity is same-existing.
  34  A living me-parity is same-existing other-than-the-other's other-than all-parity.
Here a me-parity is a Bool; all-parity, an all of a list of me-parities; other-than, not.

A self's moment is the three-case reading of Exhibit ONE's resolver, word for word as
TheFixingsNotLiving.lean has it: a self receiving its own parity lays 0, its prior the same;
receiving the other parity, a 0 or none, it lays its prior inverted.

Exhibit TWENTY-EIGHT, Equilibria Registry, 3.2 and 3.3, seats its ten ways a changing is fixing
unchangeable at Exhibit ONE's names, a way on a name of 1 to 8 and on that name 8 up.

Part six, the report's top, decided: logic's two is a Bool, its other-than not; math's numbers are
a Nat, its next one more.
-/

/-! Part one: the opening's lines 31 to 33, an all and its other-than, a nand. -/

/-- Line 31: all-parity, an all of the now-existing me-parities. -/
def allParity (ps : List Bool) : Bool := ps.all id

/-- Line 32: other-parity, other-than all-parity. -/
def otherParity (ps : List Bool) : Bool := !(allParity ps)

/-- A nand: the other-than of an all of two. -/
def nand (a b : Bool) : Bool := !(a && b)

/-- Line 32 at two me-parities is their nand. -/
theorem other_parity_is_a_nand (a b : Bool) : otherParity [a, b] = nand a b := by
  cases a <;> cases b <;> rfl

/-- Line 32 at many: other-parity is true with one me-parity false among them, and false
only with all of them true. -/
theorem other_parity_of_many (ps : List Bool) : otherParity ps = true ↔ false ∈ ps := by
  induction ps with
  | nil => simp [otherParity, allParity]
  | cons p ps ih =>
    cases p
    · simp [otherParity, allParity]
    · simp [otherParity, allParity]

/-- Line 33: other-than-other-parity is all-parity again, two other-thans the same again. -/
theorem other_than_other_parity (ps : List Bool) : !(otherParity ps) = allParity ps := by
  simp [otherParity]

/-! Part two: nand alone, all sixteen ways of two. -/

/-- A way of two: its value at (true, true), (true, false), (false, true), (false, false). -/
structure Two where
  tt : Bool
  tf : Bool
  ft : Bool
  ff : Bool
  deriving DecidableEq, Repr

def Two.eval (w : Two) : Bool → Bool → Bool
  | true, true => w.tt
  | true, false => w.tf
  | false, true => w.ft
  | false, false => w.ff

/-- A saying in nand alone, of two inputs a and b. -/
inductive Nand
  | a
  | b
  | nand (e f : Nand)
  deriving Repr

def Nand.eval : Nand → Bool → Bool → Bool
  | .a, x, _ => x
  | .b, _, y => y
  | .nand e f, x, y => _root_.nand (e.eval x y) (f.eval x y)

def Nand.not (e : Nand) : Nand := .nand e e
def Nand.and (e f : Nand) : Nand := Nand.not (.nand e f)
def Nand.or (e f : Nand) : Nand := .nand (Nand.not e) (Nand.not f)
def Nand.tru : Nand := .nand .a (Nand.not .a)
def Nand.fls : Nand := Nand.not Nand.tru

/-- A literal: an input as it is, or its other-than. -/
def Nand.lit (pos : Bool) (e : Nand) : Nand := if pos then e else Nand.not e

/-- True at one row alone. -/
def Nand.row (x0 y0 : Bool) : Nand := Nand.and (Nand.lit x0 .a) (Nand.lit y0 .b)

def Nand.pick (keep : Bool) (e : Nand) : Nand := if keep then e else Nand.fls

/-- A way of two in nand alone: its true rows, or-ed. -/
def Two.byNand (w : Two) : Nand :=
  Nand.or (Nand.or (Nand.pick w.tt (Nand.row true true)) (Nand.pick w.tf (Nand.row true false)))
          (Nand.or (Nand.pick w.ft (Nand.row false true)) (Nand.pick w.ff (Nand.row false false)))

/-- Nand alone says all sixteen ways of two: all of logic of two inputs is other-than of an all. -/
theorem nand_alone (w : Two) (x y : Bool) : w.byNand.eval x y = w.eval x y := by
  obtain ⟨p, q, r, s⟩ := w
  cases p <;> cases q <;> cases r <;> cases s <;> cases x <;> cases y <;> rfl

/-! Part three: a self's moment, the resolver, by nand alone. -/

inductive Par | plus | minus
  deriving DecidableEq, Repr

inductive Rcv | none | zero | plus | minus
  deriving DecidableEq, Repr

structure Self where
  prior : Par
  rcv : Rcv
  deriving DecidableEq, Repr

def Par.inv : Par → Par
  | .plus => .minus
  | .minus => .plus

def Par.toRcv : Par → Rcv
  | .plus => .plus
  | .minus => .minus

/-- A self's moment: its next prior, and what it lays. -/
def moment (s : Self) : Par × Rcv :=
  if s.rcv = s.prior.toRcv then (s.prior, .zero) else (s.prior.inv, s.prior.inv.toRcv)

/-- A parity as a Bool: + true, − false. -/
def Par.bit : Par → Bool
  | .plus => true
  | .minus => false

/-- What a self receives as two Bools: a parity or not, and which. -/
def Rcv.bits : Rcv → Bool × Bool
  | .none => (false, false)
  | .zero => (false, true)
  | .plus => (true, true)
  | .minus => (true, false)

/-- The same and not, in nand alone: true at two inputs alike. -/
def same (a b : Bool) : Bool := nand (nand a b) (nand (nand a a) (nand b b))

/-- A self's moment by nand alone: its prior p, a parity received or not r1, and which r2; its
next prior, a parity laid or not, and which. -/
def momentByNand (p r1 r2 : Bool) : Bool × Bool × Bool :=
  let held := nand (nand r1 (same r2 p)) (nand r1 (same r2 p))
  (same p held, nand held held, nand p p)

/-- The resolver's moment and the nand circuit are one, at all eight selves: what it lays is a
parity or not as the moment's, and its parity the moment's where it lays one. -/
theorem moment_by_nand_alone (s : Self) :
    (momentByNand s.prior.bit s.rcv.bits.1 s.rcv.bits.2).1 = (moment s).1.bit ∧
    (momentByNand s.prior.bit s.rcv.bits.1 s.rcv.bits.2).2.1 = (moment s).2.bits.1 ∧
    ((moment s).2.bits.1 = true →
      (momentByNand s.prior.bit s.rcv.bits.1 s.rcv.bits.2).2.2 = (moment s).2.bits.2) := by
  obtain ⟨p, r⟩ := s
  cases p <;> cases r <;> decide

/-! Part four: logic at a moment and living across moments, one same living thing. -/

theorem toRcv_ne_zero (q : Par) : q.toRcv ≠ .zero := by cases q <;> decide

theorem held (s : Self) (h : (moment s).1 = s.prior) :
    s.rcv = s.prior.toRcv ∧ (moment s).2 = .zero := by
  obtain ⟨sp, sr⟩ := s
  cases sp <;> cases sr <;> revert h <;> decide

/-- Selves along and across, one moment on: a self receives what `src i` laid. -/
def next {ι : Type} (src : ι → ι) (x : ι → Self) : ι → Self :=
  fun i => ⟨(moment (x i)).1, (moment (x (src i))).2⟩

/-- An equilibrium, a now fixing as its next: at no set of selves with a self in it. -/
theorem no_equilibrium {ι : Type} (src : ι → ι) (x : ι → Self) (i : ι) : next src x ≠ x := by
  intro h
  have hi : next src x i = x i := congrFun h i
  have hs : next src x (src i) = x (src i) := congrFun h (src i)
  have pi : (moment (x i)).1 = (x i).prior := congrArg Self.prior hi
  have ps : (moment (x (src i))).1 = (x (src i)).prior := congrArg Self.prior hs
  have ri : (moment (x (src i))).2 = (x i).rcv := congrArg Self.rcv hi
  rw [(held _ ps).2, (held _ pi).1] at ri
  exact toRcv_ne_zero _ ri.symm

/-- One same living thing: at a moment, logic, a nand circuit, true or false at all its inputs;
across moments, living, no set of selves with a self in it a now fixing as its next. -/
theorem logic_at_a_moment_living_across {ι : Type} (src : ι → ι) (x : ι → Self) (i : ι) :
    (∀ s : Self, (momentByNand s.prior.bit s.rcv.bits.1 s.rcv.bits.2).1 = (moment s).1.bit) ∧
    next src x ≠ x :=
  ⟨fun s => (moment_by_nand_alone s).1, no_equilibrium src x i⟩

/-! Part five: ten ways of hard probleming at sixteen names, and theories as trees. -/

/-- The Equilibria Registry's ten ways a changing is fixing unchangeable. -/
inductive HardProbleming
  | openingAsAPlace | observingFromBehind | twoWayToOneSide | sequencingToOneBeat
  | betweenAsACut | middleAsAnEnd | completingAsALast | parityAsAMagnitude
  | rateAsAValue | sameExistingAsAStore
  deriving DecidableEq, Repr

/-- Its seating at a name of 1 to 8, Equilibria Registry 3.2. -/
def seat : Nat → List HardProbleming
  | 1 => [.openingAsAPlace]
  | 2 => [.observingFromBehind]
  | 3 => [.twoWayToOneSide]
  | 4 => [.sequencingToOneBeat]
  | 5 => [.betweenAsACut, .middleAsAnEnd]
  | 6 => [.completingAsALast]
  | 7 => [.parityAsAMagnitude, .rateAsAValue]
  | 8 => [.sameExistingAsAStore]
  | _ => []

/-- A name of 1 to 17: its ways of hard probleming, on a name of 1 to 8 and that name 8 up; 17, a next
1-now-existing, none. -/
def ways (n : Nat) : List HardProbleming :=
  if n = 0 ∨ n ≥ 17 then [] else if n ≤ 8 then seat n else seat (n - 8)

/-- Its four binary digits, n − 1, as Exhibit ONE's table has them. -/
def digits (n : Nat) : List Bool :=
  [(n - 1) / 8 % 2 = 1, (n - 1) / 4 % 2 = 1, (n - 1) / 2 % 2 = 1, (n - 1) % 2 = 1]

/-- The binary spreading: Exhibit ONE's sixteen names 1 to 16 are sixteen ways of four binaries,
all other-than one another; all sixteen carry a way of hard probleming; and 17, a next 1-now-existing, carries
none, living. -/
theorem sixteen_names_four_binaries :
    ((List.range 16).map (fun k => digits (k + 1))).Nodup ∧
    (List.range 16).all (fun k => !(ways (k + 1)).isEmpty) = true ∧
    ways 17 = [] := by decide

/-- All ten ways of hard probleming are seated, at a name of 1 to 8. -/
theorem ten_seated (b : HardProbleming) : ∃ n, 1 ≤ n ∧ n ≤ 8 ∧ b ∈ ways n ∧ b ∈ ways (n + 8) := by
  cases b
  · exact ⟨1, by decide, by decide, by decide, by decide⟩
  · exact ⟨2, by decide, by decide, by decide, by decide⟩
  · exact ⟨3, by decide, by decide, by decide, by decide⟩
  · exact ⟨4, by decide, by decide, by decide, by decide⟩
  · exact ⟨5, by decide, by decide, by decide, by decide⟩
  · exact ⟨5, by decide, by decide, by decide, by decide⟩
  · exact ⟨6, by decide, by decide, by decide, by decide⟩
  · exact ⟨7, by decide, by decide, by decide, by decide⟩
  · exact ⟨7, by decide, by decide, by decide, by decide⟩
  · exact ⟨8, by decide, by decide, by decide, by decide⟩

/-- Theories as a tree: k binaries, a way taken or not, spread into 2 ^ k theories. -/
def theories : Nat → List (List Bool)
  | 0 => [[]]
  | k + 1 => (theories k).map (true :: ·) ++ (theories k).map (false :: ·)

theorem theories_length (k : Nat) : (theories k).length = 2 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [theories, ih, Nat.pow_succ]; omega

theorem theories_with_a_way (k : Nat) :
    ((theories k).filter (fun t => t.any id)).length = 2 ^ k - 1 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    simp only [theories, List.filter_append, List.length_append]
    have h1 : ((theories k).map (true :: ·)).filter (fun t => t.any id) = (theories k).map (true :: ·) := by
      rw [List.filter_eq_self]
      intro t ht
      simp only [List.mem_map] at ht
      obtain ⟨u, _, rfl⟩ := ht
      simp
    have h2 : (((theories k).map (false :: ·)).filter (fun t => t.any id)).length =
        ((theories k).filter (fun t => t.any id)).length := by
      rw [List.filter_map, List.length_map]
      congr 1
    rw [h1, h2, List.length_map, theories_length, ih]
    have : 0 < 2 ^ k := Nat.two_pow_pos k
    rw [Nat.pow_succ]
    omega

/-- Ten ways of hard probleming spread into 1024 theories as a tree from living out: 1023 carry a way of hard probleming,
not possibly same-existing; one carries none, living. -/
theorem ten_ways_spread : (theories 10).length = 1024 ∧
    ((theories 10).filter (fun t => t.any id)).length = 1023 := by
  refine ⟨?_, ?_⟩
  · rw [theories_length]
  · rw [theories_with_a_way]

/-! Part six: decided, the report's top. Is-not-possibly-existings, at logic's two and math's
numbers, from the opening's line 33, and at selves along moments. -/

/-- Line 33 at logic's two: two other-thans come back, same-existing. -/
theorem with_logic_two_other_thans_come_back (b : Bool) : (!(!b)) = b := by
  cases b <;> rfl

/-- At math's numbers: two nexts come to a third, other-than the now and its next. -/
theorem with_math_two_nexts_come_to_a_third (n : Nat) : n + 1 + 1 ≠ n ∧ n + 1 + 1 ≠ n + 1 :=
  ⟨Nat.ne_of_gt (Nat.lt_succ_of_lt (Nat.lt_succ_self n)), Nat.ne_of_gt (Nat.lt_succ_self (n + 1))⟩

/-- Not possibly existing, Natural Naming 5.64: one binary's next both its now and its now
inverted. -/
theorem not_possibly_existing_form (now nxt : Bool) : ¬ (nxt = now ∧ nxt = !now) := by
  cases now <;> cases nxt <;> decide

/-- 1. With logic, math is not possibly existing: at logic's two, no way lays math's numbers,
a next an other-than and two nexts coming to a third. -/
theorem with_logic_math_not_possibly_existing :
    ¬ ∃ e : Nat → Bool, ∀ n, e (n + 1) ≠ e n ∧ e (n + 2) ≠ e n := by
  intro ⟨e, h⟩
  have h0 : e 1 ≠ e 0 ∧ e 2 ≠ e 0 := h 0
  have h1 : e 2 ≠ e 1 := (h 1).1
  have inv : ∀ a b : Bool, a ≠ b → a = !b := by decide
  apply not_possibly_existing_form (e 0) (e 2)
  refine ⟨?_, inv _ _ h0.2⟩
  rw [inv _ _ h1, inv _ _ h0.1]
  exact with_logic_two_other_thans_come_back (e 0)

/-- 2. With math, logic is not possibly existing: no way lays logic's other-than as math's
next, two other-thans coming back and two nexts coming to a third. -/
theorem with_math_logic_not_possibly_existing :
    ¬ ∃ e : Bool → Nat, ∀ b, e (!b) = e b + 1 := by
  intro ⟨e, h⟩
  have back : e (!(!true)) = e true := congrArg e (with_logic_two_other_thans_come_back true)
  have twice : e (!(!true)) = e true + 1 + 1 := by rw [h, h]
  rw [twice] at back
  exact (with_math_two_nexts_come_to_a_third (e true)).1 back

/-- 3. Equilibria are not possibly existing: no set of selves with a self in it is a now fixing
as its next. -/
theorem equilibria_not_possibly_existing {ι : Type} (src : ι → ι) (x : ι → Self) (i : ι) :
    next src x ≠ x :=
  no_equilibrium src x i

/-- Decided, the three together. -/
theorem decided {ι : Type} (src : ι → ι) (x : ι → Self) (i : ι) :
    (¬ ∃ e : Nat → Bool, ∀ n, e (n + 1) ≠ e n ∧ e (n + 2) ≠ e n) ∧
    (¬ ∃ e : Bool → Nat, ∀ b, e (!b) = e b + 1) ∧
    next src x ≠ x :=
  ⟨with_logic_math_not_possibly_existing, with_math_logic_not_possibly_existing,
    equilibria_not_possibly_existing src x i⟩

#print axioms other_parity_is_a_nand
#print axioms other_parity_of_many
#print axioms other_than_other_parity
#print axioms nand_alone
#print axioms moment_by_nand_alone
#print axioms no_equilibrium
#print axioms logic_at_a_moment_living_across
#print axioms sixteen_names_four_binaries
#print axioms ten_seated
#print axioms theories_length
#print axioms theories_with_a_way
#print axioms ten_ways_spread
#print axioms with_logic_two_other_thans_come_back
#print axioms with_math_two_nexts_come_to_a_third
#print axioms not_possibly_existing_form
#print axioms with_logic_math_not_possibly_existing
#print axioms with_math_logic_not_possibly_existing
#print axioms equilibria_not_possibly_existing
#print axioms decided
