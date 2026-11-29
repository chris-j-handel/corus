"""A partner's suggesting of 29 November at the concern of the five constants beside the five dimensions, executed:
nothing about the presentation is fixed; look at the functionality; the living is all five or none of the five; fixing
the five is photographing the living, a stable form claimed as truth and carried to other nows as a hard problem, where
truth is locally other-than. Reads Natural Intelligence, Natural Naming, Exhibit ONE's code and this folder's math page
from ROOT; writes no file; decides nothing. Each answer is all or none at all.

Use: python3 -I incoming/v410euler/instruments/the_five_all_or_none_by_their_function.py <root>

What is executed here, each by its own lines:
  1  The presentation: the identity written five ways, the five constants in other orders, the same identity in all.
  2  The functionality: a constant's job, as the math page says it, and the job executed, the same in all writings:
     0 adds nothing, 1 multiplies by nothing, i turns a quarter, e is its own rate, pi is how far to -1.
  3  All five or none of the five: the identity with all five, and with any one moved off its value, not; i to -i
     alone keeps it, the two-way the formula fixes to one side.
  4  The living all five or none: one moment of Exhibit ONE's code is with all the five dimensions' names, and
     Natural Intelligence says all five go with a moment.
  5  Locally other-than: one parity received, + to a self with a prior + and to a self with a prior -, is the same for
     the one and an inversion for the other; Natural Intelligence's now of each bi-coupling its own, a common now a
     clock over things; and Natural Naming's hard problem, a 0 not changing, leaving out the parities going through it.
  6  The five go round: a self's five with 1 are 1 to 5, its next five with 3 are 3 to 7; a pairing fixed at the five
     with 1 is not the next five's.

By a partner's saying of 29 November at v410primes, the method is pattern matching universes of betweens: a line here
is a pattern matched, is or is-not, with its universe named in the line, the moments or numbers stepped, or all of
them by a co-chaining of the code; going through the code as code is with all of it.
"""
import ast, cmath, glob, math, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()
ni = living('Natural_Intelligence').replace('**', '')
nn = living('Exhibit_TWENTY_Natural_Naming').replace('**', '')
one = living('Exhibit_ONE_Natural_Resolver')
math_page = open(os.path.join(R, 'incoming', 'v410euler', 'Euler_s_formula_math_explaining_the_stable_form_from_its_givens.md'), encoding='utf-8').read()
code = re.search(r'```python\n(.*?)```', one, re.S).group(1)
tree = ast.parse(code)
ns = {}
exec(code, ns)
_1_now_existing = ns['_1_now_existing']

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')
near = lambda z: abs(z) < 1e-12
E, PI, I = math.e, math.pi, 1j

# ---- 1 -------------------------------------------------------------------------------------------------------------
print('1 · The presentation, nothing of it fixed:')
writings = {
    'e^(iπ) + 1 = 0': cmath.exp(I * PI) + 1 - 0,
    '1 + e^(iπ) = 0': 1 + cmath.exp(I * PI) - 0,
    'e^(πi) + 1 = 0': cmath.exp(PI * I) + 1 - 0,
    '0 = e^(iπ) + 1': 0 - (cmath.exp(I * PI) + 1),
    '0 = 1 + e^(πi)': 0 - (1 + cmath.exp(PI * I)),
}
orders = {w: tuple(re.findall(r'[eiπ10]', w)) for w in writings}
say(all(near(v) for v in writings.values()) and len(set(orders.values())) == len(writings) and 'e^(iπ) + 1 = 0' in math_page,
    'five writings of the identity, the five constants in five orders, and the same identity in all five')

# ---- 2 -------------------------------------------------------------------------------------------------------------
print('2 · The functionality, the same in all writings:')
part9 = math_page[math_page.index('## Part 9'):]
jobs = ['Adding it changes nothing: z + 0 = z', 'Multiplying by it changes nothing: z · 1 = z',
        'Multiplies π, turning the exponent off the real line; i · i = −1 (T32)', 'The base: e^z means exp(z) (N1)',
        'How far exp must go along i to reach −1']
zs = [complex(a, b) for a in (-2, -0.5, 0, 1.5) for b in (-1, 0, 2)]
h = 1e-6
say(all(j in part9 for j in jobs)
    and all(z + 0 == z and z * 1 == z and near(I * (I * z) + z) for z in zs)
    and abs((math.exp(1 + h) - math.exp(1 - h)) / (2 * h) - E) < 1e-6
    and near(cmath.exp(I * PI) + 1) and all(abs(cmath.exp(I * t) + 1) > 1e-3 for t in [k * PI / 64 for k in range(64)]),
    'the jobs as the math page says them; 0 adds nothing and 1 multiplies by nothing, at twelve z; i twice turns z to −z; e^x its own rate at 1; π the least t of exp(it) reaching −1 among t = kπ/64')

# ---- 3 -------------------------------------------------------------------------------------------------------------
print('3 · All five or none of the five, on the math side:')
def identity(e=E, i=I, pi=PI, one_=1, zero=0):
    return abs(cmath.exp(i * pi * math.log(e)) + one_ - zero) < 1e-12
moved = {'e to 2.7': identity(e=2.7), 'i to 2i': identity(i=2j), 'π to 3.14': identity(pi=3.14), '1 to 1.01': identity(one_=1.01), '0 to 0.01': identity(zero=0.01)}
say(identity() and not any(moved.values()), 'with all five the identity is; with any one moved off its value, it is not: ' + ', '.join(moved))
say(identity(i=-1j), 'i to −i alone keeps it: the two-way the formula fixes to one side, i or −i')

# ---- 4 -------------------------------------------------------------------------------------------------------------
print('4 · The living, all five or none of the five:')
dims = {1: {16, 13}, 2: {2, 14, 15}, 3: {3, 7, 4, 12}, 4: {10, 11}, 5: {9, 5, 17}}
used = set()
for f in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)):
    for n in ast.walk(f):
        m = re.match(r'_(\d+)_', getattr(n, 'id', getattr(n, 'arg', getattr(n, 'name', ''))) or '')
        if m: used.add(int(m.group(1)))
say(set().union(*dims.values()) <= used and len([f for f in ast.walk(tree) if isinstance(f, ast.FunctionDef)]) == 3,
    'one moment of Exhibit ONE\'s code, its three functions, is with all the five dimensions\' names, none apart')
say('With each moment two dimensions are changing and three not-changing' in ni and 'All five are bi-moral within.' in ni,
    'Natural Intelligence: with each moment two dimensions are changing and three not-changing, all five a moment\'s; all five bi-moral within')

# ---- 5 -------------------------------------------------------------------------------------------------------------
print('5 · Locally other-than:')
same_share, same_next = _1_now_existing([('t', 1)], [('t', 1)])
other_share, other_next = _1_now_existing([('t', -1)], [('t', 1)])
say(dict(same_share)['t'] == 0 and dict(same_next)['t'] == 1 and dict(other_next)['t'] == 1 and dict(other_share)['t'] == 1,
    'one parity received, +: to a self with a prior + it is the same, a 0 and its prior going on; to a self with a prior − it is an inversion, − to +')
say("Everything existing is sharing one now with each bi-coupling at each scale, each bi-coupling's now its own." in ni
    and 'Each bi-coupling is with its own number and its own beat. A common now would be one number for all, a clock over things.' in ni
    and 'A hard problem is a 0, not changing, as a whole, leaving out parities going through it, and its resolving has both' in nn,
    'Natural Intelligence: a bi-coupling\'s now its own, a common now a clock over things; Natural Naming: a hard problem a 0 not changing, leaving out the parities going through it')
say('A second now is two prior-existing records lying side by side.' in ni and 'A fixing from beside is only a naming.' in ni,
    'Natural Intelligence: a second now is two prior-existing records side by side, a photograph; a fixing from beside only a naming')

# ---- 6 -------------------------------------------------------------------------------------------------------------
print('6 · The five go round:')
five_1, five_3 = set(range(1, 6)), set(range(3, 8))
say("A self's five dimensions with 1 are 1 to 5. Its next five, with 3, are 3 to 7. Three numbers, 3, 4 and 5, are of both. Two, 6 and 7, are new." in ni
    and five_1 & five_3 == {3, 4, 5} and five_3 - five_1 == {6, 7} and five_1 != five_3,
    'a self\'s five with 1 are 1 to 5 and its next five with 3 are 3 to 7: three of both and two new; a pairing fixed at the five with 1 is not the next five\'s')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
