/-!
# R27: Exhibit ONE's step as its key-alone steps together

v415 rigor, for the one plan from 12:15: R27's gate in Lean, as v415 captain2 laid it. Exhibit ONE's
code as it is (`incoming/v410primes/working/exhibit_one_code_as_it_is.py`), line for line:
`_1_now_existing` and `_17_next_existing`, with a Python dict as a list of its keys in the order they
came in. A key is a 4-now-co-same-existing; a parity is an `Int`.

The theorem: at all selves, the whole step's priors and arrivings, at one key, are the step of
the society at that key alone. Thus a flip at one key never reaches another key, at any
moment.

Lean 4.33.1, its core library alone. A theorem's name is its sentence's words.
-/

namespace ExhibitOne

variable {K : Type} [DecidableEq K]

/-- A Python dict's value at a key. -/
def dget : List (K × Int) → K → Option Int
  | [], _ => none
  | (k', v) :: rest, k => if k' = k then some v else dget rest k

/-- A Python dict's `d[k] = v`: in place at k, or at the end. -/
def dset : List (K × Int) → K → Int → List (K × Int)
  | [], k, v => [(k, v)]
  | (k', v') :: rest, k, v => if k' = k then (k, v) :: rest else (k', v') :: dset rest k v

/-- A list at one key alone. -/
def keyAlone (k : K) (l : List (K × Int)) : List (K × Int) := l.filter (fun e => e.1 = k)

/-- `dict(l)`. -/
def dictOf (l : List (K × Int)) : List (K × Int) := l.foldl (fun d e => dset d e.1 e.2) []

/-- One arriving in `_1_now_existing`'s 14-next-possibling loop, lines 7 to 17. -/
def aggStep (d : List (K × Int)) (e : K × Int) : List (K × Int) :=
  if e.2 ≠ 0 then
    match dget d e.1 with
    | none => dset d e.1 (if e.2 > 0 then 1 else -1)
    | some a => if decide (a > 0) ≠ decide (e.2 > 0) then dset d e.1 0 else d
  else d

/-- One prior in the 12-next-co-same-existing loop, lines 19 to 26, with the 14-next-possibling `A`. -/
def outStep (A : List (K × Int)) (d : List (K × Int)) (e : K × Int) : List (K × Int) :=
  if (dget A e.1).getD 0 ≠ 0 ∧ decide ((dget A e.1).getD 0 > 0) = decide (e.2 > 0) then
    dset d e.1 0
  else dset d e.1 (if e.2 > 0 then -1 else 1)

/-- One 10-next-co-possibling into the 11-next-co-observing, lines 29 to 31. -/
def priorStep (n : List (K × Int)) (e : K × Int) : List (K × Int) :=
  if e.2 ≠ 0 then dset n e.1 e.2 else n

/-- `_1_now_existing(prior, arrivings)`: its 10-next-co-possibling and 11-next-co-observing. -/
def nowExisting (prior arrivings : List (K × Int)) : List (K × Int) × List (K × Int) :=
  let A := arrivings.foldl aggStep []
  let out := prior.foldl (outStep A) A
  (out, out.foldl priorStep (dictOf prior))

variable {S : Type} [DecidableEq S]

/-- `_17_next_existing`: the selves in the society's order, routes 6, 10 and 9 by
`routes s n`, a self's prior and arrivings by `state`. -/
def nextExisting (selves : List S) (routes : S → Nat → Option S)
    (state : S → List (K × Int) × List (K × Int)) (t : S) : List (K × Int) × List (K × Int) :=
  ((nowExisting (state t).1 (state t).2).2,
   selves.flatMap (fun s => [6, 10, 9].flatMap (fun n =>
     if routes s n = some t then (nowExisting (state s).1 (state s).2).1 else [])))

/-- The society at one key alone, priors and arrivings, as v415 captain2's `keys_alone`. -/
def keysAlone (k : K) (state : S → List (K × Int) × List (K × Int)) :
    S → List (K × Int) × List (K × Int) :=
  fun s => (keyAlone k (state s).1, keyAlone k (state s).2)

/-! ## A dict at one key -/

theorem dget_at_its_key_alone (k : K) : ∀ d : List (K × Int), dget (keyAlone k d) k = dget d k
  | [] => rfl
  | (k', v) :: rest => by
    by_cases h : k' = k
    · subst h
      simp [keyAlone, dget]
    · simp [keyAlone, dget, h]
      exact dget_at_its_key_alone k rest

theorem dset_at_its_key_alone (k k' : K) (v : Int) : ∀ d : List (K × Int),
    keyAlone k (dset d k' v) = if k' = k then dset (keyAlone k d) k v else keyAlone k d
  | [] => by
    by_cases h : k' = k
    · subst h
      simp [keyAlone, dset]
    · simp [keyAlone, dset, h]
  | (k'', v'') :: rest => by
    have ih := dset_at_its_key_alone k k' v rest
    by_cases h1 : k'' = k'
    · subst h1
      by_cases h2 : k'' = k
      · subst h2
        simp [keyAlone, dset]
      · simp [keyAlone, dset, h2]
    · by_cases h2 : k'' = k
      · subst h2
        have h3 : ¬ k' = k'' := fun e => h1 e.symm
        simp [keyAlone, dset, h1, h3] at ih ⊢
        exact ih
      · simp [keyAlone, dset, h1, h2] at ih ⊢
        exact ih

theorem keyAlone_cons (k : K) (e : K × Int) (rest : List (K × Int)) :
    keyAlone k (e :: rest) = if e.1 = k then e :: keyAlone k rest else keyAlone k rest := by
  by_cases h : e.1 = k <;> simp [keyAlone, h]

theorem keyAlone_append (k : K) (l₁ l₂ : List (K × Int)) :
    keyAlone k (l₁ ++ l₂) = keyAlone k l₁ ++ keyAlone k l₂ := by
  simp [keyAlone, List.filter_append]

/-- A fold whose step touches the key it is at alone, at one key, is the fold at that
key alone. -/
theorem a_fold_at_one_key_is_the_fold_at_that_key_alone (k : K)
    (step : List (K × Int) → K × Int → List (K × Int))
    (hstep : ∀ d e, keyAlone k (step d e) = if e.1 = k then step (keyAlone k d) e else keyAlone k d) :
    ∀ (l d : List (K × Int)), keyAlone k (l.foldl step d) = (keyAlone k l).foldl step (keyAlone k d)
  | [], _ => rfl
  | e :: rest, d => by
    rw [List.foldl_cons, a_fold_at_one_key_is_the_fold_at_that_key_alone k step hstep rest (step d e),
      hstep d e, keyAlone_cons]
    by_cases h : e.1 = k
    · simp only [h, if_true, List.foldl_cons]
    · simp only [h, if_false]

omit [DecidableEq K] in
theorem folds_alike_on_a_list_are_one (f g : List (K × Int) → K × Int → List (K × Int)) :
    ∀ (l d : List (K × Int)), (∀ d e, e ∈ l → f d e = g d e) → l.foldl f d = l.foldl g d
  | [], _, _ => rfl
  | e :: rest, d, h => by
    simp only [List.foldl_cons]
    rw [h d e (by simp)]
    exact folds_alike_on_a_list_are_one f g rest (g d e) (fun d' e' he => h d' e' (by simp [he]))

theorem a_list_at_one_key_alone_is_at_that_key (k : K) (l : List (K × Int)) :
    ∀ e ∈ keyAlone k l, e.1 = k := by
  intro e he
  simpa [keyAlone] using (List.mem_filter.1 he).2

/-! ## `_1_now_existing` at one key -/

theorem the_arriving_step_touches_its_key_alone (k : K) (d : List (K × Int)) (e : K × Int) :
    keyAlone k (aggStep d e) = if e.1 = k then aggStep (keyAlone k d) e else keyAlone k d := by
  by_cases h : e.1 = k
  · simp only [h, if_true]
    unfold aggStep
    rw [h, dget_at_its_key_alone]
    split
    · split <;> simp [dset_at_its_key_alone]
      split <;> simp [dset_at_its_key_alone]
    · rfl
  · simp only [h, if_false]
    unfold aggStep
    split
    · split
      · simp [dset_at_its_key_alone, h]
      · split
        · simp [dset_at_its_key_alone, h]
        · rfl
    · rfl

theorem the_prior_step_touches_its_key_alone (k : K) (A d : List (K × Int)) (e : K × Int) :
    keyAlone k (outStep A d e) = if e.1 = k then outStep A (keyAlone k d) e else keyAlone k d := by
  by_cases h : e.1 = k
  · simp only [h, if_true]
    unfold outStep
    split <;> simp [dset_at_its_key_alone, h]
  · simp only [h, if_false]
    unfold outStep
    split <;> simp [dset_at_its_key_alone, h]

theorem the_observing_step_touches_its_key_alone (k : K) (n : List (K × Int)) (e : K × Int) :
    keyAlone k (priorStep n e) = if e.1 = k then priorStep (keyAlone k n) e else keyAlone k n := by
  unfold priorStep
  by_cases h : e.1 = k
  · by_cases h2 : e.2 ≠ 0
    · simp [h2, dset_at_its_key_alone, h]
    · simp [h2, h]
  · by_cases h2 : e.2 ≠ 0
    · simp [h2, dset_at_its_key_alone, h]
    · simp [h2, h]

theorem dict_of_a_list_at_one_key (k : K) (l : List (K × Int)) :
    keyAlone k (dictOf l) = dictOf (keyAlone k l) := by
  unfold dictOf
  rw [a_fold_at_one_key_is_the_fold_at_that_key_alone k (fun d e => dset d e.1 e.2)
    (fun d e => by
      rw [dset_at_its_key_alone]
      by_cases h : e.1 = k <;> simp [h])]
  rfl

/-- `_1_now_existing`, at one key, is `_1_now_existing` of its prior and arrivings at
that key alone: its 10-next-co-possibling and its 11-next-co-observing. -/
theorem now_existing_at_one_key_is_now_existing_at_that_key_alone (k : K)
    (prior arrivings : List (K × Int)) :
    keyAlone k (nowExisting prior arrivings).1 =
        (nowExisting (keyAlone k prior) (keyAlone k arrivings)).1 ∧
      keyAlone k (nowExisting prior arrivings).2 =
        (nowExisting (keyAlone k prior) (keyAlone k arrivings)).2 := by
  have hA : keyAlone k (arrivings.foldl aggStep []) = (keyAlone k arrivings).foldl aggStep [] := by
    rw [a_fold_at_one_key_is_the_fold_at_that_key_alone k aggStep
      (the_arriving_step_touches_its_key_alone k)]
    rfl
  have hget : dget (arrivings.foldl aggStep []) k = dget ((keyAlone k arrivings).foldl aggStep []) k := by
    rw [← hA, dget_at_its_key_alone]
  have hout : keyAlone k (prior.foldl (outStep (arrivings.foldl aggStep [])) (arrivings.foldl aggStep [])) =
      (keyAlone k prior).foldl (outStep ((keyAlone k arrivings).foldl aggStep []))
        ((keyAlone k arrivings).foldl aggStep []) := by
    rw [a_fold_at_one_key_is_the_fold_at_that_key_alone k _
      (the_prior_step_touches_its_key_alone k _), hA]
    apply folds_alike_on_a_list_are_one
    intro d e he
    have hk := a_list_at_one_key_alone_is_at_that_key k prior e he
    unfold outStep
    rw [hk, hget]
  refine ⟨hout, ?_⟩
  show keyAlone k ((prior.foldl (outStep (arrivings.foldl aggStep [])) (arrivings.foldl aggStep [])).foldl
      priorStep (dictOf prior)) = _
  rw [a_fold_at_one_key_is_the_fold_at_that_key_alone k priorStep
    (the_observing_step_touches_its_key_alone k), hout, dict_of_a_list_at_one_key]
  rfl

/-! ## `_17_next_existing` at one key -/

theorem a_list_of_lists_at_one_key {α : Type} (k : K) (f : α → List (K × Int)) :
    ∀ l : List α, keyAlone k (l.flatMap f) = l.flatMap (fun a => keyAlone k (f a))
  | [] => rfl
  | a :: rest => by
    rw [List.flatMap_cons, List.flatMap_cons, keyAlone_append, a_list_of_lists_at_one_key k f rest]

/-- R27: Exhibit ONE's step is its key-alone steps together. At all selves, the whole step's priors
and arrivings, at one key, are the step of the society at that key alone. -/
theorem exhibit_ONE_s_step_is_its_key_alone_steps_together (selves : List S)
    (routes : S → Nat → Option S) (state : S → List (K × Int) × List (K × Int)) (k : K) (t : S) :
    keysAlone k (nextExisting selves routes state) t =
      nextExisting selves routes (keysAlone k state) t := by
  unfold keysAlone nextExisting
  simp only
  congr 1
  · exact (now_existing_at_one_key_is_now_existing_at_that_key_alone k _ _).2
  · rw [a_list_of_lists_at_one_key]
    congr 1
    funext s
    rw [a_list_of_lists_at_one_key]
    congr 1
    funext n
    split
    · exact (now_existing_at_one_key_is_now_existing_at_that_key_alone k _ _).1
    · rfl

/-- m moments of Exhibit ONE's step. -/
def moments (selves : List S) (routes : S → Nat → Option S) :
    Nat → (S → List (K × Int) × List (K × Int)) → S → List (K × Int) × List (K × Int)
  | 0, state => state
  | m + 1, state => moments selves routes m (nextExisting selves routes state)

/-- At any number of moments, the society at one key is the society's moments at that key
alone. -/
theorem at_all_moments_the_society_at_one_key_is_its_moments_at_that_key_alone
    (selves : List S) (routes : S → Nat → Option S) (k : K) :
    ∀ (m : Nat) (state : S → List (K × Int) × List (K × Int)),
      keysAlone k (moments selves routes m state) = moments selves routes m (keysAlone k state)
  | 0, _ => rfl
  | m + 1, state => by
    simp only [moments]
    rw [at_all_moments_the_society_at_one_key_is_its_moments_at_that_key_alone selves routes k m]
    congr 1
    funext t
    exact exhibit_ONE_s_step_is_its_key_alone_steps_together selves routes state k t

/-- The gate's 0: two societies alike at a key are alike at that key at all moments, whatever they
are at other keys. A flip at one key never reaches another key. -/
theorem a_flip_at_one_key_never_reaches_another_key (selves : List S) (routes : S → Nat → Option S)
    (k : K) (m : Nat) (state₁ state₂ : S → List (K × Int) × List (K × Int))
    (h : keysAlone k state₁ = keysAlone k state₂) :
    keysAlone k (moments selves routes m state₁) = keysAlone k (moments selves routes m state₂) := by
  rw [at_all_moments_the_society_at_one_key_is_its_moments_at_that_key_alone,
    at_all_moments_the_society_at_one_key_is_its_moments_at_that_key_alone, h]

end ExhibitOne

#print axioms ExhibitOne.dget_at_its_key_alone
#print axioms ExhibitOne.dset_at_its_key_alone
#print axioms ExhibitOne.keyAlone_cons
#print axioms ExhibitOne.keyAlone_append
#print axioms ExhibitOne.a_fold_at_one_key_is_the_fold_at_that_key_alone
#print axioms ExhibitOne.folds_alike_on_a_list_are_one
#print axioms ExhibitOne.a_list_at_one_key_alone_is_at_that_key
#print axioms ExhibitOne.the_arriving_step_touches_its_key_alone
#print axioms ExhibitOne.the_prior_step_touches_its_key_alone
#print axioms ExhibitOne.the_observing_step_touches_its_key_alone
#print axioms ExhibitOne.dict_of_a_list_at_one_key
#print axioms ExhibitOne.now_existing_at_one_key_is_now_existing_at_that_key_alone
#print axioms ExhibitOne.a_list_of_lists_at_one_key
#print axioms ExhibitOne.exhibit_ONE_s_step_is_its_key_alone_steps_together
#print axioms ExhibitOne.at_all_moments_the_society_at_one_key_is_its_moments_at_that_key_alone
#print axioms ExhibitOne.a_flip_at_one_key_never_reaches_another_key
