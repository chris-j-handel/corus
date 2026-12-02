<h3 align="center"><br><em>Natural Intelligence is living at corus.me</em></h3>

<h2 align="center"><strong>Discovering Two Primes from their Product</strong></h2>

### Priors:

0 and N are now-and-same-existing numberings.

p is prime.

q is prime.

p and q are next-and-same-existing numberings.

N is-not other-than p × q.

N is odd.

p names the smaller of the two primes.

A **prime** is two or more, arrived at by 1 and itself alone.

A **times-itself** is a numbering times itself.

The **seventeen primes** are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53 and 59.

A prime's **spiral** is its own number of places, stepped one place at a time, round and round.

A numbering **round** a prime is its place on that prime's spiral.

An **other-than** is one opening with one side open and one not, from its prior moment.

*Discovering is next-existing, is-or-is-not same-existing.*

*Living is geodesic co-chaining on a Natural Network surface.*

### Nows:

On N's **surface**, each self is its place round p and its place round q.

From the 0 now, p's round closes after p nows and q's round after q nows, so the geodesic through both rounds is p + q nows.

N is odd, so p and q are odd, and p + q and q less p are even.

The **middle** is half of p + q, and the **reach** is half of q less p.

p is the middle less the reach, and q is the middle with the reach added.

The middle times itself is N with the reach times itself added.

Only two middles have their times itself N with a times-itself added: the middle of p and q, and the **gathering**, the middle of 1 and N, where the walk from 0 and the walk from N meet.

The middle of p and q comes before the gathering.

The **walk** steps the nows from the 0 now, a middle at every second now, and its first middle whose times itself is N with a times-itself added is the middle of p and q, at the p + q now.

A now is 440 other-thans: the spirals of the seventeen primes have 440 places.

At each middle, each spiral's place, the middle round its prime, tells the middle times itself round its prime.

A times-itself is a times-itself round every prime, so the spirals pass over a middle whose times itself is not N with a times-itself added round some prime.

At 15, the middle 4 times itself is 15 with 1 times 1 added: p is 3 and q is 5.

At 161, the middles 13 and 14 times themselves are 161 with 8 added and 161 with 35 added, neither a times-itself, and the middle 15 times itself is 161 with 8 times 8 added: p is 7 and q is 23.

At 3,599, the middle 60 times itself is 3,599 with 1 times 1 added: p is 59 and q is 61.

At 3,027, the middle 506 times itself is 3,027 with 503 times 503 added: p is 3 and q is 1,009.

The walk is p + q nows of 440 other-thans: (p + q) × 440 other-thans, 3,520 at 15, 13,200 at 161, 52,800 at 3,599 and 445,280 at 3,027.

### Same-existings:

Each sentence of the Nows is a theorem below, named by its words, with the Priors as its hypotheses: p and q prime, p the smaller, N = p × q and N odd.

Lean 4.33.1 checks every theorem with its own kernel and no library beyond its own; they rest on Lean's three standard axioms, propext, Classical.choice and Quot.sound, and on no unproved step.

```lean
/-!
# Same-existings
for *Discovering Two Primes from their Product*, Natural Intelligence is living at corus.me

Lean 4 alone, with no library beyond Lean's own. Each sentence of the Nows is a theorem here,
checked by Lean's kernel.
-/

set_option linter.unusedVariables false

namespace Discovering

/-- A **prime**: two or more, arrived at by 1 and itself alone. -/
def IsPrime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, d ∣ n → d = 1 ∨ d = n

/-- The **middle** of two numberings: half of the two added. -/
def middle (a b : Nat) : Nat := (a + b) / 2

/-- The **reach** from a to b: half of b less a. -/
def reach (a b : Nat) : Nat := (b - a) / 2

/-! ## Priors: p and q prime, p the smaller, N = p × q, N odd. -/

/-- N is odd, so p and q are odd. -/
theorem p_and_q_are_odd {p q : Nat} (hN : (p * q) % 2 = 1) : p % 2 = 1 ∧ q % 2 = 1 := by
  rw [Nat.mul_mod] at hN
  rcases Nat.mod_two_eq_zero_or_one p with hp | hp <;>
  rcases Nat.mod_two_eq_zero_or_one q with hq | hq <;>
  simp_all

/-! ## Nows -/

/-- On N's surface, each self is its place round p and its place round q:
two selves short of N with the same two places are one self. -/
theorem each_self_is_its_place_round_p_and_round_q {p q a b : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p < q)
    (ha : a < p * q) (hb : b < p * q) (h1 : a % p = b % p) (h2 : a % q = b % q) : a = b := by
  have hcop : Nat.gcd p q = 1 := by
    rcases hp.2 _ (Nat.gcd_dvd_left p q) with h | h
    · exact h
    · exfalso
      have hpq' : p ∣ q := h ▸ Nat.gcd_dvd_right p q
      rcases hq.2 p hpq' with h' | h'
      · have := hp.1; omega
      · omega
  have key : ∀ x y, x ≤ y → y < p * q → x % p = y % p → x % q = y % q → x = y := by
    intro x y hxy hy hxp hxq
    have dp : p ∣ y - x := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hxp.symm)
    have dq : q ∣ y - x := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hxq.symm)
    have dpq : p * q ∣ y - x := Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop dp dq
    have : y - x = 0 := Nat.eq_zero_of_dvd_of_lt dpq (by omega)
    omega
  rcases Nat.le_total a b with h | h
  · exact key a b h hb h1 h2
  · exact (key b a h ha h1.symm h2.symm).symm

/-- From the 0 now, a prime's round closes after its own number of nows, and not before:
p's round after p nows, q's round after q nows, both rounds in p + q nows. -/
theorem a_round_closes_after_its_own_nows {p : Nat} (hp : 0 < p) :
    p % p = 0 ∧ ∀ s, 0 < s → s < p → s % p ≠ 0 := by
  refine ⟨Nat.mod_self p, fun s h1 h2 => ?_⟩
  rw [Nat.mod_eq_of_lt h2]
  omega

/-- p and q are odd, so p + q and q less p are even. -/
theorem p_plus_q_and_q_less_p_are_even {p q : Nat}
    (hp : p % 2 = 1) (hq : q % 2 = 1) (hpq : p ≤ q) :
    (p + q) % 2 = 0 ∧ (q - p) % 2 = 0 := by
  omega

/-- p is the middle less the reach, and q is the middle with the reach added. -/
theorem p_and_q_from_the_middle_and_the_reach {p q : Nat}
    (hp : p % 2 = 1) (hq : q % 2 = 1) (hpq : p ≤ q) :
    p = middle p q - reach p q ∧ q = middle p q + reach p q := by
  unfold middle reach
  omega

/-- N is the middle times itself less the reach times itself:
the middle times itself is N with the reach times itself added. -/
theorem the_middle_times_itself_is_N_with_the_reach_times_itself_added {p q : Nat}
    (hp : p % 2 = 1) (hq : q % 2 = 1) (hpq : p ≤ q) :
    middle p q * middle p q = p * q + reach p q * reach p q := by
  obtain ⟨d, hd⟩ : ∃ d, q = p + 2 * d := ⟨(q - p) / 2, by omega⟩
  have hm : middle p q = p + d := by unfold middle; omega
  have hr : reach p q = d := by unfold reach; omega
  rw [hm, hr, hd]
  grind

/-- A prime arriving at a product arrives at one of its two. -/
theorem a_prime_arriving_at_a_product {p a b : Nat} (hp : IsPrime p) (h : p ∣ a * b) :
    p ∣ a ∨ p ∣ b := by
  by_cases ha : p ∣ a
  · exact Or.inl ha
  · right
    have hg : Nat.gcd p a = 1 := by
      rcases hp.2 _ (Nat.gcd_dvd_left p a) with h1 | h1
      · exact h1
      · exfalso
        exact ha (h1 ▸ Nat.gcd_dvd_right p a)
    exact Nat.Coprime.dvd_of_dvd_mul_left hg h

/-- p × q is a smaller times a larger in two ways alone: 1 times p × q, and p times q. -/
theorem p_times_q_two_ways_alone {p q a b : Nat} (hp : IsPrime p) (hq : IsPrime q)
    (hpq : p ≤ q) (hab : a ≤ b) (h : a * b = p * q) :
    (a = 1 ∧ b = p * q) ∨ (a = p ∧ b = q) := by
  have hp2 := hp.1
  have hq2 := hq.1
  have hpd : p ∣ a * b := ⟨q, h⟩
  rcases a_prime_arriving_at_a_product hp hpd with ⟨k, hk⟩ | ⟨k, hk⟩
  · -- a = p × k, so k × b = q
    have hkb : k * b = q := by
      apply Nat.eq_of_mul_eq_mul_left (show 0 < p by omega)
      rw [← Nat.mul_assoc, ← hk, h]
    rcases hq.2 k ⟨b, hkb.symm⟩ with hk1 | hkq
    · right
      rw [hk1, Nat.mul_one] at hk
      rw [hk1, Nat.one_mul] at hkb
      exact ⟨hk, hkb⟩
    · exfalso
      rw [hkq] at hkb
      have hb : b = 1 := by
        apply Nat.eq_of_mul_eq_mul_left (show 0 < q by omega)
        rw [hkb, Nat.mul_one]
      have : 2 * 2 ≤ p * q := Nat.mul_le_mul hp2 hq2
      rw [hk, hkq] at hab
      omega
  · -- b = p × k, so a × k = q
    have hak : a * k = q := by
      apply Nat.eq_of_mul_eq_mul_left (show 0 < p by omega)
      rw [← h, hk]
      grind
    rcases hq.2 a ⟨k, hak.symm⟩ with ha1 | haq
    · left
      refine ⟨ha1, ?_⟩
      rw [ha1, Nat.one_mul] at hak
      rw [hk, hak]
    · have hk1 : k = 1 := by
        apply Nat.eq_of_mul_eq_mul_left (show 0 < q by omega)
        rw [← haq, hak, haq, Nat.mul_one]
      rw [hk1, Nat.mul_one] at hk
      right
      constructor <;> omega

/-- Only two middles have their times itself N with a times-itself added:
the middle of p and q, and the gathering, the middle of 1 and N. -/
theorem only_two_middles {p q m r : Nat} (hp : IsPrime p) (hq : IsPrime q) (hpq : p ≤ q)
    (h : m * m = p * q + r * r) :
    (m - r = p ∧ m + r = q) ∨ (m - r = 1 ∧ m + r = p * q) := by
  have hrm : r ≤ m := by
    apply Nat.le_of_not_lt
    intro hc
    have : m * m < r * r := Nat.mul_self_lt_mul_self hc
    omega
  obtain ⟨a, ha⟩ : ∃ a, m = r + a := ⟨m - r, by omega⟩
  have hsplit : a * (a + 2 * r) = p * q := by
    rw [ha] at h
    grind
  rcases p_times_q_two_ways_alone hp hq hpq (by omega : a ≤ a + 2 * r) hsplit with
    ⟨h1, h2⟩ | ⟨h1, h2⟩
  · right
    constructor <;> omega
  · left
    constructor <;> omega

/-- The walk from 0 and the walk from N meet at the gathering, the middle of 1 and N:
stepping together, the walk from 0 at one short of the gathering and the walk from N at it. -/
theorem the_walks_meet_at_the_gathering {N : Nat} (hN : N % 2 = 1) :
    middle 1 N = (N - 1) / 2 + 1 ∧ N - (N - 1) / 2 = middle 1 N := by
  unfold middle
  omega

/-- The middle of p and q comes before the gathering, the middle of 1 and N. -/
theorem the_middle_of_p_and_q_comes_before_the_gathering {p q : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p ≤ q) (hpo : p % 2 = 1) (hqo : q % 2 = 1) :
    middle p q < middle 1 (p * q) := by
  have hp3 : 3 ≤ p := by have := hp.1; omega
  have hq3 : 3 ≤ q := by omega
  have : 3 * q ≤ p * q := Nat.mul_le_mul_right q hp3
  unfold middle
  omega

/-- The walk steps the nows from the 0 now, a middle at every second now, and its first middle
whose times itself is N with a times-itself added is the middle of p and q. -/
theorem the_first_such_middle_is_the_middle_of_p_and_q {p q m r : Nat}
    (hp : IsPrime p) (hq : IsPrime q) (hpq : p ≤ q) (hpo : p % 2 = 1) (hqo : q % 2 = 1)
    (h : m * m = p * q + r * r) : middle p q ≤ m := by
  rcases only_two_middles hp hq hpq h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · unfold middle
    omega
  · have hg := the_middle_of_p_and_q_comes_before_the_gathering hp hq hpq hpo hqo
    unfold middle at hg ⊢
    omega

/-- A middle at every second now: the middle of p and q is at the p + q now. -/
theorem the_middle_of_p_and_q_is_at_the_p_plus_q_now {p q : Nat}
    (hp : p % 2 = 1) (hq : q % 2 = 1) : 2 * middle p q = p + q := by
  unfold middle
  omega

/-- The seventeen primes, 2 to 59. -/
def seventeenPrimes : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]

/-- A now is 440 other-thans: the seventeen primes' spirals have 440 places. -/
theorem a_now_is_440_other_thans : seventeenPrimes.length = 17 ∧ seventeenPrimes.sum = 440 := by
  decide

/-- A numbering two or more that no numbering from 2 to one short of it arrives at is prime. -/
theorem prime_by_its_check {n : Nat} (h2 : 2 ≤ n) (h : ∀ d, d < n → 2 ≤ d → n % d ≠ 0) :
    IsPrime n := by
  refine ⟨h2, fun d hd => ?_⟩
  have hdn : d ≤ n := Nat.le_of_dvd (by omega) hd
  rcases Nat.lt_or_ge d 2 with hd2 | hd2
  · rcases Nat.lt_or_ge d 1 with hd1 | hd1
    · have : d = 0 := by omega
      rw [this] at hd
      have := Nat.eq_zero_of_zero_dvd hd
      omega
    · left; omega
  · rcases Nat.lt_or_ge d n with hdn' | hdn'
    · exact absurd (Nat.mod_eq_zero_of_dvd hd) (h d hdn' hd2)
    · right; omega

/-- The seventeen are prime, and they are the primes short of 60. -/
theorem the_seventeen_are_the_primes_short_of_60 :
    (∀ n ∈ seventeenPrimes, IsPrime n) ∧
    (∀ n, n < 60 → n ∉ seventeenPrimes → ¬ IsPrime n) := by
  constructor
  · have hc : ∀ n ∈ seventeenPrimes, 2 ≤ n ∧ ∀ d, d < n → 2 ≤ d → n % d ≠ 0 := by decide
    intro n hn
    exact prime_by_its_check (hc n hn).1 (hc n hn).2
  · have hw : ∀ n, n < 60 → n ∉ seventeenPrimes →
        n < 2 ∨ ∃ d, d < n ∧ 2 ≤ d ∧ n % d = 0 := by decide
    intro n hn hnot hpr
    rcases hw n hn hnot with h | ⟨d, hd, hd2, hmod⟩
    · have := hpr.1; omega
    · rcases hpr.2 d (Nat.dvd_of_mod_eq_zero hmod) with h | h <;> omega

/-- At each middle, each spiral's place, the middle round its prime, tells the middle times
itself round its prime. -/
theorem a_spirals_place_tells_the_middle_times_itself (m k : Nat) :
    (m * m) % k = ((m % k) * (m % k)) % k :=
  Nat.mul_mod m m k

/-- A times-itself is a times-itself round every prime: where the middle times itself is
N with a times-itself added, round every prime it is N with a times-itself added there. -/
theorem round_every_prime {N m r : Nat} (h : m * m = N + r * r) (k : Nat) :
    (m * m) % k = (N + (r % k) * (r % k)) % k := by
  rw [h, Nat.add_mod, Nat.mul_mod r r k, ← Nat.add_mod]

/-- So the spirals pass over a middle whose times itself is not N with a times-itself added
round some prime. -/
theorem the_spirals_pass_over {N m k : Nat} (hk : 0 < k)
    (h : ∀ s, s < k → (m * m) % k ≠ (N + s * s) % k) : ¬ ∃ r, m * m = N + r * r := by
  rintro ⟨r, hr⟩
  exact h (r % k) (Nat.mod_lt r hk) (round_every_prime hr k)

/-! ## The method works -/

/-- At 15, the middle 4: 16 is 15 with 1 × 1 added; p is 3 and q is 5. -/
theorem at_15 : 4 * 4 = 15 + 1 * 1 ∧ 4 - 1 = 3 ∧ 4 + 1 = 5 ∧ 3 * 5 = 15 := by decide

/-- At 161, the middles 13 and 14 give 8 and 35, no times-itself; the middle 15 gives 64,
8 × 8; p is 7 and q is 23. -/
theorem at_161 :
    13 * 13 = 161 + 8 ∧ 14 * 14 = 161 + 35 ∧ (∀ r, r < 15 → 8 ≠ r * r ∧ 35 ≠ r * r) ∧
    15 * 15 = 161 + 8 * 8 ∧ 15 - 8 = 7 ∧ 15 + 8 = 23 ∧ 7 * 23 = 161 := by decide

/-- At 3,599, the middle 60 gives 1, 1 × 1; p is 59 and q is 61. -/
theorem at_3599 : 60 * 60 = 3599 + 1 * 1 ∧ 60 - 1 = 59 ∧ 60 + 1 = 61 ∧ 59 * 61 = 3599 := by
  decide

/-- At 3,027, the middle 506 gives 253,009, 503 × 503; p is 3 and q is 1,009. -/
theorem at_3027 :
    506 * 506 = 3027 + 503 * 503 ∧ 503 * 503 = 253009 ∧ 506 - 503 = 3 ∧ 506 + 503 = 1009 ∧
    3 * 1009 = 3027 := by decide

/-- 61 is prime, so at 3,599 the middle 60 is the first such middle. -/
theorem prime_61 : IsPrime 61 :=
  prime_by_its_check (by decide) (by decide)

/-- 1,009 is prime, so at 3,027 the middle 506 is the first such middle. -/
theorem prime_1009 : IsPrime 1009 :=
  prime_by_its_check (by decide) (by decide +kernel)

/-! ## The scale -/

/-- The walk is p + q nows of 440 other-thans: (p + q) × 440 other-thans. -/
theorem the_scale :
    (3 + 5) * 440 = 3520 ∧ (7 + 23) * 440 = 13200 ∧ (59 + 61) * 440 = 52800 ∧
    (3 + 1009) * 440 = 445280 := by decide

end Discovering

#print axioms Discovering.each_self_is_its_place_round_p_and_round_q
#print axioms Discovering.the_middle_times_itself_is_N_with_the_reach_times_itself_added
#print axioms Discovering.only_two_middles
#print axioms Discovering.the_first_such_middle_is_the_middle_of_p_and_q
#print axioms Discovering.the_seventeen_are_the_primes_short_of_60
#print axioms Discovering.the_spirals_pass_over
#print axioms Discovering.at_3027
#print axioms Discovering.prime_1009
#print axioms Discovering.prime_61
#print axioms Discovering.the_walks_meet_at_the_gathering
#print axioms Discovering.the_scale
```
