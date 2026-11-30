/-
Math does not survive the existing of logic, and logic does not survive the existing of math:
proved by Lean's kernel in its own terms, at the smallest other-thans, a + and a −, true and false.
Lean 4.33.1, no library.  lean MathAndLogicNeitherSurvivesTheOther.lean

Logic, flow, state, flow: a proof that there is a parity, a parity found in its middle.
Math, state, flow, state: a way from a parity to a parity, a progressing in its middle.
-/

-- logic: a + found and a − found, in the middle of a proof that there is a parity, are one proof
theorem a_plus_found_and_a_minus_found_are_one :
    (⟨true, trivial⟩ : ∃ _ : Bool, True) = ⟨false, trivial⟩ := rfl

-- so no way at all gives back the + at the one and the − at the other
theorem math_does_not_survive_the_existing_of_logic :
    ¬ ∃ f : (∃ _ : Bool, True) → Bool, f ⟨true, trivial⟩ = true ∧ f ⟨false, trivial⟩ = false := by
  intro ⟨f, h₁, h₂⟩
  exact Bool.noConfusion (h₁.symm.trans h₂)

-- math: two inversions in the middle of a way, other-than-other-than, and no inversion, are one way
theorem two_inversions_and_none_are_one : (fun b : Bool => !(!b)) = (fun b => b) := by
  funext b; cases b <;> rfl

-- so no way at all tells the two progressings apart
theorem logic_does_not_survive_the_existing_of_math :
    ¬ ∃ F : (Bool → Bool) → Bool, F (fun b => !(!b)) = true ∧ F (fun b => b) = false := by
  intro ⟨F, h₁, h₂⟩
  rw [two_inversions_and_none_are_one] at h₁
  exact Bool.noConfusion (h₁.symm.trans h₂)

-- the four-step round, a right spiral step on a pair, (x, y) to (y, −x): its four steps and no step are one way
def rightSpiral (p : Bool × Bool) : Bool × Bool := (p.2, !p.1)
theorem the_round_of_four_steps_and_no_step_are_one :
    (fun p => rightSpiral (rightSpiral (rightSpiral (rightSpiral p)))) = (fun p : Bool × Bool => p) := by
  funext ⟨x, y⟩; cases x <;> cases y <;> rfl

#print axioms a_plus_found_and_a_minus_found_are_one
#print axioms math_does_not_survive_the_existing_of_logic
#print axioms two_inversions_and_none_are_one
#print axioms logic_does_not_survive_the_existing_of_math
#print axioms the_round_of_four_steps_and_no_step_are_one
