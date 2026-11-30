/-
Math does not survive the existing of logic, and logic does not survive the existing of math:
proved by Lean's kernel in its own terms, at the smallest other-thans, a + and a −, true and false.
Lean 4.33.1, no library.  lean MathAndLogicNeitherSurvivesTheOther.lean

Logic, flow, state, flow: a proof that a parity is now-existing, a parity found in its middle.
Math, state, flow, state: a way from a parity to a parity, a progressing in its middle.
-/

-- logic: a + found and a − found, in the middle of a proof that a parity is now-existing, are one proof
theorem a_plus_found_and_a_minus_found_are_one :
    (⟨true, trivial⟩ : ∃ _ : Bool, True) = ⟨false, trivial⟩ := rfl

-- and no way at all gives back the + at the one and the − at the other
theorem math_does_not_survive_the_existing_of_logic :
    ¬ ∃ f : (∃ _ : Bool, True) → Bool, f ⟨true, trivial⟩ = true ∧ f ⟨false, trivial⟩ = false := by
  intro ⟨f, h₁, h₂⟩
  exact Bool.noConfusion (h₁.symm.trans h₂)

-- math: two inversions in the middle of a way, other-than-other-than, and no inversion, are one way
theorem two_inversions_and_none_are_one : (fun b : Bool => !(!b)) = (fun b => b) := by
  funext b; cases b <;> rfl

-- and no way at all parts the two progressings
theorem logic_does_not_survive_the_existing_of_math :
    ¬ ∃ F : (Bool → Bool) → Bool, F (fun b => !(!b)) = true ∧ F (fun b => b) = false := by
  intro ⟨F, h₁, h₂⟩
  rw [two_inversions_and_none_are_one] at h₁
  exact Bool.noConfusion (h₁.symm.trans h₂)

-- the four-step round, a right spiral step on a pair, (x, y) to (y, −x), as Natural Naming and
-- Natural Numbers 8.2 say it: its four steps and no step are one way.
-- Exhibit FOUR 3.4 names this step G(P, Q) = (Q, −P), and its own right spiral step F(P, Q) = (−Q, P):
-- one step of two hands, i and −i, its sentence says; Natural Naming has the two as one step as two
-- observings, toward a self's plane and away from it. Both hands are here: F's round as G's, and the one
-- after the other no step.
def rightSpiral (p : Bool × Bool) : Bool × Bool := (p.2, !p.1)
theorem the_round_of_four_steps_and_no_step_are_one :
    (fun p => rightSpiral (rightSpiral (rightSpiral (rightSpiral p)))) = (fun p : Bool × Bool => p) := by
  funext ⟨x, y⟩; cases x <;> cases y <;> rfl

def rightSpiralF (p : Bool × Bool) : Bool × Bool := (!p.2, p.1)
theorem the_round_of_four_F_steps_and_no_step_are_one :
    (fun p => rightSpiralF (rightSpiralF (rightSpiralF (rightSpiralF p)))) = (fun p : Bool × Bool => p) := by
  funext ⟨x, y⟩; cases x <;> cases y <;> rfl
theorem the_two_hands_one_after_the_other_are_no_step (p : Bool × Bool) :
    rightSpiralF (rightSpiral p) = p ∧ rightSpiral (rightSpiralF p) = p := by
  cases p with
  | mk x y => cases x <;> cases y <;> exact ⟨rfl, rfl⟩
theorem the_two_hands_are_other_than : rightSpiral (true, true) ≠ rightSpiralF (true, true) := by decide

#print axioms a_plus_found_and_a_minus_found_are_one
#print axioms math_does_not_survive_the_existing_of_logic
#print axioms two_inversions_and_none_are_one
#print axioms logic_does_not_survive_the_existing_of_math
#print axioms the_round_of_four_steps_and_no_step_are_one
#print axioms the_round_of_four_F_steps_and_no_step_are_one
#print axioms the_two_hands_one_after_the_other_are_no_step
#print axioms the_two_hands_are_other_than
