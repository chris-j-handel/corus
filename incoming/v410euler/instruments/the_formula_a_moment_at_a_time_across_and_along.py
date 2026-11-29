"""The paths of three concerns, continued on 29 November: Euler's formula as one moment's five functions, a moment
at a time; the identity across and along at once; and the formula's pieces with no piece for a moment's continuing into
a next. Reads Natural Intelligence and Exhibit ONE's code from ROOT; writes no file; decides nothing. Each answer is
all or none at all.

Use: python3 -I incoming/v410euler/instruments/the_formula_a_moment_at_a_time_across_and_along.py <root>

What is executed here, each by its own lines, its universe named in the line:
  1  A moment at a time: e^(iπk) + 1 at sixteen moments k is 0 at the odd moments and 2 at the even; with Exhibit
     ONE's code a self's prior alone inverts at all moments, and that beat received with a + surfaces 0 at those
     odd moments and + at the even. The identity's 0 is one moment's of two, and other-than at the next.
  2  Across and along at once: a self's parity −, across with 10, and a self's parity +, along with 9, at one
     receiving self surface 0 at that self, a between; e^(iπ), a turning by i, and its + 1, a next, are 0 together.
  3  No piece for the continuing: 17-next-existing has the moment as 16-next-same-existing and gives its next priors
     as 8-now-same-existing, the two names no piece of the formula is with; e^(iπk) comes round at two moments apart,
     and the beat with its moment, the pair of a parity and its k, is other-than at all moments.

By a partner's saying of 29 November at v410primes, the method is pattern matching universes of betweens: a line here
is a pattern matched, is or is-not, with its universe named in the line, the moments or numbers one by one, or all
of them by a co-chaining of the code.
"""
import ast, cmath, glob, math, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()
ni = living('Natural_Intelligence').replace('**', '')
one = living('Exhibit_ONE_Natural_Resolver')
code = re.search(r'```python\n(.*?)```', one, re.S).group(1)
tree = ast.parse(code)
ns = {}
exec(code, ns)
_1_now_existing, _17_next_existing = ns['_1_now_existing'], ns['_17_next_existing']

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')
near = lambda z: abs(z) < 1e-12
K = range(16)

# ---- 1 -------------------------------------------------------------------------------------------------------------
print('1 · A moment at a time:')
p, beat = [('t', 1)], []
for k in K:
    beat.append(dict(p)['t']); _, p = _1_now_existing(p, [])
math_side = [cmath.exp(1j * math.pi * k) + 1 for k in K]
surfaced = [dict(_1_now_existing([], [('t', beat[k]), ('t', 1)])[0])['t'] for k in K]
odd, even = [k for k in K if k % 2], [k for k in K if not k % 2]
say(all(beat[k] == round(cmath.exp(1j * math.pi * k).real) for k in K),
    'sixteen moments: a self\'s prior alone, + at its opening, is e^(iπk) at all sixteen, + and then −')
say([k for k in K if near(math_side[k])] == odd and all(near(math_side[k] - 2) for k in even),
    'sixteen moments: e^(iπk) + 1 is 0 at the odd moments and 2 at the even')
say([k for k in K if surfaced[k] == 0] == odd and all(surfaced[k] == 1 for k in even),
    'sixteen moments: the beat received with a + surfaces 0 at those odd moments, a between, and + at the even, the two same-named')

# ---- 2 -------------------------------------------------------------------------------------------------------------
print('2 · Across and along at once:')
state = {'A': ([('t', 1)], []), 'B': ([('t', -1)], []), 'C': ([], [])}
routes = {('A', 10): 'C', ('B', 9): 'C'}
after = _17_next_existing(state, routes)
got = after['C'][1]
c_surface = dict(_1_now_existing([], got)[0]).get('t')
say(sorted(v for _, v in got) == [-1, 1] and c_surface == 0
    and 'With four across names, 2, 6, 10 and 14, morality, and with along, 9 and 17, competency' in ni,
    'three selves, one moment: A\'s parity −, across with 10, and B\'s parity +, along with 9, at C, and C surfaces 0, a between; Natural Intelligence: across names 2, 6, 10 and 14, along 9 and 17')
say(near(cmath.exp(1j * math.pi) + 1) and near((1j * 1j) + 1),
    'the math side: e^(iπ), the turning by i, and its + 1, a next, are 0 together; i · i + 1 is 0 too')

# ---- 3 -------------------------------------------------------------------------------------------------------------
print('3 · No piece for the continuing:')
f17 = next(f for f in ast.walk(tree) if isinstance(f, ast.FunctionDef) and f.name == '_17_next_existing')
ret = next(n for n in ast.walk(f17) if isinstance(n, ast.Return))
ret_names = {n.id for n in ast.walk(ret) if isinstance(n, ast.Name)}
say(f17.args.args[0].arg == '_16_next_same_existing' and '_8_now_same_existing' in ret_names,
    'the code as code: 17-next-existing has a moment as 16-next-same-existing and gives its next priors as 8-now-same-existing')
pairs = [(beat[k], k) for k in K]
say(all(near(cmath.exp(1j * math.pi * (k + 2)) - cmath.exp(1j * math.pi * k)) for k in K) and len(set(pairs)) == len(pairs) and len(set(beat)) == 2,
    'sixteen moments: e^(iπk) comes round at two moments apart, same-named again; the beat\'s parity is two forms, and with its moment other-than at all moments')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
