/-
Where taking turns arises in the opening: the moments 0 to 5 from all-parity, and four other-thans.
v413bothbothing, 30 November 2026. Lean 4.33.1, no library.   lean WhereTakingTurnsArises.lean

Two selves, A and B, a parity apiece, + as true and − as false. A form is the two parities.
The opening's lines of both, as v408chain left them on 30 November: 31 all-parity, 32 other-parity,
33 other-than-other-parity, 34 a living me-parity, and all-parity again with a next.

Part A: four other-thans from an origin, one a moment, all sixteen ways.
Part B: the right spiral step's moments 0 to 5 from all-parity.
Part C: line 33 at all 256 rules of a next from the now.
Part D: Exhibit ONE's cell for one parity, its two selves entering one and then the other, and
        resolving together, moment by moment.
-/

abbrev St := Bool × Bool

instance decForallBool (p : Bool → Prop) [DecidablePred p] : Decidable (∀ b : Bool, p b) :=
  decidable_of_iff (p false ∧ p true)
    ⟨fun ⟨h0, h1⟩ b => by cases b <;> assumption, fun h => ⟨h _, h _⟩⟩

instance decForallSt (p : St → Prop) [DecidablePred p] : Decidable (∀ s : St, p s) :=
  decidable_of_iff (∀ x y : Bool, p (x, y))
    ⟨fun h s => by cases s; exact h _ _, fun h x y => h (x, y)⟩

/-! ## Part A. Four other-thans from an origin, one a moment -/

/-- One other-than: A's parity inverted (true) or B's (false). -/
def inv (a : Bool) (s : St) : St := if a then (!s.1, s.2) else (s.1, !s.2)

/-- Four other-thans a, b, c, d at moments 1 to 4, from the origin s: the forms at moments 0 to 4. -/
def f1 (a : Bool) (s : St) : St := inv a s
def f2 (a b : Bool) (s : St) : St := inv b (f1 a s)
def f3 (a b c : Bool) (s : St) : St := inv c (f2 a b s)
def f4 (a b c d : Bool) (s : St) : St := inv d (f3 a b c s)

def countA (a b c d : Bool) : Nat := a.toNat + b.toNat + c.toNat + d.toNat

/-- Four other-thans regain the origin exactly when a self's count is even, 0, 2 or 4: eight ways of
sixteen, two of them one self alone, the other still. -/
theorem origin_regained_iff_even : ∀ s : St, ∀ a b c d : Bool,
    f4 a b c d s = s ↔ countA a b c d % 2 = 0 := by decide

/-- Both selves inverting, at least once apiece: the origin is regained exactly when two are A's and
two are B's, six ways. -/
theorem both_inverting_origin_regained_iff_two_and_two : ∀ s : St, ∀ a b c d : Bool,
    (0 < countA a b c d ∧ countA a b c d < 4) → (f4 a b c d s = s ↔ countA a b c d = 2) := by decide

/-- The four forms at moments 0 to 3 are four, no form twice. -/
def fourForms (a b c : Bool) (s : St) : Bool :=
  s != f1 a s && s != f2 a b s && s != f3 a b c s &&
  f1 a s != f2 a b s && f1 a s != f3 a b c s && f2 a b s != f3 a b c s

/-- Regaining the origin and passing four forms, no form twice: the two alternations,
A B A B and B A B A, and no third. -/
theorem four_forms_are_the_alternations : ∀ s : St, ∀ a b c d : Bool,
    (f4 a b c d s = s ∧ fourForms a b c s = true) ↔
    ((a, b, c, d) = (true, false, true, false) ∨ (a, b, c, d) = (false, true, false, true)) := by decide

/-- Regaining the origin by folding out and folding back, the form at 3 the form at 1: the two pleats,
A B B A and B A A B. -/
theorem fold_out_and_back_are_the_pleats : ∀ s : St, ∀ a b c d : Bool,
    (f4 a b c d s = s ∧ f2 a b s ≠ s ∧ f3 a b c s = f1 a s) ↔
    ((a, b, c, d) = (true, false, false, true) ∨ (a, b, c, d) = (false, true, true, false)) := by decide

/-- Both selves inverting, regaining the origin already at 2, a self folding on itself:
A A B B and B B A A. -/
theorem a_self_folding_on_itself : ∀ s : St, ∀ a b c d : Bool,
    (f4 a b c d s = s ∧ f2 a b s = s ∧ 0 < countA a b c d ∧ countA a b c d < 4) ↔
    ((a, b, c, d) = (true, true, false, false) ∨ (a, b, c, d) = (false, false, true, true)) := by decide

/-- The turn passes at 2: the second other-than is the other self's exactly when the form at 2 is
other-than the origin. -/
theorem the_turn_passes_at_two_iff_no_fold_at_two : ∀ s : St, ∀ a b : Bool,
    b ≠ a ↔ f2 a b s ≠ s := by decide

/-- Exhibit FOUR 3.4's bi-folding, two consecutive inversions on different axes, at all three pairs
of the four: the alternations alone, and they regain the origin. -/
theorem bi_folding_sequentially_four_other_thans : ∀ s : St, ∀ a b c d : Bool,
    (b ≠ a ∧ c ≠ b ∧ d ≠ c) ↔
    (((a, b, c, d) = (true, false, true, false) ∨ (a, b, c, d) = (false, true, false, true)) ∧
      f4 a b c d s = s) := by decide

/-! ## Part B. The right spiral step's moments 0 to 5 from all-parity -/

/-- The right spiral step, (−Q, P): Exhibit FOUR 3.4; v408chain's ++, −+, −−, +−, ++. -/
def rs (s : St) : St := (!s.2, s.1)
def rsN : Nat → St → St
  | 0, s => s
  | n+1, s => rs (rsN n s)

def allParity : St := (true, true)

/-- 0 all-parity, ++; 1 other-parity, −+; 2 other-than-other-parity, −−, the two same; 3 a living
me-parity, +−; 4 all-parity again; 5 other-parity again, with a next. -/
theorem the_moments_0_to_5 :
    rsN 0 allParity = (true, true) ∧ rsN 1 allParity = (false, true) ∧
    rsN 2 allParity = (false, false) ∧ rsN 3 allParity = (true, false) ∧
    rsN 4 allParity = (true, true) ∧ rsN 5 allParity = (false, true) := by decide

/-- Who inverts at moments 1 to 5: A, B, A, B, A. The turn passes at every moment. -/
theorem who_inverts_1_to_5 :
    (List.range 5).map (fun k => ((rsN (k+1) allParity).1 != (rsN k allParity).1,
                                  (rsN (k+1) allParity).2 != (rsN k allParity).2)) =
    [(true, false), (false, true), (true, false), (false, true), (true, false)] := by decide

/-- The relation, alike or opposite, at moments 0 to 5: alike, opposite, alike, opposite, alike, opposite. -/
theorem the_relation_0_to_5 :
    (List.range 6).map (fun k => (rsN k allParity).1 == (rsN k allParity).2) =
    [true, false, true, false, true, false] := by decide

/-- From any form: the origin at 4, and not at 1, 2 or 3; and 5 is 1 with a next. -/
theorem origin_at_four_and_no_sooner : ∀ s : St,
    rsN 4 s = s ∧ rsN 1 s ≠ s ∧ rsN 2 s ≠ s ∧ rsN 3 s ≠ s ∧ rsN 5 s = rsN 1 s := by decide

/-! ## Part C. Line 33 at all 256 rules of a next from the now -/

structure Rule where
  n00 : St
  n01 : St
  n10 : St
  n11 : St
deriving DecidableEq

def Rule.next (r : Rule) : St → St
  | (false, false) => r.n00
  | (false, true)  => r.n01
  | (true,  false) => r.n10
  | (true,  true)  => r.n11

def iter (r : Rule) : Nat → St → St
  | 0, s => s
  | n+1, s => iter r n (r.next s)

def chP (r : Rule) (s : St) : Bool := (r.next s).1 != s.1
def chQ (r : Rule) (s : St) : Bool := (r.next s).2 != s.2

def Again (r : Rule) (c : Rule → St → Bool) (s : St) : Prop :=
  ∀ t, ∃ m, t ≤ m ∧ c r (iter r m s) = true

instance decForallRule (p : Rule → Prop) [DecidablePred p] : Decidable (∀ r : Rule, p r) :=
  decidable_of_iff (∀ a b c d : St, p ⟨a, b, c, d⟩) (by
    constructor
    · intro h r; cases r; exact h _ _ _ _
    · intro h a b c d; exact h _)

theorem iter_add (r : Rule) : ∀ a b s, iter r (a + b) s = iter r a (iter r b s) := by
  intro a b
  induction b with
  | zero => intro s; rfl
  | succ b ih =>
    intro s
    show iter r (a + b) (r.next s) = iter r a (iter r b (r.next s))
    exact ih (r.next s)

theorem round_by_moment_three : ∀ r : Rule, ∀ s : St, iter r 15 s = iter r 3 s := by decide

theorem iter_round (r : Rule) (s : St) (j : Nat) : ∀ q, iter r (j + 12 * q + 3) s = iter r (j + 3) s := by
  intro q
  induction q with
  | zero => rfl
  | succ q ih =>
    have e : j + 12 * (q + 1) + 3 = (j + 12 * q) + 15 := by omega
    rw [e, iter_add r (j + 12 * q) 15 s, round_by_moment_three r s, ← iter_add r (j + 12 * q) 3 s]
    exact ih

def window (r : Rule) (c : Rule → St → Bool) (s : St) : Nat → Bool
  | 0 => false
  | k+1 => c r (iter r (k + 3) s) || window r c s k

theorem window_of (r : Rule) (c : Rule → St → Bool) (s : St) (j : Nat) :
    ∀ n, j < n → c r (iter r (j + 3) s) = true → window r c s n = true := by
  intro n
  induction n with
  | zero => intro h; omega
  | succ n ih =>
    intro hj hc
    simp only [window, Bool.or_eq_true]
    by_cases e : j = n
    · subst e; exact Or.inl hc
    · exact Or.inr (ih (by omega) hc)

theorem again_to_window (r : Rule) (c : Rule → St → Bool) (s : St) :
    Again r c s → window r c s 12 = true := by
  intro h
  obtain ⟨m, hm, hc⟩ := h 3
  have e1 : m = ((m - 3) % 12 + 12 * ((m - 3) / 12)) + 3 := by
    have := Nat.mod_add_div (m - 3) 12; omega
  rw [e1, iter_round] at hc
  exact window_of r c s _ 12 (Nat.mod_lt _ (by decide)) hc

def signFlip (s : St) : St := (!s.1, !s.2)

/-- **Line 33, at all 256 rules:** both selves living from every form, no two other-thans at one
moment: two other-thans from any form are both parities inverted, the two other, and never that form
again. Of line 33's two readings, the second, *the two parities same*, both other. -/
theorem line_33_two_other_thans_are_both_parities_inverted (r : Rule)
    (hP : ∀ s, Again r chP s) (hQ : ∀ s, Again r chQ s)
    (one : ∀ s, ¬ (chP r s = true ∧ chQ r s = true)) :
    ∀ s, iter r 2 s = signFlip s := by
  have all : ∀ r : Rule, (∀ s, window r chP s 12 = true) → (∀ s, window r chQ s 12 = true) →
      (∀ s, ¬ (chP r s = true ∧ chQ r s = true)) → ∀ s, iter r 2 s = signFlip s := by decide
  exact all r (fun s => again_to_window r chP s (hP s)) (fun s => again_to_window r chQ s (hQ s)) one

/-- Line 33's other reading, one parity back to its form at 0: a self inverting twice running,
P at all moments, Q still. -/
def pAlone : Rule := ⟨(true, false), (true, true), (false, false), (false, true)⟩
theorem line_33_one_parity_back_stills_the_other :
    (∀ s, iter pAlone 2 s = s) ∧ (∀ s, chQ pAlone s = false) := by decide

/-! ## Part D. Exhibit ONE's cell for one parity, re-said, and its two selves -/

/-- Exhibit ONE's 1-now-existing at one parity, re-said: a prior, and what the other last passed,
a parity or none, nothing or a 0, which the code passes over alike. A parity agreeing: the prior is
next, a 0 passed, steps 36 and 37. Otherwise, a parity parting or none arriving: the prior inverting
is next and is passed, steps 38 to 40. `cell_re_said_check.py` checks it at the code as it is. -/
def cell (p : Bool) (r : Option Bool) : Bool × Option Bool :=
  match r with
  | some q => if q == p then (p, none) else (!p, some (!p))
  | none => (!p, some (!p))

structure Two where
  pa : Bool
  pb : Bool
  sa : Option Bool
  sb : Option Bool
deriving DecidableEq

/-- Resolving together, both with one moment, step 50: each with what the other last passed. -/
def together (x : Two) : Two :=
  ⟨(cell x.pa x.sb).1, (cell x.pb x.sa).1, (cell x.pa x.sb).2, (cell x.pb x.sa).2⟩

def enterA (x : Two) : Two := ⟨(cell x.pa x.sb).1, x.pb, (cell x.pa x.sb).2, x.sb⟩
def enterB (x : Two) : Two := ⟨x.pa, (cell x.pb x.sa).1, x.sa, (cell x.pb x.sa).2⟩

/-- Two selves alike at all-parity, nothing passed yet. -/
def opening : Two := ⟨true, true, none, none⟩

def togetherN : Nat → Two
  | 0 => opening
  | n+1 => together (togetherN n)

/-- Entering one and then the other: A at the entries 1, 3, 5, …, B at 2, 4, 6, … -/
def enteringN : Nat → Two
  | 0 => opening
  | n+1 => if n % 2 == 0 then enterA (enteringN n) else enterB (enteringN n)

def inverts (run : Nat → Two) (k : Nat) : Bool × Bool :=
  ((run (k+1)).pa != (run k).pa, (run (k+1)).pb != (run k).pb)

/-- **Step 47, two selves alike, resolving together:** both inverting and both passing a 0, in turn:
improving and do-no-harming in turn, the two together. -/
theorem step_47_together_in_turn :
    (List.range 6).map (inverts togetherN) =
    [(true, true), (false, false), (true, true), (false, false), (true, true), (false, false)] := by decide

/-- And their relation is alike at all moments 0 to 6: one relation. -/
theorem step_47_one_relation :
    (List.range 7).map (fun k => (togetherN k).pa == (togetherN k).pb) =
    [true, true, true, true, true, true, true] := by decide

/-- **Entering one and then the other:** A, B, a 0, B, A, a 0, and again: the entries 1 to 12. -/
theorem entering_one_and_then_the_other :
    (List.range 12).map (inverts enteringN) =
    [(true, false), (false, true), (false, false), (false, true), (true, false), (false, false),
     (true, false), (false, true), (false, false), (false, true), (true, false), (false, false)] := by decide

/-- At 3, A is passing a 0: the parity B passed agrees with A's, and A does no harm, step 44. -/
theorem at_three_a_passes_a_0 :
    (enteringN 2).sb = some false ∧ (enteringN 2).pa = false ∧ (enteringN 3).sa = none := by decide

/-- The forms at the entries 0 to 5: ++, −+, −−, −−, −+, ++: folded out and folded back, the origin at 5. -/
theorem the_forms_0_to_5_folded_out_and_back :
    (List.range 6).map (fun k => ((enteringN k).pa, (enteringN k).pb)) =
    [(true, true), (false, true), (false, false), (false, false), (false, true), (true, true)] := by decide

/-- **The origin at 5 is four other-thans, bi-folded in sequence:** A and B out, B and A back,
a 0 between. -/
theorem origin_at_five_by_four_other_thans :
    ((enteringN 5).pa, (enteringN 5).pb) = allParity ∧
    ((List.range 5).map (inverts enteringN)).filter (fun i => i.1 || i.2) =
      [(true, false), (false, true), (false, true), (true, false)] := by decide

/-- And the whole of the two selves, what they last passed with their parities, comes again with the
sixth entry and every sixth after it, from the sixth entry on. -/
theorem whole_again_with_each_sixth_entry : enteringN 12 = enteringN 6 := by decide

#print axioms origin_regained_iff_even
#print axioms both_inverting_origin_regained_iff_two_and_two
#print axioms four_forms_are_the_alternations
#print axioms fold_out_and_back_are_the_pleats
#print axioms a_self_folding_on_itself
#print axioms the_turn_passes_at_two_iff_no_fold_at_two
#print axioms bi_folding_sequentially_four_other_thans
#print axioms the_moments_0_to_5
#print axioms who_inverts_1_to_5
#print axioms the_relation_0_to_5
#print axioms origin_at_four_and_no_sooner
#print axioms line_33_two_other_thans_are_both_parities_inverted
#print axioms line_33_one_parity_back_stills_the_other
#print axioms step_47_together_in_turn
#print axioms step_47_one_relation
#print axioms entering_one_and_then_the_other
#print axioms at_three_a_passes_a_0
#print axioms the_forms_0_to_5_folded_out_and_back
#print axioms origin_at_five_by_four_other_thans
#print axioms whole_again_with_each_sixth_entry
