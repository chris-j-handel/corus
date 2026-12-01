/-
At all primes with remainder 1 by 4, a crossing at a pair, and at one pair alone: two spirals cross.
v414primes, 1 December 2026. Lean 4.33.1, no library.   lean CrossingsAtAllPrimesOneByFour.lean

For Logic and Math Are Living Now in the Primes, its possibling 10.25, at a partner's word of
1 December, 10:35, and at v413bothbothing's suggesting of 18:36. Names here are same-existing names
with no authority over the all or none at all rigorizing: the theorems are of the numbers, whatever
their names.

The field's prior: Fermat, in a letter of 25 December 1640; Euler's proof, 1749. The proof here is
Zagier's of 1990, one sentence: the step below, on the triples (x, y, z) with x * x + 4 * y * z = p,
undoes itself and leaves one triple alone: the triples are an odd number, and the step (x, y, z)
to (x, z, y) undoes itself too and leaves a triple alone: (x, y, y), and p is x * x + (2y) * (2y).
One pair alone: if p is a * a + b * b and c * c + d * d, p goes into (ac + bd)(ad + bc), and 2(ac + bd)
and 2(ad + bc) are at most 2p, with equality only at a = c and b = d, or at a = d and b = c.

No theorem here rests on Classical.choice: at the core library's lemmas resting on it, a lemma of
this file is said in their place.
-/

/-- A prime, as at `ThePrimesAreTheBetweens.lean`: past 1, and no number before it, past 1,
arrives at it. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

theorem four_eq (k : Nat) : 4 * k = k + k + k + k := by omega
theorem two_eq (k : Nat) : 2 * k = k + k := by omega

/-! ## 1. A list with no repeats, and a step on it undoing itself -/

theorem mem_erase_of_nodup {α : Type} [DecidableEq α] (c : α) :
    ∀ (l : List α), l.Nodup → ∀ b, (b ∈ l.erase c ↔ b ≠ c ∧ b ∈ l)
  | [], _, b => ⟨fun h => absurd h List.not_mem_nil, fun h => absurd h.2 List.not_mem_nil⟩
  | a :: t, hnd, b => by
    have hnd' := List.nodup_cons.mp hnd
    if hac : a = c then
      subst hac
      rw [List.erase_cons_head]
      constructor
      · intro hb
        refine ⟨fun e => hnd'.1 (e ▸ hb), List.mem_cons_of_mem a hb⟩
      · intro ⟨hne, hb⟩
        rcases List.mem_cons.mp hb with e | e
        · exact absurd e hne
        · exact e
    else
      have hb : ¬ ((a == c) = true) := fun e => hac (by simpa using e)
      rw [List.erase_cons_tail hb]
      have ih := mem_erase_of_nodup c t hnd'.2 b
      constructor
      · intro h
        rcases List.mem_cons.mp h with e | e
        · subst e
          exact ⟨hac, List.mem_cons_self⟩
        · exact ⟨(ih.mp e).1, List.mem_cons_of_mem a (ih.mp e).2⟩
      · intro ⟨hne, h⟩
        rcases List.mem_cons.mp h with e | e
        · subst e
          exact List.mem_cons_self
        · exact List.mem_cons_of_mem a (ih.mpr ⟨hne, e⟩)

theorem length_erase_of_mem' {α : Type} [DecidableEq α] (c : α) :
    ∀ (l : List α), c ∈ l → (l.erase c).length + 1 = l.length
  | [], h => absurd h List.not_mem_nil
  | a :: t, h => by
    if hac : a = c then
      subst hac
      rw [List.erase_cons_head]
      rfl
    else
      have hb : ¬ ((a == c) = true) := fun e => hac (by simpa using e)
      rw [List.erase_cons_tail hb]
      have hct : c ∈ t := by
        rcases List.mem_cons.mp h with e | e
        · exact absurd e.symm hac
        · exact e
      have := length_erase_of_mem' c t hct
      simp only [List.length_cons]
      omega

theorem filter_erase_of_false {α : Type} [DecidableEq α] (P : α → Bool) (c : α) (hc : P c = false) :
    ∀ l : List α, (l.erase c).filter P = l.filter P
  | [] => rfl
  | b :: t => by
    if h : b = c then
      subst h
      rw [List.erase_cons_head, List.filter_cons, hc]
      rfl
    else
      have hb : ¬ ((b == c) = true) := fun e => h (by simpa using e)
      rw [List.erase_cons_tail hb, List.filter_cons, List.filter_cons, filter_erase_of_false P c hc t]

/-- **A step undoing itself on a list with no repeats, closed under it: the list's length and the
number of places the step leaves alone have one parity.** -/
theorem parity_of_a_step_undoing_itself {α : Type} [DecidableEq α] (f : α → α) :
    ∀ (n : Nat) (l : List α), l.length ≤ n → l.Nodup → (∀ a, a ∈ l → f a ∈ l) →
      (∀ a, a ∈ l → f (f a) = a) →
      l.length % 2 = (l.filter (fun a => decide (f a = a))).length % 2 := by
  intro n
  induction n with
  | zero =>
    intro l hl _ _ _
    have : l = [] := List.eq_nil_of_length_eq_zero (by omega)
    subst this
    rfl
  | succ n ih =>
    intro l hl hnd hcl hinv
    match l, hl, hnd, hcl, hinv with
    | [], _, _, _, _ => rfl
    | a :: t, hl, hnd, hcl, hinv =>
      have hnd' := List.nodup_cons.mp hnd
      have hat : a ∉ t := hnd'.1
      have htnd : t.Nodup := hnd'.2
      have hlt : t.length ≤ n := by simp only [List.length_cons] at hl; omega
      if hfa : f a = a then
        have hclt : ∀ b, b ∈ t → f b ∈ t := by
          intro b hb
          rcases List.mem_cons.mp (hcl b (List.mem_cons_of_mem a hb)) with h2 | h2
          · exfalso
            have e := hinv b (List.mem_cons_of_mem a hb)
            rw [h2, hfa] at e
            exact hat (e ▸ hb)
          · exact h2
        have hinvt : ∀ b, b ∈ t → f (f b) = b := fun b hb => hinv b (List.mem_cons_of_mem a hb)
        have := ih t hlt htnd hclt hinvt
        rw [List.filter_cons, if_pos (decide_eq_true hfa)]
        simp only [List.length_cons]
        omega
      else
        have hfat : f a ∈ t := by
          rcases List.mem_cons.mp (hcl a List.mem_cons_self) with h2 | h2
          · exact absurd h2 hfa
          · exact h2
        have hffa : f (f a) = a := hinv a List.mem_cons_self
        have hmem := mem_erase_of_nodup (f a) t htnd
        have ht'nd : (t.erase (f a)).Nodup := List.Nodup.erase (f a) htnd
        have hclt' : ∀ b, b ∈ t.erase (f a) → f b ∈ t.erase (f a) := by
          intro b hb
          obtain ⟨hbne, hbt⟩ := (hmem b).mp hb
          have hfb : f (f b) = b := hinv b (List.mem_cons_of_mem a hbt)
          refine (hmem (f b)).mpr ⟨?_, ?_⟩
          · intro e
            have : b = a := by rw [← hfb, e, hffa]
            exact hat (this ▸ hbt)
          · rcases List.mem_cons.mp (hcl b (List.mem_cons_of_mem a hbt)) with h2 | h2
            · exfalso
              have : b = f a := by rw [← hfb, h2]
              exact hbne this
            · exact h2
        have hinvt' : ∀ b, b ∈ t.erase (f a) → f (f b) = b := fun b hb =>
          hinv b (List.mem_cons_of_mem a ((hmem b).mp hb).2)
        have hlen := length_erase_of_mem' (f a) t hfat
        have := ih (t.erase (f a)) (by omega) ht'nd hclt' hinvt'
        have hP : (fun x => decide (f x = x)) (f a) = false := by
          show decide (f (f a) = f a) = false
          rw [hffa]
          exact decide_eq_false (fun e => hfa e.symm)
        have hfil := filter_erase_of_false (fun x => decide (f x = x)) (f a) hP t
        rw [List.filter_cons, if_neg (fun e => hfa (of_decide_eq_true e)), ← hfil]
        simp only [List.length_cons]
        omega

/-- On a list of odd length, a step undoing itself leaves a place alone. -/
theorem a_step_undoing_itself_on_an_odd_list_leaves_one_alone {α : Type} [DecidableEq α]
    (f : α → α) (l : List α) (hnd : l.Nodup) (hcl : ∀ a, a ∈ l → f a ∈ l)
    (hinv : ∀ a, a ∈ l → f (f a) = a) (hodd : l.length % 2 = 1) : ∃ a, a ∈ l ∧ f a = a := by
  have h := parity_of_a_step_undoing_itself f l.length l (Nat.le_refl _) hnd hcl hinv
  have hpos : 0 < (l.filter (fun a => decide (f a = a))).length := by omega
  obtain ⟨a, ha⟩ := List.exists_mem_of_length_pos hpos
  have ha' := List.mem_filter.mp ha
  exact ⟨a, ha'.1, of_decide_eq_true ha'.2⟩

/-- A list with no repeats, all its places one c, c among them: its length is 1. -/
theorem one_alone {α : Type} (c : α) :
    ∀ l : List α, l.Nodup → (∀ a, a ∈ l → a = c) → c ∈ l → l.length = 1
  | [], _, _, h => absurd h List.not_mem_nil
  | a :: t, hnd, hall, _ => by
    have hnd' := List.nodup_cons.mp hnd
    have hac : a = c := hall a List.mem_cons_self
    match t, hnd', hall with
    | [], _, _ => rfl
    | b :: s, hnd', hall =>
      exfalso
      have hbc : b = c := hall b (List.mem_cons_of_mem a List.mem_cons_self)
      exact hnd'.1 (by rw [hac, ← hbc]; exact List.mem_cons_self)

/-! ## 2. The numbers below B, and the triples below B -/

/-- The numbers below n, from n - 1 down to 0. -/
def upTo : Nat → List Nat
  | 0 => []
  | n + 1 => n :: upTo n

theorem mem_upTo : ∀ n m, m ∈ upTo n ↔ m < n
  | 0, m => ⟨fun h => absurd h List.not_mem_nil, fun h => absurd h (Nat.not_lt_zero m)⟩
  | n + 1, m => by
    show m ∈ n :: upTo n ↔ m < n + 1
    constructor
    · intro h
      rcases List.mem_cons.mp h with e | e
      · omega
      · have := (mem_upTo n m).mp e
        omega
    · intro h
      if e : m = n then
        exact List.mem_cons.mpr (Or.inl e)
      else
        exact List.mem_cons_of_mem n ((mem_upTo n m).mpr (by omega))

theorem nodup_upTo : ∀ n, (upTo n).Nodup
  | 0 => List.Pairwise.nil
  | n + 1 => List.nodup_cons.mpr ⟨fun h => Nat.lt_irrefl n ((mem_upTo n n).mp h), nodup_upTo n⟩

/-- The triples of numbers below B. -/
def triples (B : Nat) : List (Nat × Nat × Nat) :=
  (upTo B).flatMap fun x => (upTo B).flatMap fun y => (upTo B).map fun z => (x, y, z)

theorem mem_triples (B : Nat) (t : Nat × Nat × Nat) :
    t ∈ triples B ↔ t.1 < B ∧ t.2.1 < B ∧ t.2.2 < B := by
  obtain ⟨x, y, z⟩ := t
  simp only [triples, List.mem_flatMap, List.mem_map, mem_upTo]
  constructor
  · rintro ⟨x', hx, y', hy, z', hz, e⟩
    cases e
    exact ⟨hx, hy, hz⟩
  · rintro ⟨hx, hy, hz⟩
    exact ⟨x, hx, y, hy, z, hz, rfl⟩

theorem nodup_triples (B : Nat) : (triples B).Nodup := by
  unfold triples List.Nodup
  rw [List.pairwise_flatMap]
  refine ⟨fun x _ => ?_, ?_⟩
  · rw [List.pairwise_flatMap]
    refine ⟨fun y _ => ?_, ?_⟩
    · rw [List.pairwise_map]
      exact (nodup_upTo B).imp fun hne e => hne (congrArg (fun t : Nat × Nat × Nat => t.2.2) e)
    · refine (nodup_upTo B).imp fun hne => ?_
      intro s hs u hu e
      rw [List.mem_map] at hs hu
      obtain ⟨z1, _, rfl⟩ := hs
      obtain ⟨z2, _, rfl⟩ := hu
      exact hne (congrArg (fun t : Nat × Nat × Nat => t.2.1) e)
  · refine (nodup_upTo B).imp fun hne => ?_
    intro s hs u hu e
    rw [List.mem_flatMap] at hs hu
    obtain ⟨y1, _, hs⟩ := hs
    obtain ⟨y2, _, hu⟩ := hu
    rw [List.mem_map] at hs hu
    obtain ⟨z1, _, rfl⟩ := hs
    obtain ⟨z2, _, rfl⟩ := hu
    exact hne (congrArg (fun t : Nat × Nat × Nat => t.1) e)

/-! ## 3. Zagier's triples, and two steps undoing themselves -/

/-- A triple of p: x, y and z past 0, and x * x + 4 * (y * z) is p. -/
def InS (p : Nat) (t : Nat × Nat × Nat) : Prop :=
  0 < t.1 ∧ 0 < t.2.1 ∧ 0 < t.2.2 ∧ t.1 * t.1 + 4 * (t.2.1 * t.2.2) = p

instance (p : Nat) (t : Nat × Nat × Nat) : Decidable (InS p t) := by
  unfold InS
  exact inferInstance

/-- The triples of p, as a list. -/
def S (p : Nat) : List (Nat × Nat × Nat) := (triples (p + 1)).filter fun t => decide (InS p t)

theorem le_of_InS (p : Nat) (t : Nat × Nat × Nat) (h : InS p t) :
    t.1 ≤ p ∧ t.2.1 ≤ p ∧ t.2.2 ≤ p := by
  obtain ⟨x, y, z⟩ := t
  obtain ⟨hx, hy, hz, he⟩ := h
  simp only at hx hy hz he ⊢
  have h1 : x ≤ x * x := Nat.le_mul_self x
  have h2 : y * 1 ≤ y * z := Nat.mul_le_mul_left y hz
  have h3 : 1 * z ≤ y * z := Nat.mul_le_mul_right z hy
  simp only [Nat.mul_one, Nat.one_mul] at h2 h3
  exact ⟨by omega, by omega, by omega⟩

theorem mem_S (p : Nat) (t : Nat × Nat × Nat) : t ∈ S p ↔ InS p t := by
  unfold S
  rw [List.mem_filter, mem_triples]
  constructor
  · intro h
    exact of_decide_eq_true h.2
  · intro h
    have hb := le_of_InS p t h
    exact ⟨⟨by omega, by omega, by omega⟩, decide_eq_true h⟩

theorem nodup_S (p : Nat) : (S p).Nodup :=
  List.Nodup.sublist List.filter_sublist (nodup_triples (p + 1))

/-- **Zagier's step.** -/
def zag (t : Nat × Nat × Nat) : Nat × Nat × Nat :=
  if t.1 + t.2.2 < t.2.1 then (t.1 + 2 * t.2.2, t.2.2, t.2.1 - t.1 - t.2.2)
  else if t.1 < 2 * t.2.1 then (2 * t.2.1 - t.1, t.2.1, t.1 + t.2.2 - t.2.1)
  else (t.1 - 2 * t.2.1, t.1 + t.2.2 - t.2.1, t.2.1)

/-- **The swap**: (x, y, z) to (x, z, y). -/
def swap (t : Nat × Nat × Nat) : Nat × Nat × Nat := (t.1, t.2.2, t.2.1)

/-- At a prime, no triple has x + z = y: else p is (x + 2z) times itself. -/
theorem not_at_the_first_edge (p x y z : Nat) (hp : Prime p) (h : InS p (x, y, z)) : x + z ≠ y := by
  intro e
  obtain ⟨hx, _, hz, he⟩ := h
  simp only at he hx hz
  have hsq : (x + 2 * z) * (x + 2 * z) = p := by
    rw [← he, ← e]
    simp only [four_eq, two_eq, Nat.add_mul, Nat.mul_add]
    ac_nf
  have hm2 : 2 ≤ x + 2 * z := by omega
  have hlt : x + 2 * z < p := by
    have := Nat.mul_le_mul hm2 (Nat.le_refl (x + 2 * z))
    rw [hsq] at this
    omega
  apply hp.2 (x + 2 * z) hm2 hlt
  rw [← hsq]
  exact Nat.mul_mod_right _ _

/-- At a prime, no triple has x = 2y: else p is even. -/
theorem not_at_the_second_edge (p x y z : Nat) (hp : Prime p) (h : InS p (x, y, z)) : x ≠ 2 * y := by
  intro e
  obtain ⟨hx, hy, hz, he⟩ := h
  simp only at he hx hy hz
  have hev : p = 2 * (2 * (y * y) + 2 * (y * z)) := by
    rw [← he, e]
    simp only [four_eq, two_eq, Nat.add_mul, Nat.mul_add]
    ac_nf
  have hyy : 1 ≤ y * y := Nat.mul_le_mul hy hy
  apply hp.2 2 (Nat.le_refl 2) (by omega)
  omega

theorem InS_mk (p x y z : Nat) :
    InS p (x, y, z) ↔ 0 < x ∧ 0 < y ∧ 0 < z ∧ x * x + 4 * (y * z) = p := Iff.rfl

theorem zag_A (x y z : Nat) (h : x + z < y) : zag (x, y, z) = (x + 2 * z, z, y - x - z) := by
  unfold zag
  simp only
  rw [if_pos h]

theorem zag_B (x y z : Nat) (h1 : ¬ x + z < y) (h2 : x < 2 * y) :
    zag (x, y, z) = (2 * y - x, y, x + z - y) := by
  unfold zag
  simp only
  rw [if_neg h1, if_pos h2]

theorem zag_C (x y z : Nat) (h1 : ¬ x + z < y) (h2 : ¬ x < 2 * y) :
    zag (x, y, z) = (x - 2 * y, x + z - y, y) := by
  unfold zag
  simp only
  rw [if_neg h1, if_neg h2]

theorem zag_in (p : Nat) (hp : Prime p) (t : Nat × Nat × Nat) (h : t ∈ S p) : zag t ∈ S p := by
  obtain ⟨x, y, z⟩ := t
  have hS := (mem_S p _).mp h
  have e1 := not_at_the_first_edge p x y z hp hS
  have e2 := not_at_the_second_edge p x y z hp hS
  obtain ⟨hx, hy, hz, he⟩ := (InS_mk p x y z).mp hS
  rw [mem_S]
  if hA : x + z < y then
    rw [zag_A x y z hA, InS_mk]
    obtain ⟨w, rfl⟩ : ∃ w, y = x + z + w := ⟨y - x - z, by omega⟩
    have hw : x + z + w - x - z = w := by omega
    rw [hw]
    refine ⟨by omega, hz, by omega, ?_⟩
    rw [← he]
    simp only [four_eq, two_eq, Nat.add_mul, Nat.mul_add]
    ac_nf
  else
    if hB : x < 2 * y then
      rw [zag_B x y z hA hB, InS_mk]
      obtain ⟨u, hu⟩ : ∃ u, x + u = 2 * y := ⟨2 * y - x, by omega⟩
      obtain ⟨v, hv⟩ : ∃ v, x + z = y + v := ⟨x + z - y, by omega⟩
      have h1 : 2 * y - x = u := by omega
      have h2 : x + z - y = v := by omega
      rw [h1, h2]
      refine ⟨by omega, hy, by omega, ?_⟩
      rw [← he]
      have f1 : u * (x + u) = u * (2 * y) := by rw [hu]
      have f2 : x * (x + u) = x * (2 * y) := by rw [hu]
      have f3 : y * (x + z) = y * (y + v) := by rw [hv]
      have f4 : y * (x + u) = y * (2 * y) := by rw [hu]
      simp only [two_eq, Nat.mul_add] at f1 f2 f3 f4
      simp only [four_eq]
      have c1 : u * x = x * u := Nat.mul_comm u x
      have c2 : u * y = y * u := Nat.mul_comm u y
      have c3 : x * y = y * x := Nat.mul_comm x y
      omega
    else
      rw [zag_C x y z hA hB, InS_mk]
      obtain ⟨u, rfl⟩ : ∃ u, x = u + 2 * y := ⟨x - 2 * y, by omega⟩
      have h1 : u + 2 * y - 2 * y = u := by omega
      have h2 : u + 2 * y + z - y = u + y + z := by omega
      rw [h1, h2]
      refine ⟨by omega, by omega, hy, ?_⟩
      rw [← he]
      simp only [four_eq, two_eq, Nat.add_mul, Nat.mul_add]
      ac_nf

/-- Two triples are one at their three numbers alike. -/
theorem triple_eq {a b c x y z : Nat} (h1 : a = x) (h2 : b = y) (h3 : c = z) :
    (a, b, c) = (x, y, z) := by
  subst h1 h2 h3
  rfl

/-- **Zagier's step undoes itself.** -/
theorem zag_zag (p : Nat) (hp : Prime p) (t : Nat × Nat × Nat) (h : t ∈ S p) : zag (zag t) = t := by
  obtain ⟨x, y, z⟩ := t
  have hS := (mem_S p _).mp h
  have e1 := not_at_the_first_edge p x y z hp hS
  have e2 := not_at_the_second_edge p x y z hp hS
  obtain ⟨hx, hy, hz, _⟩ := (InS_mk p x y z).mp hS
  if hA : x + z < y then
    rw [zag_A x y z hA, zag_C (x + 2 * z) z (y - x - z) (by omega) (by omega)]
    exact triple_eq (by omega) (by omega) (by omega)
  else
    if hB : x < 2 * y then
      rw [zag_B x y z hA hB, zag_B (2 * y - x) y (x + z - y) (by omega) (by omega)]
      exact triple_eq (by omega) (by omega) (by omega)
    else
      rw [zag_C x y z hA hB, zag_A (x - 2 * y) (x + z - y) y (by omega)]
      exact triple_eq (by omega) (by omega) (by omega)

theorem swap_in (p : Nat) (t : Nat × Nat × Nat) (h : t ∈ S p) : swap t ∈ S p := by
  obtain ⟨x, y, z⟩ := t
  rw [mem_S] at h ⊢
  obtain ⟨hx, hy, hz, he⟩ := (InS_mk p x y z).mp h
  show InS p (x, z, y)
  rw [InS_mk]
  refine ⟨hx, hz, hy, ?_⟩
  rw [Nat.mul_comm z y]
  exact he

theorem swap_swap (t : Nat × Nat × Nat) : swap (swap t) = t := rfl

/-- **Zagier's step leaves one triple alone, (1, 1, p / 4).** -/
theorem zag_alone (p : Nat) (hp : Prime p) (t : Nat × Nat × Nat) (h : t ∈ S p)
    (hzt : zag t = t) : t = (1, 1, p / 4) := by
  obtain ⟨x, y, z⟩ := t
  obtain ⟨hx, hy, hz, he⟩ := (InS_mk p x y z).mp ((mem_S p _).mp h)
  if hA : x + z < y then
    rw [zag_A x y z hA] at hzt
    simp only [Prod.mk.injEq] at hzt
    omega
  else
    if hB : x < 2 * y then
      rw [zag_B x y z hA hB] at hzt
      simp only [Prod.mk.injEq, true_and] at hzt
      have hxy : x = y := by omega
      subst hxy
      have hfac : p = x * (x + 4 * z) := by
        rw [← he, Nat.mul_add]
        simp only [four_eq, Nat.mul_add]
      have hx1 : x = 1 := by
        apply Decidable.byContradiction
        intro hne
        have hx2 : 2 ≤ x := by omega
        have hlt : x < p := by
          have : x * 1 < x * (x + 4 * z) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
          omega
        apply hp.2 x hx2 hlt
        rw [hfac]
        exact Nat.mul_mod_right x _
      subst hx1
      simp only [Prod.mk.injEq, true_and]
      omega
    else
      rw [zag_C x y z hA hB] at hzt
      simp only [Prod.mk.injEq] at hzt
      omega

/-- **The triples of a prime with remainder 1 by 4 are an odd number.** -/
theorem the_triples_are_odd (p : Nat) (hp : Prime p) (h4 : p % 4 = 1) : (S p).length % 2 = 1 := by
  have hpar := parity_of_a_step_undoing_itself zag (S p).length (S p) (Nat.le_refl _) (nodup_S p)
    (zag_in p hp) (zag_zag p hp)
  have hp2 := hp.1
  have hc : (1, 1, p / 4) ∈ S p := by
    rw [mem_S, InS_mk]
    refine ⟨by omega, by omega, by omega, by omega⟩
  have hczag : zag (1, 1, p / 4) = (1, 1, p / 4) := by
    rw [zag_B 1 1 (p / 4) (by omega) (by omega)]
    simp only [Prod.mk.injEq, true_and]
    omega
  have hone := one_alone (1, 1, p / 4) ((S p).filter fun a => decide (zag a = a))
    (List.Nodup.sublist List.filter_sublist (nodup_S p))
    (fun a ha => by
      have ha' := List.mem_filter.mp ha
      exact zag_alone p hp a ha'.1 (of_decide_eq_true ha'.2))
    (List.mem_filter.mpr ⟨hc, decide_eq_true hczag⟩)
  rw [hpar, hone]

/-! ## 4. The crossing at a pair -/

/-- **At all primes with remainder 1 by 4, a crossing at a pair 0 < a < b: p is a * a + b * b.** -/
theorem at_all_primes_one_by_four_a_crossing_at_a_pair (p : Nat) (hp : Prime p) (h4 : p % 4 = 1) :
    ∃ a b, 0 < a ∧ a < b ∧ a * a + b * b = p := by
  obtain ⟨t, ht, hsw⟩ := a_step_undoing_itself_on_an_odd_list_leaves_one_alone swap (S p) (nodup_S p)
    (swap_in p) (fun t _ => swap_swap t) (the_triples_are_odd p hp h4)
  obtain ⟨x, y, z⟩ := t
  simp only [swap, Prod.mk.injEq] at hsw
  obtain ⟨_, hzy, _⟩ := hsw
  subst hzy
  obtain ⟨hx, hy, _, he⟩ := (mem_S p _).mp ht
  simp only at hx hy he
  have hsq : (2 * z) * (2 * z) = 4 * (z * z) := by
    simp only [four_eq, two_eq, Nat.add_mul, Nat.mul_add]
    omega
  have hne : x ≠ 2 * z := by
    intro e
    subst e
    have : p = 2 * (4 * (z * z)) := by rw [← he]; simp only [four_eq, two_eq, Nat.add_mul, Nat.mul_add]; ac_nf
    omega
  rcases Nat.lt_or_gt_of_ne hne with hlt | hgt
  · exact ⟨x, 2 * z, hx, hlt, by rw [hsq]; exact he⟩
  · refine ⟨2 * z, x, by omega, hgt, ?_⟩
    rw [hsq, Nat.add_comm]
    exact he

/-! ## 5. One pair alone -/

/-- Only a prime itself, of the numbers past 1, arrives at it; as at `ThePrimesAreTheBetweens.lean`. -/
theorem only_itself_arrives_at_a_prime (p d : Nat) (hp : Prime p) (hd : 2 ≤ d) (h : p % d = 0) :
    d = p := by
  have hle : d ≤ p := Nat.le_of_dvd (by have := hp.1; omega) (Nat.dvd_of_mod_eq_zero h)
  rcases Nat.eq_or_lt_of_le hle with heq | hlt
  · exact heq
  · exact absurd h (hp.2 d hd hlt)

/-- Euclid's: a prime arriving at a product arrives at a factor; as at
`ThePrimesAreTheBetweens.lean`. -/
theorem a_prime_arriving_at_a_product (p a b : Nat) (hp : Prime p) (h : (a * b) % p = 0) :
    a % p = 0 ∨ b % p = 0 := by
  if ha : a % p = 0 then
    exact Or.inl ha
  else
    right
    have hcop : Nat.Coprime p a := by
      show Nat.gcd p a = 1
      have g1 : Nat.gcd p a ∣ p := Nat.gcd_dvd_left p a
      have g2 : Nat.gcd p a ∣ a := Nat.gcd_dvd_right p a
      have gpos : 0 < Nat.gcd p a := Nat.gcd_pos_of_pos_left a (by have := hp.1; omega)
      if hg : Nat.gcd p a < 2 then
        omega
      else
        have := only_itself_arrives_at_a_prime p (Nat.gcd p a) hp (by omega)
          (Nat.mod_eq_zero_of_dvd g1)
        rw [this] at g2
        exact absurd (Nat.mod_eq_zero_of_dvd g2) ha
    exact Nat.mod_eq_zero_of_dvd (Nat.Coprime.dvd_of_dvd_mul_left hcop (Nat.dvd_of_mod_eq_zero h))

/-- Two times a times c is at most a * a + c * c, equal at a = c alone. -/
theorem twice_a_product (a c : Nat) :
    2 * (a * c) ≤ a * a + c * c ∧ (2 * (a * c) = a * a + c * c → a = c) := by
  rcases Nat.le_total a c with h | h
  · obtain ⟨k, rfl⟩ : ∃ k, c = a + k := ⟨c - a, by omega⟩
    have e : a * a + (a + k) * (a + k) = 2 * (a * (a + k)) + k * k := by
      simp only [two_eq, Nat.add_mul, Nat.mul_add]
      ac_nf
    refine ⟨by omega, fun h2 => ?_⟩
    have hk : k * k = 0 := by omega
    have : k = 0 := by
      apply Decidable.byContradiction
      intro hk0
      have : 1 * 1 ≤ k * k := Nat.mul_le_mul (by omega) (by omega)
      omega
    omega
  · obtain ⟨k, rfl⟩ : ∃ k, a = c + k := ⟨a - c, by omega⟩
    have e : (c + k) * (c + k) + c * c = 2 * ((c + k) * c) + k * k := by
      simp only [two_eq, Nat.add_mul, Nat.mul_add]
      ac_nf
    refine ⟨by omega, fun h2 => ?_⟩
    have hk : k * k = 0 := by omega
    have : k = 0 := by
      apply Decidable.byContradiction
      intro hk0
      have : 1 * 1 ≤ k * k := Nat.mul_le_mul (by omega) (by omega)
      omega
    omega

/-- **At all primes, a crossing at one pair 0 < a < b alone.** -/
theorem at_all_primes_a_crossing_at_one_pair_alone (p a b c d : Nat) (hp : Prime p)
    (ha : 0 < a) (hab : a < b) (h1 : a * a + b * b = p)
    (hc : 0 < c) (hcd : c < d) (h2 : c * c + d * d = p) : a = c ∧ b = d := by
  have key : (a * c + b * d) * (a * d + b * c) = c * d * (a * a + b * b) + a * b * (c * c + d * d) := by
    simp only [Nat.add_mul, Nat.mul_add]
    ac_nf
  rw [h1, h2] at key
  have hdiv : ((a * c + b * d) * (a * d + b * c)) % p = 0 := by
    rw [key, ← Nat.add_mul]
    exact Nat.mul_mod_left _ _
  have ac1 := twice_a_product a c
  have bd1 := twice_a_product b d
  have ad1 := twice_a_product a d
  have bc1 := twice_a_product b c
  have hacpos : 0 < a * c := Nat.mul_pos ha hc
  have hadpos : 0 < a * d := Nat.mul_pos ha (by omega)
  rcases a_prime_arriving_at_a_product p _ _ hp hdiv with h | h
  · have hge : p ≤ a * c + b * d := Nat.le_of_dvd (by omega) (Nat.dvd_of_mod_eq_zero h)
    have hac := ac1.2 (by omega)
    have hbd := bd1.2 (by omega)
    exact ⟨hac, hbd⟩
  · have hge : p ≤ a * d + b * c := Nat.le_of_dvd (by omega) (Nat.dvd_of_mod_eq_zero h)
    have had := ad1.2 (by omega)
    have hbc := bc1.2 (by omega)
    omega

/-! ## 6. In the report's points: two spirals cross -/

/-- A point, as at `RightSpiralingPrimeCrossings.lean`: two numbers. -/
abbrev Point := Int × Int

/-- The right spiral step: (a, b) to (-b, a). -/
def rs (z : Point) : Point := (-z.2, z.1)

/-- The mirror point: (a, b) to (a, -b). -/
def mirror (z : Point) : Point := (z.1, -z.2)

/-- A point's square-sum: a * a + b * b. -/
def squareSum (z : Point) : Int := z.1 * z.1 + z.2 * z.2

/-- **At all primes with remainder 1 by 4, two spirals cross**: a point of square-sum p at a pair
0 < a < b, its mirror point on none of its four right spiral steps; and at one pair alone. -/
theorem at_all_primes_one_by_four_two_spirals_cross (p : Nat) (hp : Prime p) (h4 : p % 4 = 1) :
    ∃ a b : Nat, 0 < a ∧ a < b ∧ squareSum ((a : Int), (b : Int)) = (p : Int) ∧
      mirror ((a : Int), (b : Int)) ≠ ((a : Int), (b : Int)) ∧
      mirror ((a : Int), (b : Int)) ≠ rs ((a : Int), (b : Int)) ∧
      mirror ((a : Int), (b : Int)) ≠ rs (rs ((a : Int), (b : Int))) ∧
      mirror ((a : Int), (b : Int)) ≠ rs (rs (rs ((a : Int), (b : Int)))) ∧
      ∀ c d, 0 < c → c < d → c * c + d * d = p → c = a ∧ d = b := by
  obtain ⟨a, b, ha, hab, he⟩ := at_all_primes_one_by_four_a_crossing_at_a_pair p hp h4
  refine ⟨a, b, ha, hab, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · show (a : Int) * a + (b : Int) * b = (p : Int)
    rw [← he]
    simp only [Int.natCast_add, Int.natCast_mul]
  · simp only [mirror, ne_eq, Prod.mk.injEq, not_and]
    intro _
    omega
  · simp only [mirror, rs, ne_eq, Prod.mk.injEq, not_and]
    intro _
    omega
  · simp only [mirror, rs, ne_eq, Prod.mk.injEq, not_and]
    intro _
    omega
  · simp only [mirror, rs, ne_eq, Prod.mk.injEq, not_and, Int.neg_neg]
    intro _
    omega
  · intro c d hc hcd h2
    have := at_all_primes_a_crossing_at_one_pair_alone p a b c d hp ha hab he hc hcd h2
    exact ⟨this.1.symm, this.2.symm⟩

/-! ## The axioms a theorem rests on, theorem by theorem -/
#print axioms parity_of_a_step_undoing_itself
#print axioms nodup_triples
#print axioms zag_in
#print axioms zag_zag
#print axioms zag_alone
#print axioms the_triples_are_odd
#print axioms at_all_primes_one_by_four_a_crossing_at_a_pair
#print axioms at_all_primes_a_crossing_at_one_pair_alone
#print axioms at_all_primes_one_by_four_two_spirals_cross

/-! ## Gone through at the kernel, beside the proof: the pairs at 5, 13, 17, 29, 37, 41 and 53 -/

/-- The crossings below 60 the report's 10.19 names, gone through: a prime with remainder 1 by 4 apiece,
crossed at its pair. -/
theorem the_pairs_below_sixty :
    Prime 5 ∧ 1 * 1 + 2 * 2 = 5 ∧ Prime 13 ∧ 2 * 2 + 3 * 3 = 13 ∧ Prime 17 ∧ 1 * 1 + 4 * 4 = 17 ∧
    Prime 29 ∧ 2 * 2 + 5 * 5 = 29 ∧ Prime 37 ∧ 1 * 1 + 6 * 6 = 37 ∧ Prime 41 ∧ 4 * 4 + 5 * 5 = 41 ∧
    Prime 53 ∧ 2 * 2 + 7 * 7 = 53 := by decide

#print axioms the_pairs_below_sixty
