/-
Row 2, fixed from behind, from its prior: a source behind is taken whole, with no check, and statements follow from it.
Lean 4.33.1, no library.  lean TheTenRows_from_behind.lean
-/
axiom from_behind : 2 + 2 = 5
theorem two_and_two : 2 + 2 = 5 := from_behind
theorem zero_is_one : 0 = 1 := by have h := from_behind; omega
#print axioms two_and_two
#print axioms zero_is_one
