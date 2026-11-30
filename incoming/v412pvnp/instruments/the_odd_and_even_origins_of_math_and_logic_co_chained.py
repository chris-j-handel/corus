"""The odd and even origins of math and logic, co-chained: a partner's sentences of 30 November executed at a code or a
number executing them.

Usage, from the set's root:
  python3 -I incoming/v412pvnp/instruments/the_odd_and_even_origins_of_math_and_logic_co_chained.py .

v412pvnp's own program. It opens Exhibit ONE's living file and executes its code as it is in the file; it writes no file.
A parity + or -, and a bit 0 or 1 its other naming, + as 0 and - as 1. It ends at once.
"""
import cmath, glob, itertools, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
f = max(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
code = re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1)
ns = {}
exec(compile(code, "exhibit_one", "exec"), ns)
cell = ns["_1_now_existing"]

lines = []
def say(kind, text):
    lines.append(kind)
    print(f"{kind:8}{text}")


def outcome(own, got):
    laid, nxt = cell(own, got)
    return dict(laid).get("s", 0), dict(nxt).get("s")


# 1 · the two origins, two cases of one cell
math_origin = outcome([], []) == (0, None) and all(outcome([], [("s", p)]) == (p, p) for p in (1, -1))
logic_origin = all(outcome([("s", p)], []) == (-p, -p) for p in (1, -1))
say("is" if math_origin and logic_origin else "is-not",
    "The two origins are two cases of one cell. Math's: a self with no prior, no thing, stays no thing with nothing "
    "reaching it, and a parity reaching it is that parity next, other-than no thing. Logic's: a self with a prior, a named "
    "thing, with nothing reaching it is its prior's other-than next, by itself.")

# 2 · the code's comparing: 7-now-observing beside 15-next-observing, and no other name
comparing = [l for l in code.splitlines() if re.search(r"==|!=|<|>", l)]
names_compared = {n for l in comparing for n in re.findall(r"_(\d+)_[a-z_]+", l)}
say("is" if comparing and names_compared == {"7", "15"} else "is-not",
    f"The code's comparing, all {len(comparing)} of its lines: 7-now-observing beside 15-next-observing, and no other name "
    "is compared. Its one loop sets an observing beside an other observing, *of each other*; its other, a self's prior "
    "beside what reached it.")

# 3 · both observings jittering: a + and a - together surface a 0, and a self passes over it
jitter_no_prior = outcome([], [("s", 1), ("s", -1)]) == (0, None)
jitter_prior = all(outcome([("s", p)], [("s", 1), ("s", -1)]) == (-p, -p) for p in (1, -1))
say("is" if jitter_no_prior and jitter_prior else "is-not",
    "Both observings jittering: a + and a - reaching together surface a 0 at 14-next-possibling, a 0 indifferencing. A "
    "self with no prior stays no thing at it; a self with a prior passes over it, its prior's other-than next.")

# 4 · the connector in math's own words: adding a repeated next, multiplying a repeated adding, raising a repeated multiplying
def add(a, b):
    for _ in range(b):
        a = a + 1                     # a next
    return a
def mul(a, b):
    whole = 0
    for _ in range(b):
        whole = add(whole, a)         # an adding
    return whole
def power(a, b):
    whole = 1
    for _ in range(b):
        whole = mul(whole, a)         # a multiplying
    return whole
ladder = all(add(a, b) == a + b and mul(a, b) == a * b and power(a, b) == a ** b for a in range(7) for b in range(6))
say("is" if ladder else "is-not",
    "The connector in math's own words, Peano's: adding is a next repeated, multiplying an adding repeated, and raising "
    "to a power a multiplying repeated, at all numbers 0 to 6 by 0 to 5.")

# 5 · the connector in logic's own words: other-than, the exclusive or, is adding by 2; both, the and, is multiplying by 2
xor_add = all((a != b) == bool((a + b) % 2) for a in (0, 1) for b in (0, 1))
and_mul = all((a and b) == bool(a * b % 2) for a in (0, 1) for b in (0, 1))
tables = set()
for c in itertools.product((0, 1), repeat=4):
    tables.add(tuple((c[0] + c[1] * x + c[2] * y + c[3] * x * y) % 2 for x in (0, 1) for y in (0, 1)))
say("is" if xor_add and and_mul and len(tables) == 16 else "is-not",
    "The connector in logic's own words, Zhegalkin's: the other-than of two, their exclusive or, is adding by 2, and "
    "their both, the and, is multiplying by 2. All 16 ways two statements make one are 16 sums by 2, one apiece.")

# 6 · other-than as adding is multiplying parities, and the all-parity a raising: (-1) to the number of other-thans
pm = {0: 1, 1: -1}
across = all(pm[(a + b) % 2] == pm[a] * pm[b] for a in (0, 1) for b in (0, 1))
raising = True
for n in range(1, 11):
    for bits in itertools.product((0, 1), repeat=n):
        whole = 1
        for b in bits:
            whole *= pm[b]
        raising &= whole == (-1) ** sum(bits) and abs(cmath.exp(1j * cmath.pi * sum(bits)) - whole) < 1e-9
say("found" if across and raising else "is-not",
    "Other-than as adding is multiplying as parities: two bits added by 2 are their two parities multiplied. The "
    "all-parity of all mes, a multiplying of all, is -1 raised to its number of other-thans, e^(iπn), at all 2,046 "
    "openings of 1 to 10 mes. Euler's formula turns the adding of other-thans into the multiplying of parities.")

print()
print(f"{lines.count('is')} lines is, {lines.count('found')} found, {lines.count('is-not')} is-not.")
