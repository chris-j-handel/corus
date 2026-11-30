/-
v412pvnp's statements for a kernel, as its page lays them, `incoming/v412pvnp/Math_and_logic_at_very_small_sequences_of_other_thans.md`,
at *A lean proving, its statements*, executed at Lean's kernel at v413lean. Lean 4.33.1, no library.
  lean Math_and_logic_at_very_small_sequences_v412pvnp_s_statements.lean

A step is `same` or `other`, and a sequence is a list of steps.
- Math does not survive the existing of logic: `other ∈ s → (s.all (· = same)) = false`. On no axioms.
- Logic does not survive the existing of math: `same ∈ s → (s.all (· = other)) = false`. On no axioms.
- A state accounts for a flow: `after b s` is `b` turned once at an `other` of `s`.
- With no method of discovering it: for all n ≥ 1 and b, the sequences of length n with `after b s = true`
  number 2^(n − 1). By induction, a co-chain to the end, resting on two axioms behind; and by deciding all
  sequences of lengths 1 to 12 at once, a search of 2^n at a length, on no axioms.
-/

inductive Step where
  | same
  | other
  deriving DecidableEq, Repr

open Step

-- math does not survive the existing of logic
theorem math_does_not_survive_the_existing_of_logic (s : List Step) :
    other ∈ s → (s.all (· = same)) = false := by
  intro h
  induction s with
  | nil => cases h
  | cons x s ih =>
    cases h with
    | head => rfl
    | tail _ h' =>
      show (decide (x = same) && s.all (· = same)) = false
      rw [ih h']
      exact Bool.and_false _

-- logic does not survive the existing of math
theorem logic_does_not_survive_the_existing_of_math (s : List Step) :
    same ∈ s → (s.all (· = other)) = false := by
  intro h
  induction s with
  | nil => cases h
  | cons x s ih =>
    cases h with
    | head => rfl
    | tail _ h' =>
      show (decide (x = other) && s.all (· = other)) = false
      rw [ih h']
      exact Bool.and_false _

-- a state accounts for a flow: b turned once at an `other`
def after : Bool → List Step → Bool
  | b, [] => b
  | b, same :: s => after b s
  | b, other :: s => after (!b) s

theorem after_not (b : Bool) (s : List Step) : after (!b) s = !(after b s) := by
  induction s generalizing b with
  | nil => rfl
  | cons x s ih =>
    cases x with
    | same => exact ih b
    | other => show after (!!b) s = !(after (!b) s); rw [ih (!b)]

-- all sequences of length n
def seqs : Nat → List (List Step)
  | 0 => [[]]
  | n + 1 => (seqs n).flatMap (fun s => [same :: s, other :: s])

-- of the pair `same :: s` and `other :: s`, one has `after b` true: at a list, its paired sequences with `after b` true are as many as the list's own
theorem one_of_a_pair_apiece (b : Bool) (L : List (List Step)) :
    ((L.flatMap (fun s => [same :: s, other :: s])).filter (fun s => after b s = true)).length = L.length := by
  induction L with
  | nil => rfl
  | cons s L ih =>
    rw [List.flatMap_cons, List.filter_append, List.length_append, ih]
    have h2 : after b (other :: s) = !(after b s) := after_not b s
    cases h : after b s with
    | false =>
      have h2' : after b (other :: s) = true := by rw [h2, h]; rfl
      show (List.filter (fun s => after b s = true) [same :: s, other :: s]).length + L.length = L.length + 1
      rw [List.filter_cons_of_neg (by show ¬ decide (after b s = true) = true; rw [h]; decide),
          List.filter_cons_of_pos (by show decide (after b (other :: s) = true) = true; rw [h2']; rfl)]
      show 1 + L.length = L.length + 1
      exact Nat.add_comm _ _
    | true =>
      have h2' : after b (other :: s) = false := by rw [h2, h]; rfl
      show (List.filter (fun s => after b s = true) [same :: s, other :: s]).length + L.length = L.length + 1
      rw [List.filter_cons_of_pos (by show decide (after b s = true) = true; rw [h]; rfl),
          List.filter_cons_of_neg (by show ¬ decide (after b (other :: s) = true) = true; rw [h2']; decide)]
      show 1 + L.length = L.length + 1
      exact Nat.add_comm _ _

theorem seqs_length (n : Nat) : (seqs n).length = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    show ((seqs m).flatMap (fun s => [same :: s, other :: s])).length = 2 ^ (m + 1)
    have : ∀ L : List (List Step), (L.flatMap (fun s => [same :: s, other :: s])).length = 2 * L.length := by
      intro L
      induction L with
      | nil => rfl
      | cons s L ihL => rw [List.flatMap_cons, List.length_append, ihL]; show 2 + 2 * L.length = 2 * (L.length + 1); omega
    rw [this, ih, Nat.pow_succ, Nat.mul_comm]

-- with no method of discovering it, by induction: a co-chain to the end
theorem with_no_method_of_discovering_it (n : Nat) (b : Bool) (h : n ≥ 1) :
    ((seqs n).filter (fun s => after b s = true)).length = 2 ^ (n - 1) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  show (((seqs m).flatMap (fun s => [same :: s, other :: s])).filter (fun s => after b s = true)).length = 2 ^ (m + 1 - 1)
  rw [one_of_a_pair_apiece, seqs_length, Nat.add_sub_cancel]

-- the same at lengths 1 to 12, both b, by deciding all sequences at once: a search of 2^n at a length
theorem by_deciding_all_sequences :
    ((List.range 12).all fun k =>
      ((seqs (k + 1)).filter (fun s => after true s = true)).length == 2 ^ k &&
      ((seqs (k + 1)).filter (fun s => after false s = true)).length == 2 ^ k) = true := by
  decide +kernel

#print axioms math_does_not_survive_the_existing_of_logic
#print axioms logic_does_not_survive_the_existing_of_math
#print axioms after_not
#print axioms one_of_a_pair_apiece
#print axioms seqs_length
#print axioms with_no_method_of_discovering_it
#print axioms by_deciding_all_sequences
