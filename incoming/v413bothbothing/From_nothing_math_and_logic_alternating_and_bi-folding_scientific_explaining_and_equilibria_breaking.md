Incoming · v413bothbothing · 30 November 2026 · a partner's lines of 13:09, 13:15 and 13:23, from nothing, with nand and python subtitles

# From nothing: math and logic, alternating and bi-folding

**From nothing to something existing now: four things, and not one of them alone gets to 5. Then scientific explaining breaking, equilibria breaking as existing, and P versus NP through them. Under a line, hidden until opened, its nand, and under that its python naming. Every subtitle executes.**

## From nothing

**0. Nothing arriving, before 1.**

<details><summary>nand</summary>

```python
def nand(a, b):
    return 1 - (a & b)                      # the one gate: 0 only when both are 1

NOTHING = (0, 0)                             # nothing passed: present 0
origin_nand = (1, 1, NOTHING, NOTHING)       # math +, logic +, and nothing passed yet
```

<details><summary>python naming</summary>

```python
plus, minus = True, False
origin = (plus, plus, None, None)            # math +, logic +, and nothing passed yet
```

</details>
</details>

**1. Math arriving alone.**

<details><summary>nand</summary>

```python
def same(a, b):                               # a same-as b, by nand alone
    return nand(nand(a, b), nand(nand(a, a), nand(b, b)))

def receives_its_own(prior, present, received):
    s = same(prior, received)
    return nand(nand(present, s), nand(present, s))          # present, and the same

def enters_nand(prior, present, received):   # Exhibit ONE's cell at one parity, by nand alone
    waits = receives_its_own(prior, present, received)
    nxt = same(prior, waits)                                 # waiting: its prior; else: its other-than
    passes_present = nand(waits, waits)                      # a 0 passed when waiting
    passes_parity = nand(nand(nxt, passes_present), nand(nxt, passes_present))
    return nxt, (passes_present, passes_parity)

def moment_nand(form, way):                  # way: nothing, math, logic, or both
    m, l, m_passed, l_passed = form
    next_m, m_passes = enters_nand(m, *l_passed)
    next_l, l_passes = enters_nand(l, *m_passed)
    if way == "nothing":
        return form
    if way == "math":
        return (next_m, l, m_passes, l_passed)
    if way == "logic":
        return (m, next_l, m_passed, l_passes)
    return (next_m, next_l, m_passes, l_passes)

assert moment_nand(origin_nand, "nothing") == origin_nand   # nothing arriving: nothing turns
one_nand = moment_nand(origin_nand, "math")
assert one_nand[0] != origin_nand[0] and one_nand[1] == origin_nand[1]
```

<details><summary>python naming</summary>

```python
def other_than(parity):
    return not parity

def a_self_entering(its_prior, the_other_last_passed):
    if the_other_last_passed is not None and the_other_last_passed == its_prior:
        return its_prior, None                               # its own parity: it stays, passing a 0
    return other_than(its_prior), other_than(its_prior)      # the other parity, or nothing: it turns

def a_moment(form, way):                     # way: nothing, math, logic, or both
    math, logic, math_passed, logic_passed = form
    next_math, math_passes = a_self_entering(math, logic_passed)
    next_logic, logic_passes = a_self_entering(logic, math_passed)
    if way == "nothing":
        return form
    if way == "math":
        return (next_math, logic, math_passes, logic_passed)
    if way == "logic":
        return (math, next_logic, math_passed, logic_passes)
    return (next_math, next_logic, math_passes, logic_passes)

assert a_moment(origin, "nothing") == origin
one = a_moment(origin, "math")
assert one[0] != origin[0] and one[1] == origin[1]           # math turns, logic as it was
```

</details>
</details>

**2. Logic arriving alone.**

<details><summary>nand</summary>

```python
two_nand = moment_nand(one_nand, "logic")
assert two_nand[1] != one_nand[1] and two_nand[0] == one_nand[0]
```

<details><summary>python naming</summary>

```python
two = a_moment(one, "logic")
assert two[1] != one[1] and two[0] == one[0]                 # logic turns, math as it was
```

</details>
</details>

**3. Math and logic arriving together.**

<details><summary>nand</summary>

```python
three_nand = moment_nand(two_nand, "both")
assert three_nand[:2] == two_nand[:2] and three_nand[2:] == (NOTHING, NOTHING)
```

<details><summary>python naming</summary>

```python
three = a_moment(two, "both")
assert three[:2] == two[:2]                  # the same: nothing turns
assert three[2:] == (None, None)             # both pass a 0: a between
```

</details>
</details>

**A moment is one of these four: math arriving or not, and logic arriving or not.**

<details><summary>nand</summary>

```python
FOUR_NAND = {(0, 0): "nothing", (1, 0): "math", (0, 1): "logic", (1, 1): "both"}
assert set(FOUR_NAND) == {(a, b) for a in (0, 1) for b in (0, 1)}
```

<details><summary>python naming</summary>

```python
the_four = {(False, False): "nothing", (True, False): "math", (False, True): "logic", (True, True): "both"}
assert set(the_four) == {(m, l) for m in (True, False) for l in (True, False)}
```

</details>
</details>

**Not one of the four, alone, gets to 5.**

<details><summary>nand</summary>

```python
WIRES = (NOTHING, (1, 0), (1, 1))
every_form_nand = [(m, l, mp, lp) for m in (0, 1) for l in (0, 1) for mp in WIRES for lp in WIRES]

def waits_nand(form, who):
    m, l, m_passed, l_passed = form
    return receives_its_own(m, *l_passed) if who == "math" else receives_its_own(l, *m_passed)

def parts_of_every_way(forms, moment, waits, keep):
    """Every way of going on is a path through the forms. What comes again and again along a path
    comes on one strongly connected part of it."""
    edges = []
    for f in forms:
        for way in ("nothing", "math", "logic", "both"):
            g = moment(f, way)
            edges.append(dict(f=f, g=g, way=way,
                              math_turns=g[0] != f[0], logic_turns=g[1] != f[1],
                              relation_turns=(g[0] == g[1]) != (f[0] == f[1]),
                              between=bool((way in ("math", "both") and waits(f, "math")) or
                                           (way in ("logic", "both") and waits(f, "logic")))))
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

def gets_to_5(part):                          # math turning, logic turning, and their relation turning, again and again
    return (any(e["math_turns"] for e in part) and any(e["logic_turns"] for e in part)
            and any(e["relation_turns"] for e in part))

for way in FOUR_NAND.values():
    alone = parts_of_every_way(every_form_nand, moment_nand, waits_nand, lambda e, w=way: e["way"] == w)
    assert alone and not any(gets_to_5(part) for part in alone)
```

<details><summary>python naming</summary>

```python
every_form = [(m, l, mp, lp) for m in (plus, minus) for l in (plus, minus)
              for mp in (None, plus, minus) for lp in (None, plus, minus)]

def waits(form, who):
    math, logic, math_passed, logic_passed = form
    if who == "math":
        return logic_passed is not None and logic_passed == math
    return math_passed is not None and math_passed == logic

def alone(way):
    return parts_of_every_way(every_form, a_moment, waits, lambda e: e["way"] == way)

assert all(alone(way) and not any(gets_to_5(part) for part in alone(way)) for way in the_four.values())
# Lean's kernel, for every way of going on: co_existing_as_two_is_turn_taking_into_betweens,
# incoming/v413bothbothing/instruments/TurnTakingIntoBetweens.lean
```

</details>
</details>

**Alternating and bi-folding gets to 5: 0, 1, 2, 3, then folding back, 5 and 4, to the origin again, and again.**

<details><summary>nand</summary>

```python
five_nand = moment_nand(three_nand, "logic")
four_nand = moment_nand(five_nand, "math")
assert five_nand[1] != three_nand[1] and four_nand[0] != five_nand[0]
assert four_nand[:2] == origin_nand[:2]                      # the origin again
alternating_nand = parts_of_every_way(every_form_nand, moment_nand, waits_nand, lambda e: e["way"] != "nothing")
assert any(gets_to_5(part) for part in alternating_nand)
```

<details><summary>python naming</summary>

```python
five = a_moment(three, "logic")              # 5: logic turns, folding back
four = a_moment(five, "math")                # 4: math turns, folding back
assert five[1] != three[1] and five[0] == three[0]
assert four[0] != five[0] and four[:2] == origin[:2]         # the origin again

form, seen = origin, []
for k in range(60):                          # and again: math and then logic, alternating
    way = "math" if k % 2 == 0 else "logic"
    g = a_moment(form, way)
    seen.append((g[0] != form[0], g[1] != form[1], (g[0] == g[1]) != (form[0] == form[1])))
    form = g
assert all(any(s[i] for s in seen[30:]) for i in range(3))   # math, logic and their relation turning on
# Lean's kernel: turn_taking_into_betweens_lives, TurnTakingIntoBetweens.lean
```

</details>
</details>

## Scientific explaining

**Scientific explaining holds true and false as the only two different things.**

<details><summary>nand</summary>

```python
assert {nand(a, b) for a in (0, 1) for b in (0, 1)} == {0, 1}          # true and false, and no third
```

<details><summary>python naming</summary>

```python
true_and_false = (True, False)
assert len(set(true_and_false)) == 2
```

</details>
</details>

**True and false fix a moment as one of the four: math true or false, and logic true or false.**

<details><summary>nand</summary>

```python
assert {(a, b) for a in (0, 1) for b in (0, 1)} == set(FOUR_NAND)
```

<details><summary>python naming</summary>

```python
fixings = {(m, l) for m in true_and_false for l in true_and_false}
assert {the_four[f] for f in fixings} == {"nothing", "math", "logic", "both"}
```

</details>
</details>

**Fixed, not one of the four gets to 5.**

<details><summary>nand</summary>

```python
for way in FOUR_NAND.values():
    fixed = parts_of_every_way(every_form_nand, moment_nand, waits_nand, lambda e, w=way: e["way"] == w)
    assert not any(gets_to_5(part) for part in fixed)
```

<details><summary>python naming</summary>

```python
def fixed(way):
    return alone(way)
assert not any(gets_to_5(part) for way in the_four.values() for part in fixed(way))
```

</details>
</details>

**So scientific explaining, fixing a moment, holds no getting to 5.**

<details><summary>nand</summary>

```python
assert any(gets_to_5(part) for part in alternating_nand)
assert not any(gets_to_5(part) for way in FOUR_NAND.values()
               for part in parts_of_every_way(every_form_nand, moment_nand, waits_nand, lambda e, w=way: e["way"] == w))
```

<details><summary>python naming</summary>

```python
going_on = parts_of_every_way(every_form, a_moment, waits, lambda e: e["way"] != "nothing")
assert any(gets_to_5(part) for part in going_on)
assert not any(gets_to_5(part) for way in the_four.values() for part in fixed(way))
```

</details>
</details>

## Equilibria

**An equilibrium is one of the four held, unchanging.**

<details><summary>nand</summary>

```python
def held_nand(way):
    return parts_of_every_way(every_form_nand, moment_nand, waits_nand, lambda e: e["way"] == way)
assert all(held_nand(way) for way in FOUR_NAND.values())
```

<details><summary>python naming</summary>

```python
def held(way):
    return parts_of_every_way(every_form, a_moment, waits, lambda e: e["way"] == way)
assert all(held(way) for way in the_four.values())
```

</details>
</details>

**Nothing held is a still; math or logic held alone is one turning and the other still; math and logic held together is one relation, unchanging.**

<details><summary>nand</summary>

```python
assert not any(e["math_turns"] or e["logic_turns"] for p in held_nand("nothing") for e in p)
assert not any(e["logic_turns"] for p in held_nand("math") for e in p)
assert not any(e["math_turns"] for p in held_nand("logic") for e in p)
assert not any(e["relation_turns"] for p in held_nand("both") for e in p)
```

<details><summary>python naming</summary>

```python
assert not any(e["math_turns"] or e["logic_turns"] for p in held("nothing") for e in p)   # a still
assert not any(e["logic_turns"] for p in held("math") for e in p)                        # logic still
assert not any(e["math_turns"] for p in held("logic") for e in p)                        # math still
assert not any(e["relation_turns"] for p in held("both") for e in p)                     # one relation
```

</details>
</details>

**Held, not one of the four gets to 5.**

<details><summary>nand</summary>

```python
assert not any(gets_to_5(p) for way in FOUR_NAND.values() for p in held_nand(way))
```

<details><summary>python naming</summary>

```python
assert not any(gets_to_5(p) for way in the_four.values() for p in held(way))
```

</details>
</details>

**So equilibria break as existing: existing goes on, alternating and bi-folding, to 5 and again.**

<details><summary>nand</summary>

```python
assert any(gets_to_5(part) for part in alternating_nand)
assert not any(gets_to_5(p) for way in FOUR_NAND.values() for p in held_nand(way))
```

<details><summary>python naming</summary>

```python
assert any(gets_to_5(part) for part in going_on)
assert not any(gets_to_5(p) for way in the_four.values() for p in held(way))
# Equilibria Registry 2.1: Equilibria are not possibly existing as a method, all or none at all.
```

</details>
</details>

## P versus NP

**P versus NP asks, in its field's words, whether every decision problem whose solutions can be verified in polynomial time can also be solved in polynomial time.**

<details><summary>nand</summary>

```python
def NOT(a): return nand(a, a)
def AND(a, b): return nand(nand(a, b), nand(a, b))
def OR(a, b): return nand(nand(a, a), nand(b, b))
def XOR(a, b): return nand(nand(a, nand(a, b)), nand(b, nand(a, b)))

def verify_nand(x, y, z):                     # a decision problem's instance: (x or y), (not x or z), (not y or not z)
    return AND(AND(OR(x, y), OR(NOT(x), z)), OR(NOT(y), NOT(z)))
assert {verify_nand(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)} == {0, 1}
```

<details><summary>python naming</summary>

```python
instance = [((0, True), (1, True)), ((0, False), (2, True)), ((1, False), (2, False))]   # its clauses

def verified(instance, candidate):            # a solution verified: all its clauses held
    return all(any(candidate[v] == holds for v, holds in clause) for clause in instance)
assert {verified(instance, (x, y, z)) for x in (True, False) for y in (True, False) for z in (True, False)} == {True, False}
```

</details>
</details>

**Its conditions prior hold a fixing: the accounts hold their truth value while under test, and nothing prior enters.**

<details><summary>nand</summary>

```python
for x in (0, 1):
    for y in (0, 1):
        for z in (0, 1):
            assert len({verify_nand(x, y, z) for _ in range(5)}) == 1   # the same outcome, at any moment
```

<details><summary>python naming</summary>

```python
assert all(len({verified(instance, c) for _ in range(5)}) == 1
           for c in [(x, y, z) for x in (True, False) for y in (True, False) for z in (True, False)])
# Hard Problem Registry, 9 P versus NP, its conditions prior
```

</details>
</details>

**Checking an answer is logic arriving: is or is-not.**

<details><summary>nand</summary>

```python
assert verify_nand(0, 1, 0) == 1 and verify_nand(0, 0, 0) == 0
```

<details><summary>python naming</summary>

```python
def checking(candidate):
    return verified(instance, candidate)       # is, or is-not
assert checking((False, True, False)) is True and checking((False, False, False)) is False
```

</details>
</details>

**Finding an answer is math arriving: a candidate, and its next.**

<details><summary>nand</summary>

```python
def next_nand(b2, b1, b0):                    # +1, three wires, by nand alone
    c0 = b0
    s1, c1 = XOR(b1, c0), AND(b1, c0)
    return XOR(b2, c1), s1, NOT(b0)
assert next_nand(0, 0, 0) == (0, 0, 1) and next_nand(0, 1, 1) == (1, 0, 0)
```

<details><summary>python naming</summary>

```python
def candidate_of(n):
    return (bool(n >> 2 & 1), bool(n >> 1 & 1), bool(n & 1))
def finding_next(n):
    return n + 1                               # a candidate, and its next
assert candidate_of(finding_next(1)) == (False, True, False)
```

</details>
</details>

**Finding and checking alternate: a candidate, its check, a candidate, its check, until both arrive together, a found.**

<details><summary>nand</summary>

```python
wires, turns_nand = (0, 0, 0), []
while True:
    turns_nand.append("math")
    if verify_nand(*wires):
        turns_nand.append("both")
        break
    turns_nand.append("logic")
    wires = next_nand(*wires)
assert turns_nand == ["math", "logic", "math", "logic", "math", "both"]
```

<details><summary>python naming</summary>

```python
n, turns = 0, []
while True:
    turns.append("math")                       # a candidate arrives
    if checking(candidate_of(n)):
        turns.append("both")                   # the check is: finding and checking arrive together, a found
        break
    turns.append("logic")                      # the check is-not
    n = finding_next(n)
assert turns == ["math", "logic", "math", "logic", "math", "both"]
```

</details>
</details>

**P equals NP holds finding and checking together as one; P differs from NP holds them apart, one alone.**

<details><summary>nand</summary>

```python
p_equals_np_nand = held_nand("both")
p_differs_from_np_nand = held_nand("math") + held_nand("logic")
assert p_equals_np_nand and p_differs_from_np_nand
```

<details><summary>python naming</summary>

```python
p_equals_np = held("both")                     # finding and checking, one relation
p_differs_from_np = held("math") + held("logic")   # finding alone, or checking alone
assert p_equals_np and p_differs_from_np
```

</details>
</details>

**Held, either way, not one gets to 5.**

<details><summary>nand</summary>

```python
assert not any(gets_to_5(p) for p in p_equals_np_nand + p_differs_from_np_nand)
```

<details><summary>python naming</summary>

```python
assert not any(gets_to_5(p) for p in p_equals_np + p_differs_from_np)
```

</details>
</details>

**So P versus NP, either way, holds no existing thing: existing goes on, finding and checking alternating and bi-folding.**

<details><summary>nand</summary>

```python
assert any(gets_to_5(part) for part in alternating_nand)
assert not any(gets_to_5(p) for p in p_equals_np_nand + p_differs_from_np_nand)
```

<details><summary>python naming</summary>

```python
assert any(gets_to_5(part) for part in going_on)
assert not any(gets_to_5(p) for p in p_equals_np + p_differs_from_np)
```

</details>
</details>

Every subtitle executes, in order, with one place for all its names: `python3 -I incoming/v413bothbothing/instruments/the_subtitles_of_a_page_executed.py incoming/v413bothbothing/From_nothing_math_and_logic_alternating_and_bi-folding_scientific_explaining_and_equilibria_breaking.md`.
