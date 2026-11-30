/-
Turn-taking into betweens: the one way two selves of Exhibit ONE's cell co-exist as two.
v413bothbothing, 30 November 2026. Lean 4.33.1, no library.   lean TurnTakingIntoBetweens.lean

A partner's saying of 30 November, 12:33, as said:
  The only possible method of Math and logic co-existing is by turn-taking into betweens.

The named universe, the proving place: two selves, A and B, a parity apiece, bi-coupled both ways.
A self enters by Exhibit ONE's cell at one parity, its 1-now-existing, with what the other last
passed: a parity, or none, nothing or a 0, which the code passes over alike. A self receiving a parity
the same as its own stays, and passes a 0: a between (Exhibit THIRTY, steps 29, 37 and 44). A way of
entering is any infinite sequence of letters: A enters, B enters, or both with one moment.

Co-existing as two: A inverting again and again, B inverting again and again, and their relation,
alike or opposite, inverting again and again.

Proved: under any way of entering whatsoever, co-existing as two has single enterings, turns, again
and again, and betweens, 0s, again and again. And entering one and then the other lives so.
-/

/-- Exhibit ONE's 1-now-existing at one parity, re-said; checked at the code as it is by
`where_taking_turns_arises_by_the_code.py`, at all eight inputs. -/
def cell (p : Bool) (r : Option Bool) : Bool × Option Bool :=
  match r with
  | some q => if q == p then (p, none) else (!p, some (!p))
  | none => (!p, some (!p))

structure Two where
  pa : Bool
  pb : Bool
  sa : Option Bool
  sb : Option Bool
deriving DecidableEq

inductive Letter where
  | A | B | AB
deriving DecidableEq

def step (x : Two) : Letter → Two
  | .A => ⟨(cell x.pa x.sb).1, x.pb, (cell x.pa x.sb).2, x.sb⟩
  | .B => ⟨x.pa, (cell x.pb x.sa).1, x.sa, (cell x.pb x.sa).2⟩
  | .AB => ⟨(cell x.pa x.sb).1, (cell x.pb x.sa).1, (cell x.pa x.sb).2, (cell x.pb x.sa).2⟩

def entersA : Letter → Bool | .A => true | .B => false | .AB => true
def entersB : Letter → Bool | .A => false | .B => true | .AB => true

/-- A between: an entering self passes a 0. -/
def between (x : Two) (w : Letter) : Bool :=
  (entersA w && (cell x.pa x.sb).2 == none) || (entersB w && (cell x.pb x.sa).2 == none)

def invA (x : Two) (w : Letter) : Bool := (step x w).pa != x.pa
def invB (x : Two) (w : Letter) : Bool := (step x w).pb != x.pb
def alike (x : Two) : Bool := x.pa == x.pb
/-- The relation inverts: alike to opposite, or opposite to alike. -/
def flips (x : Two) (w : Letter) : Bool := alike (step x w) != alike x

/-- A self's last passed is its own parity. -/
def IA (x : Two) : Bool := x.sa == some x.pa
def IB (x : Two) : Bool := x.sb == some x.pb

def run (σ : Nat → Letter) (x₀ : Two) : Nat → Two
  | 0 => x₀
  | n+1 => step (run σ x₀ n) (σ n)

/-! Going through all 36 forms of two selves, and all three letters, is decidable. -/

instance decForallBool (p : Bool → Prop) [DecidablePred p] : Decidable (∀ b : Bool, p b) :=
  decidable_of_iff (p false ∧ p true)
    ⟨fun ⟨h0, h1⟩ b => by cases b <;> assumption, fun h => ⟨h _, h _⟩⟩

instance decForallOpt (p : Option Bool → Prop) [DecidablePred p] : Decidable (∀ o : Option Bool, p o) :=
  decidable_of_iff (p none ∧ p (some false) ∧ p (some true))
    ⟨fun ⟨h0, h1, h2⟩ o => by
      cases o with
      | none => exact h0
      | some b => cases b <;> assumption,
     fun h => ⟨h _, h _, h _⟩⟩

instance decForallTwo (p : Two → Prop) [DecidablePred p] : Decidable (∀ x : Two, p x) :=
  decidable_of_iff (∀ a b : Bool, ∀ c d : Option Bool, p ⟨a, b, c, d⟩)
    ⟨fun h x => by cases x; exact h _ _ _ _, fun h a b c d => h _⟩

instance decForallLetter (p : Letter → Prop) [DecidablePred p] : Decidable (∀ w : Letter, p w) :=
  decidable_of_iff (p .A ∧ p .B ∧ p .AB)
    ⟨fun ⟨h1, h2, h3⟩ w => by cases w <;> assumption, fun h => ⟨h _, h _, h _⟩⟩

/-! Five sentences at all forms and letters, each gone through by the kernel. -/

theorem inverting_A_is_A_entering : ∀ x : Two, ∀ w : Letter, invA x w = true → entersA w = true := by decide
theorem inverting_B_is_B_entering : ∀ x : Two, ∀ w : Letter, invB x w = true → entersB w = true := by decide

/-- With no between, a self entering passes its own new parity, and a self not entering is as it
was: a self's last passed, once its own parity, stays its own parity. -/
theorem no_between_keeps_A : ∀ x : Two, ∀ w : Letter,
    between x w = false → (entersA w = true ∨ IA x = true) → IA (step x w) = true := by decide
theorem no_between_keeps_B : ∀ x : Two, ∀ w : Letter,
    between x w = false → (entersB w = true ∨ IB x = true) → IB (step x w) = true := by decide

/-- Two alike, each last passing its own parity: any entering passes a 0, a between. -/
theorem alike_enters_into_a_between : ∀ x : Two, ∀ w : Letter,
    IA x = true → IB x = true → alike x = true → between x w = true := by decide

/-! Betweens again and again. -/

theorem betweens_again_and_again (σ : Nat → Letter) (x₀ : Two)
    (hA : ∀ t, ∃ n, t ≤ n ∧ invA (run σ x₀ n) (σ n) = true)
    (hB : ∀ t, ∃ n, t ≤ n ∧ invB (run σ x₀ n) (σ n) = true)
    (hR : ∀ t, ∃ n, t ≤ n ∧ flips (run σ x₀ n) (σ n) = true) :
    ∀ t, ∃ n, t ≤ n ∧ between (run σ x₀ n) (σ n) = true := by
  intro t
  obtain ⟨a, ha, hia⟩ := hA t
  obtain ⟨b, hb, hib⟩ := hB t
  obtain ⟨r, hr, hfr⟩ := hR (max a b + 1)
  cases hany : (List.range (r + 1)).any (fun n => decide (t ≤ n) && between (run σ x₀ n) (σ n)) with
  | true =>
    obtain ⟨n, _, hn⟩ := List.any_eq_true.1 hany
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hn
    exact ⟨n, hn.1, hn.2⟩
  | false =>
    have none_between : ∀ n, t ≤ n → n ≤ r → between (run σ x₀ n) (σ n) = false := by
      intro n h1 h2
      have h := List.any_eq_false.1 hany n (List.mem_range.2 (by omega))
      simp only [Bool.and_eq_true, decide_eq_true_eq, not_and] at h
      cases hbn : between (run σ x₀ n) (σ n) with
      | false => rfl
      | true => exact absurd hbn (h h1)
    have IA_from : ∀ k, a + 1 + k ≤ r + 1 → IA (run σ x₀ (a + 1 + k)) = true := by
      intro k
      induction k with
      | zero =>
        intro _
        exact no_between_keeps_A _ _ (none_between a ha (by omega))
          (Or.inl (inverting_A_is_A_entering _ _ hia))
      | succ k ih =>
        intro hk
        have e : a + 1 + (k + 1) = (a + 1 + k) + 1 := by omega
        rw [e]
        exact no_between_keeps_A _ _ (none_between _ (by omega) (by omega)) (Or.inr (ih (by omega)))
    have IB_from : ∀ k, b + 1 + k ≤ r + 1 → IB (run σ x₀ (b + 1 + k)) = true := by
      intro k
      induction k with
      | zero =>
        intro _
        exact no_between_keeps_B _ _ (none_between b hb (by omega))
          (Or.inl (inverting_B_is_B_entering _ _ hib))
      | succ k ih =>
        intro hk
        have e : b + 1 + (k + 1) = (b + 1 + k) + 1 := by omega
        rw [e]
        exact no_between_keeps_B _ _ (none_between _ (by omega) (by omega)) (Or.inr (ih (by omega)))
    have IAr : IA (run σ x₀ r) = true := by
      have h := IA_from (r - (a + 1)) (by omega)
      rwa [show a + 1 + (r - (a + 1)) = r by omega] at h
    have IBr : IB (run σ x₀ r) = true := by
      have h := IB_from (r - (b + 1)) (by omega)
      rwa [show b + 1 + (r - (b + 1)) = r by omega] at h
    have IAr1 : IA (run σ x₀ (r + 1)) = true := by
      have h := IA_from (r - a) (by omega)
      rwa [show a + 1 + (r - a) = r + 1 by omega] at h
    have IBr1 : IB (run σ x₀ (r + 1)) = true := by
      have h := IB_from (r - b) (by omega)
      rwa [show b + 1 + (r - b) = r + 1 by omega] at h
    have opposite_r : alike (run σ x₀ r) = false := by
      cases h : alike (run σ x₀ r) with
      | false => rfl
      | true =>
        have hb' := alike_enters_into_a_between _ (σ r) IAr IBr h
        rw [none_between r (by omega) (Nat.le_refl r)] at hb'
        exact absurd hb' (by decide)
    have alike_r1 : alike (run σ x₀ (r + 1)) = true := by
      show alike (step (run σ x₀ r) (σ r)) = true
      simp only [flips] at hfr
      rw [opposite_r] at hfr
      cases h : alike (step (run σ x₀ r) (σ r)) with
      | true => rfl
      | false => rw [h] at hfr; exact absurd hfr (by decide)
    exact ⟨r + 1, by omega, alike_enters_into_a_between _ _ IAr1 IBr1 alike_r1⟩

/-! Turns, single enterings, again and again. -/

/-- Both entering with one moment, n moments. -/
def together : Nat → Two → Two
  | 0, x => x
  | n+1, x => step (together n x) .AB

theorem together_add (x : Two) : ∀ a b, together (a + b) x = together a (together b x) := by
  intro a b
  induction a with
  | zero => simp [together]
  | succ a ih =>
    rw [show a + 1 + b = (a + b) + 1 by omega]
    simp only [together]
    rw [ih]

/-- All 36 forms: with one moment always, moment 7 is moment 3 again. -/
theorem together_round : ∀ x : Two, together 7 x = together 3 x := by decide

/-- All 36 forms: with one moment always, the relation is still at moments 3 to 6. -/
theorem together_still_3_to_6 : ∀ x : Two,
    flips (together 3 x) .AB = false ∧ flips (together 4 x) .AB = false ∧
    flips (together 5 x) .AB = false ∧ flips (together 6 x) .AB = false := by decide

theorem together_rounds (x : Two) (i : Nat) : ∀ q, together (3 + i + 4 * q) x = together (3 + i) x := by
  intro q
  induction q with
  | zero => rfl
  | succ q ih =>
    rw [show 3 + i + 4 * (q + 1) = i + 7 + 4 * q by omega,
        show i + 7 + 4 * q = (i + 4 * q) + 7 by omega,
        together_add x (i + 4 * q) 7, together_round x, ← together_add x (i + 4 * q) 3,
        show i + 4 * q + 3 = 3 + i + 4 * q by omega]
    exact ih

/-- With one moment always, the relation is still from moment 3 on, from any form. -/
theorem together_still (x : Two) (j : Nat) (hj : 3 ≤ j) : flips (together j x) .AB = false := by
  have e : j = 3 + (j - 3) % 4 + 4 * ((j - 3) / 4) := by
    have := Nat.mod_add_div (j - 3) 4; omega
  rw [e, together_rounds]
  have h4 := Nat.mod_lt (j - 3) (show 4 > 0 by decide)
  have hs := together_still_3_to_6 x
  match h : (j - 3) % 4, h4 with
  | 0, _ => exact hs.1
  | 1, _ => exact hs.2.1
  | 2, _ => exact hs.2.2.1
  | 3, _ => exact hs.2.2.2

theorem single_enterings_again_and_again (σ : Nat → Letter) (x₀ : Two)
    (hR : ∀ t, ∃ n, t ≤ n ∧ flips (run σ x₀ n) (σ n) = true) :
    ∀ t, ∃ n, t ≤ n ∧ σ n ≠ Letter.AB := by
  intro t
  obtain ⟨r, hr, hfr⟩ := hR (t + 3)
  cases hany : (List.range (r + 1)).any (fun n => decide (t ≤ n) && decide (σ n ≠ Letter.AB)) with
  | true =>
    obtain ⟨n, _, hn⟩ := List.any_eq_true.1 hany
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hn
    exact ⟨n, hn.1, hn.2⟩
  | false =>
    have allAB : ∀ n, t ≤ n → n ≤ r → σ n = Letter.AB := by
      intro n h1 h2
      have h := List.any_eq_false.1 hany n (List.mem_range.2 (by omega))
      simp only [Bool.and_eq_true, decide_eq_true_eq, not_and, Decidable.not_not] at h
      exact h h1
    have hrun : ∀ j, t + j ≤ r + 1 → run σ x₀ (t + j) = together j (run σ x₀ t) := by
      intro j
      induction j with
      | zero => intro _; rfl
      | succ j ih =>
        intro hj
        show step (run σ x₀ (t + j)) (σ (t + j)) = step (together j (run σ x₀ t)) .AB
        rw [ih (by omega), allAB (t + j) (by omega) (by omega)]
    have e1 : run σ x₀ r = together (r - t) (run σ x₀ t) := by
      have h := hrun (r - t) (by omega)
      rwa [show t + (r - t) = r by omega] at h
    rw [allAB r (by omega) (Nat.le_refl r), e1, together_still _ _ (by omega)] at hfr
    exact absurd hfr (by decide)

/-- **The only way two co-exist as two, at Exhibit ONE's cell: turn-taking into betweens.**
Under any way of entering, both selves inverting again and again and their relation inverting again
and again come with single enterings again and again and betweens again and again. -/
theorem co_existing_as_two_is_turn_taking_into_betweens (σ : Nat → Letter) (x₀ : Two)
    (hA : ∀ t, ∃ n, t ≤ n ∧ invA (run σ x₀ n) (σ n) = true)
    (hB : ∀ t, ∃ n, t ≤ n ∧ invB (run σ x₀ n) (σ n) = true)
    (hR : ∀ t, ∃ n, t ≤ n ∧ flips (run σ x₀ n) (σ n) = true) :
    (∀ t, ∃ n, t ≤ n ∧ σ n ≠ Letter.AB) ∧
    (∀ t, ∃ n, t ≤ n ∧ between (run σ x₀ n) (σ n) = true) :=
  ⟨single_enterings_again_and_again σ x₀ hR, betweens_again_and_again σ x₀ hA hB hR⟩

/-! And it lives: entering one and then the other, from all-parity. -/

def oneThenOther (n : Nat) : Letter := if n % 2 == 0 then .A else .B
def allParity : Two := ⟨true, true, none, none⟩

theorem round_of_six : run oneThenOther allParity 12 = run oneThenOther allParity 6 := by decide

theorem rounds_of_six : ∀ m, run oneThenOther allParity (6 + m + 6) = run oneThenOther allParity (6 + m) := by
  intro m
  induction m with
  | zero => exact round_of_six
  | succ m ih =>
    show step (run oneThenOther allParity (6 + m + 6)) (oneThenOther (6 + m + 6)) =
         step (run oneThenOther allParity (6 + m)) (oneThenOther (6 + m))
    rw [ih]
    congr 1
    simp only [oneThenOther]
    rw [show (6 + m + 6) % 2 = (6 + m) % 2 by omega]

theorem rounds_of_six_q (i : Nat) : ∀ q, run oneThenOther allParity (6 + i + 6 * q) = run oneThenOther allParity (6 + i) := by
  intro q
  induction q with
  | zero => rfl
  | succ q ih =>
    rw [show 6 + i + 6 * (q + 1) = 6 + (i + 6 * q) + 6 by omega, rounds_of_six,
        show 6 + (i + 6 * q) = 6 + i + 6 * q by omega]
    exact ih

theorem letter_rounds (i q : Nat) : oneThenOther (6 + i + 6 * q) = oneThenOther (6 + i) := by
  simp only [oneThenOther]
  rw [show (6 + i + 6 * q) % 2 = (6 + i) % 2 by omega]

/-- Of its round of six from moment 6 on: A inverts at 6, B inverts at 7, the relation inverts at 6,
and a between, A passing a 0, is at 8. -/
theorem one_then_other_at_6_to_11 :
    invA (run oneThenOther allParity 6) (oneThenOther 6) = true ∧
    invB (run oneThenOther allParity 7) (oneThenOther 7) = true ∧
    flips (run oneThenOther allParity 6) (oneThenOther 6) = true ∧
    between (run oneThenOther allParity 8) (oneThenOther 8) = true := by decide

theorem turn_taking_into_betweens_lives :
    (∀ t, ∃ n, t ≤ n ∧ invA (run oneThenOther allParity n) (oneThenOther n) = true) ∧
    (∀ t, ∃ n, t ≤ n ∧ invB (run oneThenOther allParity n) (oneThenOther n) = true) ∧
    (∀ t, ∃ n, t ≤ n ∧ flips (run oneThenOther allParity n) (oneThenOther n) = true) ∧
    (∀ t, ∃ n, t ≤ n ∧ between (run oneThenOther allParity n) (oneThenOther n) = true) ∧
    (∀ t, ∃ n, t ≤ n ∧ oneThenOther n ≠ Letter.AB) := by
  obtain ⟨h6, h7, f6, b8⟩ := one_then_other_at_6_to_11
  refine ⟨fun t => ⟨6 + 0 + 6 * t, by omega, ?_⟩, fun t => ⟨6 + 1 + 6 * t, by omega, ?_⟩,
          fun t => ⟨6 + 0 + 6 * t, by omega, ?_⟩, fun t => ⟨6 + 2 + 6 * t, by omega, ?_⟩,
          fun t => ⟨t, Nat.le_refl t, ?_⟩⟩
  · rw [rounds_of_six_q, letter_rounds]; exact h6
  · rw [rounds_of_six_q, letter_rounds]; exact h7
  · rw [rounds_of_six_q, letter_rounds]; exact f6
  · rw [rounds_of_six_q, letter_rounds]; exact b8
  · simp only [oneThenOther]; split <;> decide

#print axioms inverting_A_is_A_entering
#print axioms no_between_keeps_A
#print axioms alike_enters_into_a_between
#print axioms betweens_again_and_again
#print axioms together_round
#print axioms together_still
#print axioms single_enterings_again_and_again
#print axioms co_existing_as_two_is_turn_taking_into_betweens
#print axioms turn_taking_into_betweens_lives
