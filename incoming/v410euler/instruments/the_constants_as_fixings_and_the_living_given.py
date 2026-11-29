"""A partner's saying of 29 November, executed: Euler's constants as the math side's way of removing the living,
each a fixing, a second now; the math side's givens the living, given and not explained there; resolving the living's
explaining, the math free. Reads this folder's math page, Natural Intelligence's part 1.4 and Exhibit ONE's code from
the newest living files at ROOT; writes no file; decides nothing. Each answer is all or none at all.

Use: python3 -I incoming/v410euler/instruments/the_constants_as_fixings_and_the_living_given.py <root>

What is executed here, each by its own lines:
  1  The five fixings and the one method, as Natural Intelligence 1.4 says them, found word for word.
  2  The constants' definings, as the math page says them: 0 := ∅, 1 := S(0) = {0}, i := (0, 1), e := exp(1), π := 2p.
  3  The math side's e, made by its own series with exact fractions: a partial sum is never the next one, and no
     partial sum is e. e is the total of all the terms, a container, and no partial sum of them.
  4  The math side's 1, made by its own defining: 1 = {0} holds 0, its prior, as its member; 2 = {0, 1} holds both.
     The record, a prior as if now.
  5  The math side's i: one pair, (0, 1), multiplying at all the powers of i to the n: one form at all moments.
  6  The living side, Exhibit ONE's code explored as code: no constant of Euler's formula in it but 0 and 1, the
     two as parities, a between and a direction; and the names' own numbers.
  7  The math page's givens P1 and P2, marks written, copied and told apart and a row checked, with the code's own
     moves: comparisons, copies, findings at a name and puttings at a name, and no other move.

By a partner's saying of 29 November at v410primes, the method is pattern matching universes of betweens: a line here
is a pattern matched, is or is-not, with its universe named in the line, the moments or numbers one by one, or all
of them by a co-chaining of the code; exploring the code as code is with all of it.
"""
import ast, collections, glob, os, re, sys
from fractions import Fraction as F
from math import factorial

R = sys.argv[1] if len(sys.argv) > 1 else '.'
def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()
ni = living('Natural_Intelligence')
one = living('Exhibit_ONE_Natural_Resolver')
math_page = open(os.path.join(R, 'incoming', 'v410euler', 'Euler_s_formula_math_explaining_the_stable_form_from_its_givens.md'), encoding='utf-8').read()
code = re.search(r'```python\n(.*?)```', one, re.S).group(1)
tree = ast.parse(code)

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')

# ---- 1 -------------------------------------------------------------------------------------------------------------
print('1 · Natural Intelligence 1.4, the five fixings and the one method:')
five = ['A size between one form and a next form brings a ground, a floor or a scale, a now fixing.',
        'A fixing form is one form with two nows.',
        'A total across changing is a container, a now around nows.',
        'A common beat is a clock over changing, a second now beside a first.',
        'A record beside a thing is a prior as if now.',
        'Each of these five is a second now.']
say(all(s in ni for s in five), 'a ground, a fixing form, a total, a common beat and a record, each a second now')
say('A second method that is a fixing brings a form still from beside, only a naming.' in ni
    and 'Any second method a self is proposing comes to one binary: fixing a form, or same-existing.' in ni
    and 'Resolving among parities is one method of the same-existing set of all now-existing things, and only one is possible.' in ni.replace('**', ''),
    'a fixing a form from outside, only a naming; a second method one binary, fixing a form or same-existing; resolving among parities the one method')

# ---- 2 -------------------------------------------------------------------------------------------------------------
print('2 · The constants\' definings, as the math page says them:')
definings = ['- D9 0 := ∅.', '- D12 1 := S(0) = {0};', '- D32 i := (0, 1).', '- D38 e := exp(1) = Σ 1/n!.', '- D40 π := 2p.']
say(all(d in math_page for d in definings), 'D9 0 := ∅; D12 1 := S(0) = {0}; D32 i := (0, 1); D38 e := exp(1) = Σ 1/n!; D40 π := 2p')

# ---- 3 -------------------------------------------------------------------------------------------------------------
print('3 · The math side\'s e, by its series, with exact fractions:')
sums = [sum(F(1, factorial(k)) for k in range(n + 1)) for n in range(41)]
say(all(sums[n + 1] - sums[n] == F(1, factorial(n + 1)) > 0 for n in range(40)) and len(set(sums)) == len(sums),
    'a term adds 1/n! to the sum, and no sum is an other\'s, 41 sums')
say(all(sums[n] < sums[n] + F(1, factorial(n + 1)) <= sums[n + 1] for n in range(40)) and all(s.denominator > 1 for s in sums[2:]),
    'no partial sum is the total: a sum is short of the next, and from the third sum on no sum is a whole number')

# ---- 4 -------------------------------------------------------------------------------------------------------------
print('4 · The math side\'s 1, by its own defining, S(x) := x ∪ {x}:')
S = lambda x: x | frozenset([x])
zero = frozenset()
one_set, two_set = S(zero), S(S(zero))
say(one_set == frozenset([zero]) and zero in one_set and two_set == frozenset([zero, one_set]),
    '1 = {0} holds 0, its prior, as its member, and 2 = {0, 1} holds both: a prior as if now')

# ---- 5 -------------------------------------------------------------------------------------------------------------
print('5 · The math side\'s i, one pair multiplying at all powers:')
def mul(p, q): return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
p, used = (1, 0), set()
for n in range(16):
    used.add((0, 1)); p = mul(p, (0, 1))
say(used == {(0, 1)} and p == (1, 0), 'i to the n, sixteen powers, the one pair (0, 1) multiplying at all of them: one form with all nows')

# ---- 6 -------------------------------------------------------------------------------------------------------------
print('6 · The living side, Exhibit ONE\'s code explored as code:')
consts = [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and not isinstance(n.value, str)]
say(set(consts) <= {0, 1, None, 6, 9, 10} and not any(isinstance(c, float) for c in consts),
    'its constants are 0 and 1, None, and 6, 9 and 10, its names\' own numbers: no π, no e, no i, and no other number')
ones = [n for n in ast.walk(tree) if isinstance(n, ast.IfExp)]
say(len(ones) == 2 and all({ast.unparse(n.body), ast.unparse(n.orelse)} == {'1', '-1'} for n in ones),
    'its 1 is a direction: twice, 1 or −1 by a parity\'s being + or not; its 0 the between of the two')

# ---- 7 -------------------------------------------------------------------------------------------------------------
print('7 · The math page\'s givens, and the code\'s own moves:')
say('- P1 Marks. A finite row of marks can be written, copied, and told apart from another row.' in math_page
    and '- P2 Checking. Whether a row follows from other rows by a stated rule can be checked in finitely many steps.' in math_page,
    'the math page gives P1, marks written, copied and told apart, and P2, a row checked, and explains neither')
calls = collections.Counter((n.func.attr if isinstance(n.func, ast.Attribute) else n.func.id) for n in ast.walk(tree) if isinstance(n, ast.Call))
moves = {'dict': 'copying', 'list': 'copying', 'get': 'finding at a name', 'items': 'finding at a name', 'extend': 'putting at a name',
         '_1_now_existing': 'a name', '_9_next_co_discovering': 'a name'}
compares = sum(len(n.ops) for n in ast.walk(tree) if isinstance(n, ast.Compare))
say(set(calls) <= set(moves) and compares > 0 and not [n for n in ast.walk(tree) if isinstance(n, (ast.BinOp, ast.AugAssign))],
    f'the code\'s moves: {compares} comparisons, telling apart; {calls["dict"] + calls["list"]} copies; {calls["get"] + calls["items"]} findings at a name; {calls["extend"]} puttings at a name; and its names; no other move')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
