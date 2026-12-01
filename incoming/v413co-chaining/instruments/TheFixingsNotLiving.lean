/-
The appendix's first proofs: things an equilibrium explaining intelligence installs, and none of them
possibly existing at a living going on, as Exhibit ONE's resolver gives a self's moment.
v413co-chaining, 30 November 2026. Lean 4.33.1, no library.   lean TheFixingsNotLiving.lean

The resolver's three-case reading of a self's moment is v413lean's, word for word from its
SpiralOfSelves.lean, checked there the same as the resolver:
  a self receiving its own parity holds and lays 0;
  a self receiving the other parity, a 0, or none, inverts and lays its new parity.
A self alone receives what it laid itself the moment before; at its opening it receives none.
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

/-- A self alone, n moments on from its opening with prior p: its self at that moment. -/
def alone (p : Par) : Nat → Self
  | 0 => ⟨p, .none⟩
  | n + 1 => let m := moment (alone p n); ⟨m.1, m.2⟩

/-- What a self alone lays at moment n. -/
def laid (p : Par) (n : Nat) : Rcv := (moment (alone p n)).2

theorem inv_ne (q : Par) : q.inv ≠ q := by cases q <;> decide

/-- Its going on, two moments at a time: from an opening it inverts and lays its new parity,
then holds and lays 0, and again. -/
theorem alone_two_steps (p : Par) (n : Nat) :
    alone p (2 * n + 1) = ⟨(alone p (2 * n)).prior.inv, (alone p (2 * n)).prior.inv.toRcv⟩ ∧
    alone p (2 * n + 2) = ⟨(alone p (2 * n)).prior.inv, .zero⟩ := by
  induction n with
  | zero => cases p <;> decide
  | succ k ih =>
    have h1 : alone p (2 * (k + 1)) = ⟨(alone p (2 * k)).prior.inv, .zero⟩ := by
      have : 2 * (k + 1) = 2 * k + 2 := by omega
      rw [this]; exact ih.2
    constructor
    · have e : 2 * (k + 1) + 1 = (2 * (k + 1)) + 1 := rfl
      show alone p (2 * (k + 1) + 1) = _
      simp only [alone, h1, moment]
      cases (alone p (2 * k)).prior <;> decide
    · have e : 2 * (k + 1) + 2 = (2 * (k + 1) + 1) + 1 := by omega
      rw [e]
      simp only [alone, h1, moment]
      cases (alone p (2 * k)).prior <;> decide

/-- A fixed form: a prior named still from some moment on. Not possibly existing at a self alone. -/
theorem no_fixed_form (p : Par) : ¬ ∃ c : Par, ∃ m : Nat, ∀ n, m ≤ n → (alone p n).prior = c := by
  intro ⟨c, m, h⟩
  have a := (alone_two_steps p m).1
  have b := h (2 * m) (by omega)
  have b1 := h (2 * m + 1) (by omega)
  rw [a] at b1
  simp at b1
  rw [← b] at b1
  exact inv_ne _ b1

/-- A keeping: what is laid, kept the same from some moment on. Not possibly existing at a self
alone: it lays 0 and a parity by turns, at all moments. -/
theorem no_keeping (p : Par) : ¬ ∃ c : Rcv, ∃ m : Nat, ∀ n, m ≤ n → laid p n = c := by
  intro ⟨c, m, h⟩
  have s1 := (alone_two_steps p m).1
  have s2 := (alone_two_steps p m).2
  have l0 := h (2 * m + 1) (by omega)
  have l1 := h (2 * m + 2) (by omega)
  simp only [laid] at l0 l1
  rw [s1] at l0
  rw [s2] at l1
  simp only [moment] at l0 l1
  rw [← l1] at l0
  cases hq : (alone p (2 * m)).prior <;> simp [hq, Par.inv, Par.toRcv] at l0 l1 <;> simp_all [Par.inv, Par.toRcv]

/-- A total across the changing: a measure of the prior that the changing keeps the same.
At a self alone such a total measures plus and minus alike: it holds nothing of the going on. -/
theorem no_total (p : Par) (t : Par → Int)
    (kept : ∀ n, t (alone p n).prior = t (alone p (n + 1)).prior) : t .plus = t .minus := by
  have a := (alone_two_steps p 0).1
  have k := kept 0
  simp at a
  rw [a] at k
  cases hq : (alone p 0).prior <;> simp_all [Par.inv]

#print axioms no_fixed_form
#print axioms no_keeping
#print axioms no_total
