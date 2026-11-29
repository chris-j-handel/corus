"""A partner's saying of 28 November, executed: observing, possibling and discovering, other-than adding, multiplying
and raising to a power, resolving Euler's formula co-sequentially; and the formula's turning with its moment, a cycle
at the parities and a spiral at the moments. Reads Exhibit ONE Natural Resolver, its code, and Natural Mathematics'
part 2.3 from the newest living files at ROOT; writes no file; decides nothing. Each answer is all or none at all.

Use: python3 -I incoming/v410euler/instruments/the_resolver_other_than_the_three_operations_a_spiral_at_the_moments.py <root>

What is executed here, each by its own lines:
  1  Exhibit ONE's code read as code: no adding, multiplying, raising, dividing or taking away of one value with
     another anywhere in it; a parity's only move an inverting, the sign of 1; its is-or-is-nots comparisons alone.
  2  Its three names' functions and what they take: 1-now-existing with 3-now-co-observing and 2-now-possibling,
     9-next-co-discovering with 10-next-co-possibling and 5-now-co-existing, 17-next-existing with
     16-next-same-existing and 5-now-co-existing: observing, possibling and discovering, with same-existing.
  3  The formula's moves made by that code, with no operation: the right spiral step, both parities inverting, and
     one with its −1 received together surfacing 0.
  4  A cycle at the parities and a spiral at the moments: a spiral of one's pair of parities again after four
     moments, and its pair with its moment other-than at all moments; with it, the math side's i to the n with n,
     Natural Mathematics 2.3's own: a sequence (iⁿ, n) reaches no pair twice.

By a partner's saying of 29 November at v410primes, the method is pattern matching universes of betweens: a line here
is a pattern matched, is or is-not, with its universe named in the line, the moments or numbers one by one, or all
of them by a co-chaining of the code; exploring the code as code is with all of it.
"""
import ast, glob, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()
one = living('Exhibit_ONE_Natural_Resolver')
four = living('Exhibit_FOUR_Natural_Mathematics')
code = re.search(r'```python\n(.*?)```', one, re.S).group(1)
tree = ast.parse(code)
ns = {}
exec(code, ns)
_1_now_existing, _17_next_existing = ns['_1_now_existing'], ns['_17_next_existing']

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')

# ---- 1 -------------------------------------------------------------------------------------------------------------
print('1 · Exhibit ONE\'s code, read as code:')
binary = [n for n in ast.walk(tree) if isinstance(n, (ast.BinOp, ast.AugAssign))]
say(binary == [], 'no adding, multiplying, raising, dividing or taking away of one value with another anywhere in the code')
unary = [n for n in ast.walk(tree) if isinstance(n, ast.UnaryOp)]
say(len(unary) == 2 and all(isinstance(n.op, ast.USub) and isinstance(n.operand, ast.Constant) and n.operand.value == 1 for n in unary),
    'a parity\'s one move is an inverting: the code\'s only sign is the − of −1, twice, and on nothing else')
kinds = {type(o).__name__ for n in ast.walk(tree) if isinstance(n, ast.Compare) for o in n.ops}
say(kinds <= {'Gt', 'NotEq', 'Eq', 'Is', 'In'} and len(kinds) > 0,
    'its is-or-is-nots are comparisons alone: is a parity +, is it 0, are two parities other-than, is a bi-coupling of 5')

# ---- 2 -------------------------------------------------------------------------------------------------------------
print('2 · Its three names\' functions, and what each takes:')
defs = {n.name: [a.arg for a in n.args.args] for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
say(defs == {'_1_now_existing': ['_3_now_co_observing', '_2_now_possibling'],
             '_9_next_co_discovering': ['_10_next_co_possibling', '_5_now_co_existing'],
             '_17_next_existing': ['_16_next_same_existing', '_5_now_co_existing']},
    '1-now-existing takes 3-now-co-observing and 2-now-possibling; 9-next-co-discovering takes 10-next-co-possibling and 5-now-co-existing; 17-next-existing takes 16-next-same-existing and 5-now-co-existing')
ret = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == '_1_now_existing'][0].body[-1]
say(isinstance(ret, ast.Return) and '_10_next_co_possibling' in ast.unparse(ret) and '_11_next_co_observing' in ast.unparse(ret),
    '1-now-existing gives back 10-next-co-possibling and 11-next-co-observing: a self\'s moment is observing and possibling in, possibling and observing out')
say('Four-cycling is observing prior-existing, possibling now-existing, discovering next-existing and same-existing.' in one,
    'Exhibit ONE says the four-cycling in that order: observing prior-existing, possibling now-existing, discovering next-existing and same-existing')

# ---- 3 -------------------------------------------------------------------------------------------------------------
print('3 · The formula\'s moves, made by that code with no operation:')
def spiral_of_one(prior, moments):
    p, got, pri, states = [('x', prior)], [], [], []
    for _ in range(moments):
        states.append((tuple(p), tuple(q for q in got if q[1] != 0)))
        s, n = _1_now_existing(p, got)
        pri.append(dict(p)['x'])
        got, p = s, n
    return pri, states
pri, states = spiral_of_one(-1, 14)
pairs = [(pri[m], pri[m + 1]) for m in range(1, 13)]
say(all(pairs[m + 1] == (pairs[m][1], -pairs[m][0]) for m in range(10)), 'the right spiral step: a pair (x, y) to (y, −x), moment by moment')
say(all(pairs[m + 2] == (-pairs[m][0], -pairs[m][1]) for m in range(10)), 'two moments on, both parities inverting: −1')
s, _ = _1_now_existing([], [('one', 1), ('one', -1)])
say(dict(s)['one'] == 0, 'one and its −1, received together, surface 0')

# ---- 4 -------------------------------------------------------------------------------------------------------------
print('4 · A cycle at the parities, a spiral at the moments:')
say(all(pairs[m + 4] == pairs[m] for m in range(8)) and states[5] == states[1],
    'the living side: the pair of parities is again what it was after four moments, and the state with it')
points = [(pairs[m], m) for m in range(12)]
say(len(set(points)) == len(points), 'the living side: the pair with its moment is other-than at all moments, twelve moments')
def mul(p, q): return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
ipow = [(1, 0)]
for _ in range(15): ipow.append(mul(ipow[-1], (0, 1)))
say(all(ipow[n + 4] == ipow[n] for n in range(12)) and len({(ipow[n], n) for n in range(16)}) == 16,
    'the math side: i to the n is again after four, and with n no pair twice, sixteen n')
say('a sequence (iⁿ, n) reaches no pair twice' in four and 'Four right spiral steps reach 1 again by parities, and by moments they reach none again' in four,
    'Natural Mathematics 2.3 says it: four right spiral steps reach 1 again by parities, and by moments none again')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
