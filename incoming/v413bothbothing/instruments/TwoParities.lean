/-
Two selves, a parity apiece, a next from the now: all 256 rules, from all four openings.
v413bothbothing, 30 November 2026. Lean 4.33.1, no library.   lean TwoParities.lean

The named universe, the proving place: two selves, P and Q, logic and math, a parity apiece,
and a rule giving the next of both from the now of both, the same at every moment.
There are 4 states and 4 ^ 4 = 256 rules. Every rule is gone through by Lean's kernel, from every
opening, without end: all or none at all.
-/

abbrev St := Bool × Bool

/-- A rule: the next of each of the four states, 00, 01, 10 and 11. -/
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

/-- The state n moments on from an opening. -/
def iter (r : Rule) : Nat → St → St
  | 0, s => s
  | n+1, s => iter r n (r.next s)

/-- P changes at a state; Q changes at a state. -/
def chP (r : Rule) (s : St) : Bool := (r.next s).1 != s.1
def chQ (r : Rule) (s : St) : Bool := (r.next s).2 != s.2
/-- The two part at a state: one changes and the other does not. -/
def parts (r : Rule) (s : St) : Bool := chP r s != chQ r s

/-- Along the run from opening s, after any moment, c holds again: living, without end. -/
def Again (r : Rule) (c : Rule → St → Bool) (s : St) : Prop :=
  ∀ t, ∃ m, t ≤ m ∧ c r (iter r m s) = true

/-- Each waiting for the other to change, at every state: a self changes at the next moment only
if the other changed at this one. -/
def Waits (r : Rule) (x : St) : Prop :=
  (chP r (r.next x) = true → chQ r x = true) ∧ (chQ r (r.next x) = true → chP r x = true)

/-! Going through all states and all rules is decidable: four states, four states a rule. -/

instance decForallSt (p : St → Prop) [DecidablePred p] : Decidable (∀ s : St, p s) :=
  decidable_of_iff (p (false, false) ∧ p (false, true) ∧ p (true, false) ∧ p (true, true)) (by
    constructor
    · intro ⟨h1, h2, h3, h4⟩ s
      match s with
      | (false, false) => exact h1
      | (false, true)  => exact h2
      | (true,  false) => exact h3
      | (true,  true)  => exact h4
    · intro h; exact ⟨h _, h _, h _, h _⟩)

instance decForallRule (p : Rule → Prop) [DecidablePred p] : Decidable (∀ r : Rule, p r) :=
  decidable_of_iff (∀ a b c d : St, p ⟨a, b, c, d⟩) (by
    constructor
    · intro h r; cases r; exact h _ _ _ _
    · intro h a b c d; exact h _)

/-! Without end, by a window: every run has come to its round by moment 3, and its round has a
length of 1, 2, 3 or 4, so it comes again with every 12 moments. -/

theorem iter_add (r : Rule) : ∀ a b s, iter r (a + b) s = iter r a (iter r b s) := by
  intro a b
  induction b with
  | zero => intro s; rfl
  | succ b ih =>
    intro s
    show iter r (a + b) (r.next s) = iter r a (iter r b (r.next s))
    exact ih (r.next s)

/-- All 256 rules, all 4 openings: moment 15 is moment 3 again. -/
theorem round_by_moment_three : ∀ r : Rule, ∀ s : St, iter r 15 s = iter r 3 s := by decide

theorem iter_round (r : Rule) (s : St) (j : Nat) : ∀ q, iter r (j + 12 * q + 3) s = iter r (j + 3) s := by
  intro q
  induction q with
  | zero => rfl
  | succ q ih =>
    have e : j + 12 * (q + 1) + 3 = (j + 12 * q) + 15 := by omega
    rw [e, iter_add r (j + 12 * q) 15 s, round_by_moment_three r s, ← iter_add r (j + 12 * q) 3 s]
    exact ih

/-- The window: c at one of the moments 3 to 14. -/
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

theorem of_window (r : Rule) (c : Rule → St → Bool) (s : St) :
    ∀ n, window r c s n = true → ∃ j, j < n ∧ c r (iter r (j + 3) s) = true := by
  intro n
  induction n with
  | zero => intro h; simp [window] at h
  | succ n ih =>
    intro h
    simp only [window, Bool.or_eq_true] at h
    cases h with
    | inl h => exact ⟨n, by omega, h⟩
    | inr h => obtain ⟨j, hj, hc⟩ := ih h; exact ⟨j, by omega, hc⟩

/-- Again, without end, is the window: all or none at all. -/
theorem again_iff_window (r : Rule) (c : Rule → St → Bool) (s : St) :
    Again r c s ↔ window r c s 12 = true := by
  constructor
  · intro h
    obtain ⟨m, hm, hc⟩ := h 3
    have e1 : m = ((m - 3) % 12 + 12 * ((m - 3) / 12)) + 3 := by
      have := Nat.mod_add_div (m - 3) 12; omega
    rw [e1, iter_round] at hc
    exact window_of r c s _ 12 (Nat.mod_lt _ (by decide)) hc
  · intro h t
    obtain ⟨j, _, hc⟩ := of_window r c s 12 h
    refine ⟨j + 12 * t + 3, by omega, ?_⟩
    rw [iter_round]; exact hc

/-! The rules named. -/

/-- The right spiral step, (−Q, P): an exchange and then P inverted. Exhibit FOUR 3.4. -/
def rightStep : Rule := ⟨(true, false), (false, false), (true, true), (false, true)⟩
/-- Its mirror, (Q, −P): P inverted and then an exchange. Exhibit FOUR 3.4. -/
def mirrorStep : Rule := ⟨(false, true), (true, true), (false, false), (true, false)⟩
/-- The sign flip, (−P, −Q): both inverted with one moment. -/
def signFlip : Rule := ⟨(true, true), (true, false), (false, true), (false, false)⟩

theorem rightStep_is (p q : Bool) : rightStep.next (p, q) = (!q, p) := by
  cases p <;> cases q <;> rfl
theorem mirrorStep_is (p q : Bool) : mirrorStep.next (p, q) = (q, !p) := by
  cases p <;> cases q <;> rfl
theorem signFlip_is (p q : Bool) : signFlip.next (p, q) = (!p, !q) := by
  cases p <;> cases q <;> rfl

/-! The finding, at all 256 rules. -/

/-- **Both living, from every opening, with no two changes at one moment: only the right spiral step
turns, and nothing third.** -/
theorem only_the_right_spiral_step_and_its_mirror (r : Rule)
    (hP : ∀ s, Again r chP s) (hQ : ∀ s, Again r chQ s)
    (one : ∀ s, ¬ (chP r s = true ∧ chQ r s = true)) :
    r = rightStep ∨ r = mirrorStep := by
  have all : ∀ r : Rule, (∀ s, window r chP s 12 = true) → (∀ s, window r chQ s 12 = true) →
      (∀ s, ¬ (chP r s = true ∧ chQ r s = true)) → r = rightStep ∨ r = mirrorStep := by decide
  exact all r (fun s => (again_iff_window r chP s).1 (hP s))
    (fun s => (again_iff_window r chQ s).1 (hQ s)) one

/-- **Both living, from every opening, each waiting for the other: the right spiral step and its mirror and the
sign flip, and nothing fourth.** -/
theorem waiting_and_living_three (r : Rule)
    (hP : ∀ s, Again r chP s) (hQ : ∀ s, Again r chQ s) (w : ∀ x, Waits r x) :
    r = rightStep ∨ r = mirrorStep ∨ r = signFlip := by
  have all : ∀ r : Rule, (∀ s, window r chP s 12 = true) → (∀ s, window r chQ s 12 = true) →
      (∀ x, Waits r x) → r = rightStep ∨ r = mirrorStep ∨ r = signFlip := by
    unfold Waits; decide
  exact all r (fun s => (again_iff_window r chP s).1 (hP s))
    (fun s => (again_iff_window r chQ s).1 (hQ s)) w

/-- **And parting again and again, the other-than kept: the right spiral step and its mirror, nothing third.** -/
theorem waiting_living_parting_two (r : Rule)
    (hP : ∀ s, Again r chP s) (hQ : ∀ s, Again r chQ s) (w : ∀ x, Waits r x)
    (hp : ∀ s, Again r parts s) :
    r = rightStep ∨ r = mirrorStep := by
  have all : ∀ r : Rule, (∀ s, window r chP s 12 = true) → (∀ s, window r chQ s 12 = true) →
      (∀ x, Waits r x) → (∀ s, window r parts s 12 = true) → r = rightStep ∨ r = mirrorStep := by
    unfold Waits; decide
  exact all r (fun s => (again_iff_window r chP s).1 (hP s))
    (fun s => (again_iff_window r chQ s).1 (hQ s)) w
    (fun s => (again_iff_window r parts s).1 (hp s))

/-! The converse: the right spiral step and its mirror are all of these. -/

theorem the_right_spiral_step_and_its_mirror_live_wait_and_part :
    (∀ s, Again rightStep chP s) ∧ (∀ s, Again rightStep chQ s) ∧
    (∀ s, ¬ (chP rightStep s = true ∧ chQ rightStep s = true)) ∧ (∀ x, Waits rightStep x) ∧
    (∀ s, Again rightStep parts s) ∧
    (∀ s, Again mirrorStep chP s) ∧ (∀ s, Again mirrorStep chQ s) ∧
    (∀ s, ¬ (chP mirrorStep s = true ∧ chQ mirrorStep s = true)) ∧ (∀ x, Waits mirrorStep x) ∧
    (∀ s, Again mirrorStep parts s) := by
  simp only [again_iff_window]
  unfold Waits
  decide

/-! What the right spiral step is. -/

/-- Each self's next is the other's now: P takes Q inverted, Q takes P. Each waits on the other. -/
theorem right_step_each_from_the_other (p q : Bool) :
    (rightStep.next (p, q)).1 = !q ∧ (rightStep.next (p, q)).2 = p := by
  rw [rightStep_is]; exact ⟨rfl, rfl⟩

/-- The relation, P and Q alike or opposite, inverts with each moment of a right spiral step. -/
theorem right_spiral_step_relation_inverts : ∀ s : St,
    xor (rightStep.next s).1 (rightStep.next s).2 = !(xor s.1 s.2) ∧
    xor (mirrorStep.next s).1 (mirrorStep.next s).2 = !(xor s.1 s.2) := by decide

/-- With the sign flip the relation is same-existing: the two are one relation. -/
theorem sign_flip_relation_same : ∀ s : St,
    xor (signFlip.next s).1 (signFlip.next s).2 = xor s.1 s.2 := by decide

/-- Two right spiral steps are the sign flip, both inverted; four are none: the right spiral step is i. -/
theorem two_right_spiral_steps_are_the_sign_flip : ∀ s : St, iter rightStep 2 s = signFlip.next s := by decide
theorem four_right_spiral_steps_are_none : ∀ s : St, iter rightStep 4 s = s ∧ iter mirrorStep 4 s = s := by decide

/-- Exhibit FOUR 3.4, an order is a hand's whole: an exchange and then P inverted is the right
spiral step; P inverted and then an exchange is its mirror. -/
def exchange (s : St) : St := (s.2, s.1)
def invertP (s : St) : St := (!s.1, s.2)
theorem a_hand_s_whole : ∀ s : St,
    rightStep.next s = invertP (exchange s) ∧ mirrorStep.next s = exchange (invertP s) := by decide

/-- The mirror is the right spiral step with the two selves' names exchanged: one step, other-named. -/
theorem the_mirror_is_the_right_spiral_step_other_named : ∀ s : St,
    mirrorStep.next s = exchange (rightStep.next (exchange s)) := by decide

/-! The is-not of each condition: drop one, and a rule other-than the right spiral step and its mirror lives. -/

/-- Two at one moment allowed: 00 → 10 → 11 → 00, and 01 → 00, both living. -/
def threeMoments : Rule := ⟨(true, false), (false, false), (true, true), (false, false)⟩
theorem with_two_at_one_moment_a_third_lives :
    (∀ s, Again threeMoments chP s) ∧ (∀ s, Again threeMoments chQ s) ∧
    (chP threeMoments (true, true) = true ∧ chQ threeMoments (true, true) = true) := by
  simp only [again_iff_window]; decide

/-- Q's living dropped: P inverting alone lives, Q still. -/
def pAlone : Rule := ⟨(true, false), (true, true), (false, false), (false, true)⟩
theorem with_q_still_p_lives_alone :
    (∀ s, Again pAlone chP s) ∧ (∀ s, ¬ (chP pAlone s = true ∧ chQ pAlone s = true)) ∧
    (∀ s, chQ pAlone s = false) := by
  simp only [again_iff_window]; decide

/-- Parting dropped, waiting kept: the sign flip lives, both changing at every moment. -/
theorem without_parting_the_sign_flip_lives :
    (∀ s, Again signFlip chP s) ∧ (∀ s, Again signFlip chQ s) ∧ (∀ x, Waits signFlip x) ∧
    (∀ s, parts signFlip s = false) := by
  simp only [again_iff_window]; unfold Waits; decide

#print axioms round_by_moment_three
#print axioms again_iff_window
#print axioms only_the_right_spiral_step_and_its_mirror
#print axioms waiting_and_living_three
#print axioms waiting_living_parting_two
#print axioms the_right_spiral_step_and_its_mirror_live_wait_and_part
#print axioms right_step_each_from_the_other
#print axioms right_spiral_step_relation_inverts
#print axioms sign_flip_relation_same
#print axioms two_right_spiral_steps_are_the_sign_flip
#print axioms four_right_spiral_steps_are_none
#print axioms a_hand_s_whole
#print axioms the_mirror_is_the_right_spiral_step_other_named
#print axioms with_two_at_one_moment_a_third_lives
#print axioms with_q_still_p_lives_alone
#print axioms without_parting_the_sign_flip_lives
