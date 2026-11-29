"""The eight pieces of Euler's formula, 0, 1, i, e, pi, adding, multiplying and raising to a power, with Natural
Naming's ten unchangeables, 4.9: an unchangeable with its name now and its name 8 up next. Reads Natural Naming,
Natural Intelligence and this folder's bridge table and math page from ROOT; writes no file; decides nothing. Each
answer is all or none at all.

Use: python3 -I incoming/v410euler/instruments/the_eight_pieces_with_the_ten_unchangeables.py <root>

What is executed here, each by its own lines:
  1  Natural Naming 4.9's ten unchangeables, read from the living file: a name now from 1 to 8 and its name 8 up
     next apiece; 8 and 6 with one, 7 and 5 with two, as the part says.
  2  The bridge table's eight pieces, a row apiece: the unchangeable its cell names is Natural Naming's word for word,
     with its two names, the now name and the next name 8 up.
  3  Eight pieces with eight unchangeables, none twice; their now names 1 to 7; no piece with a same-existing fixed
     as a store, 8 and 16, nor with a middle fixed as an end.
  4  The math side's grounds of the two said on 29 November: multiplying, m times n enumerating an m by n space,
     and m times S(n) is m times n and m, repeated adding; raising to a power, m to the S(n) is m to the n times m,
     a next power from the one behind, and exp(0) = 1 and exp(x + 1) = e exp(x), exp by its own series; both at
     across names, 2, 6, 10 and 14.

By a partner's saying of 29 November at v410primes, the method is pattern matching universes of betweens: a line here
is a pattern matched, is or is-not, with its universe named in the line; a candidate is said with its is and its
is-not, and its ground is its executing and its cohering.
"""
import glob, math, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()
nn = living('Exhibit_TWENTY_Natural_Naming')
ni = living('Natural_Intelligence').replace('**', '')
here = os.path.join(R, 'incoming', 'v410euler')
bridge = open(os.path.join(here, 'Euler_s_formula_the_bridge_table_between_its_two_sides.md'), encoding='utf-8').read()
math_page = open(os.path.join(here, 'Euler_s_formula_math_explaining_the_stable_form_from_its_givens.md'), encoding='utf-8').read()

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')

# ---- 1 -------------------------------------------------------------------------------------------------------------
print('1 · Natural Naming 4.9, the ten unchangeables:')
part = nn[nn.find('## 4.9 Ten unchangeables'):]
part = part[:part.find('\n## ', 5)]
body = part[part.find('Each entry:'):part.find('Dilemma, paradox')]
ten = {}
for e in re.split(r'\n- \*\*', body)[1:]:
    b = re.search(r'\*b\* (\d+)-([a-z-]+) · (\d+)-([a-z-]+), (\w+)', e)
    ten[e[:e.find('**')]] = (int(b.group(1)), f'{b.group(1)}-{b.group(2)}', int(b.group(3)), f'{b.group(3)}-{b.group(4)}')
nows = [v[0] for v in ten.values()]
say(len(ten) == 10 and all(v[2] == v[0] + 8 for v in ten.values()) and sorted(set(nows)) == list(range(1, 9)),
    'ten unchangeables, a name now from 1 to 8 and its name 8 up next apiece')
say(nows.count(8) == nows.count(6) == 1 and nows.count(7) == nows.count(5) == 2
    and '8-now-same-existing, a self\'s next prior between moments, and 6-now-co-possibling, parities sharing across, each have one of ten, and 7-now-observing and 5-now-co-existing each have two.' in nn,
    'Natural Naming: 8 and 6 have one of ten apiece, and 7 and 5 two apiece')
say('Each of ten is with its name, now, and its name 8 up, next' in nn.replace('**', ''),
    'Natural Naming: each of ten is with its name, now, and its name 8 up, next')

# ---- 2 -------------------------------------------------------------------------------------------------------------
print('2 · The bridge table\'s eight pieces, a row apiece:')
rows = {r.split(' | ')[0].lstrip('| ').split(':')[0]: r.split(' | ')[2] for r in bridge.split('\n') if r.startswith('| ') and r.count(' | ') >= 3}
pieces = {'0': '0', '1': '1', 'i': 'i', 'e': 'e', 'π': 'π', '+': '+', '×': '×', 'exp': 'exp'}
found = {}
for p in pieces:
    cell = rows.get(p, '')
    hit = [u for u in ten if cell.lower().startswith(u) and f'{ten[u][1]} · {ten[u][3]}' in cell]
    found[p] = hit[0] if len(hit) == 1 else None
say(all(found.values()), 'all eight cells name an unchangeable of Natural Naming 4.9 word for word, with its now name and its next name: '
    + '; '.join(f'{p} {found[p]}' for p in pieces if found[p]))

# ---- 3 -------------------------------------------------------------------------------------------------------------
print('3 · Eight pieces, eight unchangeables:')
used = [found[p] for p in pieces]
say(None not in used and len(set(used)) == 8, 'eight unchangeables, none twice')
say(None not in used and sorted({ten[u][0] for u in used}) == list(range(1, 8)) and sorted(set(ten) - set(used)) == ['a middle fixed as an end', 'a same-existing fixed as a store'],
    'their now names 1 to 7; no piece with 8-now-same-existing and 16-next-same-existing, a same-existing fixed as a store, nor with a middle fixed as an end')

whole_cell, eq_cell = rows.get('The identity as a whole', ''), rows.get('=', '')
say(whole_cell.startswith('A middle fixed as an end') and eq_cell.startswith('A same-existing fixed as a store')
    and f"{ten['a middle fixed as an end'][1]} · {ten['a middle fixed as an end'][3]}" in whole_cell
    and f"{ten['a same-existing fixed as a store'][1]} · {ten['a same-existing fixed as a store'][3]}" in eq_cell,
    'with a partner\'s is of 29 November, the two left: the identity whole with a middle fixed as an end, and the equality with a same-existing fixed as a store; ten rows, ten unchangeables, none twice')

# ---- 4 -------------------------------------------------------------------------------------------------------------
print('4 · The math side\'s grounds of multiplying and raising to a power:')
say(all(len([(a, b) for a in range(m) for b in range(n)]) == m * n and m * (n + 1) == m * n + m for m in range(13) for n in range(13))
    and 'm · S(n) := m · n + m' in math_page,
    'multiplying: m × n enumerates an m by n space, 0 to 12, and m · S(n) = m · n + m, repeated adding: space-enumerating, a bound fixed as a last')
def exp(z, terms=60):
    s, t = 0, 1
    for n in range(terms):
        s += t; t = t * z / (n + 1)
    return s
e = exp(1)
say('m^S(n) := m^n · m' in math_page and 'e^z := exp(z)' in math_page and all(m ** (n + 1) == m ** n * m for m in range(13) for n in range(13))
    and exp(0) == 1 and all(abs(exp(x + 1) - e * exp(x)) < 1e-12 * max(1, abs(e * exp(x))) for x in [k / 4 for k in range(-12, 13)]),
    'raising to a power: m^S(n) = m^n · m, a next power from the one behind, 0 to 12; exp(0) = 1, and exp(x + 1) = e · exp(x) at x from −3 to 3 by quarters, exp by its own series: origin-seeking, a source fixed from behind')
across = {2, 6, 10, 14}
say('With four across names, 2, 6, 10 and 14, morality' in ni and {ten[found['×']][0], ten[found['×']][2]} <= across and {ten[found['exp']][0], ten[found['exp']][2]} <= across
    and 'multiplying across' in bridge,
    'both at across names: × at 6 and 14, raising to a power at 2 and 10, with a partner\'s word, multiplying across')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
