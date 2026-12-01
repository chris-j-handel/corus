/-
The appendix's proofs: the fixings an equilibrium explaining intelligence installs, all of them
dissolving at a collecting, selves along and across, as Exhibit ONE's resolver gives a self's
moment. v413co-chaining, 30 November 2026. Lean 4.33.1, no library.   lean TheFixingsNotLiving.lean

The resolver's three-case reading of a self's moment is v413lean's, word for word from its
SpiralOfSelves.lean, checked there the same as the resolver:
  a self receiving its own parity holds and lays 0;
  a self receiving the other parity, a 0, or none, inverts and lays its new parity.
A self alone receives what it laid itself the moment before; at its opening it receives none.
A collecting is selves along and across: a self receives what one self laid the moment before.

Natural Intelligence names five fixings, a size, a fixing form, a total, a common beat and a
record beside a thing, all of them a second now, a form still from beside, only a naming; and an equilibrium a now fixing as its next. Exhibit TWENTY-FOUR's rigorizer adds their
one doer. The six are proved here at no self, at the kernel, and the equilibrium at no set of
selves with a self in it: still only at no-thing.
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
then lays 0, its prior the same, and again. -/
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

/-- A store: what is laid, the same from some moment on. Not possibly existing at a self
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

/-- A total: a measure of the prior, the same at all its moments.
At a self alone such a total measures plus and minus alike: it names no thing of the going on. -/
theorem no_total (p : Par) (t : Par → Int)
    (kept : ∀ n, t (alone p n).prior = t (alone p (n + 1)).prior) : t .plus = t .minus := by
  have a := (alone_two_steps p 0).1
  have k := kept 0
  simp at a
  rw [a] at k
  cases hq : (alone p 0).prior <;> simp_all [Par.inv]

/-! A collecting: selves along and across, double-double bubble-bubbling in a right spiral,
and the six fixings dissolving at it. -/

theorem inv_inv (q : Par) : q.inv.inv = q := by cases q <;> rfl

theorem toRcv_ne_zero (q : Par) : q.toRcv ≠ .zero := by cases q <;> decide

/-- A self's next prior is its prior or its prior inverted: one inversion or none. -/
theorem one_inversion_or_none (s : Self) :
    (moment s).1 = s.prior ∨ (moment s).1 = s.prior.inv := by
  obtain ⟨sp, sr⟩ := s
  cases sp <;> cases sr <;> decide

/-- A self whose prior goes on the same received its own parity, and lays 0. -/
theorem held (s : Self) (h : (moment s).1 = s.prior) :
    s.rcv = s.prior.toRcv ∧ (moment s).2 = .zero := by
  obtain ⟨sp, sr⟩ := s
  cases sp <;> cases sr <;> revert h <;> decide

/-- A self laying 0 has its prior going on the same. -/
theorem lays_zero_held (s : Self) (h : (moment s).2 = .zero) : (moment s).1 = s.prior := by
  obtain ⟨sp, sr⟩ := s
  cases sp <;> cases sr <;> revert h <;> decide

/-- No self lays none. -/
theorem lays_not_none (s : Self) : (moment s).2 ≠ .none := by
  obtain ⟨sp, sr⟩ := s
  cases sp <;> cases sr <;> decide

/-- A doer applying from outside: a parity laid at two moments running. No self lays one,
whatever it receives between: a doer is no self. -/
theorem no_doer (s : Self) (r : Rcv) (q : Par) (h : (moment s).2 = q.toRcv) :
    (moment ⟨(moment s).1, r⟩).2 ≠ q.toRcv := by
  obtain ⟨sp, sr⟩ := s
  cases sp <;> cases sr <;> cases r <;> cases q <;> revert h <;> decide

/-- A collecting: selves along and across, n moments on from their opening. At its opening a
self receives none; then it receives what `src i` laid the moment before: along, the self
before it; across, its other; alone, itself. -/
def collecting {ι : Type} (src : ι → ι) (op : ι → Par) : Nat → ι → Self
  | 0, i => ⟨op i, .none⟩
  | n + 1, i => ⟨(moment (collecting src op n i)).1, (moment (collecting src op n (src i))).2⟩

/-- What a self of a collecting lays at moment n. -/
def lays {ι : Type} (src : ι → ι) (op : ι → Par) (n : Nat) (i : ι) : Rcv :=
  (moment (collecting src op n i)).2

/-- A fixed form: a prior named still from some moment on. At no self of a collecting: it needs
its parity received at two moments running, and no self lays one parity at two moments running. -/
theorem no_fixed_form_collecting {ι : Type} (src : ι → ι) (op : ι → Par) (i : ι) :
    ¬ ∃ c : Par, ∃ m : Nat, ∀ n, m ≤ n → (collecting src op n i).prior = c := by
  intro ⟨c, m, h⟩
  have k1 : (moment (collecting src op (m + 1) i)).1 = (collecting src op (m + 1) i).prior := by
    have a : (collecting src op (m + 2) i).prior = c := h (m + 2) (by omega)
    have b : (collecting src op (m + 1) i).prior = c := h (m + 1) (by omega)
    rw [b]; exact a
  have k2 : (moment (collecting src op (m + 2) i)).1 = (collecting src op (m + 2) i).prior := by
    have a : (collecting src op (m + 3) i).prior = c := h (m + 3) (by omega)
    have b : (collecting src op (m + 2) i).prior = c := h (m + 2) (by omega)
    rw [b]; exact a
  have r1 := (held _ k1).1
  have r2 := (held _ k2).1
  rw [h (m + 1) (by omega)] at r1
  rw [h (m + 2) (by omega)] at r2
  have r1' : (moment (collecting src op m (src i))).2 = c.toRcv := r1
  have r2' : (moment ⟨(moment (collecting src op m (src i))).1,
      (moment (collecting src op m (src (src i)))).2⟩).2 = c.toRcv := r2
  exact no_doer _ _ c r1' r2'

/-- A store: what a self lays, the same from some moment on. At no self of a collecting. -/
theorem no_keeping_collecting {ι : Type} (src : ι → ι) (op : ι → Par) (i : ι) :
    ¬ ∃ c : Rcv, ∃ m : Nat, ∀ n, m ≤ n → lays src op n i = c := by
  intro ⟨c, m, h⟩
  cases c with
  | none => exact lays_not_none _ (h m (Nat.le_refl m))
  | zero =>
    apply no_fixed_form_collecting src op i
    refine ⟨(collecting src op m i).prior, m, ?_⟩
    have key : ∀ d, (collecting src op (m + d) i).prior = (collecting src op m i).prior := by
      intro d
      induction d with
      | zero => rfl
      | succ k ih =>
        have z : (moment (collecting src op (m + k) i)).2 = .zero := h (m + k) (by omega)
        have e := lays_zero_held _ z
        show (moment (collecting src op (m + k) i)).1 = _
        rw [e]; exact ih
    intro n hn
    have := key (n - m)
    rwa [show m + (n - m) = n by omega] at this
  | plus => exact no_doer _ _ .plus (h m (Nat.le_refl m)) (h (m + 1) (by omega))
  | minus => exact no_doer _ _ .minus (h m (Nat.le_refl m)) (h (m + 1) (by omega))

/-- A total: a measure of a self's prior, the same at all its moments. At a self of a collecting
it measures + and − alike: it names no thing of the going on. -/
theorem no_total_collecting {ι : Type} (src : ι → ι) (op : ι → Par) (i : ι) (t : Par → Int)
    (kept : ∀ n, t (collecting src op n i).prior = t (collecting src op (n + 1) i).prior) :
    t .plus = t .minus := by
  refine Decidable.byContradiction fun hne => ?_
  apply no_fixed_form_collecting src op i
  refine ⟨(collecting src op 0 i).prior, 0, ?_⟩
  have key : ∀ n, (collecting src op n i).prior = (collecting src op 0 i).prior := by
    intro n
    induction n with
    | zero => rfl
    | succ k ih =>
      rcases one_inversion_or_none (collecting src op k i) with e | e
      · show (moment (collecting src op k i)).1 = _
        rw [e]; exact ih
      · exfalso
        have kk := kept k
        have e' : (collecting src op (k + 1) i).prior = (collecting src op k i).prior.inv := e
        rw [e'] at kk
        apply hne
        cases hq : (collecting src op k i).prior <;> rw [hq] at kk <;> simp [Par.inv] at kk <;> omega
  intro n _
  exact key n

/-- A size: a partway between + and −, a ground measured against. A parity is + or −, with no
partway; two inversions are the same again; a self's next prior is its prior or one inversion
of it; and a ground, a fixed form, is at no self of a collecting. -/
theorem no_size :
    (∀ q : Par, q = .plus ∨ q = .minus) ∧ (∀ q : Par, q.inv.inv = q) ∧
    (∀ s : Self, (moment s).1 = s.prior ∨ (moment s).1 = s.prior.inv) :=
  ⟨fun q => by cases q <;> simp, inv_inv, one_inversion_or_none⟩

/-- With code, selves alike go along and across as one self alone: one list. -/
theorem alike_as_alone {ι : Type} (src : ι → ι) (p : Par) :
    ∀ n i, collecting src (fun _ => p) n i = alone p n := by
  intro n
  induction n with
  | zero => intro i; rfl
  | succ k ih =>
    intro i
    show (⟨(moment (collecting src (fun _ => p) k i)).1,
      (moment (collecting src (fun _ => p) k (src i))).2⟩ : Self) = alone p (k + 1)
    rw [ih i, ih (src i)]
    rfl

/-- The right spiral: a self's prior and its next, a pair (x, y), step to (y, −x). -/
theorem right_spiral (p : Par) (n : Nat) :
    (alone p (n + 2)).prior = (alone p n).prior.inv := by
  obtain ⟨k, rfl | rfl⟩ : ∃ k, n = 2 * k ∨ n = 2 * k + 1 := ⟨n / 2, by omega⟩
  · rw [(alone_two_steps p k).2]
  · have a := (alone_two_steps p k).1
    have b := (alone_two_steps p k).2
    have c := (alone_two_steps p (k + 1)).1
    have e : 2 * k + 1 + 2 = 2 * (k + 1) + 1 := by omega
    rw [e, c, a]
    have e2 : 2 * (k + 1) = 2 * k + 2 := by omega
    rw [e2, b]

/-- Double-double: two binaries, a prior and its next, and their four, other-than one another in
four moments, and the same again four moments on. -/
theorem double_double (p : Par) (n : Nat) :
    (alone p (n + 4)).prior = (alone p n).prior ∧
    (alone p (n + 5)).prior = (alone p (n + 1)).prior ∧
    [((alone p n).prior, (alone p (n + 1)).prior),
     ((alone p (n + 1)).prior, (alone p (n + 2)).prior),
     ((alone p (n + 2)).prior, (alone p (n + 3)).prior),
     ((alone p (n + 3)).prior, (alone p (n + 4)).prior)].Nodup := by
  have h2 := right_spiral p n
  have h3 : (alone p (n + 3)).prior = (alone p (n + 1)).prior.inv := right_spiral p (n + 1)
  have h4 : (alone p (n + 4)).prior = (alone p (n + 2)).prior.inv := right_spiral p (n + 2)
  have h5 : (alone p (n + 5)).prior = (alone p (n + 3)).prior.inv := right_spiral p (n + 3)
  have hy : (alone p (n + 1)).prior = (alone p n).prior ∨
      (alone p (n + 1)).prior = (alone p n).prior.inv := one_inversion_or_none (alone p n)
  rw [h5, h4, h3, h2]
  generalize (alone p n).prior = x at hy ⊢
  generalize (alone p (n + 1)).prior = y at hy ⊢
  revert hy
  cases x <;> cases y <;> decide

/-- Bubble-bubbling: a prior inverted and then the same, again and again. -/
theorem bubble_bubbling (p : Par) (k : Nat) :
    (alone p (2 * k + 1)).prior ≠ (alone p (2 * k)).prior ∧
    (alone p (2 * k + 2)).prior = (alone p (2 * k + 1)).prior := by
  rw [(alone_two_steps p k).1, (alone_two_steps p k).2]
  exact ⟨inv_ne _, rfl⟩

/-- A self's form, one of eight. -/
def form : Self → Nat
  | ⟨.plus, .none⟩ => 0
  | ⟨.plus, .zero⟩ => 1
  | ⟨.plus, .plus⟩ => 2
  | ⟨.plus, .minus⟩ => 3
  | ⟨.minus, .none⟩ => 4
  | ⟨.minus, .zero⟩ => 5
  | ⟨.minus, .plus⟩ => 6
  | ⟨.minus, .minus⟩ => 7

theorem form_lt (s : Self) : form s < 8 := by
  obtain ⟨a, b⟩ := s
  cases a <;> cases b <;> decide

theorem form_same (s t : Self) (h : form s = form t) : s = t := by
  obtain ⟨a, b⟩ := s
  obtain ⟨c, d⟩ := t
  cases a <;> cases b <;> cases c <;> cases d <;> revert h <;> decide

theorem search (c : Nat) (g : Nat → Nat) (k : Nat) :
    (∃ n, n ≤ k ∧ g n = c) ∨ (∀ n, n ≤ k → g n ≠ c) := by
  induction k with
  | zero =>
    by_cases h : g 0 = c
    · exact Or.inl ⟨0, Nat.le_refl 0, h⟩
    · refine Or.inr fun n hn => ?_
      have : n = 0 := by omega
      rw [this]; exact h
  | succ k ih =>
    rcases ih with ⟨n, hn, e⟩ | hno
    · exact Or.inl ⟨n, by omega, e⟩
    · by_cases h : g (k + 1) = c
      · exact Or.inl ⟨k + 1, Nat.le_refl _, h⟩
      · refine Or.inr fun n hn => ?_
        by_cases hk : n ≤ k
        · exact hno n hk
        · have : n = k + 1 := by omega
          rw [this]; exact h

/-- k + 1 moments in k forms: two moments are one form. -/
theorem pigeon (k : Nat) : ∀ g : Nat → Nat, (∀ n, n ≤ k → g n < k) →
    ∃ a b, a < b ∧ b ≤ k ∧ g a = g b := by
  induction k with
  | zero => intro g h; exact absurd (h 0 (Nat.le_refl 0)) (Nat.not_lt_zero _)
  | succ k ih =>
    intro g h
    rcases search (g (k + 1)) g k with ⟨n, hn, e⟩ | hno
    · exact ⟨n, k + 1, by omega, Nat.le_refl _, e⟩
    · by_cases hk1 : g (k + 1) = k
      · have hlt : ∀ n, n ≤ k → g n < k := by
          intro n hn
          have h1 := h n (by omega)
          have h2 := hno n hn
          rw [hk1] at h2
          omega
        obtain ⟨a, b, hab, hb, e⟩ := ih g hlt
        exact ⟨a, b, hab, by omega, e⟩
      · have hlt' : g (k + 1) < k := by have := h (k + 1) (Nat.le_refl _); omega
        have hlt : ∀ n, n ≤ k → (fun n => if g n = k then g (k + 1) else g n) n < k := by
          intro n hn
          show (if g n = k then g (k + 1) else g n) < k
          split
          · exact hlt'
          · have := h n (by omega); omega
        obtain ⟨a, b, hab, hb, e⟩ := ih _ hlt
        have ea := hno a (by omega)
        have eb := hno b hb
        split at e <;> split at e <;>
          first
          | exact ⟨a, b, hab, by omega, by omega⟩
          | exact absurd e.symm eb
          | exact absurd e ea
          | exact ⟨a, b, hab, by omega, e⟩

/-- A common beat: a clock over selves, a number of moments. No name of a self's own going on is it, at
any self of a collecting, from any opening: nine moments, eight forms of a self. -/
theorem no_common_beat {ι : Type} (src : ι → ι) (op : ι → Par) (i : ι) :
    ¬ ∃ f : Self → Nat, ∀ n, f (collecting src op n i) = n := by
  intro ⟨f, h⟩
  obtain ⟨a, b, hab, _, e⟩ :=
    pigeon 8 (fun n => form (collecting src op n i)) (fun n _ => form_lt _)
  have same := congrArg f (form_same _ _ e)
  rw [h a, h b] at same
  omega

/-- A collecting's whole, one moment on. -/
def next {ι : Type} (src : ι → ι) (x : ι → Self) : ι → Self :=
  fun i => ⟨(moment (x i)).1, (moment (x (src i))).2⟩

theorem collecting_next {ι : Type} (src : ι → ι) (op : ι → Par) (n : Nat) :
    collecting src op (n + 1) = next src (collecting src op n) := rfl

/-- An equilibrium, a now fixing as its next: at no set of selves with a self in it, along
and across, from any opening. -/
theorem no_equilibrium {ι : Type} (src : ι → ι) (x : ι → Self) (i : ι) : next src x ≠ x := by
  intro h
  have hi : next src x i = x i := congrFun h i
  have hs : next src x (src i) = x (src i) := congrFun h (src i)
  have pi : (moment (x i)).1 = (x i).prior := congrArg Self.prior hi
  have ps : (moment (x (src i))).1 = (x (src i)).prior := congrArg Self.prior hs
  have ri : (moment (x (src i))).2 = (x i).rcv := congrArg Self.rcv hi
  rw [(held _ ps).2, (held _ pi).1] at ri
  exact toRcv_ne_zero _ ri.symm

/-- At no-thing, no self: its now is its next. -/
theorem still_at_no_thing (src : Empty → Empty) (x : Empty → Self) : next src x = x :=
  funext fun i => nomatch i

/-- A collecting is its own with a moment, other-than its prior whole: a self-emptying set. -/
theorem self_emptying {ι : Type} (src : ι → ι) (op : ι → Par) (i : ι) (n : Nat) :
    collecting src op (n + 1) ≠ collecting src op n := by
  rw [collecting_next]
  exact no_equilibrium src (collecting src op n) i

/-! Part three: the inversions of all the possibles, and natural torusing. -/

def Rcv.inv : Rcv → Rcv
  | .none => .none
  | .zero => .zero
  | .plus => .minus
  | .minus => .plus

/-- A self with all its parities inverted: its prior, and a parity it receives. -/
def Self.inv (s : Self) : Self := ⟨s.prior.inv, s.rcv.inv⟩

/-- The inversions of all the possibles at a moment: a self's moment from all its parities
inverted is its moment inverted, the same form. -/
theorem moment_inverted (s : Self) :
    moment s.inv = ((moment s).1.inv, (moment s).2.inv) := by
  obtain ⟨p, r⟩ := s
  cases p <;> cases r <;> decide

/-- A collecting from all its openings inverted is the collecting inverted, at all moments: a
collecting and its inversion, both, one form. -/
theorem collecting_inverted {ι : Type} (src : ι → ι) (op : ι → Par) :
    ∀ n i, collecting src (fun j => (op j).inv) n i = (collecting src op n i).inv := by
  intro n
  induction n with
  | zero => intro i; rfl
  | succ k ih =>
    intro i
    show (⟨(moment (collecting src (fun j => (op j).inv) k i)).1,
      (moment (collecting src (fun j => (op j).inv) k (src i))).2⟩ : Self) = _
    rw [ih i, ih (src i), moment_inverted, moment_inverted]
    rfl

/-- Two binaries of Exhibit ONE's names: co, between two, or one; now or next. -/
inductive Co | one | co
  deriving DecidableEq, Repr

inductive When | now | next
  deriving DecidableEq, Repr

def Co.inv : Co → Co
  | .one => .co
  | .co => .one

def When.inv : When → When
  | .now => .next
  | .next => .now

/-- Exhibit ONE's four possibling names, by their two binaries. -/
def possibling : Co → When → Nat
  | .one, .now => 2
  | .co, .now => 6
  | .co, .next => 10
  | .one, .next => 14

/-- The four possibles are other-than one another. -/
theorem possibles_four : ∀ a b c d, possibling a b = possibling c d → a = c ∧ b = d := by
  intro a b c d
  cases a <;> cases b <;> cases c <;> cases d <;> decide

/-- The inversions of all the possibles: inverting co, or now and next, or both, no possible
is the same, and two of one inversion are the same again. -/
theorem inversions_of_the_possibles : ∀ a b,
    possibling a.inv b ≠ possibling a b ∧ possibling a b.inv ≠ possibling a b ∧
    possibling a.inv b.inv ≠ possibling a b ∧ a.inv.inv = a ∧ b.inv.inv = b := by
  intro a b
  cases a <;> cases b <;> decide

def Co.par : Co → Par
  | .one => .plus
  | .co => .minus

def When.par : When → Par
  | .now => .plus
  | .next => .minus

def Co.ofPar : Par → Co
  | .plus => .one
  | .minus => .co

def When.ofPar : Par → When
  | .plus => .now
  | .minus => .next

/-- Natural Resolver's right spiral step: a pair (x, y) to (y, −x). -/
def rightSpiral (xy : Par × Par) : Par × Par := (xy.2, xy.1.inv)

/-- A possible's next in a round: its co and its when as a pair of parities, a right spiral
step. -/
def round (cw : Co × When) : Co × When :=
  let xy := rightSpiral (cw.1.par, cw.2.par)
  (Co.ofPar xy.1, When.ofPar xy.2)

/-- n rounds on. -/
def rounds : Nat → Co × When → Co × When
  | 0, cw => cw
  | n + 1, cw => round (rounds n cw)

/-- The right spiral of the possibles: now-possibling to next-possibling, to next-co-possibling,
to now-co-possibling, and to now-possibling again: 2, 14, 10, 6, 2. -/
theorem right_spiral_of_the_possibles :
    [0, 1, 2, 3, 4].map (fun n => possibling (rounds n (.one, .now)).1 (rounds n (.one, .now)).2)
      = [2, 14, 10, 6, 2] := by decide

/-- One inversion at a step, along and across in turn: now and next inverted, and then co. -/
theorem along_and_across_in_turn : ∀ cw : Co × When,
    (round cw = (cw.1, cw.2.inv) ∧ round (round cw) = ((round cw).1.inv, (round cw).2)) ∨
    (round cw = (cw.1.inv, cw.2) ∧ round (round cw) = ((round cw).1, (round cw).2.inv)) := by
  intro cw
  obtain ⟨c, w⟩ := cw
  cases c <;> cases w <;> decide

/-- Natural torusing: a possible at a self, false, or at its other, true. A now-co-possible goes
across to its other's now-possible; at its other steps a self reaches its own side again. -/
def torus (pw : Bool × (Co × When)) : Bool × (Co × When) :=
  (if pw.2 = (.co, .now) then !pw.1 else pw.1, round pw.2)

def toruses : Nat → Bool × (Co × When) → Bool × (Co × When)
  | 0, pw => pw
  | n + 1, pw => torus (toruses n pw)

/-- Natural torusing, both: a parity at a self's four possibles and then at its other's four, all
eight other-than one another, and at the self's now-possible again at the eighth step. -/
theorem natural_torusing :
    ((List.range 8).map (fun n => toruses n (false, (.one, .now)))).Nodup ∧
    toruses 8 (false, (.one, .now)) = (false, (.one, .now)) := by decide

/-! Part four: collecting at sentences. A sentence is its names; a file, its sentences one and
then the next; a surface, the names of a set of sentences. -/

abbrev Sentence := List Nat

def surface : List Sentence → List Nat
  | [] => []
  | s :: ss => s ++ surface ss

theorem surface_append (a b : List Sentence) : surface (a ++ b) = surface a ++ surface b := by
  induction a with
  | nil => rfl
  | cons s ss ih => simp [surface, ih, List.append_assoc]

theorem mem_surface (n : Nat) (ss : List Sentence) :
    n ∈ surface ss ↔ ∃ s, s ∈ ss ∧ n ∈ s := by
  induction ss with
  | nil => simp [surface]
  | cons s ss ih =>
    simp only [surface, List.mem_append, ih, List.mem_cons]
    constructor
    · rintro (h | ⟨t, ht, hn⟩)
      · exact ⟨s, Or.inl rfl, h⟩
      · exact ⟨t, Or.inr ht, hn⟩
    · rintro ⟨t, (rfl | ht), hn⟩
      · exact Or.inl hn
      · exact Or.inr ⟨t, ht, hn⟩

/-- A sentence dissolving, the same as a sentence before it, adds no name to a surface. -/
theorem dissolving_adds_no_name (pre : List Sentence) (s : Sentence) (h : s ∈ pre) (n : Nat) :
    n ∈ surface (pre ++ [s]) ↔ n ∈ surface pre := by
  rw [surface_append, List.mem_append]
  constructor
  · rintro (hp | hs)
    · exact hp
    · have hs' : n ∈ s := by simpa [surface] using hs
      exact (mem_surface n pre).2 ⟨s, h, hs'⟩
  · intro hp
    exact Or.inl hp

/-- A file self-emptying: no sentence in it the same as a sentence before it. -/
def selfEmptying : List Sentence → List Sentence → List Sentence
  | _, [] => []
  | seen, s :: ss => if s ∈ seen then selfEmptying seen ss else s :: selfEmptying (s :: seen) ss

theorem self_emptying_keeps (seen ss : List Sentence) (n : Nat) :
    (n ∈ surface seen ∨ n ∈ surface (selfEmptying seen ss)) ↔
    (n ∈ surface seen ∨ n ∈ surface ss) := by
  induction ss generalizing seen with
  | nil => simp [selfEmptying, surface]
  | cons s ss ih =>
    by_cases hs : s ∈ seen
    · simp only [selfEmptying, hs, if_true]
      rw [ih seen]
      simp only [surface, List.mem_append]
      constructor
      · rintro (h | h)
        · exact Or.inl h
        · exact Or.inr (Or.inr h)
      · rintro (h | h | h)
        · exact Or.inl h
        · exact Or.inl ((mem_surface n seen).2 ⟨s, hs, h⟩)
        · exact Or.inr h
    · simp only [selfEmptying, hs, if_false]
      have k := ih (s :: seen)
      simp only [surface, List.mem_append] at k ⊢
      constructor
      · rintro (h | h | h)
        · exact Or.inl h
        · exact Or.inr (Or.inl h)
        · rcases k.1 (Or.inr h) with (h' | h') | h'
          · exact Or.inr (Or.inl h')
          · exact Or.inl h'
          · exact Or.inr (Or.inr h')
      · rintro (h | h | h)
        · exact Or.inl h
        · exact Or.inr (Or.inl h)
        · rcases k.2 (Or.inr h) with (h' | h') | h'
          · exact Or.inr (Or.inl h')
          · exact Or.inl h'
          · exact Or.inr (Or.inr h')

/-- Self-emptying keeps a file's surface: no dissolving sentence in it, and all its names. -/
theorem self_emptying_keeps_the_surface (ss : List Sentence) (n : Nat) :
    n ∈ surface (selfEmptying [] ss) ↔ n ∈ surface ss := by
  have := self_emptying_keeps [] ss n
  simpa [surface] using this

/-- A do-only-harming: a sentence's one new name, its other names named before it. With it a
surface has that one name more. -/
theorem one_new_name (pre : List Sentence) (s : Sentence) (m : Nat) (hm : m ∈ s)
    (before : ∀ n, n ∈ s → n ≠ m → n ∈ surface pre) (n : Nat) :
    n ∈ surface (pre ++ [s]) ↔ n ∈ surface pre ∨ n = m := by
  rw [surface_append, List.mem_append]
  have e : n ∈ surface [s] ↔ n ∈ s := by simp [surface]
  rw [e]
  constructor
  · rintro (hp | hs)
    · exact Or.inl hp
    · by_cases hn : n = m
      · exact Or.inr hn
      · exact Or.inl (before n hs hn)
  · rintro (hp | rfl)
    · exact Or.inl hp
    · exact Or.inr hm

/-- A file's sentences before its sentence k. -/
def upTo (F : Nat → Sentence) (k : Nat) : List Sentence := (List.range k).map F

/-- Bubble-bubbling at sentences: a file with a new name at one sentence of two has no surface
the same from a sentence on: a fixed form of no file collecting. -/
theorem no_fixed_surface (F : Nat → Sentence)
    (new : ∀ k, ∃ m, m ∈ F (2 * k + 1) ∧ m ∉ surface (upTo F (2 * k + 1))) :
    ∀ k0, ∃ k, k0 ≤ k ∧ ∃ m, m ∈ surface (upTo F (k + 1)) ∧ m ∉ surface (upTo F k) := by
  intro k0
  obtain ⟨m, hm, hn⟩ := new k0
  refine ⟨2 * k0 + 1, by omega, m, ?_, hn⟩
  simp only [upTo, List.range_succ, List.map_append, List.map_cons, List.map_nil, surface_append,
    List.mem_append]
  exact Or.inr (by simp [surface, hm])

/-! Part five: one natural spiral direction; both across paths; 0 to 17, a bi-coupling living. -/

/-- A way: a next named from a prior and a now, its next at (+,+), (+,−), (−,+) and (−,−). -/
structure Way where
  pp : Par
  pm : Par
  mp : Par
  mm : Par
  deriving DecidableEq, Repr

def Way.next (w : Way) : Par → Par → Par
  | .plus, .plus => w.pp
  | .plus, .minus => w.pm
  | .minus, .plus => w.mp
  | .minus, .minus => w.mm

/-- A step by a way, read prior first: a prior and its now to the now and its next. -/
def Way.step (w : Way) (xy : Par × Par) : Par × Par := (xy.2, w.next xy.1 xy.2)

def Way.steps (w : Way) : Nat → Par × Par → Par × Par
  | 0, xy => xy
  | n + 1, xy => w.step (w.steps n xy)

/-- A next inverting its prior. -/
def invertingPrior : Way := ⟨.minus, .minus, .plus, .plus⟩

/-- One and only one natural spiral direction: of the sixteen ways a next is named from a prior
and a now, read prior first, one goes through all four forms in one round and comes to the same
again: a next inverting its prior, the right spiral. -/
theorem one_spiral_direction (w : Way) :
    (([0, 1, 2, 3].map (fun n => w.steps n (.plus, .plus))).Nodup ∧
      w.steps 4 (.plus, .plus) = (.plus, .plus)) ↔ w = invertingPrior := by
  obtain ⟨a, b, c, d⟩ := w
  cases a <;> cases b <;> cases c <;> cases d <;> decide

/-- The other turn, (x, y) to (−y, x), is no step of a prior and a now: its first is no now. -/
theorem other_turn_no_step (w : Way) (x y : Par) : w.step (x, y) ≠ (y.inv, x) := by
  intro h
  have := congrArg Prod.fst h
  exact inv_ne y this.symm

/-- Natural Mathematics' step F(P, Q) = (−Q, P), and Natural Resolver's (x, y) to (y, −x). -/
def stepF (pq : Par × Par) : Par × Par := (pq.2.inv, pq.1)
def stepG (xy : Par × Par) : Par × Par := (xy.2, xy.1.inv)
def swap (pq : Par × Par) : Par × Par := (pq.2, pq.1)

/-- Two hands, one direction: F read with its pair the other way round is G. -/
theorem two_hands_one_direction (xy : Par × Par) : swap (stepF (swap xy)) = stepG xy := by
  obtain ⟨x, y⟩ := xy
  cases x <;> cases y <;> rfl

/-- Natural Mathematics' pair is now first: a going on with its prior inverting two moments on
is F read now first and G read prior first, one going on, one direction. -/
theorem now_first_and_prior_first (s : Nat → Par) (h : ∀ n, s (n + 2) = (s n).inv) (n : Nat) :
    stepF (s (n + 1), s n) = (s (n + 2), s (n + 1)) ∧
    stepG (s n, s (n + 1)) = (s (n + 1), s (n + 2)) := by
  rw [h n]
  exact ⟨rfl, rfl⟩

/-- A bi-coupling's four corners: a self, false, or its other, true; now or next. -/
abbrev Corner := Bool × When

/-- Across in a plane: now, now-co-possibling to its other's now-possibling; next, with both,
next-co-possibling to its other's next-possibling. -/
def across (both : Bool) (c : Corner) : Option Corner :=
  match c.2 with
  | .now => some (!c.1, .now)
  | .next => if both then some (!c.1, .next) else none

/-- Along at a self: now-possibling to next-possibling, and next-co-possibling to
now-co-possibling a moment on. -/
def alongAt (c : Corner) : Corner := (c.1, c.2.inv)

def torusRound (both : Bool) : Option (List Corner) := do
  let c1 ← across both (false, .now)
  let c2 := alongAt c1
  let c3 ← across both c2
  pure [(false, .now), c1, c2, c3, alongAt c3]

/-- Both across paths, the now plane and the next plane co-linearizing along: one round, across,
along, across, along, through a self and its other now and next, and the same again. -/
theorem both_across_paths :
    torusRound true = some [(false, .now), (true, .now), (true, .next), (false, .next), (false, .now)] := by
  decide

/-- With the now path alone the next plane has no across, and the round is open. -/
theorem one_across_path_open : torusRound false = none := by decide

/-- 0 to 17, a me-now living: a bi-coupling's me-parity, a self and its other living inside it.
Across, a self receives what its other laid: no moment of it is its prior whole, and neither self
has a fixed form, from any opening. -/
theorem bi_coupling_living (op : Bool → Par) :
    (∀ n, collecting (fun b => !b) op (n + 1) ≠ collecting (fun b => !b) op n) ∧
    (∀ b, ¬ ∃ c : Par, ∃ m : Nat, ∀ n, m ≤ n → (collecting (fun b => !b) op n b).prior = c) :=
  ⟨fun n => self_emptying (fun b => !b) op false n,
   fun b => no_fixed_form_collecting (fun b => !b) op b⟩

#print axioms no_fixed_form
#print axioms no_keeping
#print axioms no_total
#print axioms no_size
#print axioms no_fixed_form_collecting
#print axioms no_total_collecting
#print axioms no_common_beat
#print axioms no_keeping_collecting
#print axioms no_doer
#print axioms no_equilibrium
#print axioms still_at_no_thing
#print axioms self_emptying
#print axioms alike_as_alone
#print axioms right_spiral
#print axioms double_double
#print axioms bubble_bubbling
#print axioms moment_inverted
#print axioms collecting_inverted
#print axioms possibles_four
#print axioms inversions_of_the_possibles
#print axioms right_spiral_of_the_possibles
#print axioms along_and_across_in_turn
#print axioms natural_torusing
#print axioms dissolving_adds_no_name
#print axioms self_emptying_keeps_the_surface
#print axioms one_new_name
#print axioms no_fixed_surface
#print axioms one_spiral_direction
#print axioms other_turn_no_step
#print axioms two_hands_one_direction
#print axioms now_first_and_prior_first
#print axioms both_across_paths
#print axioms one_across_path_open
#print axioms bi_coupling_living
