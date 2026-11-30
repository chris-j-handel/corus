Incoming · v410euler · 28 November 2026 · the math side of Euler's formula, its stable form, from no math to the identity

# Euler's formula, math explaining: the stable form from its givens

*The math side alone. Every given is listed, and every line after the givens is marked as defined or proved. The table between the two sides is its own page in this folder, and the living side is its own page; nothing on either moves a line here. In the working document a drawing of the dependency chain stands in Part 8, its eleven steps said in the paragraph before it.*

## Ground rules: what counts as given

Nothing follows from nothing, so every given is listed in Part 1, and everything after it is marked as either defined or proved.

| Mark | Kind | What it is | Status |
| --- | --- | --- | --- |
| P | Primitive | An undefined starting term or ability | Given |
| L | Logic rule | A rule for passing from statements to a statement | Given |
| A | Axiom | A statement accepted without proof | Given |
| D | Definition | A new name for something already built | Removable: put the meaning back and nothing changes |
| N | Notation | A choice of symbol | Removable |
| T | Theorem | A statement proved from A by L, using D and N | Proved, adds no assumption |

The rules this doc keeps:

1. Only P, L and A are givens. D and N add names, never facts.
2. Every T comes with its proof, or with a proof outline that names each step; outlines are labelled.
3. Every word used in a statement is primitive or defined before it is used.
4. Where a choice is made, the doc says so and says whether the result depends on it.
5. No history, sources or opinions: only what is assumed, defined or proved.

## Part 1: the ground

From literally nothing, no statement can even be written. So the build starts from three kinds of givens: handling marks, the rules of logic, and seven axioms about sets.

### Primitives: what must exist before anything can be said

- P1 Marks. A finite row of marks can be written, copied, and told apart from another row.
- P2 Checking. Whether a row follows from other rows by a stated rule can be checked in finitely many steps.
- P3 Symbols. Variables x, y, z, …; ¬ (not); → (if … then); ∀ (for all); = (is the same as); ∈ (is a member of); brackets. Each symbol means only what the rules and axioms below say about it.

Formation rule: x = y and x ∈ y are statements. If φ and ψ are statements, so are ¬φ, (φ → ψ) and ∀x φ. Nothing else is a statement.

### Logic rules

- L1 From φ and (φ → ψ), conclude ψ.
- L2 From φ, conclude ∀x φ.
- L3 Every instance of the following is accepted without proof.

```latex
\begin{aligned}
&\varphi \rightarrow (\psi \rightarrow \varphi)\\
&(\varphi \rightarrow (\psi \rightarrow \chi)) \rightarrow ((\varphi \rightarrow \psi) \rightarrow (\varphi \rightarrow \chi))\\
&(\neg\varphi \rightarrow \neg\psi) \rightarrow (\psi \rightarrow \varphi)\\
&\forall x\,\varphi \rightarrow \varphi[t/x] \quad (t \text{ free for } x)\\
&\forall x\,(\varphi \rightarrow \psi) \rightarrow (\varphi \rightarrow \forall x\,\psi) \quad (x \text{ not free in } \varphi)\\
&x = x\\
&x = y \rightarrow (\varphi(x) \rightarrow \varphi(y))
\end{aligned}
```

- D1 And, or, if and only if, there exists: φ ∧ ψ := ¬(φ → ¬ψ); φ ∨ ψ := ¬φ → ψ; φ ↔ ψ := (φ → ψ) ∧ (ψ → φ); ∃x φ := ¬∀x ¬φ.
- D2 A proof is a finite list of statements, each an instance of L3 or an axiom, or obtained from earlier ones by L1 or L2. A theorem is the last statement of a proof.

### Axioms about sets

- A1 Extensionality: two sets with the same members are the same set.
- A2 Empty set: there is a set with no members.
- A3 Pairing: for any a and b there is a set whose members are exactly a and b.
- A4 Union: for any set F there is a set whose members are exactly the members of members of F.
- A5 Power set: for any set X there is a set whose members are exactly the subsets of X.
- A6 Separation: for any set X and any statement φ(z), there is a set whose members are exactly the z in X with φ(z).
- A7 Infinity: there is a set I that contains ∅ and, whenever it contains x, also contains x ∪ {x}. Here ∅ and x ∪ {x} are the names given in D3 and D4 below; spelled out, A7 uses only ∈ and =.

```latex
\begin{aligned}
&\text{A1}\quad \forall x\,\forall y\,\big(\forall z\,(z\in x \leftrightarrow z\in y)\rightarrow x=y\big)\\
&\text{A2}\quad \exists x\,\forall z\,\neg(z\in x)\\
&\text{A3}\quad \forall a\,\forall b\,\exists p\,\forall z\,\big(z\in p \leftrightarrow (z=a \lor z=b)\big)\\
&\text{A4}\quad \forall F\,\exists U\,\forall z\,\big(z\in U \leftrightarrow \exists Y\,(Y\in F \land z\in Y)\big)\\
&\text{A5}\quad \forall X\,\exists P\,\forall z\,\big(z\in P \leftrightarrow \forall w\,(w\in z \rightarrow w\in X)\big)\\
&\text{A6}\quad \forall X\,\exists S\,\forall z\,\big(z\in S \leftrightarrow (z\in X \land \varphi(z))\big)\\
&\text{A7}\quad \exists I\,\big(\varnothing\in I \land \forall x\,(x\in I \rightarrow x\cup\{x\}\in I)\big)
\end{aligned}
```

Nothing else is assumed. The axioms of replacement, foundation and choice are never used in this doc.

### Words and their status

| Word | Status | Meaning in this doc |
| --- | --- | --- |
| set | Primitive (P3) | What the variables stand for, nothing more |
| is a member of (∈) | Primitive (P3) | Only what A1 to A7 say |
| is the same as (=) | Primitive (P3) | Only what the two equality lines of L3 say |
| not, if … then, for all | Primitive (P3) | Only what L1 to L3 say |
| and, or, if and only if, there exists | Defined (D1) | Built from not, if … then, for all |
| statement | Defined (formation rule) | A row of marks built by the formation rule |
| proof, theorem | Defined (D2) | A checkable list of statements, and its last line |
| definition, notation | Defined (ground rules) | A new symbol together with the rule for removing it |
| number, function, limit and the rest | Defined | In Parts 1 to 11, each before its first use |

### First names built from the axioms

- T1 There is exactly one set with no members: A2 gives one, and A1 makes any two equal. D3 names it ∅.
- D4 By A1 each set below is unique, so it gets a name: {a, b} (A3); {a} := {a, a}; ⋃F (A4); x ∪ y := ⋃{x, y}; 𝒫(X) (A5); {z ∈ X : φ(z)} (A6); x ∩ y := {z ∈ x : z ∈ y}.
- D5 Ordered pair: (a, b) := {{a}, {a, b}}.
- T2 (a, b) = (c, d) if and only if a = c and b = d. Proof outline: compare members; {a} is the only one-member member of (a, b) when a ≠ b, and (a, a) = {{a}}.
- D6 Product: A × B := the set of all (a, b) with a ∈ A and b ∈ B. It exists by A6, as a subset of 𝒫(𝒫(A ∪ B)).
- D7 Function: a function f from A to B is a subset of A × B containing, for each a in A, exactly one pair (a, b). Write f(a) = b.
- D8 Equivalence relation on A: a subset \~ of A × A with a \~ a; if a \~ b then b \~ a; if a \~ b and b \~ c then a \~ c. Class: \[a\] := {x ∈ A : x \~ a}. Quotient: A/\~ := the set of all classes, a subset of 𝒫(A).
- T3 \[a\] = \[b\] if and only if a \~ b. Proof: if a \~ b, the three properties give \[a\] ⊆ \[b\] and \[b\] ⊆ \[a\]; conversely a ∈ \[a\] = \[b\].

### What rigor cannot certify

The givens are not proved free of contradiction, and they cannot be from within. No consistent, mechanically checkable system that includes basic arithmetic proves its own consistency (the second incompleteness theorem). So every result below has the form: if the givens, then this.

## Part 2: natural numbers, 0, 1 and the three operations

The counting numbers are built from ∅ alone. Addition, multiplication and exponentiation are each the operation before, repeated.

### 0, successor and ℕ

- D9 0 := ∅. The successor of a set x is S(x) := x ∪ {x}.
- D10 A set I is inductive if 0 ∈ I and S(x) ∈ I for every x ∈ I. A7 says an inductive set exists.
- D11 ℕ := the members of a fixed inductive set I₀ that belong to every inductive set. It exists by A6.
- T4 ℕ is inductive, ℕ ⊆ J for every inductive J, and ℕ does not depend on the choice of I₀.
- T5 Induction. If X ⊆ ℕ, 0 ∈ X, and n ∈ X implies S(n) ∈ X, then X = ℕ. Proof: X is inductive, so ℕ ⊆ X by T4.
- D12 1 := S(0) = {0}; 2 := S(1) = {0, 1}; 3 := S(2); and so on.
- T6 For all m, n in ℕ: S(n) ≠ 0, and S(m) = S(n) implies m = n. In particular 0 ≠ 1. Proof outline: n ∈ S(n), so S(n) is not empty. For the second part, T5 shows every n is transitive (members of members of n are members of n) and is not a member of itself, and then S(m) = S(n) forces m = n.

### Recursion: defining by repeating

- T7 Recursion. For any set A, any a ∈ A and any function g from A to A, there is exactly one function f from ℕ to A with f(0) = a and f(S(n)) = g(f(n)) for all n. Proof outline: take f to be the intersection of all subsets R of ℕ × A that contain (0, a) and contain (S(n), g(x)) whenever they contain (n, x). T5 shows f is a function, and T5 again shows it is the only one. A version where g may also use n is proved the same way.

### The three operations

```latex
\begin{aligned}
m + 0 &:= m, & m + S(n) &:= S(m + n)\\
m \cdot 0 &:= 0, & m \cdot S(n) &:= m \cdot n + m\\
m^{0} &:= 1, & m^{S(n)} &:= m^{n} \cdot m
\end{aligned}
```

- D13 Addition, D14 multiplication and D15 exponentiation are the three lines above, each given by T7 with m held fixed.
- Each repeats the one before: adding n takes the successor n times; multiplying by n adds m, n times; raising to n multiplies by m, n times.
- T8 m + 1 = S(m). Proof: m + S(0) = S(m + 0) = S(m).
- T9 For all k, m, n in ℕ, each proved by T5 on one variable:
  - (k + m) + n = k + (m + n); m + n = n + m; m + 0 = m.
  - (k · m) · n = k · (m · n); m · n = n · m; m · 1 = m; k · (m + n) = k · m + k · n.
  - If k + m = k + n, then m = n.
- T10 Laws of exponents: m^(a + b) = m^a · m^b and (m^a)^b = m^(a · b).

Proof of the first law, by T5 on b. For b = 0: m^(a + 0) = m^a = m^a · 1 = m^a · m^0. If it holds for b, then:

```latex
m^{a + S(b)} = m^{S(a+b)} = m^{a+b}\cdot m = (m^{a}\cdot m^{b})\cdot m = m^{a}\cdot (m^{b}\cdot m) = m^{a}\cdot m^{S(b)}
```

T10 is the hinge of the whole build: exponentiation turns addition into multiplication. Part 6 keeps exactly this law when exponents become complex numbers.

### Order

- D16 m < n means m ∈ n; m ≤ n means m < n or m = n.
- T11 For all m, n in ℕ, exactly one of m < n, m = n, n < m holds. Every nonempty subset of ℕ has a least member. m < n if and only if m + k = n for some k ≠ 0. If m < n, then m + k < n + k, and m · k < n · k when k ≠ 0. Proof outline: each by T5.

## Part 3: integers and rationals

Negative numbers and fractions are classes of pairs. Keeping the laws of Part 2 forces (−1) · (−1) = 1, and makes every square at least 0.

### Integers ℤ

- D17 On ℕ × ℕ, let (a, b) \~ (c, d) mean a + d = b + c. T12: this is an equivalence relation (transitivity uses the cancellation law of T9). ℤ := (ℕ × ℕ)/\~, and \[(a, b)\] is read “a minus b”.
- D18 \[(a, b)\] + \[(c, d)\] := \[(a + c, b + d)\] and \[(a, b)\] · \[(c, d)\] := \[(a·c + b·d, a·d + b·c)\].
- T13 These results do not depend on which pairs are picked from the classes. With 0 := \[(0, 0)\] and 1 := \[(1, 0)\], ℤ obeys every law of T9. Every x has exactly one −x with x + (−x) = 0, namely −\[(a, b)\] = \[(b, a)\]. Proof outline: each law reduces to T9 in ℕ.
- T14 n ↦ \[(n, 0)\] is one-to-one from ℕ into ℤ and keeps +, · and order, so each n is identified with its image. The 0 and 1 of ℤ are the 0 and 1 of ℕ.
- D19 x − y := x + (−y). \[(a, b)\] < \[(c, d)\] means a + d < b + c.
- D20 An order is total when, for all x and y, exactly one of x < y, x = y, y < x holds, and x < y with y < z gives x < z. A total order respects + and · when x < y implies x + z < y + z, and 0 < x with 0 < y implies 0 < x · y. The order of ℤ does (T14 with T11).

### What keeping the laws forces

- T15 x · 0 = 0 for every x. Proof: x · 0 = x · (0 + 0) = x · 0 + x · 0; add −(x · 0) to both sides.
- T16 (−1) · (−1) = 1, and (−x) · (−y) = x · y. Proof: (−1)·(−1) + (−1)·1 = (−1)·((−1) + 1) = (−1)·0 = 0, and (−1)·1 = −1, so (−1)·(−1) = 1. Then −x = (−1)·x gives the second part. As pairs: \[(0, 1)\] · \[(0, 1)\] = \[(0·0 + 1·1, 0·1 + 1·0)\] = \[(1, 0)\] = 1.
- T17 Under any total order that respects + and ·, x · x ≥ 0 for every x. Proof: if x ≥ 0, then x · x ≥ 0; if x < 0, then −x > 0 and x · x = (−x) · (−x) > 0 by T16. Since 1 = 1 · 1 > 0, we get −1 < 0, so x · x = −1 has no solution in any ordered system.

### Rationals ℚ

- D21 A field is a set with + and · and members 0 ≠ 1 obeying the laws of T13, in which every x ≠ 0 has an x⁻¹ with x · x⁻¹ = 1. An ordered field also has a total order that respects + and · (D20).
- D22 On ℤ × (ℤ ∖ {0}), let (a, b) \~ (c, d) mean a·d = b·c. ℚ := the classes, and \[(a, b)\] is read a/b. \[(a, b)\] + \[(c, d)\] := \[(a·d + b·c, b·d)\]; \[(a, b)\] · \[(c, d)\] := \[(a·c, b·d)\]; \[(a, b)\] > 0 means a·b > 0.
- T18 ℚ is an ordered field, with \[(a, b)\]⁻¹ = \[(b, a)\] when a ≠ 0. a ↦ \[(a, 1)\] identifies ℤ with part of ℚ. ℚ is Archimedean: every x in ℚ has some n in ℕ with x < n. Proof outline: each law reduces to T13.
- T19 ℚ has gaps. No x in ℚ has x · x = 2: if (a/b)² = 2 in lowest terms, then a² = 2b², so a = 2c, so b² = 2c², and both are even, which lowest terms forbid. Lowest terms exist by the least-member property of T11. Hence the set {x ∈ ℚ : x ≤ 0 or x · x < 2} has upper bounds in ℚ but no least one: a least one would square to 2.

## Part 4: real numbers

A real number is a cut in ℚ. Built this way, having no gaps (the least-upper-bound property) is a theorem, and limits, series and π all rest on it.

### Cuts

- D23 A cut is a subset α of ℚ that is neither empty nor all of ℚ, contains every rational below each of its members, and has no largest member.
- D24 ℝ := the set of all cuts, a subset of 𝒫(ℚ) by A5 and A6. α ≤ β means α ⊆ β. α + β := {p + q : p ∈ α, q ∈ β}. Each rational r gives the cut r\* := {p ∈ ℚ : p < r}, and 0 := 0\*, 1 := 1\*. −α := {p ∈ ℚ : −p − r ∉ α for some rational r > 0}. For α, β > 0, α·β := {q ∈ ℚ : q ≤ 0, or q = r·s with r ∈ α, s ∈ β, r > 0, s > 0}. Other signs follow from α·0 := 0, (−α)·β := −(α·β) and (−α)·(−β) := α·β.
- T20 ℝ is an ordered field, and r ↦ r\* keeps +, · and order, so ℚ is identified with part of ℝ. Proof outline: each law of D21 is checked on cuts, using T18.

### No gaps: the least-upper-bound property

- D25 An upper bound of E ⊆ ℝ is a β with α ≤ β for every α in E. A least upper bound, sup E, is an upper bound that is ≤ every upper bound. inf E is defined the same way from below.
- T21 Every nonempty E ⊆ ℝ with an upper bound has a least upper bound, namely γ := ⋃E.

Proof of T21. γ is a cut: it is not empty; it lies inside an upper bound β, so γ ≠ ℚ; and it is closed downward with no largest member, because each member of E is. γ is an upper bound, since α ⊆ γ for each α in E. Any upper bound β contains every α in E, so γ ⊆ β.

T21 is the one place where having no gaps enters the build. It is proved, not assumed: it comes from union (A4) and power set (A5).

- T22 ℝ is Archimedean. Every x ≥ 0 has exactly one y ≥ 0 with y·y = x, written √x. Proof outline: both from T21; take y := sup{t ≥ 0 : t·t ≤ x}.
- T23 Any two ordered fields with the least-upper-bound property are matched by exactly one one-to-one map that keeps +, · and order. So nothing below depends on having used cuts.

### Limits and series

- D26 |x| := x if x ≥ 0, and −x otherwise. T24: |x·y| = |x|·|y| and |x + y| ≤ |x| + |y|.
- D27 A sequence is a function from ℕ; x\_n is its value at n. It converges to L if for every ε > 0 there is N in ℕ with |x\_n − L| < ε for all n ≥ N. Then lim x\_n := L.
- T25 A sequence has at most one limit, and limits respect sums and products: lim(x\_n + y\_n) = lim x\_n + lim y\_n and lim(x\_n·y\_n) = lim x\_n · lim y\_n.
- D28 A sequence is Cauchy if for every ε > 0 there is N with |x\_m − x\_n| < ε for all m, n ≥ N.
- T26 In ℝ every Cauchy sequence converges, and every increasing sequence with an upper bound converges to the sup of its values. Proof outline: both from T21; in the first, the limit is the sup over n of inf{x\_k : k ≥ n}.
- D29 For a sequence a\_n, the partial sums s\_N := a\_0 + … + a\_N are defined by T7. The series Σ a\_n converges if s\_N converges, and its sum is lim s\_N.
- T27 If |a\_n| ≤ b\_n and Σ b\_n converges, then Σ |a\_n| and Σ a\_n converge. For 0 ≤ r < 1, Σ r^n converges to 1/(1 − r). Proof outline: partial sums are Cauchy, then T26.
- T28 Alternating series. If b\_0 ≥ b\_1 ≥ … ≥ 0 and lim b\_n = 0, then Σ (−1)^n b\_n converges. Its tail after any partial sum has the sign of the tail's first term and is no larger in size.

### Continuity

- D30 A function f from D ⊆ ℝ to ℝ is continuous at c if for every ε > 0 there is δ > 0 with |f(x) − f(c)| < ε whenever x ∈ D and |x − c| < δ. It is continuous if it is continuous at every c in D.
- T29 Intermediate values. If f is continuous on \[a, b\] with f(a) > 0 > f(b), then f(c) = 0 for some c with a < c < b.

Proof of T29. Let S := {x ∈ \[a, b\] : f(x) > 0} and c := sup S (T21). If f(c) > 0, then c < b and continuity puts points above c in S, so c is not an upper bound. If f(c) < 0, continuity gives δ > 0 with f < 0 on (c − δ, c\], so c − δ is a smaller upper bound. Hence f(c) = 0, and c ≠ a, b.

Every proof in this doc uses continuity in the ε–δ form above, so no choice axiom is needed anywhere.

## Part 5: complex numbers

A complex number is an ordered pair of reals. With the only multiplication that keeps the field laws, the pair i := (0, 1) squares to −1: this is computed, not assumed.

### Pairs

- D31 ℂ := ℝ × ℝ, with (a, b) + (c, d) := (a + c, b + d) and (a, b) · (c, d) := (a·c − b·d, a·d + b·c).
- T30 ℂ is a field, with 0 := (0, 0), 1 := (1, 0), −(a, b) = (−a, −b), and (a, b)⁻¹ = (a/(a² + b²), −b/(a² + b²)) when (a, b) ≠ 0. Proof outline: each law is checked by expanding; a² + b² > 0 by T17 when (a, b) ≠ 0.
- T31 a ↦ (a, 0) is one-to-one from ℝ into ℂ and keeps + and ·, so each real a is identified with (a, 0).

### i

- D32 i := (0, 1).
- T32 i · i = −1. Proof: (0, 1) · (0, 1) = (0·0 − 1·1, 0·1 + 1·0) = (−1, 0) = −1.
- T33 Every z in ℂ equals a + b·i for exactly one pair of reals a, b, since (a, b) = (a, 0) + (b, 0)·(0, 1). Write Re z := a and Im z := b.
- T34 Why this product. In any field that contains ℝ and some j with j·j = −1, the field laws force (a + b·j)·(c + d·j) = (a·c − b·d) + (a·d + b·c)·j. So D31 is the only product that meets the requirement, and T30 shows the requirement is consistent.
- T35 No total order on ℂ respects + and ·. Proof: T17 would give −1 = i·i ≥ 0 and 1 = 1·1 > 0, so 0 = 1 + (−1) > 0.
- T36 Exactly two members of ℂ square to −1: i and −i. Proof: z·z = −1 gives (z − i)·(z + i) = 0, and in a field a product is 0 only when a factor is.
- D33 The conjugate of z = a + b·i is z̄ := a − b·i.
- T37 Conjugation keeps + and ·, fixes every real, and swaps i and −i. So any equation built from +, ·, real numbers and limits that holds for i also holds for −i. Which square root is called i is a choice such results do not depend on.

### Size and limits

- D34 |z| := √(a² + b²) for z = a + b·i, by T22.
- T38 z·z̄ = |z|², |z·w| = |z|·|w|, |z + w| ≤ |z| + |w| and |z̄| = |z|. Proof outline: expand; the third by squaring both sides.
- D35 Limits, Cauchy sequences and series in ℂ are defined as in D27 to D29, with the |z| of D34.
- T39 In ℂ every Cauchy sequence converges, absolute convergence implies convergence, and limits respect +, · and conjugation. Proof outline: |Re z| and |Im z| are ≤ |z| ≤ |Re z| + |Im z|, so each claim reduces to ℝ (T26, T27).

## Part 6: the exponential function and e

exp is one series that converges for every complex number and turns addition into multiplication (T43). e is its value at 1, and e^z is only a name for exp(z).

### Powers and the series

- D36 For z in ℂ and n in ℕ: z^0 := 1 and z^(n+1) := z^n · z; 0! := 1 and (n+1)! := n! · (n+1). Both by T7.
- T40 Binomial theorem: (z + w)^n = Σ C(n, k) z^k w^(n−k) over k = 0 to n, with C(n, k) := n!/(k!(n−k)!). Proof: T5 on n, using C(n, k) + C(n, k+1) = C(n+1, k+1).
- D37 exp(z) := Σ z^n/n! over n = 0, 1, 2, …

```latex
\exp(z) := \sum_{n=0}^{\infty} \frac{z^{n}}{n!} = 1 + z + \frac{z^{2}}{2!} + \frac{z^{3}}{3!} + \cdots
```

- T41 The series converges absolutely for every z in ℂ. Proof: pick N ≥ 2|z|. For n ≥ N, |z|^(n+1)/(n+1)! ≤ ½ · |z|^n/n!, so from N on the terms are below a geometric series with ratio ½ (T27, T39).

### The addition law

- T42 Product of series. If Σ a\_n and Σ b\_n converge absolutely, then Σ c\_n with c\_n := Σ a\_k b\_(n−k) over k = 0 to n converges absolutely, to (Σ a\_n)(Σ b\_n). Proof outline: the partial sums of Σ |c\_n| are at most (Σ |a\_n|)(Σ |b\_n|). The gap between the product of the N-th partial sums and the N-th partial sum of Σ c\_n is a sum of terms a\_k b\_m with k + m > N, which is bounded by tails tending to 0.
- T43 exp(z + w) = exp(z) · exp(w) for all z, w in ℂ. Proof: by T42 the product is Σ c\_n, and by T40 each c\_n is (z + w)^n/n!:

```latex
c_n = \sum_{k=0}^{n} \frac{z^{k}}{k!}\cdot\frac{w^{\,n-k}}{(n-k)!} = \frac{1}{n!}\sum_{k=0}^{n}\binom{n}{k} z^{k} w^{\,n-k} = \frac{(z+w)^{n}}{n!}
```

T43 is T10 kept: the law that turns adding into multiplying, now for all complex exponents.

- T44 exp(0) = 1. exp(z) · exp(−z) = 1, so exp(z) ≠ 0. The conjugate of exp(z) is exp(z̄). Proof: the first from the series; the second from T43; the third because conjugation passes through partial sums and limits (T37, T39).
- T45 exp is continuous. Proof: |exp(z + h) − exp(z)| = |exp(z)| · |exp(h) − 1|, and |exp(h) − 1| ≤ |h| · exp(|h|) ≤ 3|h| when |h| ≤ 1 (T46 below gives exp(1) < 3; the series has no negative terms at |h|).

### e, and what e^z means

- D38 e := exp(1) = Σ 1/n!.
- T46 2 < e < 3. Proof: e ≥ 1 + 1 + ½ > 2. Since 1/n! ≤ 1/2^(n−1) for n ≥ 1, with strict inequality from n = 3, e < 1 + Σ 1/2^(n−1) = 3.
- T47 exp(n) = e^n for every n in ℕ, with e^n the repeated product of D36. Proof by T5: exp(0) = 1 = e^0, and exp(n + 1) = exp(n) · exp(1) = e^n · e = e^(n+1) by T43. In the same way exp(−n) = 1/e^n, and exp(p/q) is the positive q-th root of e^p.
- N1 For every z in ℂ, e^z := exp(z). By T47 this agrees with repeated multiplication wherever repeated multiplication has a meaning, so the old name extends without conflict. In particular e^(iπ) means exp(iπ); it does not mean e multiplied by itself iπ times.
- T48 exp(z) = lim (1 + z/n)^n, not needed for the identity. Proof: (1 + z/n)^n = Σ a\_(n,k) z^k/k! over k = 0 to n, with a\_(n,k) := n(n−1)⋯(n−k+1)/n^k between 0 and 1, and a\_(n,k) → 1 for each fixed k. Split at some K: the terms up to K tend to those of exp(z), and the rest are at most 2·Σ |z|^k/k! over k > K, which is small once K is large.

## Part 7: cos, sin and π

cos and sin are the two coordinates of exp(ix), and π is twice the first positive zero of cos. That π measures half a circle is a theorem, not a starting point.

### cos and sin

- D39 For real x: cos x := Re exp(ix) and sin x := Im exp(ix).
- T49 Euler's formula: exp(ix) = cos x + i·sin x for every real x. Proof: T33 applied to exp(ix). With D39 the formula is immediate; its content is in T54 to T62, which show these are the circle's cos, sin and π.
- T50 cos x = (exp(ix) + exp(−ix))/2 and sin x = (exp(ix) − exp(−ix))/(2i), and both are real series. Proof: the conjugate of exp(ix) is exp(−ix) by T44; split the series of D37 into even and odd n, using i^(2k) = (−1)^k from T32.

```latex
\cos x = \sum_{k=0}^{\infty} \frac{(-1)^{k} x^{2k}}{(2k)!}, \qquad \sin x = \sum_{k=0}^{\infty} \frac{(-1)^{k} x^{2k+1}}{(2k+1)!}
```

- T51 cos² x + sin² x = 1, so |exp(ix)| = 1. Proof: |exp(ix)|² = exp(ix) · exp(−ix) = exp(0) = 1, by T38, T44 and T43.
- T52 cos 0 = 1 and sin 0 = 0. cos and sin are continuous (T45). cos(−x) = cos x and sin(−x) = −sin x.
- T53 cos(x + y) = cos x cos y − sin x sin y and sin(x + y) = sin x cos y + cos x sin y. Proof: take Re and Im of exp(i(x + y)) = exp(ix) · exp(iy), by T43 and D31.

### π

- T54 cos 2 < 0. Proof: by T50, cos 2 = 1 − 2 + 2/3 − 4/45 + … From the second term on, the terms shrink in size: consecutive terms have ratio 4/((2k+1)(2k+2)) < 1. By T28 the tail after 1 − 2 + 2/3 has the sign of −4/45, so cos 2 < −1/3.
- T55 sin x > 0 for 0 < x ≤ 2. Proof: group the series of sin x in pairs (allowed, since it converges absolutely):

```latex
\sin x = \sum_{k=0}^{\infty} \frac{x^{4k+1}}{(4k+1)!}\left(1 - \frac{x^{2}}{(4k+2)(4k+3)}\right)
```

For 0 < x ≤ 2, x² ≤ 4 < 6 ≤ (4k+2)(4k+3), so every bracket is positive.

- T56 cos has a smallest positive zero p, and 0 < p < 2.

Proof of T56. Z := {x : 0 < x ≤ 2 and cos x = 0} is not empty, by T29 with cos 0 = 1 > 0 > cos 2. So p := inf Z exists (T21). If cos p ≠ 0, continuity gives δ > 0 with cos ≠ 0 on (p − δ, p + δ), so p is not in Z and Z has no member below p + δ: then p is not the greatest lower bound. So cos p = 0. Continuity at 0 gives δ > 0 with cos x > 0 for 0 ≤ x < δ, so p ≥ δ > 0. Finally p < 2, since cos 2 ≠ 0.

- D40 π := 2p.
- T57 sin(π/2) = 1, so exp(iπ/2) = i. Proof: cos(π/2) = 0, so sin²(π/2) = 1 by T51, so sin(π/2) = 1 or −1. Since 0 < π/2 < 2, T55 rules out −1. Then T49 gives exp(iπ/2) = 0 + i·1 = i.

Evaluating cos with the error bounds of T28 locates p, and so π = 3.14159…, to any number of digits wanted.

### The circle: what π and angle mean (not needed for the identity)

- D41 For a function γ from \[a, b\] to ℂ: γ'(t) := lim (γ(t + h) − γ(t))/h as h → 0, when the limit exists (ε–δ form). The length of γ is the sup, over all partitions a = t₀ < t₁ < … < t\_m = b, of Σ |γ(t\_j) − γ(t\_(j−1))|.
- T58 For c in ℂ, t ↦ exp(ct) has derivative c·exp(ct). Proof: the difference quotient is exp(ct)·(exp(ch) − 1)/h, and |(exp(w) − 1)/w − 1| ≤ |w| for |w| ≤ 1, from the series. So γ(t) := exp(it) has γ'(t) = i·γ(t) and |γ'(t)| = 1: the point moves at speed 1, always at right angles to where it is.
- T59 If γ' exists and is continuous on \[a, b\], the length of γ is ∫ |γ'(t)| dt from a to b. Proof outline: the Riemann integral is built from T21 in the usual way; on each piece of a fine partition, |γ(t\_j) − γ(t\_(j−1))| differs from |γ'| times the piece's width by a small multiple of that width.
- T60 t ↦ exp(it) maps \[0, 2π) one-to-one onto the unit circle {z : |z| = 1}, and the arc from 1 to exp(iθ) has length θ for 0 ≤ θ ≤ 2π. Proof outline: T51 puts each exp(it) on the circle; exp(it) = 1 only when t is a whole multiple of 2π (T56, T57 and the signs of cos and sin on each quarter); for |z| = 1, T29 on the right quarter finds t; the length is ∫ 1 dt = θ by T58 and T59.
- T61 So π is half the length of the unit circle. A circle of radius r has length 2πr, since scaling by r multiplies every length by r. So circumference ÷ diameter = π for every circle in the plane, with distance |z − w|.
- D42 The angle of the point exp(iθ), measured from 1, is θ: the length of the arc to it. This is radian measure.
- T62 Every z ≠ 0 equals |z|·exp(iθ) for some real θ (T60 applied to z/|z|). By T43, (r·exp(iα)) · (s·exp(iβ)) = rs·exp(i(α + β)): multiplying multiplies sizes and adds angles. Multiplying by i = exp(iπ/2) turns everything by a quarter of the circle.

## Part 8: Euler's identity

e^(iπ) + 1 = 0 follows in two lines from T57 and T43. The chain behind those two lines uses the givens of Part 1 and nothing else.

### Proof

- T63 e^(iπ) = −1. Proof: e^(iπ) = exp(iπ/2 + iπ/2) = exp(iπ/2) · exp(iπ/2) = i · i = −1, by N1, T43, T57 and T32.
- T64 e^(iπ) + 1 = 0. Proof: add 1 to both sides of T63; (−1) + 1 = 0 by T13.

```latex
e^{i\pi} + 1 = \exp\!\left(\tfrac{i\pi}{2}\right)\cdot\exp\!\left(\tfrac{i\pi}{2}\right) + 1 = i\cdot i + 1 = -1 + 1 = 0
```

- T65 e^(2πi) = 1; e^(z + 2πi) = e^z for every z; and e^(−iπ) = −1. Proof: square T63; then T43; then T37, since conjugation turns T63 into the same statement for −i.
- T66 Nothing here depends on a construction choice. Every complete ordered field is matched with ℝ (T23). Every field built on ℝ with a square root of −1 is ℂ, up to swapping i and −i (T34, T37). exp, e and π are defined by formulas that every such match keeps.

### Ledger: all the identity rests on

| Kind | Items | Status |
| --- | --- | --- |
| Primitives | P1 marks, P2 checking, P3 symbols | Given |
| Logic rules | L1, L2, L3 | Given |
| Axioms | A1 to A7 | Given |
| Definitions and notation | D1 to D42, N1 | Names only, each removable |
| Theorems | T1 to T66 | Proved, or outlined step by step |

Not used anywhere: replacement, foundation or choice; any axiom of geometry; any physical assumption. The circle facts T58 to T62 are theorems, and the identity does not need them.

The main line runs: no gaps (T21) makes series converge (T26, T27), so exp exists (T41). The binomial theorem (T40) gives the addition law (T43). No gaps again gives intermediate values (T29), so π exists (T56). Then exp(iπ/2) = i (T57) and i·i = −1 (T32) close it (T63, T64).

Two lines meet at exp(iπ/2) = i: the addition law, from converging series, and π, from intermediate values. With i · i = −1 they give the identity.

## Part 9: the five constants and three operations

Each of the eight pieces is defined once, in one place, and e^(iπ) + 1 = 0 uses each exactly once. The ninth symbol, =, is the primitive of P3.

| Constant | Exact definition | Where | Its job in e^(iπ) + 1 = 0 |
| --- | --- | --- | --- |
| 0 | ∅, carried up through ℤ, ℚ, ℝ to (0, 0) in ℂ | D9, T13, D24, T30 | The result. Adding it changes nothing: z + 0 = z |
| 1 | S(0) = {∅}, carried up to (1, 0) in ℂ | D12, T13, D24, T30 | Added at the end. Multiplying by it changes nothing: z · 1 = z |
| i | (0, 1) in ℂ | D32 | Multiplies π, turning the exponent off the real line; i · i = −1 (T32) |
| e | exp(1) = Σ 1/n! = 2.71828… | D38 | The base: e^z means exp(z) (N1) |
| π | 2 × the smallest positive zero of cos | D40 | How far exp must go along i to reach −1 |

| Operation | Exact definition | Where | Where it appears |
| --- | --- | --- | --- |
| Addition | m + S(n) := S(m + n) in ℕ, then carried through ℤ, ℚ, ℝ, ℂ | D13, D18, D22, D24, D31 | + 1 |
| Multiplication | m · S(n) := m · n + m in ℕ, then carried through; in ℂ, (a, b)(c, d) = (ac − bd, ad + bc) | D14, D18, D22, D24, D31 | i · π |
| Exponentiation | m^S(n) := m^n · m in ℕ; for complex exponents, e^z := exp(z) | D15, D36, N1 | e^(iπ) |

### How the pieces are related, each a theorem

- 0 and 1 are the numbers that change nothing under + and under ·, and exp carries the first to the second: exp(0) = 1 (T44).
- exp turns + into ·: exp(z + w) = exp(z) · exp(w) (T43). This is T10, kept for every complex exponent.
- −1 is the sign flip. x ↦ −x done twice changes nothing, since (−1)(−1) = 1 (T16). The only number it leaves in place is 0, since x = −x gives x + x = 0, so x = 0.
- i is a square root of the sign flip: i · i = −1 (T32). So is −i (T36). The identity holds for both (T65), so it does not depend on which root is named i (T37).
- π is the smallest t > 0 with exp(it) = −1. Proof outline: sin t > 0 for 0 < t < π, because sin > 0 up to π/2 (T55) and sin(π/2 + s) = cos s > 0 for 0 ≤ s < π/2 (T53, T56). So Im exp(it) ≠ 0 before π, and T63 gives exp(iπ) = −1.
- e is fixed by exp alone: e = exp(1), and e^n agrees with exp(n) for every n in ℕ (T47).
- In one line: one, carried half way round by exp along i, becomes its sign flip, and one with its sign flip adds to 0.

## Part 10: a turn as two inversions

Every turn of the plane is two reflections, one and then the other. The half turn e^(iπ) = −1 is the two whose lines meet at a right angle. This part adds to Parts 1 to 9 and changes none of their lines.

- D43 For real α, R\_α(z) := e^(2iα) · z̄. R\_0 is conjugation (D33).
- T67 R\_α undoes itself: R\_α(R\_α(z)) = z. It leaves in place exactly the points r·e^(iα) with r real, a line through 0 at angle α. Proof: the conjugate of e^(2iα) is e^(−2iα) (T44), so R\_α(R\_α(z)) = e^(2iα)·e^(−2iα)·z = z by T43. And z = e^(2iα)·z̄ holds exactly when e^(−iα)·z equals its own conjugate, that is, is real.
- T68 Two reflections make a turn by twice the angle between their lines: R\_α(R\_β(z)) = e^(2i(α − β)) · z. Proof: by T37, T44 and T43,

```latex
R_\alpha\big(R_\beta(z)\big) = e^{2i\alpha}\,\overline{e^{2i\beta}\,\bar z} = e^{2i\alpha}\,e^{-2i\beta}\,z = e^{2i(\alpha-\beta)}\,z
```

- T69 The identity's two turns, each as two inversions:
  - i is R\_(π/4) after R\_0, and R\_0 after R\_(π/4) is −i. The lines stand 45° apart, and the order decides which square root of −1 comes out.
  - e^(iπ) = −1 is R\_(π/2) after R\_0, and also R\_0 after R\_(π/2). The lines stand at a right angle, and the order decides nothing.
  - Proof: T68 with T57, T63 and T65. On a point a + bi, R\_0 gives a − bi, and then R\_(π/2) gives −a − bi: both coordinates inverted, one and then the other.
- T70 For every α, the four maps z ↦ z, z ↦ −z, R\_α and R\_(α + π/2) each undo themselves, and any two of the last three, in either order, make the third. Proof: T67, T68 and T65. For example, R\_α(R\_(α+π/2)(z)) = e^(−iπ)·z = −z, and −R\_α(z) = e^(iπ)·e^(2iα)·z̄ = R\_(α+π/2)(z).
- T71 Sixteen points. On ℤ let p\_a(n) := a − n. Then p\_a undoes itself, and p\_a(p\_b(n)) = n + (a − b). In particular p\_17(p\_9(n)) = n + 8 and p\_9(p\_17(n)) = n − 8. Put ω^n := e^(inπ/8) for integers n; by T43 these are the powers of ω := e^(iπ/8). The map n ↦ ω^n:
  - sends n and n + 16 to one point, since ω^16 = e^(2πi) = 1 (T65);
  - turns p\_a into a reflection: ω^(a − n) = R\_(aπ/16)(ω^n);
  - turns n ↦ n + 8 into the half turn: ω^(n+8) = ω^8·ω^n = e^(iπ)·ω^n = −ω^n (T43, T63).
  - So on sixteen points round the circle, adding 8 is p\_17 after p\_9: two reflections whose lines stand 17π/16 − 9π/16 = π/2 apart, the half turn of T69. Proof: T43 and T44 give R\_(aπ/16)(ω^n) = e^(iaπ/8)·e^(−inπ/8) = ω^(a − n).
- T72 Each coordinate of i^n comes from the other. For z\_0 := 1 and z\_(n+1) := i·z\_n: Re z\_(n+1) = −Im z\_n and Im z\_(n+1) = Re z\_n. One step exchanges the two coordinates, which is R\_(π/4), and then inverts the first, which is R\_(π/2); by T68 the two together are e^(iπ/2) = i. With small steps the same pair is cos' = −sin and sin' = cos (T58 with c = i). Proof: i·(a + bi) = −b + ai; R\_(π/4)(a + bi) = i·(a − bi) = b + ai; and R\_(π/2)(b + ai) = −(b − ai) = −b + ai.

## Part 11: the +1 gap at the centre 0

The identity is the +1 gap at the centre 0: the two numbers beside 0 multiply to e^(iπ), one short of 0's square. This part adds to Parts 1 to 10 and changes none of their lines.

- D44 An integer m is even if m = 2k for some integer k, and odd if m = 2k + 1.
- T73 Every integer is even or odd, and not both; of m and m + 1, one is even and one is odd. So 0 = 2·0 is even, while −1 = 2·(−1) + 1 and 1 = 2·0 + 1 are odd. Proof outline: T5 on ℕ, then negatives by m ↦ −m.
- T74 For every n: (n − 1)(n + 1) + 1 = n². The two beside a centre multiply to one short of the centre's square: a gap of 1 at every centre. Proof: (n − 1)(n + 1) = n² + n − n − 1 = n² − 1, by the laws of T13.
- T75 At the centre 0, T74 reads (−1)·1 + 1 = 0², and (−1)·1 = −1 = e^(iπ) (T63). So e^(iπ) + 1 = 0 is T74 at the centre 0: its + 1 is the gap, its two sides are −1 and 1, and their product is e^(iπ).

```latex
(0-1)\cdot(0+1) + 1 = 0^{2} \qquad\Longleftrightarrow\qquad e^{i\pi} + 1 = 0
```

- T76 The sides in moment order: 1 = e^(i·0); one right spiral step on, i = e^(iπ/2) (T57); two steps on, −1 = e^(iπ) (T63). Each step multiplies by i (T32), so two turnings make the flip, and the flip of −1 is 1 again, since (−1)(−1) = 1 (T16).

* T77 Each side is 1 to its own observing. For a point u on the circle, z ↦ u⁻¹·z takes u to 1 and keeps every turn: u⁻¹·(u·i^n) = i^n. With u = −1 = e^(iπ), u⁻¹ = −1 and (−1)·(−1) = 1 (T16), so the −1 side's moments, to its own observing, are 1, i, −1, −i, the same as the 1 side's. Proof: T30, T32 and T16.
* T78 The two sides' moments are one cycle, half a cycle apart: −i^n = i^(n+2) for every n, and e^(i(t+π)) = e^(iπ)·e^(it) = −e^(it) for every real t (T32, T43, T63). A side's full turn, from itself back to itself, spans 2π (T65). The 1 side's runs from 0 to 2π and the −1 side's from π to 3π, so they share π to 2π, half of each.

## Part 12: the sixth of a round, a turn in three dimensions, and the sides of six

The sixth of a round is two inversions; its powers are six, a two by a three, and its third power is e^(iπ). In three dimensions the same identity holds along the line (1, 1, 1), and a turn about that line by a third of a round takes three golden rectangles onto one another. Every prime from 5 on is a side of a multiple of six, and a half turn about any centre is e^(iπ) about it. The turn of a third with an inverting is −1 along the line (1, 1, 1) and a sixth of a round across it; and a turn of space by a whole round is made by the quaternion −1. Among three places of ±1 the pairs of product −1 are none or two; and −S on ℝⁿ is −1 at the nth application for odd n, its finest turn ±π/n; and exp(z) is the limit of (1 + z/n)ⁿ; and a square root of −1, A, has ±A at its odd powers and ±1 at its even; and the map a ↦ (a1, −a1, a2, −a2, a3, −a3) carries S₃ as S₆², with a ↦ (a1, ε·a1, …, an, ε·an) carrying Sₙ as S₂ₙ² at any n, its pairs summing to 0 exactly at ε = −1; and a square root of −1 is i on the plane of x and Ax, and with a mirror −i; and (−S)^k on ℝⁿ is the exponential at n angles at once, π + 2πj/n, 2π/n apart; and on the plane of a turning's real and imaginary parts −S is the turn by its angle, at a quarter turn a square root of −1; and a cyclic shift carries a spiral whose places are each k places of alternating signs, k at a time. This part adds to Parts 1 to 11 and changes none of their lines. Its statements are executed at finitely many numbers by `instruments/bi_tri_volutioning_a_two_by_a_three_on_both_sides.py`, T102 and T103 by the tenth part of `instruments/the_ten_between_the_dead_truth_and_the_living_executed_both_ways.py`, and T104 by its fifteenth.

- D45 w := e^(iπ/3).
- T79 w = 1/2 + i·√3/2; w³ = e^(iπ) = −1 and w⁶ = 1; and w⁰, w¹, …, w⁵ are six different numbers. Proof: w³ = e^(iπ/3 + iπ/3 + iπ/3) = e^(iπ) = −1 by T43 and T63, and w⁶ = (−1)² = 1 by T16. With c := cos(π/3), cos 3x = 4cos³x − 3cos x (from T43 by the real parts of (cos x + i sin x)³ and T51) gives 4c³ − 3c + 1 = 0 at x = π/3, since cos π = −1 (T63); so (c + 1)(2c − 1)² = 0, and c > 0 because 0 < π/3 < π/2 (D40), so c = 1/2; then sin(π/3) = √3/2 by T51, sin being positive there (T55). Proof outline for the six: e^(iθ) = 1 only for θ in 2πℤ (T62 with D42), and kπ/3 for k = 1 to 5 is not.
- T80 w is two inversions on lines a twelfth of a round apart: R\_(π/6)(R\_0(z)) = e^(iπ/3)·z = w·z for every z. Proof: T68 with α − β = π/6.
- T81 The six powers of w are a two by a three. With the cube roots of 1, w⁰, w² and w⁴ (each cubed is w⁶ᵏ = 1), every power of w is (±1) times one cube root, one way only: w⁰ = 1·w⁰, w¹ = (−1)·w⁴, w² = 1·w², w³ = (−1)·w⁰, w⁴ = 1·w⁴, w⁵ = (−1)·w². Proof: −1 = w³ (T79), so (−1)^a·w^(2b) = w^(3a + 2b), and 3a + 2b for a = 0, 1 and b = 0, 1, 2 runs once through 0, 2, 4, 3, 5 and 7, which is 1 a round on (T79).
- D46 The quaternions ℍ: rows a + bi + cj + dk of four reals, added place by place, and multiplied by the distributive law with the reals multiplying all, i² = j² = k² = ijk = −1, so ij = k = −ji, jk = i = −kj and ki = j = −ik. The conjugate of q = a + bi + cj + dk is q̄ := a − bi − cj − dk, and |q|² := q·q̄ = a² + b² + c² + d². A row with a = 0 is pure, and xi + yj + zk is read as the point (x, y, z).
- T82 The product of ℍ is associative, and |p·q| = |p|·|q|. Proof outline: a + bi + cj + dk is the pair of complex numbers (a + bi, c + di), and the pair (z, v) is the 2 by 2 complex array with rows (z, v) and (−v̄, z̄), i, j and k being the arrays of (i, 0), (0, 1) and (0, i); the product of D46 is the product of arrays, which is associative, and |q|² is the array's determinant, and determinants multiply.
- T83 For q := (1 + i + j + k)/2: q³ = −1 and q⁶ = 1. Proof: with v := i + j + k, v² = i² + j² + k² + (ij + ji) + (jk + kj) + (ki + ik) = −3 by D46; so q² = (1 + 2v + v²)/4 = (−1 + v)/2, and q³ = q·q² = (1 + v)(−1 + v)/4 = (v² − 1)/4 = −1; then q⁶ = (q³)² = 1.
- T84 Euler's identity along the line (1, 1, 1). For u := (i + j + k)/√3: u² = −1 and |u| = 1; for real t, exp(tu) := Σ (tu)ⁿ/n! is cos t + u·sin t; so exp(uπ/3) = q, and exp(uπ) = −1, e^(uπ) + 1 = 0. Proof outline: u² = v²/3 = −1 (T83's v); the even powers of tu are (−1)ᵐt^(2m) and the odd powers u·(−1)ᵐt^(2m+1); the series converges absolutely by T82, as T41's; its even and odd terms give cos t and u·sin t (D39 with T41's series of exp(it)); at t = π/3, cos and sin are 1/2 and √3/2 (T79), so exp(uπ/3) = 1/2 + (√3/2)(i + j + k)/√3 = q; at t = π they are −1 and 0 (T56, T63).
- T85 Conjugation by q, x ↦ q·x·q̄, takes i to j, j to k and k to i; on the pure rows it is (x, y, z) ↦ (z, x, y), a turn of a third of a round, 120 degrees, about the line along (1, 1, 1), and its third power is the identity. Proof: q·i·q̄ = j, q·j·q̄ = k and q·k·q̄ = i by D46, computed with 2q = 1 + i + j + k and |2q|² = 4; the map keeps lengths (T82, |q| = 1), leaves i + j + k in place (q is a combination of 1 and v, which commute), and its third power is conjugation by q³ = −1 (T83), which leaves all in place.
- T86 Let φ := (1 + √5)/2. The twelve points (0, ±1, ±φ), (±1, ±φ, 0) and (±φ, 0, ±1), the corners of three rectangles 2 by 2φ in three planes at right angles, are taken onto themselves by T85's turn: the first four onto the third, the third onto the second, and the second onto the first. Proof: (x, y, z) ↦ (z, x, y) takes (0, a, b) to (b, 0, a), (b, 0, a) to (a, b, 0), and (a, b, 0) to (0, a, b), for a = ±1 and b = ±φ.
- D47 For integers m and n, m divides n if n = m·k for an integer k. A prime is an integer p ≥ 2 whose positive divisors are 1 and p alone.
- T87 Every prime p ≥ 5 is 6k − 1 or 6k + 1 for an integer k. Proof outline: every integer is 6k + r with r one of 0 to 5 (as T73, by T5 on ℕ); r = 0, 2 or 4 gives an even p, divisible by 2, and r = 3 gives p divisible by 3, neither of them prime past 3; so r is 1, or 5 = 6 − 1.
- T88 The two sides of a centre 6k are its +1 gap: (6k − 1)(6k + 1) + 1 = (6k)², T74 at n = 6k. At k = 0 the sides are −1 and 1, and the gap is T75's: e^(iπ) + 1 = 0.
- T89 For a centre c in ℂ, the map z ↦ c + e^(iπ)·(z − c) = 2c − z is a half turn about c: it takes c + d to c − d and c − d to c + d, and applied twice it is the identity. With it, (c − d)(c + d) + d² = c² for all c and d, and at d = 1 this is T74's +1 gap. Proof: e^(iπ) = −1 (T63), so c + e^(iπ)·(z − c) = c − (z − c) = 2c − z; twice, 2c − (2c − z) = z; and (c − d)(c + d) = c² − d² by the field laws of ℂ (T30), as in T74's proof. At c = 105 = 3·5·7, it takes 103, 101 and 97 to 107, 109 and 113, each a prime.
- T90 Round 3, 5 and 7 together. For an integer n let ρ(n) := (n mod 3, n mod 5, n mod 7), with the three places added and negated each round its own modulus. Then ρ(105) = (0, 0, 0), ρ(n + 1) = ρ(n) + (1, 1, 1), and ρ(2·105 − n) = −ρ(n): the +1 is the step (1, 1, 1), and T89's map about 105 is (x, y, z) ↦ (−x, −y, −z). At d = 2, 4 and 8, ρ(105 ± d) = ±d·(1, 1, 1). Proof outline: 105 = 3·5·7 leaves the remainder 0 at 3, at 5 and at 7, and the remainder of a sum or a difference is that of the remainders, by division with remainder (as T73).
- T91 Let S(x, y, z) := (z, x, y), T85's turn, u := (1, 1, 1)/√3, and P := {(x, y, z) : x + y + z = 0}, the plane across the line of u. Then −S takes u to −u, and on P it is a turn by a sixth of a round, of the hand other than S's: in the frame e1 := (1, −1, 0)/√2, e2 := (1, 1, −2)/√6 of P, with e1 × e2 = u, S is the turn by 2π/3 and −S the turn by −π/3, multiplication by w̄ = e^(−iπ/3) (D45) when P is read as ℂ by x·e1 + y·e2 ↦ x + iy. (−S)³ = −1 and (−S)⁶ = 1: −S = (−1)·S is a two by a three, the two −1 and the three S, as w = (−1)·w⁴ (T81). Proof outline: S keeps lengths and fixes u (T85), so it maps P onto P; S(e1) = (0, 1, −1)/√2 = −(1/2)·e1 + (√3/2)·e2, the turn by 2π/3 (T79's cos and sin); −1 on P is the turn by π (T63); turns of P compose by adding their angles (T68 with T43), and 2π/3 + π = 5π/3 = 2π − π/3. −1 commutes with S, so (−S)³ = (−1)³·S³ = −1.
- T92 The eight points of {−1, 1}³. Two of them, ±(1, 1, 1), lie on the line of u, and −S takes the one to the other. The other six have x + y + z = ±1 and lie at the distance √(8/3) from the line, and −S takes them round one orbit of six: (1, 1, −1), (1, −1, −1), (1, −1, 1), (−1, −1, 1), (−1, 1, 1), (−1, 1, −1), and back to (1, 1, −1). Read on P, they are the corners of a regular hexagon, a sixth of a round apart (T91); x + y + z changes sign at each, and the place of the sign other than the two others moves from the third to the first, then the second: a two by a three. Proof: the six images are computed from S and −1; |p|² = 3 and the part of p along u has length |x + y + z|/√3 = 1/√3, and the parts along u and on P are at right angles, their squared lengths adding to |p|², so the part on P has length √(3 − 1/3) = √(8/3).
- T93 For real t, conjugation by exp(tu), x ↦ exp(tu)·x·exp(−tu) on the pure rows (T84's u), is the turn of space by 2t about the line of u: it fixes the line, and on the plane across it multiplies by exp(2tu). At t = π/3 it is T85's turn by 2π/3; at t = π, with exp(uπ) = −1 (T84), it is the turn by 2π, all of space as it was; exp(tu) itself comes round at t = 2π. So q and −q make one turn of space. Proof outline: a pure x along u commutes with u; a pure x across u has u·x = −x·u (D46: for pure a ⊥ b, a·b = −b·a), so x·exp(−tu) = exp(tu)·x, and exp(tu)·x·exp(−tu) = exp(2tu)·x, the turn by 2t in the plane across u (as T43, with u for i).
- T94 For p = (p1, p2, p3) in {−1, 1}³: (p1·p2)·(p2·p3)·(p3·p1) = (p1·p2·p3)² = 1. So among the three pairs of places, those with product −1 are none or two, never one or three: none at ±(1, 1, 1), two at the six other points of T92. Proof: the product has each pi twice, and pi·pi = 1 (T16); a product of 1's and −1's is 1 exactly when its −1's are even in number.
- T95 For n ≥ 2 let S be the cyclic shift of ℝⁿ, S(x1, x2, …, xn) := (xn, x1, …, x(n−1)), T85's turn at n = 3. Then Sⁿ = 1, S fixes the line of (1, …, 1), and −S is −1 along it. (−S)ⁿ = (−1)ⁿ·Sⁿ = (−1)ⁿ: for odd n, (−S)ⁿ = −1 and (−S)²ⁿ = 1, a two by an n; for even n, (−S)ⁿ = 1. At n = 2, S exchanges the two places: along (1, 1), S is 1 and −S is −1; across, on the line of (1, −1), S is −1 and −S is 1. Proof: n shifts move a place round to itself; −1 commutes with S; S(1, …, 1) = (1, …, 1), and S(1, −1) = (−1, 1) = −(1, −1).
- T96 For n ≥ 2 and ω := e^(2πi/n), the vector v_j := (1, ω^(−j), ω^(−2j), …, ω^(−(n−1)j)) of ℂⁿ has S·v_j = ω^j·v_j (T95's S), so −S·v_j = e^(i(π + 2πj/n))·v_j, for j = 0 to n − 1: −S turns by π + 2πj/n at its j-th part. For odd n the turns nearest to none are ±π/n, at j = (n ± 1)/2, and (e^(iπ/n))ⁿ = e^(iπ) = −1. For n = m·k with k odd and any x in ℝⁿ, the sums of (−S)^k·x over the m blocks of k consecutive places are −S on ℝ^m at the block sums of x; and for x constant on the blocks, (−S)^k·x is constant on them, with the block values of −S on ℝ^m at x's block values. Proof: the s-th place of S·v_j is the (s − 1)-th of v_j, ω^(−j(s−1)) = ω^j·ω^(−js); π + 2π·(n − 1)/(2n) = 2π − π/n and π + 2π·(n + 1)/(2n) = 2π + π/n; S^k moves a place k places on, a block one block on, and a block's sum with it, and (−1)^k = −1 for odd k.
- T97 For z in ℂ, (1 + z/n)ⁿ → exp(z) as n → ∞. At z = iπ, (1 + iπ/n)ⁿ → −1 (T63). Proof outline: (1 + z/n)ⁿ = Σ over k = 0 to n of C(n, k)·zᵏ/nᵏ, with C(n, k)/nᵏ = (1/k!)·(1 − 1/n)·(1 − 2/n)⋯(1 − (k − 1)/n), between 0 and 1/k! and tending to 1/k! for each k; the terms are bounded by |z|ᵏ/k!, whose sum converges (T41), so the sum tends term by term to Σ zᵏ/k! = exp(z) (D37).
- T98 For a linear map A with A² = −1: A^(2k) = (−1)^k and A^(2k+1) = (−1)^k·A for all k in ℕ. With A = i in ℂ: i^k is ±i at odd k and ±1 at even k, and e^(iπk/2) = i^k. For a map T with T^(2p) = −1, A := T^p has A² = −1: p applications of T are a square root of the −1 of 2p. Proof: induction on k by T7, A^(2k+2) = A^(2k)·A² = −A^(2k), and A^(2k+1) = A^(2k)·A; e^(iπ/2) = i (T57) and e^(iπk/2) = (e^(iπ/2))^k (T43).
- T99 Let E: ℝ³ → ℝ⁶, E(a) := (a1, −a1, a2, −a2, a3, −a3), and S₆ and S₃ the cyclic shifts of T95. Then S₆²·E = E·S₃, so (−S₆)^(2k)·E = E·S₃^k for all k; and −S₆·E(a) = (a3, −a1, a1, −a2, a2, −a3), whose places 2 and 3, 4 and 5, and 6 and 1 are the pairs (−a1, a1), (−a2, a2) and (−a3, a3): pairs of E's form, read from the even places. Proof: S₆² moves a place two places on and a pair one pair on; (−1)^(2k) = 1; −S₆·E(a) is computed place by place.
- T100 For n ≥ 1 and ε in {1, −1}, let E_ε: ℝⁿ → ℝ²ⁿ, E_ε(a) := (a1, ε·a1, a2, ε·a2, …, an, ε·an), and S₂ₙ and Sₙ the cyclic shifts of T95. Then S₂ₙ²·E_ε = E_ε·Sₙ, so (−S₂ₙ)^(2k)·E_ε = E_ε·Sₙ^k for all k; −S₂ₙ·E_ε(a) is pairs of E_ε's form at the places 2 and 3, 4 and 5, …, 2n and 1, their firsts −a1, −a2, …, −an; and the sum of a pair is (1 + ε)·as: 0 at all pairs and all a exactly when ε = −1. E_(−1) at n = 3 is T99's E, and E_ε∘E_ε: ℝⁿ → ℝ⁴ⁿ carries Sₙ as S₄ₙ⁴. Proof: as T99's, place by place, with ε for −1; 1 + ε = 0 exactly at ε = −1; S₄ₙ⁴·E_ε∘E_ε = E_ε·S₂ₙ²·E_ε = E_ε∘E_ε·Sₙ.
- T101 Let A be a linear map of a real vector space V with A² = −1, and x ≠ 0 in V. Then x and Ax are independent, A takes x to Ax and Ax to −x, and on their span A is multiplication by i on ℂ, with x for 1 and Ax for i. For an invertible M, M⁻¹·A·M squares to −1 too; with M the conjugation c(z) := z̄ of ℂ, c∘(i·)∘c = (−i)·. Proof: A(Ax) = A²x = −x; if Ax = λx with λ real, then −x = A²x = λ²x and λ² = −1, which no real λ has (T17); (M⁻¹·A·M)² = M⁻¹·A²·M = −1; c(i·c(z)) = conj(i)·z = −i·z (T37).
- T102 For n ≥ 2, ω := e^(2πi/n) and T96's v_j, j = 0 to n − 1: the v_j are orthogonal, ⟨v_j, v_l⟩ = n at j = l and 0 otherwise, so all x in ℂⁿ are x = Σ_j c_j·v_j with c_j := ⟨x, v_j⟩/n; and for all k in ℕ, (−S)^k·x = Σ_j e^(ikθ_j)·c_j·v_j with θ_j := π + 2πj/n. For real x the parts j and n − j are conjugate, and (−S)^k·x is a sum of cos(kθ_j) and sin(kθ_j) times real vectors: the exponential at each θ_j, its two parts. The θ_j mod 2π are n points on the circle, consecutive ones 2π/n apart, and all t in ℝ are within π/n of one of them. Proof: ⟨v_j, v_l⟩ = Σ_s ω^((l − j)s), a geometric sum, n at l = j and (ω^((l − j)n) − 1)/(ω^(l − j) − 1) = 0 otherwise; −S·v_j = −ω^j·v_j = e^(iθ_j)·v_j by T96, T63 and T43; (−S)^k·x = Σ_j c_j·(e^(iθ_j))^k·v_j by linearity; e^(ikθ_j) = cos(kθ_j) + i·sin(kθ_j) (T57); θ_(j+1) − θ_j = 2π/n.
- T103 For n ≥ 2, T102's θ_j and v_j, and u_j := Re v_j and w_j := Im v_j in ℝⁿ: −S·u_j = cos θ_j·u_j − sin θ_j·w_j and −S·w_j = sin θ_j·u_j + cos θ_j·w_j. Where θ_j is no multiple of π, that is j ≠ 0 and 2j ≠ n, u_j and w_j are independent and on their plane −S is a turn by θ_j; where it is one, w_j = 0 and −S·u_j = cos θ_j·u_j, −u_j at j = 0 and u_j at 2j = n. Where 4 divides n, cos θ_j = 0 at j = n/4 and j = 3n/4: at j = n/4, θ_j = 3π/2 and −S takes u_j to w_j and w_j to −u_j; at j = 3n/4, θ_j ≡ π/2 and −S takes u_j to −w_j and w_j to u_j; on that plane (−S)² = −1, a square root of −1 as in T101, and for α, β in {1, −1} the coordinates of −S·(α·u_j + β·w_j) are (−β, α) at j = n/4 and (β, −α) at j = 3n/4: one of the two signs changed at each application, and the pair (α, β) again at the fourth. Proof: −S is real, so −S·u_j + i·(−S·w_j) = −S·v_j = e^(iθ_j)·v_j = (cos θ_j + i·sin θ_j)·(u_j + i·w_j) (T102, T57), and the real and imaginary parts are compared. v_(n−j) is the conjugate of v_j, and for j ≠ n − j modulo n the two are orthogonal (T102), so u_j = (v_j + v_(n−j))/2 and w_j = (v_j − v_(n−j))/(2i) are independent; θ_j is a multiple of π exactly when 2j/n is an integer; of (−β, α) and (α, β) the first places differ exactly when α = β and the second exactly when α ≠ β, so one place differs, and likewise for (β, −α); four quarter turns are a whole turn, (−S)⁴ = 1 on the plane.
- T104 For n, k ≥ 1, let F_k: ℝⁿ → ℝ^(kn), F_k(a) := (a1, −a1, a1, …, (−1)^(k−1)·a1, a2, …, (−1)^(k−1)·an), a's places each as k places of alternating signs, and S_(kn) and Sₙ the cyclic shifts of T95. Then S_(kn)^k·F_k = F_k·Sₙ; −S_(kn)·F_k(a) is groups of F_k's form at the places 2 to k + 1, k + 2 to 2k + 1, …, and kn with 1 to k − 1, their firsts −a1, …, −an; and (−S_(kn))^(kj)·F_k = (−1)^((k+1)j)·F_k·(−Sₙ)^j for all j: at k odd, kj applications of −S_(kn) are j applications of −Sₙ carried as they are, and at k even they are carried and inverted at j odd. F_2 is T100's E_(−1), and at n = 3 T99's E. Proof: S_(kn)^k moves a place k places on and a group one group on, so S_(kn)^k·F_k = F_k·Sₙ. −S_(kn)·F_k(a) is computed place by place: the group at the places k(s − 1) + 2 to ks + 1, read modulo kn, is −(a_s, −a_s, …, (−1)^(k−1)·a_s) = (−a_s, a_s, …), of F_k's form with first −a_s. (−S_(kn))^k = (−1)^k·S_(kn)^k, so (−S_(kn))^(kj)·F_k = (−1)^(kj)·F_k·Sₙ^j; Sₙ^j = (−1)^j·(−Sₙ)^j and F_k is linear, so F_k·Sₙ^j = (−1)^j·F_k·(−Sₙ)^j; and (−1)^(kj + j) = (−1)^((k+1)j).
