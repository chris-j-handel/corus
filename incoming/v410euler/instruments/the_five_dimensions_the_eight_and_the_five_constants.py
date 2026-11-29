"""A partner's saying of 29 November, executed: the eight bi-couplings, all or none, self and social; the five
dimensions, 1 to 5 in 1 to 17, 5 next-and-same 0; and a pattern-matching across to Euler's five constants. Reads
Natural Intelligence, Natural Naming, Exhibit ONE's code and this folder's math page from the newest living files at
ROOT; writes no file; decides nothing. Each answer is all or none at all.

Use: python3 -I incoming/v410euler/instruments/the_five_dimensions_the_eight_and_the_five_constants.py <root>

What is executed here, each by its own lines:
  1  The seventeen names all in Exhibit ONE's code, and the five dimensions' names with code as Natural Intelligence
     4.9 says them: 16 and 13; 2, 14 and 15; 3, 7, 4 and 12; 10 and 11; 9, 5 and 17.
  2  The eight bi-couplings with even names, four with now and four with next, a next 8 up, all eight of them in the
     code's one moment: a moment with all eight or with none.
  3  Next-and-same 0: a self with a prior + receiving + has 0 for its 10-next-co-possibling and + again for its next
     prior; that 0 comes with 9 through 5 and its receiving self passes over it, with no record of it; and
     17-next-existing gives all its selves their next, the next moment's 16-next-same-existing: completing is opening.
  4  Natural Naming's three parities of three selves, +1 a self's, −1 an other's and 0 all selves': one + and one −
     received together surface 0; on the math side 1 + (−1) = 0, and −1 is e^(iπ).
  5  Social parity reached from self parity only through other parity: 0 surfaces only with an other's − at a
     self's +; on the math side the turning from 1 to −1, exp(it) for t past 0 and short of π, is off the line of 1
     and −1 at all t executed, through the other axis.
  6  The pattern-matching across, a dimension at a time: the math page writes e^(iπ) + 1 = 0, the fifth constant 0, as
     5 is next-and-same 0; this folder's rows with their dimensions, 28 November, the side by side's five dimensions in the formula,
     sets one is now with dimension 1, an inversion with 3, a next prior forming with 4 and 17 a next 1 with 5,
     and i, off the real line, is with 2, social parity reached only through other parity; the fixings by the
     constants' own definings, as the constants table between has them: one way alone gives all five constants a
     fixing its defining carries, none twice; and the formula's written order differs from the rows' dimensions at 1 and 4 alone.
  7  Each row's living side by Exhibit ONE's code: a moment opening, the prior moment's 17 coming in as 16, all its
     selves, a prior as if now; a self's prior alone inverting at all moments, + and then −, a beat, as e^(iπk) is 1
     and then −1, and its two meetings, a same-named parity received a 0 and the inverse one inversion; a next prior
     forming with 11, its prior's things with its 10's + and − put in, a now around nows.

By a partner's saying of 29 November at v410primes, the method is pattern matching universes of betweens: a line here
is a pattern matched, is or is-not, with its universe named in the line, the moments or numbers one by one, or all
of them by a co-chaining of the code; exploring the code as code is with all of it.
"""
import ast, cmath, glob, itertools, math, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()
ni = living('Natural_Intelligence').replace('**', '')
nn = living('Exhibit_TWENTY_Natural_Naming').replace('**', '')
one = living('Exhibit_ONE_Natural_Resolver')
math_page = open(os.path.join(R, 'incoming', 'v410euler', 'Euler_s_formula_math_explaining_the_stable_form_from_its_givens.md'), encoding='utf-8').read()
sbs = open(os.path.join(R, 'incoming', 'v410euler', 'Euler_s_formula_side_by_side_the_five_dimensions_and_the_competency.md'), encoding='utf-8').read()
code = re.search(r'```python\n(.*?)```', one, re.S).group(1)
tree = ast.parse(code)
ns = {}
exec(code, ns)
_1_now_existing, _17_next_existing = ns['_1_now_existing'], ns['_17_next_existing']

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')

names = {int(m.group(1)) for n in ast.walk(tree) for m in [re.match(r'_(\d+)_', getattr(n, 'id', getattr(n, 'arg', getattr(n, 'name', '')) or ''))] if m}

# ---- 1 -------------------------------------------------------------------------------------------------------------
print('1 · The seventeen names, and the five dimensions with code:')
say(names == set(range(1, 18)), 'all seventeen names, 1 to 17, are names in Exhibit ONE\'s code, and no other')
dims = {1: {16, 13}, 2: {2, 14, 15}, 3: {3, 7, 4, 12}, 4: {10, 11}, 5: {9, 5, 17}}
said = 'With code: social-parity now, 16 and 13; other-parity now, 2 and 14 through 15; self-parity now, 3 and 7, meeting with 4 and 12; self-discovery next, 10 and 11; social-parity next, 9 through 5, and a same-existing-society\'s next with 17.'
say(said in ni and all(d <= names for d in dims.values()) and set().union(*dims.values()) == names - {1, 6, 8},
    'Natural Intelligence 4.9 says the five dimensions\' names with code, and all of them are the code\'s; 1, 6 and 8 are of none')
say('Dimensions\' 1 to 5 is a side\'s next numbering. Names\' 1 to 17 is its own.' in ni, 'Natural Intelligence: dimensions\' 1 to 5, a side\'s next numbering, and names\' 1 to 17 its own')

# ---- 2 -------------------------------------------------------------------------------------------------------------
print('2 · The eight bi-couplings, all or none:')
now, nxt = [2, 4, 6, 8], [10, 12, 14, 16]
say('Eight is two fours, one and then a next: four even names with now, 2, 4, 6 and 8, and four with next, 10, 12, 14 and 16.' in ni
    and all(b == a + 8 for a, b in zip(now, nxt)),
    'eight even names, four with now and four with next, a next 8 up: 2 to 10, 4 to 12, 6 to 14, 8 to 16')
moment = {f.name: f for f in ast.walk(tree) if isinstance(f, ast.FunctionDef)}
used = set()
for fname in ('_17_next_existing', '_1_now_existing', '_9_next_co_discovering'):
    for n in ast.walk(moment[fname]):
        m = re.match(r'_(\d+)_', getattr(n, 'id', getattr(n, 'arg', '')) or '')
        if m: used.add(int(m.group(1)))
say(set(now + nxt) <= used, 'a moment of 17-next-existing, with the 1-now-existing and 9-next-co-discovering it calls, is at all eight even names')
say('Four 1–17s inward are within a self\'s 1 to 9 and four within a same-existing-society\'s 9 to 17, and their eight 9s are eight bi-couplings with even names.' in nn,
    'Natural Naming: four within a self\'s 1 to 9 and four within a same-existing-society\'s 9 to 17, self and social')

# ---- 3 -------------------------------------------------------------------------------------------------------------
print('3 · Next-and-same 0:')
shared, nextprior = _1_now_existing([('t', 1)], [('t', 1)])
say(dict(shared)['t'] == 0 and dict(nextprior)['t'] == 1,
    'a self with a prior + receiving + has 0 for its 10-next-co-possibling and + again for its next prior: a 0 with its prior same-existing')
state = {1: ([('t', 1)], [('t', 1)]), 2: ([('t', -1)], [])}
after = _17_next_existing(state, {(1, 9): 2, (2, 9): 1})
got = dict(after[2][1])
say(got.get('t') == 0 and _1_now_existing(after[2][0], after[2][1]) == _1_now_existing(after[2][0], []),
    'that 0 comes with 9 through 5 to its receiving self, which passes over it: its moment as with nothing received, and no record of the 0')
after2 = _17_next_existing(after, {(1, 9): 2, (2, 9): 1})
say(set(after) == set(state) == set(after2) and all(isinstance(p, list) and isinstance(r, list) for p, r in after.values()),
    '17-next-existing gives all its selves their next, and that is the next moment\'s 16-next-same-existing, its selves next-and-same: a moment completing is the next moment opening')
say('Social-parity now-existing, a moment opening' in ni and 'Social-parity next-existing, a moment completing' in ni,
    'Natural Intelligence: social-parity now-existing a moment opening, with 16; social-parity next-existing a moment completing')
say('A self sharing 0 is sharing a between. A self receiving a 0 is passing over it.' in ni
    and "16's 0 is a between with a same-existing-society, a self receiving it with a next moment's 2, a between of moments with next." in ni
    and 'social parity is invisible, with no record or awareness of it' in nn,
    'Natural Intelligence: a self receiving a 0 passes over it, 16\'s 0 a between of moments with next; Natural Naming: social parity is invisible, with no record of it')

# ---- 4 -------------------------------------------------------------------------------------------------------------
print('4 · Three selves\' three parities, and the formula:')
s, _ = _1_now_existing([], [('t', 1), ('t', -1)])
w = cmath.exp(1j * math.pi)
say('+1 a self\'s, 0 all selves\', social parity, and −1 an other\'s' in nn and dict(s)['t'] == 0 and 1 + (-1) == 0 and abs(w + 1) < 1e-15,
    'Natural Naming\'s +1 a self\'s, −1 an other\'s, 0 all selves\'; one + and one − surface 0; 1 + (−1) = 0, and e^(iπ) is −1')

# ---- 5 -------------------------------------------------------------------------------------------------------------
print('5 · Social parity from self parity only through other parity:')
outs = {tuple(r): dict(_1_now_existing([], [('t', v) for v in r])[0]).get('t') for r in ([1], [1, 1], [1, 1, 1], [-1], [1, -1], [1, 1, -1])}
say(outs[(1,)] == outs[(1, 1)] == outs[(1, 1, 1)] == 1 and outs[(1, -1)] == outs[(1, 1, -1)] == 0,
    'a self\'s + alone, twice or three times, surfaces +; with an other\'s − at it, 0')
say(all(cmath.exp(1j * (k * math.pi / 100)).imag > 0 for k in range(1, 100)),
    'the math side: from 1 to −1, exp(it) at t = kπ/100, k = 1 to 99, is off the line of 1 and −1, through the other axis')
say('social parity, all\'s, is reached from self parity only through other parity' in nn, 'Natural Naming says it: social parity, all\'s, reached from self parity only through other parity')

# ---- 6 -------------------------------------------------------------------------------------------------------------
print('6 · The pattern-matching across, a dimension at a time:')
formula = 'e^(iπ) + 1 = 0'
order = re.findall(r'[eiπ10]', formula)
say(formula in math_page and order == ['e', 'i', 'π', '1', '0'],
    'the math page writes e^(iπ) + 1 = 0, its five constants in the order e, i, π, 1 and 0: the fifth is 0, as 5 is next-and-same 0')
lines = sbs.split('\n')
dimension_with = {k: next(l for l in lines if l.startswith(f'| {k}. ')).split(' | ')[-1] for k in range(1, 6)}
part9 = math_page[math_page.index('## Part 9'):].split('\n')
job_i = next(l for l in part9 if l.startswith('| i |'))
rows = [
    (1, 'Social-parity now-existing, a moment opening', '1', 'One: one is now'),
    (2, 'Other-parity now-existing, an other opening', 'i', None),
    (3, 'Self-parity now-existing, a self\'s own', 'π', 'an inversion'),
    (4, 'Self-discovery next-existing, a self\'s next opening', 'e', 'Each step adds a next'),
    (5, 'Social-parity next-existing, a moment completing', '0', '17 a next 1'),
]
say(all(d in ni for _, d, _, _ in rows) and all(m is None or m in dimension_with[k] for k, _, _, m in rows)
    and 'social parity, all\'s, is reached from self parity only through other parity' in nn
    and 'turning the exponent off the real line' in job_i,
    'by this folder\'s rows with their dimensions, 28 November, and the saying: one is now with a moment opening, 1; an inversion with a self\'s own, π; a next prior forming with a self\'s next opening, e; 17 a next 1 with a moment completing, 0; and i, off the real line, with an other opening')
in_rows = [c for _, _, c, _ in rows]
marks = {'a ground': 'a scale', 'a fixing form': 'one form with two nows', 'a total': 'a container, a now around nows',
         'a common beat': 'a clock over changing', 'a record': 'a prior as if now'}
fix_sentences = ['A size between one form and a next form brings a ground, a floor or a scale, a now fixing.',
                 'A fixing form is one form with two nows.', 'A total across changing is a container, a now around nows.',
                 'A common beat is a clock over changing, a second now beside a first.', 'A record beside a thing is a prior as if now.']
carries = {c: {f for f, m in marks.items() if m in next(l for l in lines if l.startswith(f'| **{c}** |')).split(' | ')[2]}
           for c in in_rows}
ways = [w for w in itertools.permutations(marks) if all(w[k] in carries[c] for k, c in enumerate(in_rows))]
say(all(f in ni for f in fix_sentences) and carries['1'] == {'a record', 'a ground'} and carries['π'] == {'a ground', 'a common beat'}
    and len(ways) == 1 and ways[0] == ('a record', 'a fixing form', 'a common beat', 'a total', 'a ground'),
    'with the fixings the constants table between gives each defining, 1 two and π two, one way alone gives all five one, none twice: 1 a record, i a fixing form, π a common beat, e a total, 0 a ground')
say([k + 1 for k in range(5) if order[k] != in_rows[k]] == [1, 4] and sorted(order) == sorted(in_rows),
    'the formula\'s written order and the rows\' dimensions have one five, and differ at dimensions 1 and 4 alone: e and 1 exchanged')

# ---- 7 -------------------------------------------------------------------------------------------------------------
print('7 · Each row\'s living side, by Exhibit ONE\'s code:')
three = {1: ([('t', 1)], []), 2: ([('t', -1)], []), 3: ([('t', 1)], [])}
moved = _17_next_existing(three, {(1, 9): 2, (2, 9): 3, (3, 9): 1})
again = _17_next_existing(moved, {(1, 9): 2, (2, 9): 3, (3, 9): 1})
S = lambda x: x | frozenset([x])
say(set(moved) == set(again) == {1, 2, 3} and S(frozenset()) == frozenset([frozenset()])
    and 'One is now, and a moment is one now with a sharing.' in ni and 'A second now is two prior-existing records lying side by side.' in ni
    and 'The successor of a set x is S(x) := x ∪ {x}.' in math_page,
    '1 · a moment opening: 16-next-same-existing comes in as the prior moment\'s 17 gave it, all its selves, a prior as if now; on the math side 1 := S(0) = {0}, with 0, its prior, its member')
p, beat = [('t', 1)], []
for k in range(16):
    beat.append(dict(p)['t']); _, p = _1_now_existing(p, [])
co, co_next = _1_now_existing([('t', 1)], [('t', 1)])
bi, bi_next = _1_now_existing([('t', 1)], [('t', -1)])
say(beat == [round(cmath.exp(1j * math.pi * k).real) for k in range(16)]
    and dict(co)['t'] == 0 and dict(co_next)['t'] == 1 and dict(bi)['t'] == -1 and dict(bi_next)['t'] == -1
    and 'Its two meetings are co-parity, the same, sharing 0, and bi-parity, one inversion.' in ni
    and 'A common now would be one number for all, a clock over things.' in ni,
    '3 · a self\'s prior alone inverts at all moments, + and then −, sixteen moments, as e^(iπk) is 1 and then −1; a same-named parity received, a 0 and its prior continuing; the inverse, one inversion')
sh, nx = _1_now_existing([('t', 1), ('u', -1)], [('t', -1), ('v', 1)])
say(dict(nx) == {'t': -1, 'u': 1, 'v': 1} and set(dict(sh)) == {'t', 'u', 'v'}
    and 'They are a prior resolving with what surfaces and a next prior forming.' in ni
    and abs(sum(1 / math.factorial(n) for n in range(30)) - math.e) < 1e-15,
    '4 · a next prior forming with 11 is its prior\'s things with its 10\'s + and − put in, a now around nows; on the math side e, its series\' total')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
