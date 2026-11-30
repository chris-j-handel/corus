"""The Hard Problem Registry's problems on the ten rows, both ways: a partner's saying of 30 November, 09:49, as said: *yes continue*,
to this session's offer of the turn before, the other registries' hard problems placed on the ten rows, the Hard Problem Registry first.

Use: python3 -I incoming/v410euler/instruments/the_hard_problems_on_the_ten_rows_both_ways.py <root>

Reads the living files and Exhibit ONE's code from ROOT; writes no file; decides nothing.
  1  The placing: Resolving the Hard Problem Registry carries the Hard Problem Registry's entries on the ten rows, each row headed
     by its two names in the resolver, now and 8 up, Natural Naming 4.9's, each entry's number and title the registry's own.
  2  Five problems whose statements numbers execute, one at each of five rows, each both ways: the field's own statement by
     numbers, with Euler's piece on its row as the model, and the living side by Exhibit ONE's code. Sorites, a between fixed as
     a cut; Levinthal's paradox, an opening fixed as a place; the aggregation of preferences, a sequencing fixed to one beat; the
     Collatz conjecture, a completing fixed as a last; Simpson's paradox, a two-way fixed to one side.
  3  The halting problem, a completing fixed as a last, both ways: the diagonal by numbers, and a self applied to itself in
     Exhibit ONE's code, a turn of four and never a last.
"""
import cmath, glob, itertools, math, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
bad = 0


def say(ok, label):
    global bad
    bad += not ok
    print(f'  {"is" if ok else "is-not"} · {label}')


def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()


def bare(t):
    return re.sub(r'\s+', ' ', t.replace('**', '').replace('*', ''))


x21, x22 = living('Exhibit_TWENTY-ONE_Hard_Problem_Registry'), living('Exhibit_TWENTY-TWO_Resolving_the_Hard_Problem_Registry')
nn = bare(living('Exhibit_TWENTY_Natural_Naming'))
code = {}
exec(re.search(r'```python\n(.*?)```', living('Exhibit_ONE_Natural_Resolver'), re.S).group(1), code)
_1_now_existing, _17_next_existing = code['_1_now_existing'], code['_17_next_existing']
PI = math.pi

# ---- 1 ------------------------------------------------------------------------------------------------------------
print('1 · The placing: the Hard Problem Registry\'s entries on the ten rows, by Resolving the Hard Problem Registry')
heads21 = {int(k): v_.strip() for k, v_ in re.findall(r'^## (\d+) (.+)$', x21, re.M)}
row, rows, place, outside = None, [], {}, {}
for line in x22.split('\n'):
    m = re.match(r'^# (\d+) (.+?) — (\d+)-[a-z-]+ and (\d+)-[a-z-]+\s*$', line)
    if m:
        row = m.group(2)
        rows.append((row, int(m.group(3)), int(m.group(4))))
        continue
    if line.startswith('# '):
        row = line[2:].strip()
    m = re.match(r'^## (\d+)\.\d+ (.+) · (\d+)\s*$', line)
    if m:
        (place if row in [r_[0] for r_ in rows] else outside)[int(m.group(3))] = (row, m.group(2).strip())
sec49 = nn[nn.index('## 4.9 Ten unchangeables, one name each'):nn.index('## 4.10 Prefixing with a position')]


def names_of(name):
    name = name[0].lower() + name[1:]
    name = name.replace(' fixing ', ' fixed ').replace('an observing fixed from behind', 'a coming fixed from behind')
    m = re.search(r'(\d+)-[a-z-]+ · (\d+)-[a-z-]+', sec49[sec49.index(name):])
    return int(m.group(1)), int(m.group(2))


counts = {r_[0]: sum(1 for v_ in place.values() if v_[0] == r_[0]) for r_ in rows}
words = sum(1 for k, (_, t_) in place.items() if heads21.get(k) == t_)
ok_place = len(rows) == 10 and all(names_of(r_[0]) == (r_[1], r_[2]) and r_[2] - r_[1] == 8 for r_ in rows)
ok_place &= len(place) == 255 and words == 254 and 172 in place and 172 not in heads21
ok_place &= set(heads21) - set(place) == {166} and 166 in outside and 155 in outside
ok_place &= 'Numbers 155 and 172 stand at no entry' in x21
say(ok_place,
    'Resolving the Hard Problem Registry carries 255 entries on the ten rows, each row headed by its two names, now and 8 up, as Natural Naming 4.9 '
    'has them: ' + '; '.join(f'{r_[0][0].lower() + r_[0][1:]}, {r_[1]} · {r_[2]}, {counts[r_[0]]}' for r_ in rows) + '. Of these, 254 carry the '
    'Hard Problem Registry\'s own number and title word for word, and 172 stands at the Resolving registry alone, as the Hard Problem Registry\'s '
    'form has it, *Numbers 155 and 172 stand at no entry*; its 166 stands at the Resolving registry\'s part 12, outside the ten, and 155 at its '
    'part 11. So the map of the hard problems is placed, by the living files\' own words')


def statement(k, prop='Statement.'):
    i = x21.index(f'\n## {k} ')
    e = x21[i:x21.index('\n## ', i + 5)]
    return bare(re.search(r'\*\*' + re.escape(prop) + r'\*\*(.*?)(?=\n\*\*|\n\*The|\Z)', e, re.S).group(1)).strip()


def spiral(n_, o):
    return {s_: ([('t', o[s_ - 1])], []) for s_ in range(1, n_ + 1)}, {(s_, 9): s_ % n_ + 1 for s_ in range(1, n_ + 1)}


def priors(st, n_):
    return tuple(dict(st[s_][0])['t'] for s_ in range(1, n_ + 1))


# ---- 2 ------------------------------------------------------------------------------------------------------------
print('2 · Five problems whose statements numbers execute, each both ways')

# Sorites, 1, a between fixed as a cut
heap = 10000
by_tolerance = [False]                                             # 1 grain: not a heap
for n_ in range(2, heap + 1):
    by_tolerance.append(by_tolerance[-1])                         # one grain added to a non-heap: not a heap
cuts = {}
for tau in (0.5, 0.9, 0.99):
    degree = [min(1.0, g / heap) for g in range(1, heap + 1)]
    cuts[tau] = next(g for g in range(1, heap + 1) if degree[g - 1] >= tau)
ok_s = not by_tolerance[-1] and all(cuts[tau] - (cuts[tau] - 1) == 1 for tau in cuts) and len(set(cuts.values())) == 3
ok_s &= statement(1).startswith('One grain of sand is not a heap.') and 'introduces a boundary between the values assigned' in statement(1, 'Unreachability.')
flip_each = True
for n_ in range(1, 10):
    for o in itertools.product((1, -1), repeat=n_):
        st, route = spiral(n_, o)
        ps = []
        for _ in range(4 * n_ + 8):
            ps.append(math.prod(priors(st, n_)))
            st = _17_next_existing(st, route)
        flip_each &= all(ps[t_ + 2] == (-1) ** n_ * ps[t_] for t_ in range(3, len(ps) - 2))
say(ok_s and flip_each and place[1][0] == 'A between fixing as a cut',
    'Sorites, 1, at a between fixed as a cut: *One grain of sand is not a heap.* Dead truth by numbers: from 1 grain, not a heap, each added grain '
    'keeping it not a heap, 10,000 grains are not a heap, against the field\'s own heap; a cut at any count is one grain added, like every '
    'other; degrees of heap move the cut and keep it, at 5,000, 9,000 and 9,900 for 0.5, 0.9 and 0.99, as the registry\'s *introduces a boundary '
    'between the values assigned*. Euler\'s piece: 0 = e^(iπ) + 1, a grain added and a grain taken away adding to 0 at every count, so no count is '
    'a cut. The living side: at all openings of spirals of 1 to 9 selves, the parities\' product two moments on is (−1)^n times itself, and one '
    'self added inverts that at every n: each added self is the one flip again, and no number of selves is a cut')

# Levinthal's paradox, 33, an opening fixed as a place
residues, per_second = 100, 1e13
years = 3 ** residues / per_second / (3600 * 24 * 365.25)
p_local = 0.5
t_half = next(t_ for t_ in range(1, 200) if (1 - (1 - p_local) ** t_) ** residues >= 0.5)
in_turn_by_3 = True
for n_ in range(1, 10):
    for o in itertools.product((1, -1), repeat=n_):
        st, route = spiral(n_, o)
        P_ = []
        for _ in range(4 * n_ + 8):
            P_.append(priors(st, n_))
            st = _17_next_existing(st, route)
        in_turn_by_3 &= all(P_[t_ + 2][s_] == -P_[t_][s_ - 1] for t_ in range(3, len(P_) - 2) for s_ in range(n_))
ok_l = years > 1e26 and years / 1.38e10 > 1e16 and t_half < 12 and in_turn_by_3
ok_l &= "Levinthal's paradox" in statement(33) and 'exceed what could be sampled in the age of the universe' in statement(33)
say(ok_l and place[33][0] == 'An opening fixing as a place',
    'Levinthal\'s paradox, 33, at an opening fixed as a place: the chain\'s conformations, as the field\'s review has it, *exceed what could be '
    f'sampled in the age of the universe*. Dead truth by numbers: 100 residues of 3 states each are 3¹⁰⁰ conformations, at 10¹³ a second {years:.1e} '
    f'years, 10¹⁶ times the age of the universe; with each residue settling on its own, a half chance each moment, all 100 are settled by moment '
    f'{t_half} at even odds. Euler\'s piece: 1, a place: a search over all places takes 3ⁿ = e^(n ln 3), raising, and a settling of each residue on '
    'its own fades as e^(−λt), local. What it leaves out, by the registry\'s own unreachability: the native state for a given sequence, which a '
    'fast route does not supply. The living side: at all openings of spirals of 1 to 9 selves, of 2ⁿ states each, the society is in its turn '
    'from moment 3 on, each self\'s next set by what reaches it: no search over the states')

# Aggregation of preferences, 5, a sequencing fixed to one beat
orders = list(itertools.permutations('ABC'))


def majority(profile, x, y):
    return sum(1 for o_ in profile if o_.index(x) < o_.index(y)) * 2 > len(profile)


condorcet = (('A', 'B', 'C'), ('B', 'C', 'A'), ('C', 'A', 'B'))
cycle = majority(condorcet, 'A', 'B') and majority(condorcet, 'B', 'C') and majority(condorcet, 'C', 'A')
cycling = sum(1 for prof in itertools.product(orders, repeat=3)
              if (majority(prof, 'A', 'B') and majority(prof, 'B', 'C') and majority(prof, 'C', 'A'))
              or (majority(prof, 'B', 'A') and majority(prof, 'C', 'B') and majority(prof, 'A', 'C')))
w3 = cmath.exp(2j * PI / 3)
rotation = True
for n_ in range(1, 10):
    for o in itertools.product((1, -1), repeat=n_):
        st, route = spiral(n_, o)
        sr, _ = spiral(n_, o[-1:] + o[:-1])
        for _ in range(3 * n_ + 3):
            a_, b_ = priors(st, n_), priors(sr, n_)
            rotation &= b_ == a_[-1:] + a_[:-1]
            st, sr = _17_next_existing(st, route), _17_next_existing(sr, route)
ok_a = cycle and cycling == 12 and abs(w3 ** 3 - 1) < 1e-15 and rotation
ok_a &= 'No rule meeting the four conditions produces a non-cycling social ordering over all profiles.' in statement(5, 'Unreachability.')
say(ok_a and place[5][0] == 'A sequencing fixing to one beat',
    'The aggregation of preferences, 5, at a sequencing fixed to one beat: *No rule meeting the four conditions produces a non-cycling social '
    'ordering over all profiles.* Dead truth by numbers: three voters ranking A, B, C as ABC, BCA and CAB give majorities A over B, B over C and C '
    'over A, a cycle; of all 216 profiles of three voters on three options, 12 cycle by majority, 1 in 18. Euler\'s piece: +, the majority beat '
    'composed around the three returns to its start, a turn of three, e^(2πi/3) each beat, so no option is first. What it leaves out: each voter\'s '
    'own order. The living side: at all openings of spirals of 1 to 9 selves, an opening turned by one self turns its whole history by one self: '
    'no self is first, and an order among selves is a naming')

# The Collatz conjecture, 42, a completing fixed as a last
limit, longest, reaches = 100000, (1, 0), True
known = {1: 0}
for start in range(2, limit + 1):
    n_, path = start, []
    while n_ not in known:
        path.append(n_)
        n_ = n_ // 2 if n_ % 2 == 0 else 3 * n_ + 1
    base = known[n_]
    for k, v_ in enumerate(reversed(path)):
        known[v_] = base + k + 1
    if known[start] > longest[1]:
        longest = (start, known[start])
after_one = [1]
for _ in range(6):
    after_one.append(after_one[-1] // 2 if after_one[-1] % 2 == 0 else 3 * after_one[-1] + 1)
ok_c = all(s_ in known for s_ in range(1, limit + 1)) and longest == (77031, 350) and after_one == [1, 4, 2, 1, 4, 2, 1]
ok_c &= 'the conjecture asserts that the orbit of every positive integer under the map reaches 1' in statement(42)
no_last = True
for n_ in range(1, 7):
    for o in itertools.product((1, -1), repeat=n_):
        st, route = spiral(n_, o)
        seen = []
        for _ in range(8 * n_ + 12):
            seen.append(priors(st, n_))
            st = _17_next_existing(st, route)
        no_last &= all(not (seen[t_] == seen[t_ + 1] == seen[t_ + 2]) for t_ in range(4 * n_ + 4, len(seen) - 2))
say(ok_c and no_last and place[42][0] == 'A completing fixing as a last',
    'The Collatz conjecture, 42, at a completing fixed as a last: *the conjecture asserts that the orbit of every positive integer under the map '
    'reaches 1*. Dead truth by numbers: every start from 1 to 100,000 reaches 1, the longest 77,031 in 350 iterations; no proof, the registry\'s '
    'persistence still open. Euler\'s piece: ×, each odd number times 3 plus 1 and each even halved, the last approached through a product of '
    'factors. What it leaves out: 1 is not a last: 1, 4, 2, 1, 4, 2, 1, a turn of three. The living side: at all openings of spirals of 1 to 6 '
    'selves, no state stays for three moments running once in its turn: never a last')

# Simpson's paradox, 40, a two-way fixed to one side
A_ = {'small': (81, 87), 'large': (192, 263)}
B_ = {'small': (234, 270), 'large': (55, 80)}


def rate(d, parts=('small', 'large')):
    return sum(d[p_][0] for p_ in parts) / sum(d[p_][1] for p_ in parts)


each_part_A = all(rate(A_, (p_,)) > rate(B_, (p_,)) for p_ in ('small', 'large'))
whole_B = rate(B_) > rate(A_)
parts_and_whole, turns_seen = True, 0
for p_, q_ in ((3, 5), (2, 7)):
    mes = [('a', s_) for s_ in range(1, p_ + 1)] + [('b', s_) for s_ in range(1, q_ + 1)]
    full = {(('a', s_), 9): ('a', s_ % p_ + 1) for s_ in range(1, p_ + 1)}
    full.update({(('b', s_), 9): ('b', s_ % q_ + 1) for s_ in range(1, q_ + 1)})
    full[(('a', 1), 10)], full[(('b', 1), 10)] = ('b', 1), ('a', 1)
    for o in itertools.islice(itertools.product((1, -1), repeat=p_ + q_), 3, 400, 37):
        st = {m_: ([('t', v_)], []) for m_, v_ in zip(mes, o)}
        for _ in range(6 * (p_ + q_) + 10):
            st = _17_next_existing(st, full)
        seq_ = []
        for _ in range(6):
            seq_.append([dict(st[m_][0])['t'] for m_ in mes])
            st = _17_next_existing(st, full)
        if any(seq_[k + 1] != [-v_ for v_ in seq_[k]] for k in range(2)):
            continue
        turns_seen += 1
        parts_and_whole &= all(all(a_ == -b_ for a_, b_ in zip(seq_[k], seq_[k + 1])) and all(
            seq_[k][i_] * seq_[k][j_] == seq_[k + 1][i_] * seq_[k + 1][j_] for i_ in range(len(mes)) for j_ in range(i_ + 1, len(mes)))
            for k in range(5))
parts_and_whole &= turns_seen > 10
ok_p = each_part_A and whole_B and parts_and_whole
ok_p &= 'can emerge, disappear or reverse when the population is divided into subpopulations' in statement(40)
say(ok_p and place[40][0] == 'A two-way fixing to one side',
    'Simpson\'s paradox, 40, at a two-way fixed to one side: an association *can emerge, disappear or reverse when the population is divided into '
    'subpopulations*. Dead truth by numbers: treatment A succeeds in 81 of 87 small and 192 of 263 large stones, B in 234 of 270 and 55 of 80: A is '
    f'better in each part, {rate(A_, ("small",)):.2f} and {rate(A_, ("large",)):.2f} against {rate(B_, ("small",)):.2f} and {rate(B_, ("large",)):.2f}, '
    f'and B in the whole, {rate(B_):.2f} against {rate(A_):.2f}. Euler\'s piece: i, the two sides of one data, parts and whole, each the other\'s '
    'reversal, the side a choice. What it leaves out: the causal structure that made the counts, which they do not hold. The living side: in two prime '
    'universes in their two-moment turn, at openings tried of 3·5 and 2·7, every me inverts at every moment while the product of any two holds: the parts reverse and their pairs do '
    'not, and both are the code\'s')

# ---- 3 ------------------------------------------------------------------------------------------------------------
print('3 · The halting problem, both ways')
diagonal_never = True
for table in itertools.product((0, 1), repeat=9):                 # every table of 3 programs on 3 inputs: 1 halts, 0 runs on
    rows_ = [table[3 * i_:3 * i_ + 3] for i_ in range(3)]
    flip = tuple(1 - rows_[i_][i_] for i_ in range(3))
    diagonal_never &= flip not in rows_ and all(flip[i_] != rows_[i_][i_] for i_ in range(3))
self_applied = [('t', 1)]
seq_ = []
st = {1: (self_applied, [])}
for _ in range(16):
    seq_.append(dict(st[1][0])['t'])
    st = _17_next_existing(st, {(1, 9): 1})
ok_h = diagonal_never and seq_[:8] == [1, -1, -1, 1, 1, -1, -1, 1] and all(seq_[k + 4] == seq_[k] for k in range(12))
ok_h &= statement(6).startswith('Is there a general procedure that, given any program and input, decides whether the program eventually stops?')
ok_h &= 'No procedure returns on all programs and inputs' in statement(6, 'Unreachability.')
say(ok_h and place[6][0] == 'A completing fixing as a last',
    'The halting problem, 6, at a completing fixed as a last: *Is there a general procedure that, given any program and input, decides whether the '
    'program eventually stops?* Dead truth by numbers: at every one of the 512 tables of three programs on three inputs, the diagonal turned, 1 − '
    'H(i, i), is no row of its table, differing from row i at input i, as the registry\'s *No procedure returns on all programs and inputs*. '
    'Euler\'s piece: e^(iπ) on the diagonal, a self-applied flip, which no row matches at its own place: the last the procedure fixes for every run '
    'cannot include the run that turns it. What it leaves out: the run itself, whose ending is known only by running it. The living side: in Exhibit '
    'ONE\'s code a self sharing to itself, applied to itself, takes +, −, −, +, a turn of four at every moment tried, never a last')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
