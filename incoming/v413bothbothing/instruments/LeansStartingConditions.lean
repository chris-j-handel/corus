/-
Lean's starting conditions, an exhibit of each.
v413bothbothing, 1 December 2026. Lean 4.33.1, no library.   lean LeansStartingConditions.lean

Names here are same-existing names with no authority over the all or none at all rigorizing: the theorems
are of the statements, whatever their names. Each name is a line of the living report beside this folder.

Lean proves from starting conditions it does not prove: its kernel's rules, and three axioms of its library,
propext, Quot.sound and Classical.choice. #print axioms names the axioms a proving rests on, and no kernel
rule. A compiled program's outcome, asserted by native_decide, joins them as a new axiom of its own.
-/

/-- **A kernel's rule:** two provings of 2 ≤ 5, one by three steps and one by deciding, are one proving, by
`rfl` and on no axiom: their prior-sequences not observed. -/
theorem two_provings_one :
    (Nat.le.step (Nat.le.step (Nat.le.step Nat.le.refl)) : 2 ≤ 5) = (by decide : 2 ≤ 5) := rfl

/-- **propext:** 1 < 2 and 0 < 1, other-than statements, true together and false together, are the same. -/
theorem two_me_parities_the_same : (1 < 2) = (0 < 1) :=
  propext ⟨fun _ => Nat.zero_lt_one, fun _ => Nat.one_lt_two⟩

/-- **funext, from Quot.sound:** adding a number to itself and doubling it, two rules with the same next
from all nows, are one rule. -/
theorem two_rules_one : (fun n : Nat => n + n) = (fun n => 2 * n) :=
  funext fun n => (Nat.two_mul n).symm

/-- **Classical.choice:** a number from a number existing alone, with no prior-sequence; marked
noncomputable, and no compiled program can give it. -/
noncomputable def a_thing_with_no_prior_sequence : Nat := Classical.choice ⟨0⟩

/-- By choice, all statements are decidable. -/
noncomputable def all_decidable_by_choice (p : Prop) : Decidable p := Classical.propDecidable p

/-- A decidable by choice and a decidable by a prior-sequence, going through 6 % 2, are one decidable: a
fixing with a prior-sequence and a fixing with none, the same at the kernel. -/
theorem a_decidable_by_choice_one_with_a_decidable_by_a_prior_sequence :
    all_decidable_by_choice (6 % 2 = 0) = (inferInstance : Decidable (6 % 2 = 0)) :=
  Subsingleton.elim _ _

/-- Gone through by the kernel: on no axiom. -/
theorem by_the_kernel : 2 ^ 20 % 7 = 4 := by decide

/-- Gone through by a compiled program: its outcome asserted as a new axiom, the kernel going through none
of it. -/
theorem by_the_compiler : 2 ^ 20 % 7 = 4 := by native_decide

#print axioms two_provings_one
#print axioms two_me_parities_the_same
#print axioms two_rules_one
#print axioms a_thing_with_no_prior_sequence
#print axioms all_decidable_by_choice
#print axioms a_decidable_by_choice_one_with_a_decidable_by_a_prior_sequence
#print axioms by_the_kernel
#print axioms by_the_compiler
#print by_the_compiler._native.native_decide.ax_1_1
