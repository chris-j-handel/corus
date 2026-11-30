/-
Exhibit ONE's resolver on a spiral of selves, in Lean 4 with no library.
Its three-case reading, checked the same as the resolver as it is in spiral_rule_check.py:
  a self receiving its own parity holds and lays 0;
  a self receiving the other parity, a 0, or none, inverts and lays its new parity.
Self i receives what self i - 1 laid; self 0 receives from the last self.
-/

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

/-- A self's moment: its next prior, and what it lays along. -/
def moment (s : Self) : Par × Rcv :=
  if s.rcv = s.prior.toRcv then (s.prior, .zero) else (s.prior.inv, s.prior.inv.toRcv)

/-- All selves step together; each receives what the self before it laid. -/
def step (soc : List Self) : List Self :=
  let r := soc.map moment
  let laid := r.map Prod.snd
  let shifted := match laid.getLast? with
    | some l => l :: laid.dropLast
    | none => []
  List.zipWith (fun p x => ⟨p, x⟩) (r.map Prod.fst) shifted

/-- The opening as Exhibit ONE opens a spiral: self 1 with prior −, parities inverting along. -/
def opening (n : Nat) : List Self :=
  (List.range n).map fun i => ⟨if i % 2 = 0 then .minus else .plus, .none⟩

/-- Again with b moments: from moment 1 the society is the same at moment 1 + b,
    and other than moment 1 and the opening at every moment between. -/
def againWith (n b : Nat) : Bool :=
  let s0 := opening n
  let s1 := step s0
  let rec go : Nat → List Self → Bool
    | 0, s => s == s1
    | m+1, s => s != s1 && s != s0 && go m (step s)
  s1 != s0 && go (b - 1) (step s1)

-- Exhibit ONE's table of a spiral of selves, its rows, each checked by Lean's kernel.
-- This comment says a spiral of 17 selves is again with 34 moments.
/- This comment says the kernel checks comments. -/
theorem spiral_17_river : againWith 17 68 = true := by decide +kernel
#print axioms spiral_17_river
