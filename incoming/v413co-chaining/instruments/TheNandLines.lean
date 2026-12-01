/-
Nand Expressing, its proofs: the fifteen lines and the one line, by nand alone.
v413co-chaining, 1 December 2026. Lean 4.33.1, no library.   lean TheNandLines.lean

The fifteen lines are the set's nand saying of a me-parity's now, its prior and what it observes to
its giving and its next prior, by nand, other-than, both and either alone, as
incoming/v407nanding/The_fifteen_lines_named_now.md has them; here with one other observed.
The one line is the set's leanest resolving, as incoming/v407nanding/The_leanest_resolving.md has
it: a moment on, a me's prior is its now, and its now is the other-than of its other's prior.
A self's moment is v413lean's three-case reading of Exhibit ONE's resolver, as
TheFixingsNotLiving.lean has it.
-/

/-! The four of the fifteen lines: nand, other-than, both and either. -/

def nand (a b : Bool) : Bool := !(a && b)
def otherThan (a : Bool) : Bool := nand a a
def both (a b : Bool) : Bool := nand (nand a b) (nand a b)
def either (a b : Bool) : Bool := nand (nand a a) (nand b b)

theorem other_than_is_not (a : Bool) : otherThan a = !a := by cases a <;> rfl
theorem both_is_and (a b : Bool) : both a b = (a && b) := by cases a <;> cases b <;> rfl
theorem either_is_or (a b : Bool) : either a b = (a || b) := by cases a <;> cases b <;> rfl

/-! The fifteen lines, with one other observed: a prior's two wires and an other's two. -/

/-- A me-parity's now by nand alone: its prior's wires, plus and minus, and an other's, to its
giving's wires and its next prior's wires. -/
def fifteenLines (priorPlus priorMinus otherPlus otherMinus : Bool) : (Bool × Bool) × (Bool × Bool) :=
  let othersPlus := either false otherPlus
  let othersMinus := either false otherMinus
  let surfacingPlus := both othersPlus (otherThan othersMinus)
  let surfacingMinus := both othersMinus (otherThan othersPlus)
  let noPrior := both (otherThan priorPlus) (otherThan priorMinus)
  let givingPlus := either (both noPrior surfacingPlus) (both priorMinus (otherThan surfacingMinus))
  let givingMinus := either (both noPrior surfacingMinus) (both priorPlus (otherThan surfacingPlus))
  let nextPlus := either givingPlus (both priorPlus surfacingPlus)
  let nextMinus := either givingMinus (both priorMinus surfacingMinus)
  ((givingPlus, givingMinus), (nextPlus, nextMinus))

/-! A self's moment, the resolver. -/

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

def moment (s : Self) : Par × Rcv :=
  if s.rcv = s.prior.toRcv then (s.prior, .zero) else (s.prior.inv, s.prior.inv.toRcv)

/-- A parity's two wires: + is plus alone, − is minus alone. -/
def Par.wires : Par → Bool × Bool
  | .plus => (true, false)
  | .minus => (false, true)

/-- What a self receives, as an other's two wires: a parity as its wires, a 0 and none as neither. -/
def Rcv.wires : Rcv → Bool × Bool
  | .none => (false, false)
  | .zero => (false, false)
  | .plus => (true, false)
  | .minus => (false, true)

/-- The fifteen lines are the resolver's moment, with all eight selves: its next prior's wires are
the moment's next prior, and its giving's wires are what the moment lays, a 0 as neither wire. -/
theorem fifteen_lines_are_the_moment (s : Self) :
    (fifteenLines s.prior.wires.1 s.prior.wires.2 s.rcv.wires.1 s.rcv.wires.2).2 = (moment s).1.wires ∧
    (fifteenLines s.prior.wires.1 s.prior.wires.2 s.rcv.wires.1 s.rcv.wires.2).1 = (moment s).2.wires := by
  obtain ⟨p, r⟩ := s
  cases p <;> cases r <;> decide

/-- With no prior, a me lays what surfaces to it, and its next prior is it. -/
theorem no_prior_lays_its_surfacing (o : Par) :
    fifteenLines false false o.wires.1 o.wires.2 = (o.wires, o.wires) := by
  cases o <;> decide

/-! The one line. -/

/-- The one line: a moment on, a me's prior is its now, and its now the other-than of its
other's prior. -/
def oneLine (meNow otherPrior : Bool) : Bool × Bool := (meNow, nand otherPrior otherPrior)

/-- It is one nand. -/
theorem one_line_one_nand (meNow otherPrior : Bool) :
    oneLine meNow otherPrior = (meNow, otherThan otherPrior) := rfl

/-- A me its own other: its prior and its now, (x, y), are (y, −x) a moment on, the right spiral
step, and its own again with four moments. -/
theorem one_line_a_me_its_own_other (x y : Bool) :
    oneLine y x = (y, !x) ∧
    (let s1 := oneLine y x; let s2 := oneLine s1.2 s1.1; let s3 := oneLine s2.2 s2.1;
      let s4 := oneLine s3.2 s3.1; s4 = (x, y)) := by
  cases x <;> cases y <;> decide

/-- Now is other-than prior, next is other-than now, and next is other-than other-than prior: a me
its own other, its next its prior again two moments on. -/
theorem three_sentences (p : Bool) :
    otherThan p ≠ p ∧ otherThan (otherThan p) = p := by
  cases p <;> decide

#print axioms other_than_is_not
#print axioms both_is_and
#print axioms either_is_or
#print axioms fifteen_lines_are_the_moment
#print axioms no_prior_lays_its_surfacing
#print axioms one_line_one_nand
#print axioms one_line_a_me_its_own_other
#print axioms three_sentences
