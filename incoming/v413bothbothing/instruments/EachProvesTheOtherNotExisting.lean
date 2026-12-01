/-
Math proving logic not existing, logic proving math not existing, and the proving living by turns.
A sketch, Lean 4.33.1, no library.

Math's other-than is the next: from no thing, 0, and a next, again and again.
Logic's other-than is the other of two: a named thing, true, and its other-than, false.
-/

/-- In math, the next never comes back: after k nexts, k past 0, a number is never itself. -/
def nexts : Nat → Nat → Nat
  | 0, n => n
  | k + 1, n => nexts k (n + 1)

theorem nexts_is_adding (k n : Nat) : nexts k n = n + k := by
  induction k generalizing n with
  | zero => rfl
  | succ k ih =>
    show nexts k (n + 1) = n + (k + 1)
    rw [ih]
    omega

theorem in_math_the_next_never_comes_back (k n : Nat) (hk : 0 < k) : nexts k n ≠ n := by
  rw [nexts_is_adding]
  omega

/-- **With math, logic is not existing:** logic's other-than-other-than, same-existing, comes back to its
thing; math's other-than of its other-than never does. -/
theorem with_math_logic_is_not_existing (n : Nat) : nexts 2 n ≠ n :=
  in_math_the_next_never_comes_back 2 n (by decide)

/-- In logic, the other-than of the other-than comes back: same-existing. -/
theorem in_logic_the_other_than_comes_back (b : Bool) : (!(!b)) = b := by
  cases b <;> rfl

/-- **With logic, math is not existing:** in logic's two, a next never coming back to an earlier thing,
other-than for other-than things, reaches false: no unending next, no 0 past which it goes on. -/
theorem with_logic_math_is_not_existing (f : Bool → Bool) (hother : ∀ a b, f a = f b → a = b) :
    ∃ b, f b = false := by
  cases h1 : f true <;> cases h2 : f false
  · exact ⟨true, h1⟩
  · exact ⟨true, h1⟩
  · exact ⟨false, h2⟩
  · exact absurd (hother true false (by rw [h1, h2])) (by decide)

/-- The proving by turns: at an even moment math proves logic not existing, at an odd moment logic proves
math not existing. -/
def the_proving (m : Nat) : Prop :=
  if m % 2 = 0 then (∀ n, nexts 2 n ≠ n)
  else (∀ f : Bool → Bool, (∀ a b, f a = f b → a = b) → ∃ b, f b = false)

/-- **The proving lives, forward, at all moments:** math's proving, then logic's, again and again. -/
theorem the_proving_lives (m : Nat) : the_proving m := by
  unfold the_proving
  split
  · exact with_math_logic_is_not_existing
  · exact with_logic_math_is_not_existing

#print axioms with_math_logic_is_not_existing
#print axioms with_logic_math_is_not_existing
#print axioms the_proving_lives
