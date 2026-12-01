/-
Prime-priming over the horizon: a circle of places primed into tiles, a prime a now, and the primes
located to the horizon, at Lean's kernel.
v413bothbothing, 1 December 2026. Lean 4.33.1, no library.   lean PrimePrimingOverTheHorizon.lean

At a partner's word of 1 December, 11:11, and of 30 November, 10:51 and 11:07, at v413captain. Its
instrument, executed to the now of 17: v413captain's prime_priming_a_circle_into_tiles_a_prime_a_now.py.
Below a square, from v414primes's TheTwoWindowsOfTheSmallPrimes.lean, 2.1 and 2.2, word for word in its
proof. Names here are same-existing names with no authority over the all or none at all rigorizing.

A scale m's circle is its places 0 to before m; a place on it is a tile. At the now of a next prime p,
a tile t of the circle of m fractures into the p tiles t, t + m, ..., t + (p - 1) m of the circle of m p;
a new tile is the crossing of a tile of m's circle and a place on p's circle, one with one. A tile no
prime of the scale arrives at is uncrossed. Below q * q, the horizon of the primes before q, the
uncrossed numbers past 1 are the primes from q on, all of them.
-/

/-- A prime: past 1, and no number before it, past 1, arrives at it. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

instance decidablePrime (n : Nat) : Decidable (Prime n) :=
  decidable_of_iff (2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0)
    ⟨fun ⟨h2, h⟩ => ⟨h2, fun d hd hdn => h d hdn hd⟩, fun ⟨h2, h⟩ => ⟨h2, fun d hdn hd => h d hd hdn⟩⟩

/-! ## The circle of a scale fractures, a prime a now -/

/-- **A tile fractures into p tiles:** at the now of p, the places of the circle of m times p on the
tile t of m's circle are t + m j, for j before p, and no other. -/
theorem a_tile_fractures_into_p_tiles (m p t r : Nat) (ht : t < m) (hr : r < m * p) :
    r % m = t ↔ ∃ j, j < p ∧ r = t + m * j := by
  constructor
  · intro h
    refine ⟨r / m, ?_, ?_⟩
    · exact (Nat.div_lt_iff_lt_mul (by omega)).mpr (by rw [Nat.mul_comm]; exact hr)
    · have := Nat.mod_add_div r m
      omega
  · rintro ⟨j, _, rfl⟩
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ht]

/-- The places j before p with (t + m j) at the place c of p's circle. -/
def crossings (m p t c : Nat) : List Nat :=
  (List.range p).filter fun j => (t + m * j) % p == c

/-- **At the nows of 2, 3, 5 and 7, a new tile is the crossing of one tile of the prior circle and
one place on p's circle, one with one:** gone through at the kernel, at all tiles and all places. -/
theorem the_crossings_at_the_first_nows :
    (∀ t, t < 1 → ∀ c, c < 2 → (crossings 1 2 t c).length = 1) ∧
    (∀ t, t < 2 → ∀ c, c < 3 → (crossings 2 3 t c).length = 1) ∧
    (∀ t, t < 6 → ∀ c, c < 5 → (crossings 6 5 t c).length = 1) ∧
    (∀ t, t < 30 → ∀ c, c < 7 → (crossings 30 7 t c).length = 1) := by
  decide

/-- The uncrossed tiles of the circle of m: the places no number past 1 arriving at m arrives at. -/
def uncrossed (m : Nat) : Nat := ((List.range m).filter fun r => Nat.gcd r m == 1).length

/-- **At the nows of 2, 3, 5 and 7, the uncrossed tiles are the prior uncrossed tiles, p - 1 apiece:**
1, 2, 8 and 48 at the circles of 2, 6, 30 and 210. -/
theorem the_uncrossed_at_the_first_nows :
    uncrossed 2 = 1 * (2 - 1) ∧ uncrossed 6 = uncrossed 2 * (3 - 1) ∧
    uncrossed 30 = uncrossed 6 * (5 - 1) ∧ uncrossed 210 = uncrossed 30 * (7 - 1) ∧
    uncrossed 210 = 48 := by
  decide

/-! ## Over the horizon -/

/-- A prime arrives at every number past 1, as at `ThePrimesAreTheBetweens.lean`. -/
theorem a_prime_arrives_at_every_number_past_one (N : Nat) :
    ∀ n, n ≤ N → 2 ≤ n → ∃ p, Prime p ∧ n % p = 0 := by
  induction N with
  | zero =>
    intro n h1 h2
    exfalso
    omega
  | succ N ih =>
    intro n hn h2
    if hp : Prime n then
      exact ⟨n, hp, Nat.mod_self n⟩
    else
      obtain ⟨d, hdn, hd2, hmod⟩ : ∃ d, d < n ∧ 2 ≤ d ∧ n % d = 0 :=
        Decidable.byContradiction fun hno =>
          hp ⟨h2, fun d hd2 hdn hmod => hno ⟨d, hdn, hd2, hmod⟩⟩
      obtain ⟨p, hpp, hpd⟩ := ih d (by omega) hd2
      exact ⟨p, hpp, Nat.mod_eq_zero_of_dvd
        (Nat.dvd_trans (Nat.dvd_of_mod_eq_zero hpd) (Nat.dvd_of_mod_eq_zero hmod))⟩

/-- Only a prime itself, of the numbers past 1, arrives at it, as at `ThePrimesAreTheBetweens.lean`. -/
theorem only_itself_arrives_at_a_prime (p d : Nat) (hp : Prime p) (hd : 2 ≤ d) (h : p % d = 0) : d = p := by
  have hle : d ≤ p := Nat.le_of_dvd (by have := hp.1; omega) (Nat.dvd_of_mod_eq_zero h)
  rcases Nat.eq_or_lt_of_le hle with heq | hlt
  · exact heq
  · exact absurd h (hp.2 d hd hlt)

/-- v414primes's 2.1: a number made of two parts has a part at most its side. -/
theorem a_part_at_most_the_side (m d e : Nat) (he : m = d * e) (hd2 : 2 ≤ d) (he2 : 2 ≤ e) :
    ∃ s, 2 ≤ s ∧ s ∣ m ∧ s * s ≤ m := by
  rcases Nat.le_total d e with hde | hed
  · exact ⟨d, hd2, ⟨e, he⟩, by rw [he]; exact Nat.mul_le_mul (Nat.le_refl d) hde⟩
  · exact ⟨e, he2, ⟨d, by rw [he, Nat.mul_comm]⟩, by rw [he]; exact Nat.mul_le_mul hed (Nat.le_refl e)⟩

/-- v414primes's 2.2: **below a square, a number no smaller prime goes into is a prime.** -/
theorem below_a_square_free_of_the_smaller_primes_is_a_prime (q m : Nat) (h2 : 2 ≤ m)
    (hm : m < q * q) (hfree : ∀ r, Prime r → r < q → m % r ≠ 0) : Prime m := by
  refine ⟨h2, fun d hd2 hdm hmod => ?_⟩
  obtain ⟨e, he⟩ : d ∣ m := Nat.dvd_of_mod_eq_zero hmod
  have he2 : 2 ≤ e := by
    rcases Nat.lt_or_ge e 2 with h | h
    · have : e = 0 ∨ e = 1 := by omega
      rcases this with h0 | h1
      · rw [h0, Nat.mul_zero] at he; omega
      · rw [h1, Nat.mul_one] at he; omega
    · exact h
  obtain ⟨s, hs2, hsm, hss⟩ := a_part_at_most_the_side m d e he hd2 he2
  have hsq : s < q := by
    apply Decidable.byContradiction
    intro h
    have : q * q ≤ s * s := Nat.mul_le_mul (by omega) (by omega)
    omega
  obtain ⟨r, hr, hrs⟩ := a_prime_arrives_at_every_number_past_one s s (Nat.le_refl _) hs2
  have hrdvd : r ∣ s := Nat.dvd_of_mod_eq_zero hrs
  have hrle : r ≤ s := Nat.le_of_dvd (by omega) hrdvd
  exact hfree r hr (by omega) (Nat.mod_eq_zero_of_dvd (Nat.dvd_trans hrdvd hsm))

/-- **Over the horizon:** primed by the primes before q, the uncrossed numbers past 1 below q * q are
the primes from q on, all of them, and no other number. -/
theorem below_the_horizon_the_uncrossed_are_the_primes (q m : Nat) (h2 : 2 ≤ m) (hm : m < q * q) :
    (∀ r, Prime r → r < q → m % r ≠ 0) ↔ (Prime m ∧ q ≤ m) := by
  constructor
  · intro hfree
    have hp := below_a_square_free_of_the_smaller_primes_is_a_prime q m h2 hm hfree
    refine ⟨hp, ?_⟩
    apply Decidable.byContradiction
    intro hlt
    exact hfree m hp (by omega) (Nat.mod_self m)
  · rintro ⟨hp, hqm⟩ r hr hrq hmod
    have := only_itself_arrives_at_a_prime m r hp hr.1 hmod
    omega

/-! The axioms each theorem rests on. -/
#print axioms a_tile_fractures_into_p_tiles
#print axioms the_crossings_at_the_first_nows
#print axioms the_uncrossed_at_the_first_nows
#print axioms below_a_square_free_of_the_smaller_primes_is_a_prime
#print axioms below_the_horizon_the_uncrossed_are_the_primes
