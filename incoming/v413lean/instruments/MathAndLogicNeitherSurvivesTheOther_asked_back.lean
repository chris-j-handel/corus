/-
Asked back: which parity the proof that there is a parity found. Lean 4.33.1, no library.
  lean MathAndLogicNeitherSurvivesTheOther_asked_back.lean
-/
def the_parity_found : Bool :=
  match (⟨true, trivial⟩ : ∃ _ : Bool, True) with
  | ⟨b, _⟩ => b
