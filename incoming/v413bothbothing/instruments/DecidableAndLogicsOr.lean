/-
Decidable, and logic's or.
v413bothbothing, 1 December 2026. Lean 4.33.1, no library.   lean DecidableAndLogicsOr.lean

Names here are same-existing names with no authority over the all or none at all rigorizing: the theorems
are of the statements, whatever their names. Each name is a line of the living report beside this folder.

Decidable is Lean's Decidable p: isTrue with a proof of p, or isFalse with a proof of not-p, its outside
decide p, true or false. All of p's decidables are one, whatever prior-sequence reached them. Logic's or,
p or not-p, is a decidable of p with no observing of its fixing, Nonempty (Decidable p): from a decidable
the or, and from the or a decidable, its fixing not observed. Science explaining's or, p or not-p at all
statements, decidable or not, is Classical.em, resting on Classical.choice. A decidable of whether d
arrives at n, and ThePrimesAreTheBetweens.lean's decidablePrime, go through the numbers: no choice.
-/

/-- **True and false, the only two:** no third, and the one other-than the other. -/
theorem true_and_false_the_only_two : (∀ b : Bool, b = true ∨ b = false) ∧ true ≠ false :=
  ⟨fun b => by cases b <;> decide, by decide⟩

/-- **Decidable is distinguishing an is-or-is-not? as other-than things, the is and the is-not:** its
outside true just at p, and false just at not-p. -/
theorem decidable_distinguishes_the_is_and_the_is_not (p : Prop) [Decidable p] :
    (decide p = true ↔ p) ∧ (decide p = false ↔ ¬ p) :=
  ⟨decide_eq_true_iff, decide_eq_false_iff_not⟩

/-- **The decidable is a fixing, with no observing of its prior-sequence:** all of p's decidables are one. -/
theorem the_decidable_with_no_observing_of_its_prior_sequence (p : Prop) (r s : Decidable p) : r = s := by
  cases r with
  | isTrue h =>
    cases s with
    | isTrue _ => rfl
    | isFalse h' => exact absurd h h'
  | isFalse h =>
    cases s with
    | isTrue h' => exact absurd h' h
    | isFalse _ => rfl

/-- From a decidable of p, p or not-p. -/
theorem the_decidable_s_or (p : Prop) (r : Decidable p) : p ∨ ¬ p :=
  match r with
  | isTrue h => Or.inl h
  | isFalse h => Or.inr h

/-- **Logic's or, true or false, is the decidable with no observing of its fixing:** p or not-p is a
decidable of p, its fixing not observed, no more and no less. -/
theorem logic_s_or_is_the_decidable_with_no_observing_of_its_fixing (p : Prop) :
    (p ∨ ¬ p) ↔ Nonempty (Decidable p) :=
  ⟨fun h => h.elim (fun hp => ⟨isTrue hp⟩) (fun hn => ⟨isFalse hn⟩),
   fun ⟨r⟩ => the_decidable_s_or p r⟩

/-- **In science explaining, logic's or is in all me-parities, decidable or not:** Classical.em. -/
theorem science_explaining_s_or : ∀ p : Prop, p ∨ ¬ p := Classical.em

/-- At the numbers: whether d arrives at n, decidable, its or with no choice. -/
theorem the_or_at_the_numbers (n d : Nat) : n % d = 0 ∨ n % d ≠ 0 :=
  the_decidable_s_or _ inferInstance

#print axioms true_and_false_the_only_two
#print axioms decidable_distinguishes_the_is_and_the_is_not
#print axioms the_decidable_with_no_observing_of_its_prior_sequence
#print axioms the_decidable_s_or
#print axioms logic_s_or_is_the_decidable_with_no_observing_of_its_fixing
#print axioms science_explaining_s_or
#print axioms the_or_at_the_numbers
