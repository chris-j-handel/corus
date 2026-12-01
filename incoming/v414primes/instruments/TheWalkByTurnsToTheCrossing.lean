/-
The walk by turns to the crossing: the swap and Zagier's step, a step apiece by turns, walk the
triples of a prime from the triple Zagier's step leaves alone to the triple the swap leaves alone,
the crossing.
v414primes, 1 December 2026. Lean 4.33.1, no library.   lean TheWalkByTurnsToTheCrossing.lean

At a partner's word of 1 December, 11:20: decided at a very difficult prime interest, shown by
exploring a surface. A triple (x, y, z) of p, x * x + 4 * y * z = p, is a windmill: an x by x square
with four y by z rectangles around it, p its area. Zagier's step tiles the same area again around
another square; the swap turns the rectangles. By turns, the two walk the windmills of p, and the
walk ends at a windmill whose rectangles are squares: p is x * x + (2y) * (2y).

At all primes with remainder 1 by 4 a triple the swap leaves alone is decided at
`CrossingsAtAllPrimesOneByFour.lean`, by the triples' odd number. Here the walk itself is gone
through at the kernel: its steps at the seven such primes to 59, and its end at all such primes
below 500. Names here are same-existing names with no authority over the all or none at all
rigorizing: the theorems are of the numbers, whatever their names.
-/

/-- A prime, as at `ThePrimesAreTheBetweens.lean`. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-- **Zagier's step**, as at `CrossingsAtAllPrimesOneByFour.lean`. -/
def zag (t : Nat × Nat × Nat) : Nat × Nat × Nat :=
  if t.1 + t.2.2 < t.2.1 then (t.1 + 2 * t.2.2, t.2.2, t.2.1 - t.1 - t.2.2)
  else if t.1 < 2 * t.2.1 then (2 * t.2.1 - t.1, t.2.1, t.1 + t.2.2 - t.2.1)
  else (t.1 - 2 * t.2.1, t.1 + t.2.2 - t.2.1, t.2.1)

/-- **The swap**: (x, y, z) to (x, z, y). -/
def swap (t : Nat × Nat × Nat) : Nat × Nat × Nat := (t.1, t.2.2, t.2.1)

/-- **The walk by turns**: from a triple, the swap and then Zagier's step, again and again, up to
the triple the swap leaves alone; the path, all its triples in order. -/
def walk : Nat → Nat × Nat × Nat → List (Nat × Nat × Nat)
  | 0, t => [t]
  | n + 1, t => if swap t = t then [t] else t :: swap t :: walk n (zag (swap t))

/-- The walk's end: its last triple. -/
def walkEnd : Nat → Nat × Nat × Nat → Nat × Nat × Nat
  | 0, t => t
  | n + 1, t => if swap t = t then t else walkEnd n (zag (swap t))

/-- **The walks at the seven primes with remainder 1 by 4 to 59**, step by step, from
(1, 1, (p − 1) / 4) to the crossing. -/
theorem the_walks_of_the_seven :
    walk 5 (1, 1, 1) = [(1, 1, 1)] ∧
    walk 13 (1, 1, 3) = [(1, 1, 3), (1, 3, 1), (3, 1, 1)] ∧
    walk 17 (1, 1, 4) = [(1, 1, 4), (1, 4, 1), (3, 1, 2), (3, 2, 1), (1, 2, 2)] ∧
    walk 29 (1, 1, 7) = [(1, 1, 7), (1, 7, 1), (3, 1, 5), (3, 5, 1), (5, 1, 1)] ∧
    walk 37 (1, 1, 9) = [(1, 1, 9), (1, 9, 1), (3, 1, 7), (3, 7, 1), (5, 1, 3), (5, 3, 1), (1, 3, 3)] ∧
    walk 41 (1, 1, 10) = [(1, 1, 10), (1, 10, 1), (3, 1, 8), (3, 8, 1), (5, 1, 4), (5, 4, 1),
      (3, 4, 2), (3, 2, 4), (1, 2, 5), (1, 5, 2), (5, 2, 2)] ∧
    walk 53 (1, 1, 13) = [(1, 1, 13), (1, 13, 1), (3, 1, 11), (3, 11, 1), (5, 1, 7), (5, 7, 1),
      (7, 1, 1)] := by
  decide +kernel

/-- **At all primes with remainder 1 by 4 below 500, the walk ends at a triple the swap leaves
alone, the crossing**: p is x * x + (2y) * (2y). -/
theorem the_walk_ends_at_the_crossing_below_500 :
    ∀ p, p < 500 → Prime p → p % 4 = 1 →
      (walkEnd p (1, 1, p / 4)).2.1 = (walkEnd p (1, 1, p / 4)).2.2 ∧
      (walkEnd p (1, 1, p / 4)).1 * (walkEnd p (1, 1, p / 4)).1 +
        (2 * (walkEnd p (1, 1, p / 4)).2.1) * (2 * (walkEnd p (1, 1, p / 4)).2.1) = p := by
  decide +kernel

#print axioms the_walks_of_the_seven
#print axioms the_walk_ends_at_the_crossing_below_500
