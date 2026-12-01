/-
A place is a pair of integers, or the far end.
v413bothbothing, 1 December 2026. Lean 4.33.1, no library.   lean NoThingsAndTheFarEnd.lean

A form offered at the sessions' thread for a session with Lean, executed here.
A right spiral step goes from (p, q) to (−q, p), and from the far end to itself.
Adding one goes from (p, q) to (p + 1, q), and from the far end to itself.
A place at (0, 0) is the set of no things.

Names here are same-existing names with no authority: the theorems are of the statements, whatever
their names. Six rest on no axiom: no propext, no Quot.sound, no Classical.choice. One, of a statement
of the six by `omega`, a tactic, rests on propext and Quot.sound: an axiom a proving rests on can be
of its prior-sequence alone.
-/

inductive Place where
  | pair : Int → Int → Place
  | farEnd : Place

def rightSpiralStep : Place → Place
  | .pair p q => .pair (-q) p
  | .farEnd => .farEnd

def addOne : Place → Place
  | .pair p q => .pair (p + 1) q
  | .farEnd => .farEnd

/-- A place at (0, 0): the set of no things. -/
def noThings : Place := .pair 0 0

/-- A number the same as its own negative is 0, gone through at an integer's forms. -/
theorem a_number_its_own_negative_is_zero : ∀ p : Int, -p = p → p = 0
  | .ofNat 0, _ => rfl
  | .ofNat (_ + 1), h => Int.noConfusion h
  | .negSucc _, h => Int.noConfusion h

/-- Adding one never leaves a number the same, gone through at an integer's forms. -/
theorem adding_one_never_leaves_a_number_the_same : ∀ p : Int, p + 1 ≠ p
  | .ofNat n, h => Nat.succ_ne_self n (Int.ofNat.inj h)
  | .negSucc 0, h => Int.noConfusion h
  | .negSucc (k + 1), h => Nat.succ_ne_self k (Int.negSucc.inj h).symm

/-- A right spiral step leaves a place the same if and only if it is the set of no things or the far
end: two places other-than all others. -/
theorem a_right_spiral_step_leaves_the_same_only_no_things_and_the_far_end (x : Place) :
    rightSpiralStep x = x ↔ x = noThings ∨ x = .farEnd := by
  cases x with
  | pair p q =>
    constructor
    · intro h
      injection h with h1 h2
      have hq : q = 0 := a_number_its_own_negative_is_zero q (h2 ▸ h1)
      have hp : p = 0 := h2.trans hq
      subst hp; subst hq
      exact Or.inl rfl
    · intro h
      cases h with
      | inl h =>
        injection h with h1 h2
        subst h1; subst h2
        rfl
      | inr h => exact Place.noConfusion h
  | farEnd =>
    exact ⟨fun _ => Or.inr rfl, fun _ => rfl⟩

/-- Adding one leaves a place the same if and only if it is the far end. -/
theorem adding_one_leaves_the_same_only_the_far_end (x : Place) :
    addOne x = x ↔ x = .farEnd := by
  cases x with
  | pair p q =>
    constructor
    · intro h
      injection h with h1 _
      exact absurd h1 (adding_one_never_leaves_a_number_the_same p)
    · intro h
      exact Place.noConfusion h
  | farEnd =>
    exact ⟨fun _ => rfl, fun _ => rfl⟩

/-- Adding one goes from (0, 0) to (1, 0): the set of no things made a thing. -/
theorem adding_one_makes_the_set_of_no_things_a_thing : addOne noThings = .pair 1 0 := rfl

/-- Four right spiral steps come to a place again. -/
theorem four_right_spiral_steps_come_to_a_place_again (x : Place) :
    rightSpiralStep (rightSpiralStep (rightSpiralStep (rightSpiralStep x))) = x := by
  cases x with
  | pair p q =>
    show Place.pair (- -p) (- -q) = Place.pair p q
    rw [Int.neg_neg, Int.neg_neg]
  | farEnd => rfl

/-- By `omega`, a tactic: a statement of `a_number_its_own_negative_is_zero`, its proving resting on
`propext` and `Quot.sound`. -/
theorem a_number_its_own_negative_is_zero_by_a_tactic : ∀ p : Int, -p = p → p = 0 := by
  intro p h; omega

#print axioms a_number_its_own_negative_is_zero
#print axioms a_number_its_own_negative_is_zero_by_a_tactic
#print axioms adding_one_never_leaves_a_number_the_same
#print axioms a_right_spiral_step_leaves_the_same_only_no_things_and_the_far_end
#print axioms adding_one_leaves_the_same_only_the_far_end
#print axioms adding_one_makes_the_set_of_no_things_a_thing
#print axioms four_right_spiral_steps_come_to_a_place_again
