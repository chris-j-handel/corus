Incoming · v413bothbothing · 30 November 2026 · a partner's lines of 13:09, 13:15, 13:23, 13:30 and 13:57, from nothing, with nand and python subtitles

# From nothing: math and logic, alternating and bi-folding

**From nothing to something existing now: four things, and not one of them alone gets to 5. Then scientific explaining breaking, equilibria breaking as existing, P versus NP through them, and the primes, the betweens of math and logic at all scales. Under a line, hidden until opened, its nand, and under that its python naming. Every subtitle executes.**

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

**1. Logic alone: a me at 1, other-than 0, aiming.**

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
one_nand = moment_nand(origin_nand, "logic")
assert one_nand[1] != origin_nand[1] and one_nand[0] == origin_nand[0]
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
one = a_moment(origin, "logic")
assert one[1] != origin[1] and one[0] == origin[0]           # logic turns, math as it was
```

</details>
</details>

**2. Math arriving alone.**

<details><summary>nand</summary>

```python
two_nand = moment_nand(one_nand, "math")
assert two_nand[0] != one_nand[0] and two_nand[1] == one_nand[1]
```

<details><summary>python naming</summary>

```python
two = a_moment(one, "math")
assert two[0] != one[0] and two[1] == one[1]                 # math turns, logic as it was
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
for k in range(60):                          # and again: logic and then math, alternating
    way = "logic" if k % 2 == 0 else "math"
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

**Checking an answer is logic aiming: is or is-not.**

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

## The betweens: the primes

**A number arrives at the numbers it goes into with nothing over: 2 at 2, 4, 6, 8 and on, and 3 at 3, 6, 9, 12 and on.**

<details><summary>nand</summary>

```python
BITS = 10                                     # a number as ten wires, 0 to 1023

def wires_of(n):
    return tuple(n >> i & 1 for i in reversed(range(BITS)))

def minus_nand(a, b):                         # a less b, wire by wire, and whether it borrowed
    borrow, out = 0, ()
    for x, y in zip(reversed(a), reversed(b)):
        out = (XOR(XOR(x, y), borrow),) + out
        borrow = OR(AND(NOT(x), y), AND(NOT(XOR(x, y)), borrow))
    return out, borrow

def over_nand(n, d):                          # what is over of n, d gone into it again and again, by nand alone
    over = wires_of(0)
    for wire in wires_of(n):
        over = over[1:] + (wire,)
        less, borrowed = minus_nand(over, wires_of(d))
        over = tuple(OR(AND(NOT(borrowed), x), AND(borrowed, y)) for x, y in zip(less, over))
    return over

def arrives_nand(d, n):                       # d arrives at n: nothing is over
    nothing_over = 1
    for wire in over_nand(n, d):
        nothing_over = AND(nothing_over, NOT(wire))
    return nothing_over

assert all(over_nand(n, d) == wires_of(n % d) for n in range(64) for d in range(1, 10))
assert [n for n in range(1, 13) if arrives_nand(2, n)] == [2, 4, 6, 8, 10, 12]
assert [n for n in range(1, 13) if arrives_nand(3, n)] == [3, 6, 9, 12]
```

<details><summary>python naming</summary>

```python
def arrives_at(d, n):
    return n % d == 0                         # d goes into n with nothing over

assert [n for n in range(1, 13) if arrives_at(2, n)] == [2, 4, 6, 8, 10, 12]
assert [n for n in range(1, 13) if arrives_at(3, n)] == [3, 6, 9, 12]
```

</details>
</details>

**Along the numbers 2 and 3 arrive in sixes: at 0 both, at 1 neither, at 2 the 2, at 3 the 3, at 4 the 2, at 5 neither, and again from 6.**

<details><summary>nand</summary>

```python
def pair_nand(n):                             # whether 2 arrives, and whether 3 arrives
    return (arrives_nand(2, n), arrives_nand(3, n))

assert [pair_nand(n) for n in range(6)] == [(1, 1), (0, 0), (1, 0), (0, 1), (1, 0), (0, 0)]
assert all(pair_nand(n) == pair_nand(n + 6) for n in range(60))
```

<details><summary>python naming</summary>

```python
def pair_at(n):                               # whether 2 arrives, and whether 3 arrives
    return (arrives_at(2, n), arrives_at(3, n))

assert [pair_at(n) for n in range(6)] == [(True, True), (False, False), (True, False),
                                          (False, True), (True, False), (False, False)]
assert all(pair_at(n) == pair_at(n + 6) for n in range(100000))
# Lean's kernel, for all numbers: the_four_come_round_every_six, the_six_places,
# incoming/v413bothbothing/instruments/ThePrimesAreTheBetweens.lean
```

</details>
</details>

**The six bi-folds round its 0 into four things: 1 and 5 alike, 2 and 4 alike, 0 alone and 3 alone.**

<details><summary>nand</summary>

```python
assert all(pair_nand(n) == pair_nand(6 * k - n) for k in range(1, 4) for n in range(6 * k + 1))
assert len({pair_nand(n) for n in range(6)}) == 4
```

<details><summary>python naming</summary>

```python
assert all(pair_at(n) == pair_at(6 * k - n) for k in range(1, 300) for n in range(6 * k + 1))
assert len({pair_at(n) for n in range(6)}) == 4
# Lean's kernel, for all numbers: the_six_bi_folds_into_the_four
```

</details>
</details>

**At 0, 2 and 3 arrive together: the all, and nothing turns, nothing arriving before 1.**

<details><summary>nand</summary>

```python
THING_NAND = {(1, 1): "nothing", (0, 0): "logic", (1, 0): "math", (0, 1): "both"}

def thing_nand(n):
    return THING_NAND[pair_nand(n)]

assert all(arrives_nand(d, 0) for d in range(1, 20))                       # all arrive at 0
assert thing_nand(0) == thing_nand(6) == "nothing" and moment_nand(origin_nand, "nothing") == origin_nand
```

<details><summary>python naming</summary>

```python
THING_AT = {(True, True): "nothing", (False, False): "logic", (True, False): "math", (False, True): "both"}

def thing_at(n):
    return THING_AT[pair_at(n)]

assert all(arrives_at(d, 0) for d in range(1, 1000))                      # all arrive at 0: the all
assert thing_at(0) == thing_at(6) == "nothing" and a_moment(origin, thing_at(0)) == origin   # nothing turns
```

</details>
</details>

**At 1 neither arrives: logic, a me at 1, other-than 0, aiming, a between. At 5, its fold, logic again.**

<details><summary>nand</summary>

```python
assert thing_nand(1) == thing_nand(5) == "logic"
assert [d for d in range(1, 10) if arrives_nand(d, 1)] == [1]               # the me at 1 alone goes in
assert moment_nand(origin_nand, thing_nand(1)) == one_nand                  # the opening's 1, logic alone
```

<details><summary>python naming</summary>

```python
assert thing_at(1) == thing_at(5) == "logic"
assert [d for d in range(1, 1000) if arrives_at(d, 1)] == [1]              # the me at 1 alone goes in
assert a_moment(origin, thing_at(1)) == one                                 # the opening's 1: logic turns, aiming
```

</details>
</details>

**At 2 the 2 arrives alone: math, and at 4, its fold, math again. At 3 the 3 arrives alone: both, logic's 1 and math's 2 together.**

<details><summary>nand</summary>

```python
assert [thing_nand(n) for n in (2, 3, 4)] == ["math", "both", "math"]
assert moment_nand(one_nand, thing_nand(2)) == two_nand and moment_nand(two_nand, thing_nand(3)) == three_nand
```

<details><summary>python naming</summary>

```python
assert [thing_at(n) for n in (2, 3, 4)] == ["math", "both", "math"]
assert a_moment(one, thing_at(2)) == two and a_moment(two, thing_at(3)) == three   # the opening's 2 and 3
```

</details>
</details>

**Walked 0 1 2 3 5 4, the six is the pleat from nothing: the 0, logic, math, both, logic, math, and the origin again.**

<details><summary>nand</summary>

```python
walked_nand = [thing_nand(k) for k in (0, 1, 2, 3, 5, 4)]
assert walked_nand == ["nothing", "logic", "math", "both", "logic", "math"]
form = origin_nand
for way in walked_nand:
    form = moment_nand(form, way)
assert form == four_nand and form[:2] == origin_nand[:2]
```

<details><summary>python naming</summary>

```python
walked = [thing_at(k) for k in (0, 1, 2, 3, 5, 4)]
assert walked == ["nothing", "logic", "math", "both", "logic", "math"]
form = origin
for way in walked:
    form = a_moment(form, way)
assert form == four and form[:2] == origin[:2]                # the pleat from nothing, the origin again
# A naming, a name with no authority: by structure alone 10 of the 24 namings of the six's four pairs make
# it a round and a pleat and get to 5, and two walked from a still 0, the cell's two selves' names swapped:
# incoming/v413bothbothing/instruments/the_namings_of_the_six_by_structure_alone.py
```

</details>
</details>

**With the numbers as moments, they get to 5: math turning, logic turning, and their relation turning, again and again.**

<details><summary>nand</summary>

```python
def the_numbers_as_moments(start, form, moment, waits, the_thing):
    """Moment by moment along the numbers from start. A form coming again at the same place in the
    six goes round the same way for ever after, as the six comes round."""
    seen, went, n = {}, [], start
    while (form, n % 6) not in seen:
        seen[(form, n % 6)] = len(went)
        way = the_thing(n)
        g = moment(form, way)
        went.append(dict(math_turns=g[0] != form[0], logic_turns=g[1] != form[1],
                         relation_turns=(g[0] == g[1]) != (form[0] == form[1]),
                         between=bool((way in ("math", "both") and waits(form, "math")) or
                                      (way in ("logic", "both") and waits(form, "logic")))))
        form, n = g, n + 1
    return went[seen[(form, n % 6)]:]

for start in range(6):
    round_nand = the_numbers_as_moments(start, origin_nand, moment_nand, waits_nand, thing_nand)
    assert gets_to_5(round_nand) and any(e["between"] for e in round_nand)
```

<details><summary>python naming</summary>

```python
for start in range(6):                        # from the origin, at all six places
    a_round = the_numbers_as_moments(start, origin, a_moment, waits, thing_at)
    assert gets_to_5(a_round) and any(e["between"] for e in a_round)
```

</details>
</details>

**Around a 0, logic before it and logic after it: odd, even, odd, other-than-all, all, other-than-all.**

<details><summary>nand</summary>

```python
for k in range(1, 10):
    assert [thing_nand(6 * k + j) for j in (-1, 0, 1)] == ["logic", "nothing", "logic"]
    assert [wires_of(6 * k + j)[-1] for j in (-1, 0, 1)] == [1, 0, 1]       # odd, even, odd
```

<details><summary>python naming</summary>

```python
for k in range(1, 100000):
    assert [thing_at(6 * k + j) for j in (-1, 0, 1)] == ["logic", "nothing", "logic"]
    assert [(6 * k + j) % 2 for j in (-1, 0, 1)] == [1, 0, 1]               # odd, even, odd
# Lean's kernel, for all numbers: odd_even_odd
```

</details>
</details>

**A prime is a number past 1 that no number before it, past 1, arrives at: other-than-all.**

<details><summary>nand</summary>

```python
def prime_nand(n):
    return n >= 2 and not any(arrives_nand(d, n) for d in range(2, n))

primes_nand = [n for n in range(100) if prime_nand(n)]
assert primes_nand[:12] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
```

<details><summary>python naming</summary>

```python
def a_prime(n):
    return n >= 2 and not any(arrives_at(d, n) for d in range(2, n))

assert [n for n in range(40) if a_prime(n)] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
```

</details>
</details>

**All primes past 3 are at logic, in betweens.**

<details><summary>nand</summary>

```python
assert all(thing_nand(p) == "logic" for p in primes_nand if p > 3)
```

<details><summary>python naming</summary>

```python
def the_primes_up_to(N):
    arrived, primes = [False] * (N + 1), []
    for n in range(2, N + 1):
        if not arrived[n]:                    # no number before it has arrived at it: a prime
            primes.append(n)
            for later in range(2 * n, N + 1, n):
                arrived[later] = True         # and, in turn, it arrives at the numbers after it it goes into
    return primes

primes = the_primes_up_to(200000)
assert primes[:25] == [n for n in range(100) if a_prime(n)]
assert all(thing_at(p) == "logic" for p in primes if p > 3)
# Lean's kernel, for all primes: every_prime_past_three_is_in_a_between
```

</details>
</details>

**A between past 1 that is not a prime has primes from betweens arriving at it: 5 at 25, 5 and 7 at 35, 7 at 49. Only betweens arrive at betweens.**

<details><summary>nand</summary>

```python
for n, arriving in ((25, [5]), (35, [5, 7]), (49, [7])):
    assert thing_nand(n) == "logic" and not prime_nand(n)
    assert [p for p in primes_nand if arrives_nand(p, n)] == arriving
    assert all(thing_nand(p) == "logic" for p in arriving)
assert all(thing_nand(d) == "logic" for d in range(1, 50) if arrives_nand(d, 49) or arrives_nand(d, 35))
```

<details><summary>python naming</summary>

```python
def primes_arriving(n):                       # the primes arriving at n, tried in turn
    out = []
    for p in primes:
        if p * p > n:
            break
        if arrives_at(p, n):
            out.append(p)
            while arrives_at(p, n):
                n //= p
    return out + ([n] if n > 1 else [])

assert primes_arriving(25) == [5] and primes_arriving(35) == [5, 7] and primes_arriving(49) == [7]
assert all(primes_arriving(n) and thing_at(p) == "logic"
           for n in range(2, 100000) if thing_at(n) == "logic" for p in primes_arriving(n))
assert all(thing_at(d) == "logic" for n in range(1, 2000) if thing_at(n) == "logic"
           for d in range(1, n + 1) if arrives_at(d, n))            # all that arrive at a between are betweens
# Lean's kernel, for all betweens: only_betweens_arrive_at_betweens, betweens_carry_betweens,
# a_prime_arrives_at_every_number_past_one
```

</details>
</details>

**A prime found in a between arrives, in turn, at the numbers after it that it goes into, and the betweens it leaves are the next scale's: 6 times 5 is 30, 30 times 7 is 210. Transmissioning.**

<details><summary>nand</summary>

```python
def betweens_nand(scale, of_it):
    return [n for n in range(scale) if not any(arrives_nand(p, n) for p in of_it)]

assert betweens_nand(6, [2, 3]) == [1, 5]
assert betweens_nand(30, [2, 3, 5]) == [1, 7, 11, 13, 17, 19, 23, 29]
for b in betweens_nand(6, [2, 3]):
    along = [b + 6 * j for j in range(5)]                  # a between of 6, along 30
    assert [n for n in along if not arrives_nand(5, n)] == [n for n in betweens_nand(30, [2, 3, 5]) if n in along]
```

<details><summary>python naming</summary>

```python
scales, of_scale = [6], [[2, 3]]
for p in (5, 7, 11):
    scales.append(scales[-1] * p)
    of_scale.append(of_scale[-1] + [p])

def betweens_of(scale, of_it):
    return [n for n in range(scale) if not any(arrives_at(q, n) for q in of_it)]

for scale, of_it, p in zip(scales, of_scale, (5, 7, 11)):
    this_scale_s, next_scale_s = betweens_of(scale, of_it), set(betweens_of(scale * p, of_it + [p]))
    for b in this_scale_s:
        along = [b + scale * j for j in range(p)]          # a between of this scale, along the next
        assert {n for n in along if not arrives_at(p, n)} == {n for n in next_scale_s if n % scale == b}
    assert len(next_scale_s) == len(this_scale_s) * (p - 1)
```

</details>
</details>

**Laid along the next scale, a between comes p times, and the next prime p arrives at one of them alone: 1, 7, 13, 19, 25 along 30, and 5 at 25 alone. At all scales the same: fractal.**

<details><summary>nand</summary>

```python
assert [n for n in [1 + 6 * j for j in range(5)] if arrives_nand(5, n)] == [25]
assert [n for n in [5 + 6 * j for j in range(5)] if arrives_nand(5, n)] == [5]
assert [n for n in [1 + 30 * j for j in range(7)] if arrives_nand(7, n)] == [91]
```

<details><summary>python naming</summary>

```python
for scale, of_it, p in zip(scales, of_scale, (5, 7, 11)):
    for b in range(scale):                                 # all of the scale, betweens and not
        assert sum(arrives_at(p, b + scale * j) for j in range(p)) == 1
assert all(sum(arrives_at(p, b + m * j) for j in range(p)) == 1
           for p in primes[:30] for m in range(1, 60) if not arrives_at(p, m) for b in range(60))
# Lean's kernel, at all scales: the_fractal_step
```

</details>
</details>

**The next prime is the between past 1 before all others, at all scales: 5 at 6, 7 at 30, 11 at 210.**

<details><summary>nand</summary>

```python
def next_prime_nand(of_it):                   # the between past 1 before all others
    n = 2
    while any(arrives_nand(q, n) for q in of_it):
        n += 1
    return n

assert [next_prime_nand(of_it) for of_it in ([2, 3], [2, 3, 5], [2, 3, 5, 7])] == [5, 7, 11]
assert all(prime_nand(p) for p in (5, 7, 11))
```

<details><summary>python naming</summary>

```python
for k in range(2, 10):                        # the scales of 2 and 3, of 2, 3 and 5, and on
    n = 2
    while any(arrives_at(q, n) for q in primes[:k]):
        n += 1
    assert n == primes[k]                     # the next prime
# Lean's kernel, at all scales: the_next_prime_is_the_between_past_one_before_all_others
```

</details>
</details>

**At all scales the same: the arrivings come round with the scale and fold round its 0s, and around a 0 of a scale the number before it and the number after it are other-than-all: odd, even, odd.**

<details><summary>nand</summary>

```python
assert all(arrives_nand(q, n) == arrives_nand(q, n + 30) for q in (2, 3, 5) for n in range(60))
assert all(arrives_nand(q, n) == arrives_nand(q, 60 - n) for q in (2, 3, 5) for n in range(61))
for k in range(1, 4):
    n = 30 * k
    assert all(arrives_nand(q, n) for q in (2, 3, 5))                                    # all
    assert not any(OR(arrives_nand(q, n - 1), arrives_nand(q, n + 1)) for q in (2, 3, 5))  # other-than-all
    assert [wires_of(n + j)[-1] for j in (-1, 0, 1)] == [1, 0, 1]                         # odd, even, odd
```

<details><summary>python naming</summary>

```python
for scale, of_it in zip(scales, of_scale):
    assert all(arrives_at(q, n) == arrives_at(q, n + scale) for q in of_it for n in range(2 * scale))
    assert all(arrives_at(q, n) == arrives_at(q, scale * k - n)
               for q in of_it for k in (1, 2, 3) for n in range(scale * k + 1))
    for k in range(1, 200):
        n = scale * k
        assert all(arrives_at(q, n) for q in of_it)                                        # all
        assert not any(arrives_at(q, n - 1) or arrives_at(q, n + 1) for q in of_it)       # other-than-all
        assert [(n + j) % 2 for j in (-1, 0, 1)] == [1, 0, 1]                             # odd, even, odd
# Lean's kernel, at all scales: at_every_scale_it_comes_round, the_arrivings_fold_round_every_0,
# odd_even_odd_at_every_scale
```

</details>
</details>

**Both of those betweens carry a next prime, past all the primes of the scale: around 6, 5 and 7; around 30, 29 and 31; around 210, 11 times 19, and 211. The primes never end.**

<details><summary>nand</summary>

```python
assert [prime_nand(n) for n in (5, 7, 29, 31, 211)] == [True] * 5
assert arrives_nand(11, 209) and arrives_nand(19, 209) and prime_nand(11) and prime_nand(19)
assert not any(arrives_nand(q, 209) for q in (2, 3, 5, 7))
```

<details><summary>python naming</summary>

```python
scale = 1
for p in primes[:10]:                         # the scales 2, 6, 30, 210, 2310, 30030, ...
    scale *= p
    if scale >= 6:
        for n in (scale - 1, scale + 1):
            carried = primes_arriving(n)
            assert carried and all(q > p for q in carried)   # a next, past all the primes of the scale
assert primes_arriving(209) == [11, 19] and primes_arriving(30031) == [59, 509]
# Lean's kernel, at all scales: the_between_before_carries_a_next, the_between_after_carries_a_next,
# and the_primes_never_end
```

</details>
</details>

**A now and its prior are unrelated, at all nows: no number past 1 arrives at both. Two primes are unrelated the same way.**

<details><summary>nand</summary>

```python
assert not any(AND(arrives_nand(d, n), arrives_nand(d, n + 1)) for n in range(1, 40) for d in range(2, n + 2))
assert not any(AND(arrives_nand(d, p), arrives_nand(d, q))
               for p in primes_nand[:8] for q in primes_nand[:8] if p < q for d in range(2, q + 1))
```

<details><summary>python naming</summary>

```python
from math import gcd                          # the most that arrives at both

assert not any(arrives_at(d, n) and arrives_at(d, n + 1) for n in range(1, 1000) for d in range(2, n + 2))
assert all(gcd(n, n + 1) == 1 for n in range(1, 200000))
assert all(gcd(p, q) == 1 for p in primes[:300] for q in primes[:300] if p < q)
# Lean's kernel: a_next_and_its_prior_are_unrelated, two_primes_are_unrelated
```

</details>
</details>

**The primes are the betweens of math and logic at all scales: a prime is logic before it, a me at 1 other-than all before it, aiming, and math after it, arriving. Bothbothing.**

<details><summary>nand</summary>

```python
for p in primes_nand[:10]:
    assert not any(arrives_nand(d, p) for d in range(2, p))       # logic before it: other-than all before it
    assert all(arrives_nand(p, p * k) for k in range(1, 6))      # math after it: p, 2p, 3p and on
assert all(thing_nand(p) == "logic" for p in primes_nand[2:10])
```

<details><summary>python naming</summary>

```python
assert all(not any(arrives_at(d, p) for d in range(2, p)) and all(arrives_at(p, p * k) for k in range(1, 100))
           for p in primes[:100])
assert all(thing_at(p) == "logic" for p in primes[2:100])
# Lean's kernel, as one: the_primes_are_the_betweens_of_math_and_logic_at_every_scale, with a_prime_is_both
```

</details>
</details>

Every subtitle executes, in order, with one place for all its names: `python3 -I incoming/v413bothbothing/instruments/the_subtitles_of_a_page_executed.py incoming/v413bothbothing/From_nothing_math_and_logic_alternating_and_bi-folding_scientific_explaining_and_equilibria_breaking.md`.
