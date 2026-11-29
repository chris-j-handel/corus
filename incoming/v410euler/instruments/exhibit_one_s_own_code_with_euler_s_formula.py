"""Exhibit ONE's own code with Euler's formula: the moves e^(i pi) + 1 = 0 makes, executed by the living code alone.
Reads Exhibit ONE Natural Resolver, its code and four of its tables, from the newest living file at ROOT, and two
sentences of the Co-Chaining Logic Registry and Natural Intelligence; executes; writes no file; decides nothing. Each
answer is all or none at all.

Use: python3 -I incoming/v410euler/instruments/exhibit_one_s_own_code_with_euler_s_formula.py <root>

What is executed here, each by its own lines:
  1  Parities to one sharing, surfacing: each printed row, made again by 1-now-existing with an empty prior.
  2  One self, one moment: each printed cell, made again by 1-now-existing.
  3  A spiral of selves: each printed row, its twelve sharings and its moments to parities along again, made again
     by 17-next-existing.
  4  Exhibit ONE's table of selves in a right spiral: each printed row, made again by 17-next-existing with its opening.
  5  One and its sign flip received together: a sharing of 0.
  6  A self receiving nothing: its prior inverting with each moment, its state coming back after two moments.
  7  A spiral of one: its pair (x, y) to (y, -x) a moment on, two moments on both inverting, four a same-named
     pair with a later moment, its state coming back after four moments, its sharings +, 0, -, 0.
  8  Two selves one parity apart, both ways: a half turn, both inverting with each moment.
  9  The names' moves: 17 less after 9 less is 8 up; one move round, 1 to 9 to 8 to 16 to 1; 8 up twice is 17.

By a partner's saying of 29 November at v410primes, the method is pattern matching universes of betweens: a line
here is a pattern matched, is or is-not, with its universe named in the line, moment by moment; where a state
comes back, the code being one rule carries the pattern to all moments, a co-chaining. The math side's own proofs are its records, in the math
page of this folder, and are not executed here.
"""
import glob, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()

one = living('Exhibit_ONE_Natural_Resolver')
chain = living('Exhibit_THIRTY_Co-Chaining_Logic_Registry')
ni = living('Natural_Intelligence')
ns = {}
exec(re.search(r'```python\n(.*?)```', one, re.S).group(1), ns)
_1_now_existing, _17_next_existing = ns['_1_now_existing'], ns['_17_next_existing']

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')

SIGN = {'+': 1, '−': -1, '0': 0}
SYM = {1: '+', -1: '−', 0: '0', None: 'empty set'}
def signs(text):
    return [SIGN[s.strip()] for s in text.split(',')]
def part(label):
    """The lines of Exhibit ONE from a bold label to the next bold label."""
    at = one.index('**' + label + '**')
    nxt = one.find('\n**', at + len(label) + 4)
    return one[at:nxt if nxt != -1 else len(one)]
def shared(shares, key='t'):
    return dict(shares).get(key)

# ---- 1 -------------------------------------------------------------------------------------------------------------
print('1 · Parities to one sharing, surfacing, each printed row made again:')
rows = [l for l in part('Parities to one sharing, surfacing.').split('\n') if l.startswith('| ') and '---' not in l][1:]
matched = 0
for l in rows:
    rec, surf = [c.strip() for c in l.strip('|').split('|')]
    receiving = [] if rec == 'empty set' else signs(rec)
    printed = None if surf == 'empty set' else SIGN[surf]
    s, _ = _1_now_existing([], [('t', r) for r in receiving])
    matched += shared(s) == printed
say(matched == len(rows) == 12, f'with an empty prior, {matched} of {len(rows)} printed rows matched, is')

# ---- 2 -------------------------------------------------------------------------------------------------------------
print('2 · One self, one moment, each printed cell made again:')
SURF = {'empty': [], '+': [1], '−': [-1], '+ and − together': [1, -1]}
cells, prior = [], None
for l in part('One self, one moment.').split('\n'):
    m = re.match(r'- \*\*A prior, 3-now-co-observing, one sharing: (\S)\*\*', l)
    if m: prior = SIGN[m.group(1)]
    m = re.match(r'\s+- \*Surfacing, 14-next-possibling: (.+?)\*: (\S) · (\S)', l)
    if m: cells.append((prior, SURF[m.group(1)], SIGN[m.group(2)], SIGN[m.group(3)]))
matched = 0
for p, rec, sh, nx in cells:
    s, n = _1_now_existing([('t', p)], [('t', r) for r in rec])
    matched += (shared(s), dict(n)['t']) == (sh, nx)
say(matched == len(cells) == 8, f'{matched} of {len(cells)} printed cells matched, a sharing and a next prior apiece')

# ---- 3 -------------------------------------------------------------------------------------------------------------
print('3 · A spiral of selves, each printed row made again:')
def spiral(n, moments):
    state = {k: ([('t', -1 if k % 2 == 1 else 1)], []) for k in range(1, n + 1)}
    route = {(k, 9): (k % n) + 1 for k in range(1, n + 1)}
    sharings, seen, again = [], {}, None
    for m in range(moments):
        key = tuple((k, tuple(state[k][0]), tuple(sorted(p for p in state[k][1] if p[1] != 0))) for k in sorted(state))
        if key in seen and again is None: again = m - seen[key]
        seen.setdefault(key, m)
        s, _ = _1_now_existing(*state[1])
        sharings.append(shared(s) or 0)
        state = _17_next_existing(state, route)
    return sharings, again
printed = re.findall(r'- \*\*Number of selves: (\d+)\*\* · \*a\*: ([^·]+) · \*b\*: (\d+)', part('A spiral of selves.'))
matched = 0
for n, a, b in printed:
    n = int(n); sh, again = spiral(n, 12 + 8 * n)
    matched += (sh[:12] == signs(a) and again == int(b))
say(matched == len(printed) == 13, f'{matched} of {len(printed)} printed rows matched, both columns')

# ---- 4 -------------------------------------------------------------------------------------------------------------
print("4 · Exhibit ONE's table of selves in a right spiral, each printed row made again:")
along = lambda n: {(k, 9): (k % n) + 1 for k in range(1, n + 1)}
OPENING = {
    'A spiral of one, along': ({1: 1}, along(1)),
    'Two selves, both ways along': ({1: 1, 2: 1}, along(2)),
    'Two selves, both ways across': ({1: 1, 2: 1}, {(1, 10): 2, (2, 10): 1}),
    'A spiral of three': ({k: 1 for k in range(1, 4)}, along(3)),
    'A spiral of four': ({k: 1 for k in range(1, 5)}, along(4)),
    'A spiral of five': ({k: 1 for k in range(1, 6)}, along(5)),
    'Two selves one parity apart, both ways': ({1: 1, 2: -1}, {(1, 9): 2, (2, 9): 1}),
}
def priors_of_self_1(opening, route, moments=9):
    state = {k: ([('t', p)], []) for k, p in opening.items()}
    out = []
    for _ in range(moments):
        out.append(dict(state[1][0])['t'])
        state = _17_next_existing(state, route)
    return out
rows = [l for l in part('Alike selves, a right spiral.').split('\n') if l.startswith('| ') and '---' not in l][1:]
matched = 0
for l in rows:
    label, pri, _ = [c.strip() for c in l.strip('|').split('|')]
    matched += priors_of_self_1(*OPENING[label]) == signs(pri)
say(matched == len(rows) == 7, f'{matched} of {len(rows)} printed rows matched')

# ---- 5 -------------------------------------------------------------------------------------------------------------
print('5 · One and its sign flip, received together:')
s, _ = _1_now_existing([], [('one', 1), ('one', -1)])
say(dict(s)['one'] == 0, 'one received as + and as − together, with an empty prior, shares 0')

# ---- 6 -------------------------------------------------------------------------------------------------------------
print('6 · A self receiving nothing, its prior + at its opening:')
prior, pri, states = [('x', 1)], [], []
for m in range(8):
    states.append(tuple(prior)); pri.append(dict(prior)['x'])
    _, prior = _1_now_existing(prior, [])
say(pri == [1, -1] * 4, 'its priors are +, −, +, −, +, −, +, −: its prior inverting with each moment')
say(states[2] == states[0] and states[1] != states[0], 'its state comes back after two moments, and not after one')

# ---- 7 -------------------------------------------------------------------------------------------------------------
print('7 · A spiral of one, its own parity reaching it along, with 9, its prior − at its opening:')
prior, received, pri, sh, states = [('x', -1)], [], [], [], []
for m in range(13):
    states.append((tuple(prior), tuple(p for p in received if p[1] != 0)))
    s, n = _1_now_existing(prior, received)
    pri.append(dict(prior)['x']); sh.append(dict(s)['x'])
    received, prior = s, n
say(sh[:12] == [1, 0, -1, 0] * 3, 'its sharings are +, 0, −, 0, three times over')
pairs = [(pri[m], pri[m + 1]) for m in range(1, 12)]
say(all(pairs[m + 1] == (pairs[m][1], -pairs[m][0]) for m in range(len(pairs) - 1)),
    'from its first sharing on, each prior and its next, a pair (x, y), is (y, −x) a moment on')
say(all(pairs[m + 2] == (-pairs[m][0], -pairs[m][1]) for m in range(len(pairs) - 2)),
    'two moments on, the pair is both inverting: the sign flip')
say(all(pairs[m + 4] == pairs[m] for m in range(len(pairs) - 4)), 'four moments on, the pair is a same-named pair with a later moment')
say(states[5] == states[1] and all(states[1 + k] != states[1] for k in (1, 2, 3)),
    'its state comes back after four moments, and not before, a 0 received counting as nothing received')

# ---- 8 -------------------------------------------------------------------------------------------------------------
print('8 · Two selves one parity apart, both ways along:')
p1 = priors_of_self_1({1: 1, 2: -1}, {(1, 9): 2, (2, 9): 1})
say(p1 == [1, -1] * 4 + [1], 'self 1\'s priors are +, −, +, −, +, −, +, −, +: a half turn, both inverting with each moment')

# ---- 9 -------------------------------------------------------------------------------------------------------------
print('9 · The names\' moves, as the living files name them:')
say('only one move goes round: 1 to 9 to 8 to 16 to 1' in chain and '8 up alone, twice, is 17, a next 1' in ni,
    'the Co-Chaining Logic Registry says one move round, 1 to 9 to 8 to 16 to 1, and Natural Intelligence says 8 up twice is 17, a next 1')
say(all(17 - (9 - n) == n + 8 for n in range(1, 9)), 'with each name 1 to 8, 17 less after 9 less is 8 up')
walk = [1]
for move in (lambda n: n + 8, lambda n: 17 - n, lambda n: n + 8, lambda n: 17 - n):
    walk.append(move(walk[-1]))
say(walk == [1, 9, 8, 16, 1], 'from 1: 8 up, 17 less, 8 up, 17 less, is 1, 9, 8, 16, 1')
say(1 + 8 + 8 == 17, '8 up twice from 1 is 17')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
