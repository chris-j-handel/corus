/-
Taking turns, each waiting for the other to change: the changes alone.
v413bothbothing, 30 November 2026. Lean 4.33.1, no library.   lean TakingTurns.lean

Two selves, logic and math. A run says, at each moment t, whether logic changes, `l t`,
and whether math changes, `m t`. Nothing else of the two selves is named: any parities, any states.

The named universe, the proving place: runs of two selves, moment by moment, without end.
-/

structure Run where
  l : Nat → Bool
  m : Nat → Bool

namespace Run

/-- Each waiting for the other to change: a self changes at a moment only if the other changed
at the moment before. -/
def Waiting (r : Run) : Prop :=
  ∀ t, (r.l (t+1) = true → r.m t = true) ∧ (r.m (t+1) = true → r.l t = true)

/-- A self living: after any moment, it changes again. -/
def Lives (f : Nat → Bool) : Prop := ∀ t, ∃ s, t ≤ s ∧ f s = true

/-- The two other-than each other: after any moment, again one changes and the other does not. -/
def Parts (r : Run) : Prop := ∀ t, ∃ s, t ≤ s ∧ r.l s ≠ r.m s

/-- Taking turns from moment T: one changes and the other does not, and at the next moment the
other changes and the one does not. -/
def TurnsFrom (r : Run) (T : Nat) : Prop :=
  ∀ t, T ≤ t → r.l t ≠ r.m t ∧ r.l (t+1) = r.m t ∧ r.m (t+1) = r.l t

/-- With waiting, a moment with no change is followed by no change at any moment after it. -/
theorem still_stays (r : Run) (w : r.Waiting) (t : Nat)
    (hl : r.l t = false) (hm : r.m t = false) :
    ∀ k, r.l (t+k) = false ∧ r.m (t+k) = false := by
  intro k
  induction k with
  | zero => exact ⟨hl, hm⟩
  | succ k ih =>
    obtain ⟨ihl, ihm⟩ := ih
    obtain ⟨wl, wm⟩ := w (t+k)
    have e : t + (k+1) = (t+k) + 1 := by omega
    rw [e]
    constructor
    · cases h : r.l (t+k+1) with
      | false => rfl
      | true => have := wl h; rw [ihm] at this; exact absurd this (by decide)
    · cases h : r.m (t+k+1) with
      | false => rfl
      | true => have := wm h; rw [ihl] at this; exact absurd this (by decide)

/-- Neither survives the other: with waiting, logic going still from moment T stills math from T + 1. -/
theorem math_does_not_survive_logic_going_still (r : Run) (w : r.Waiting) (T : Nat)
    (hl : ∀ t, T ≤ t → r.l t = false) : ∀ t, T + 1 ≤ t → r.m t = false := by
  intro t ht
  cases t with
  | zero => omega
  | succ t' =>
    cases h : r.m (t'+1) with
    | false => rfl
    | true =>
      have := (w t').2 h
      rw [hl t' (by omega)] at this
      exact absurd this (by decide)

/-- And the mirror: math going still from moment T stills logic from T + 1. -/
theorem logic_does_not_survive_math_going_still (r : Run) (w : r.Waiting) (T : Nat)
    (hm : ∀ t, T ≤ t → r.m t = false) : ∀ t, T + 1 ≤ t → r.l t = false := by
  intro t ht
  cases t with
  | zero => omega
  | succ t' =>
    cases h : r.l (t'+1) with
    | false => rfl
    | true =>
      have := (w t').1 h
      rw [hm t' (by omega)] at this
      exact absurd this (by decide)

/-- With waiting and logic living, no moment is still for both. -/
theorem no_moment_still (r : Run) (w : r.Waiting) (hL : Lives r.l) (t : Nat) :
    ¬ (r.l t = false ∧ r.m t = false) := by
  intro ⟨hl, hm⟩
  obtain ⟨s, hs, hls⟩ := hL t
  have := (still_stays r w t hl hm (s - t)).1
  have e : t + (s - t) = s := by omega
  rw [e, hls] at this
  exact absurd this (by decide)

/-- With waiting and both living, at a moment of parting the turn passes: the next moment the
other changes, and the one waits. -/
theorem the_turn_passes (r : Run) (w : r.Waiting) (hL : Lives r.l) (t : Nat)
    (h : r.l t ≠ r.m t) : r.l (t+1) = r.m t ∧ r.m (t+1) = r.l t := by
  have wt := w t
  have ns := no_moment_still r w hL (t+1)
  cases hl : r.l t <;> cases hm : r.m t
  · rw [hl, hm] at h; exact absurd rfl h
  · -- logic waits, math changes: next, math cannot change, so logic changes
    have m1 : r.m (t+1) = false := by
      cases h1 : r.m (t+1) with
      | false => rfl
      | true => have := wt.2 h1; rw [hl] at this; exact absurd this (by decide)
    have l1 : r.l (t+1) = true := by
      cases h1 : r.l (t+1) with
      | true => rfl
      | false => exact absurd ⟨h1, m1⟩ ns
    exact ⟨l1, m1⟩
  · -- logic changes, math waits: next, logic cannot change, so math changes
    have l1 : r.l (t+1) = false := by
      cases h1 : r.l (t+1) with
      | false => rfl
      | true => have := wt.1 h1; rw [hm] at this; exact absurd this (by decide)
    have m1 : r.m (t+1) = true := by
      cases h1 : r.m (t+1) with
      | true => rfl
      | false => exact absurd ⟨l1, h1⟩ ns
    exact ⟨l1, m1⟩
  · rw [hl, hm] at h; exact absurd rfl h

/-- Once parted, always taking turns: with waiting and both living, from a moment of parting on,
the two take turns at every moment, without end. -/
theorem taking_turns_once_parted (r : Run) (w : r.Waiting) (hL : Lives r.l)
    (T : Nat) (hT : r.l T ≠ r.m T) : r.TurnsFrom T := by
  have parted : ∀ k, r.l (T+k) ≠ r.m (T+k) := by
    intro k
    induction k with
    | zero => exact hT
    | succ k ih =>
      obtain ⟨e1, e2⟩ := the_turn_passes r w hL (T+k) ih
      have e : T + (k+1) = (T+k) + 1 := by omega
      rw [e, e1, e2]
      exact fun h => ih h.symm
  intro t ht
  have e : t = T + (t - T) := by omega
  have p := parted (t - T)
  rw [← e] at p
  exact ⟨p, the_turn_passes r w hL t p⟩

/-- **The only living way of two other-thans each waiting for the other:** with waiting, both
living, and the two parting again and again, there is a moment from which they take turns
at every moment, without end. -/
theorem taking_turns_is_the_only_way (r : Run) (w : r.Waiting) (hL : Lives r.l)
    (_hM : Lives r.m) (hp : r.Parts) : ∃ T, r.TurnsFrom T := by
  obtain ⟨T, _, hT⟩ := hp 0
  exact ⟨T, taking_turns_once_parted r w hL T hT⟩

/-- Before the parting, together: with waiting and logic living, at any moment the two do not
part, both change. -/
theorem together_while_not_parted (r : Run) (w : r.Waiting) (hL : Lives r.l) (t : Nat)
    (h : r.l t = r.m t) : r.l t = true ∧ r.m t = true := by
  have ns := no_moment_still r w hL t
  cases hl : r.l t <;> cases hm : r.m t
  · exact absurd ⟨hl, hm⟩ ns
  · rw [hl, hm] at h; exact absurd h (by decide)
  · rw [hl, hm] at h; exact absurd h (by decide)
  · exact ⟨rfl, rfl⟩

/-- So a run of two selves each waiting for the other, both living, is changing together until a
parting, and taking turns from the parting on, without end; never parting, it is changing
together at every moment. -/
theorem together_forever_or_turns_from_the_parting (r : Run) (w : r.Waiting) (hL : Lives r.l)
    (T : Nat) (before : ∀ t, t < T → r.l t = r.m t) (hT : r.l T ≠ r.m T) :
    (∀ t, t < T → r.l t = true ∧ r.m t = true) ∧ r.TurnsFrom T :=
  ⟨fun t ht => together_while_not_parted r w hL t (before t ht),
   taking_turns_once_parted r w hL T hT⟩

/-- And the converse: taking turns from the opening is waiting, both living, and parting. -/
theorem turns_are_waiting_living_and_parting (r : Run) (h : r.TurnsFrom 0) :
    r.Waiting ∧ Lives r.l ∧ Lives r.m ∧ r.Parts := by
  have ht : ∀ t, r.l t ≠ r.m t ∧ r.l (t+1) = r.m t ∧ r.m (t+1) = r.l t :=
    fun t => h t (Nat.zero_le t)
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro t
    obtain ⟨_, e1, e2⟩ := ht t
    exact ⟨fun h1 => e1 ▸ h1, fun h1 => e2 ▸ h1⟩
  · intro t
    obtain ⟨d, e1, _⟩ := ht t
    cases hl : r.l t with
    | true => exact ⟨t, Nat.le_refl t, hl⟩
    | false =>
      have hm : r.m t = true := by
        cases hm' : r.m t with
        | true => rfl
        | false => rw [hl, hm'] at d; exact absurd rfl d
      exact ⟨t+1, Nat.le_succ t, e1.trans hm⟩
  · intro t
    obtain ⟨d, _, e2⟩ := ht t
    cases hm : r.m t with
    | true => exact ⟨t, Nat.le_refl t, hm⟩
    | false =>
      have hl : r.l t = true := by
        cases hl' : r.l t with
        | true => rfl
        | false => rw [hl', hm] at d; exact absurd rfl d
      exact ⟨t+1, Nat.le_succ t, e2.trans hl⟩
  · intro t
    exact ⟨t, Nat.le_refl t, (ht t).1⟩

/-! The relation between the two, their me-parity: alike or opposite, moment by moment. -/

/-- A self's parity at moment t, from its parity at the opening and its changes. -/
def parityAt (c : Nat → Bool) (p : Bool) : Nat → Bool
  | 0 => p
  | t+1 => xor (parityAt c p t) (c t)

/-- The relation of the two at moment t: alike, false, or opposite, true. -/
def relation (r : Run) (a b : Bool) (t : Nat) : Bool := xor (parityAt r.l a t) (parityAt r.m b t)

theorem relation_next (r : Run) (a b : Bool) (t : Nat) :
    relation r a b (t+1) = xor (relation r a b t) (xor (r.l t) (r.m t)) := by
  simp only [relation, parityAt]
  cases parityAt r.l a t <;> cases parityAt r.m b t <;> cases r.l t <;> cases r.m t <;> rfl

/-- Taking turns, the relation inverts with each moment. -/
theorem taking_turns_the_relation_inverts_with_each_moment (r : Run) (a b : Bool) (T : Nat)
    (h : r.TurnsFrom T) : ∀ t, T ≤ t → relation r a b (t+1) = !(relation r a b t) := by
  intro t ht
  rw [relation_next]
  have d := (h t ht).1
  cases hl : r.l t <;> cases hm : r.m t <;> rw [hl, hm] at d
  · exact absurd rfl d
  · cases relation r a b t <;> rfl
  · cases relation r a b t <;> rfl
  · exact absurd rfl d

/-- Changing together, the relation is same-existing: the two are one relation. -/
theorem together_the_relation_is_same_existing (r : Run) (a b : Bool) (t : Nat)
    (h : r.l t = r.m t) : relation r a b (t+1) = relation r a b t := by
  rw [relation_next, h]
  cases relation r a b t <;> cases r.m t <;> rfl

end Run

#print axioms Run.still_stays
#print axioms Run.math_does_not_survive_logic_going_still
#print axioms Run.logic_does_not_survive_math_going_still
#print axioms Run.no_moment_still
#print axioms Run.the_turn_passes
#print axioms Run.taking_turns_once_parted
#print axioms Run.taking_turns_is_the_only_way
#print axioms Run.together_while_not_parted
#print axioms Run.together_forever_or_turns_from_the_parting
#print axioms Run.turns_are_waiting_living_and_parting
#print axioms Run.relation_next
#print axioms Run.taking_turns_the_relation_inverts_with_each_moment
#print axioms Run.together_the_relation_is_same_existing
