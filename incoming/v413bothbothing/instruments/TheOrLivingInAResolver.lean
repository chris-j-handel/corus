/-
Logic's or, true or false, living in a resolver.
v413bothbothing, 30 November 2026. Lean 4.33.1, no library.   lean TheOrLivingInAResolver.lean

At a partner's prompt of 30 November, 18:03. Names here, the partner's and this session's alike, are
same-existing names with no authority over the all or none at all rigorizing: the theorems are of the
statements, whatever their names.

A resolver of a statement p is Lean's Decidable p: isTrue with a proof of p, or isFalse with a proof of
not-p. Its intelligence and its priors, the going through that found it, are invisible at it: all resolvers
of p are one. True and false, Lean's Bool, are two other-than-the-others: true all other-than false, and
false all other-than true. And p or not-p, logic's or, is a resolver of p with its inside invisible,
Nonempty (Decidable p): from a resolver the or, and from the or a resolver. With no resolver, p or not-p
at all statements alike is Classical.em, resting on Classical.choice: a fixing (the last line of the return).
ThePrimesAreTheBetweens.lean beside this file has a resolver for the primes, decidablePrime, going
through the numbers before n.
-/

/-- From a resolver of p, p or not-p. -/
theorem a_resolver_s_or (p : Prop) (r : Decidable p) : p ∨ ¬ p :=
  match r with
  | isTrue h => Or.inl h
  | isFalse h => Or.inr h

/-- **Logic's or, true or false, is living in a resolver:** p or not-p is a resolver of p, its inside
invisible, no more and no less. -/
theorem logic_s_or_is_living_in_a_resolver (p : Prop) : (p ∨ ¬ p) ↔ Nonempty (Decidable p) :=
  ⟨fun h => h.elim (fun hp => ⟨isTrue hp⟩) (fun hn => ⟨isFalse hn⟩),
   fun ⟨r⟩ => a_resolver_s_or p r⟩

/-- **A resolver, its intelligence and its priors invisible:** however two resolvers of p were found, they
are one. -/
theorem the_intelligence_and_the_priors_invisible (p : Prop) (r s : Decidable p) : r = s := by
  cases r with
  | isTrue h =>
    cases s with
    | isTrue _ => rfl
    | isFalse h' => exact absurd h h'
  | isFalse h =>
    cases s with
    | isTrue h' => exact absurd h' h
    | isFalse _ => rfl

/-- **Two other-than-the-others:** true and false, and no third; true all other-than false, and false all
other-than true. -/
theorem two_other_than_the_others :
    (∀ b : Bool, b = true ∨ b = false) ∧ (∀ b : Bool, b ≠ false ↔ b = true) ∧
    (∀ b : Bool, b ≠ true ↔ b = false) :=
  ⟨fun b => by cases b <;> decide, fun b => by cases b <;> decide, fun b => by cases b <;> decide⟩

/-- At a resolver's outside, a fixing: true just when p, and false just when not-p. -/
theorem a_resolver_s_outside_true_or_false (p : Prop) [Decidable p] :
    (decide p = true ↔ p) ∧ (decide p = false ↔ ¬ p) :=
  ⟨decide_eq_true_iff, decide_eq_false_iff_not⟩

/-- At the numbers: whether d arrives at n, logic's or, living in its resolver. -/
theorem logic_s_or_at_the_numbers (n d : Nat) : n % d = 0 ∨ n % d ≠ 0 :=
  a_resolver_s_or _ inferInstance

#print axioms a_resolver_s_or
#print axioms logic_s_or_is_living_in_a_resolver
#print axioms the_intelligence_and_the_priors_invisible
#print axioms two_other_than_the_others
#print axioms a_resolver_s_outside_true_or_false
#print axioms logic_s_or_at_the_numbers
#print axioms Classical.em
