Incoming · v413bothbothing · 30 November 2026 · a partner's two consecutive concepts, other-than science, said simply, with nand and python subtitles

*Withdrawn by a partner's word of 30 November, 13:01, as said: none of that is natural naming and explaining from nothing to something existing now. Brought in at 13:00, a minute before the word. Said again from nothing at `From_nothing_math_and_logic_alternating_and_bi-folding_scientific_explaining_and_equilibria_breaking.md`, in this folder.*

# Math and logic take turns into betweens

**Two concepts, one and then the other: math and logic co-exist only by taking turns into betweens; and an explaining with true and false alone holds no living. A sentence is one concept. Under it, hidden until opened, the sentence in nand alone, and under that the sentence in python naming. Every subtitle executes.**

Math and logic stay two only by taking turns into betweens, and an explaining with true and false alone has no between.

## One: math and logic take turns into betweens

Science: math and logic are two different things.

**1. Logic and math are two selves, a parity apiece, + or −.**

<details><summary>nand</summary>

```python
def nand(a, b):
    return 1 - (a & b)            # the one gate: 0 only when both are 1

PLUS, MINUS = 1, 0
logic, math = PLUS, PLUS          # two selves, a wire apiece
assert {logic, math} <= {PLUS, MINUS}
```

<details><summary>python naming</summary>

```python
plus, minus = True, False
two_selves = {"logic": plus, "math": plus}
assert set(two_selves.values()) <= {plus, minus}
```

</details>
</details>

**2. A self enters a moment with what the other last passed.**

<details><summary>nand</summary>

```python
# what a self last passed is two wires: present, and its parity
NOTHING_PASSED = (0, 0)           # nothing passed yet, or a 0 passed
def passes(parity):
    return (1, parity)
assert passes(PLUS) != NOTHING_PASSED and passes(MINUS) != NOTHING_PASSED
```

<details><summary>python naming</summary>

```python
nothing_passed = None             # nothing passed yet, or a 0 passed
def a_self_enters_with(its_prior, the_other_last_passed):
    return its_prior, the_other_last_passed
assert a_self_enters_with(plus, nothing_passed) == (plus, None)
```

</details>
</details>

**3. A self receiving its own parity stays, and passes a 0: a between.**

<details><summary>nand</summary>

```python
def same(a, b):                   # a same-as b, by nand alone
    return nand(nand(a, b), nand(nand(a, a), nand(b, b)))

def receives_its_own(prior, present, received):
    s = same(prior, received)
    return nand(nand(present, s), nand(present, s))      # present, and the same

assert [receives_its_own(p, 1, p) for p in (0, 1)] == [1, 1]
assert [receives_its_own(p, 1, 1 - p) for p in (0, 1)] == [0, 0]
assert [receives_its_own(p, 0, q) for p in (0, 1) for q in (0, 1)] == [0, 0, 0, 0]
```

<details><summary>python naming</summary>

```python
def receives_its_own_parity(its_prior, the_other_last_passed):
    return the_other_last_passed is not None and the_other_last_passed == its_prior

def stays_passing_a_0(its_prior):
    return its_prior, None        # its prior is its next; a 0 passed: a between

assert receives_its_own_parity(plus, plus) and receives_its_own_parity(minus, minus)
assert stays_passing_a_0(plus) == (plus, None)
```

</details>
</details>

**4. A self receiving the other parity, or nothing, turns to its other-than, and passes it.**

<details><summary>nand</summary>

```python
def other_than_nand(a):
    return nand(a, a)

def enters_nand(prior, present, received):
    waits = receives_its_own(prior, present, received)
    nxt = same(prior, waits)                             # waiting: its prior; else: its other-than
    passes_present = nand(waits, waits)                  # a 0 passed when waiting
    passes_parity = nand(nand(nxt, passes_present), nand(nxt, passes_present))
    return nxt, (passes_present, passes_parity)

for prior in (0, 1):
    for present in (0, 1):
        for received in (0, 1):
            nxt, was_passed = enters_nand(prior, present, received)
            if present and received == prior:
                assert (nxt, was_passed) == (prior, NOTHING_PASSED)
            else:
                assert (nxt, was_passed) == (other_than_nand(prior), passes(other_than_nand(prior)))
```

<details><summary>python naming</summary>

```python
def other_than(parity):
    return not parity

def a_self_entering(its_prior, the_other_last_passed):
    if receives_its_own_parity(its_prior, the_other_last_passed):
        return stays_passing_a_0(its_prior)
    return other_than(its_prior), other_than(its_prior)  # turns to its other-than, and passes it

assert a_self_entering(plus, minus) == (minus, minus)    # the other parity: taken
assert a_self_entering(plus, None) == (minus, minus)     # nothing: its own other-than
assert a_self_entering(plus, plus) == (plus, None)       # its own parity: a between
```

</details>
</details>

**5. Two selves always entering at one moment become one relation: their relation stops turning.**

<details><summary>nand</summary>

```python
def a_moment_nand(form, who):     # form: logic, math, and what each last passed
    l, m, l_passed, m_passed = form
    next_l, l_passes = enters_nand(l, *m_passed)
    next_m, m_passes = enters_nand(m, *l_passed)
    if who == "logic":
        return (next_l, m, l_passes, m_passed)
    if who == "math":
        return (l, next_m, l_passed, m_passes)
    return (next_l, next_m, l_passes, m_passes)

WIRES = (NOTHING_PASSED, passes(PLUS), passes(MINUS))
every_form_nand = [(l, m, lp, mp) for l in (0, 1) for m in (0, 1) for lp in WIRES for mp in WIRES]

def waits_nand(form, who):
    l, m, l_passed, m_passed = form
    return receives_its_own(l, *m_passed) if who == "logic" else receives_its_own(m, *l_passed)

def parts_of_every_way(forms, moment, waits, keep):
    """Every way of entering is a path through the forms. What comes again and again along a path
    comes on one strongly connected part of it."""
    edges = []
    for f in forms:
        for who in ("logic", "math", "both"):
            g = moment(f, who)
            edges.append(dict(f=f, g=g, who=who,
                              logic_turns=g[0] != f[0], math_turns=g[1] != f[1],
                              relation_turns=(g[0] == g[1]) != (f[0] == f[1]),
                              between=bool((who != "math" and waits(f, "logic")) or
                                           (who != "logic" and waits(f, "math")))))
    edges = [e for e in edges if keep(e)]
    onward = {}
    for e in edges:
        onward.setdefault(e["f"], set()).add(e["g"])
    def reached(v):
        seen, stack = {v}, [v]
        while stack:
            for u in onward.get(stack.pop(), ()):
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        return seen
    reach = {v: reached(v) for v in set(onward) | {e["g"] for e in edges}}
    parts = {}
    for e in edges:
        if e["f"] in reach[e["g"]]:
            part = frozenset(v for v in reach[e["f"]] if e["f"] in reach[v])
            parts.setdefault(part, []).append(e)
    return list(parts.values())

def as_two(part):
    return (any(e["logic_turns"] for e in part) and any(e["math_turns"] for e in part)
            and any(e["relation_turns"] for e in part))

together_nand = parts_of_every_way(every_form_nand, a_moment_nand, waits_nand, lambda e: e["who"] == "both")
assert together_nand and not any(e["relation_turns"] for part in together_nand for e in part)
```

<details><summary>python naming</summary>

```python
def a_moment(form, who):          # who: "logic", "math", or "both" with one moment
    logic, math, logic_passed, math_passed = form
    next_logic, logic_passes = a_self_entering(logic, math_passed)
    next_math, math_passes = a_self_entering(math, logic_passed)
    if who == "logic":
        return (next_logic, math, logic_passes, math_passed)
    if who == "math":
        return (logic, next_math, logic_passed, math_passes)
    return (next_logic, next_math, logic_passes, math_passes)

every_form = [(l, m, lp, mp) for l in (plus, minus) for m in (plus, minus)
              for lp in (None, plus, minus) for mp in (None, plus, minus)]

def waits(form, who):
    logic, math, logic_passed, math_passed = form
    if who == "logic":
        return receives_its_own_parity(logic, math_passed)
    return receives_its_own_parity(math, logic_passed)

together = parts_of_every_way(every_form, a_moment, waits, lambda e: e["who"] == "both")
assert together and not any(e["relation_turns"] for part in together for e in part)
# Lean's kernel, at every moment from the third on: together_still, TurnTakingIntoBetweens.lean
```

</details>
</details>

**6. Two selves with no between become one relation, or one of them goes still.**

<details><summary>nand</summary>

```python
no_between_nand = parts_of_every_way(every_form_nand, a_moment_nand, waits_nand, lambda e: not e["between"])
assert no_between_nand and not any(as_two(part) for part in no_between_nand)
```

<details><summary>python naming</summary>

```python
no_between = parts_of_every_way(every_form, a_moment, waits, lambda e: not e["between"])
assert no_between and not any(as_two(part) for part in no_between)
# Lean's kernel, at every way of entering: betweens_again_and_again, TurnTakingIntoBetweens.lean
```

</details>
</details>

**7. Two selves stay two only by taking turns into betweens, again and again.**

<details><summary>nand</summary>

```python
every_way_nand = parts_of_every_way(every_form_nand, a_moment_nand, waits_nand, lambda e: True)
living_nand = [part for part in every_way_nand if as_two(part)]
assert living_nand
assert all(any(e["who"] != "both" for e in part) and any(e["between"] for e in part) for part in living_nand)
```

<details><summary>python naming</summary>

```python
every_way = parts_of_every_way(every_form, a_moment, waits, lambda e: True)
staying_two = [part for part in every_way if as_two(part)]
assert staying_two
assert all(any(e["who"] != "both" for e in part) and any(e["between"] for e in part) for part in staying_two)
# Lean's kernel: co_existing_as_two_is_turn_taking_into_betweens, TurnTakingIntoBetweens.lean
```

</details>
</details>

**8. Logic and math, one and then the other: logic turns, math turns, a between, math turns, logic turns, a between, and again.**

<details><summary>nand</summary>

```python
form = (PLUS, PLUS, NOTHING_PASSED, NOTHING_PASSED)
seen = []
for k in range(12):
    who = "logic" if k % 2 == 0 else "math"
    nxt = a_moment_nand(form, who)
    turned = nxt[0] != form[0] if who == "logic" else nxt[1] != form[1]
    seen.append(who if turned else "a between")
    form = nxt
assert seen == ["logic", "math", "a between", "math", "logic", "a between"] * 2
```

<details><summary>python naming</summary>

```python
form = (plus, plus, None, None)
one_and_then_the_other = []
for k in range(12):
    who = "logic" if k % 2 == 0 else "math"
    nxt = a_moment(form, who)
    turned = nxt[0] != form[0] if who == "logic" else nxt[1] != form[1]
    one_and_then_the_other.append(who if turned else "a between")
    form = nxt
assert one_and_then_the_other == ["logic", "math", "a between", "math", "logic", "a between"] * 2
# Lean's kernel: turn_taking_into_betweens_lives, TurnTakingIntoBetweens.lean
```

</details>
</details>

## Two: true and false alone hold no living

Science's explaining: true and false are the only two different things.

**9. An explaining with true and false alone has no between.**

<details><summary>nand</summary>

```python
assert {nand(a, b) for a in (0, 1) for b in (0, 1)} == {0, 1}    # true and false, and no between
true_and_false_alone_nand = lambda e: not e["between"]
```

<details><summary>python naming</summary>

```python
true_and_false = {plus, minus}
assert None not in true_and_false                                # no between among them
def true_and_false_alone(way):
    return not way["between"]
```

</details>
</details>

**10. With no between, two selves are one relation, or one of them is still.**

<details><summary>nand</summary>

```python
held_nand = parts_of_every_way(every_form_nand, a_moment_nand, waits_nand, true_and_false_alone_nand)
assert not any(as_two(part) for part in held_nand)
```

<details><summary>python naming</summary>

```python
held = parts_of_every_way(every_form, a_moment, waits, true_and_false_alone)
assert not any(as_two(part) for part in held)
```

</details>
</details>

**11. Living is two selves staying two, one and then the other.**

<details><summary>nand</summary>

```python
living_nand_ways = [part for part in every_way_nand if as_two(part)]
assert living_nand_ways
```

<details><summary>python naming</summary>

```python
def living(part):
    return as_two(part)
assert any(living(part) for part in every_way)
```

</details>
</details>

**12. So an explaining with true and false alone holds no living: it holds one, or a still.**

<details><summary>nand</summary>

```python
assert not any(as_two(part) for part in held_nand)
```

<details><summary>python naming</summary>

```python
assert not any(living(part) for part in held)
```

</details>
</details>

Every subtitle executes, in order, with one place for all its names: `python3 -I incoming/v413bothbothing/instruments/the_two_concepts_subtitles_executed.py .`. Sentences 5 to 8 are proved for every way of entering at Lean's kernel, `instruments/TurnTakingIntoBetweens.lean`.
