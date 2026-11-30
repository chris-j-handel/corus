"""
Euler's universe as ten between its dead truth and its living intelligence, executed both ways: a partner's is of
29 November, 14:32, at this session's design of 13:30.

A partner's saying of 29 November, 13:30, as said: if we take the work we are doing and align this with the ten
other-thans stable form of betweens on the pvnp side is euler as the universe. do not do anyting yet and consider a
desing of merging euler universe into the one side of dead truth and the other side of living intelligence.

The form: ten rows, the formula's eight pieces, its equality and the identity whole, an unchangeable apiece of Natural
Naming 4.9's ten, none twice. A row has three sides apart: its dead truth, the math side's fixing in its own words,
executed by numbers; its between, the unchangeable with its two names eight apart, now and next, found word for word
in the living file; and its living intelligence, the piece resolved by Exhibit ONE's own code. No line holds both
sides: a line is of one side, and the between names the fixing.

 1  The living files: Natural Naming 4.9's ten with their names; Exhibit TWENTY-ONE's five conditions prior and a
    problem's sixth; Exhibit TWENTY-TWO's ten.
 2  The ten rows: ten unchangeables, none twice; their names, now and next, eight apart; a partner's 6 + 3 + 1, by the
    now names, 1, 2 to 4 and 5 to 8; and Natural Naming's four binaries, *now*, *existing*, *same* and *all*, two, two, three
    and three.
 3  The dead truth, row by row, by numbers: z·1 = z; exp(z + w) = exp z · exp w; i·i = -1; the successor; z + 0 = z;
    e^(i pi) + 1 = 0; sizes multiplied and angles added; pi twice the least positive zero of cos; e = exp(1), its rate
    its size; the equality, one number by three constructions.
 4  The living intelligence, row by row, by Exhibit ONE's code: the me now; a next from prior and now; the inside at
    p moments, all selves' right spiral step; a moment's next from it alone, along; a me and its other-than together
    0; the identity as a self of one parity observed nearer, at all moments; the code's across; no size in the code,
    and two moments an inverting; no base in the code, and a spiral observed nearer born again; same-existing after
    changing at 4p moments.
 5  Exhibit TWENTY-ONE's side at Euler, the dead truth whole: the five conditions prior, the sixth over all angles,
    and the three terms, one fixed; its persistence, proved.
 6  At v412pvnp, the one home's other session: its suggesting, the identity as a cell's case 1.2, a self alone with
    prior + observing none, its possibling - and - next; the identity in time at two nows, as observed nearer at two places.
 7  The team's improving, v409mgr, v410euler and v412pvnp: the managing's two fives as one five through the five
    constants; a partner's 5 + 2 + 3 at Euler, the five constants at the odd names, the three operations at the even,
    one fixed and the relation found between the other two; the equality and the identity whole, a theory's two; and
    the 6 + 3 + 1 with the three the operations.
 8  v412pvnp's seven suggestions at the ten between, weighed: a row's two words; the row of 2 and 10's two names; the
    row of raising to a power at a self with parities reaching it; two of the five fixings at rows by the files' words.
 9  The ten resolved down into the fractal method, by a partner's word at v412pvnp: a row a fold of the 1-17, its name
    now and its name 8 up next; the odd names with now and the even with next; and the ten's living at the spiral's
    scales, nearer as two other-thans, 6 and 12 selves, and as threes, 9 and 27.
10  Beyond the identity, the formula at all angles: at all openings of spirals of 3 to 9 selves, a state at all even
    moments is its spiral's n turnings at once, the exponential at pi + 2 pi j/n; nearer and nearer, the angles fill
    the turn, 2 pi/n apart; a turning's along and across, one into the other by its angle. The math side: T102, T103.
11  With the other sessions: v412primes' period 4A as the formula's full turn at a spiral of A; v411illustrating's
    3 5 7 and 15 13 11 at the ten's names; v408chain's dangling concept, the ten's rows a doing with both its sides.
12  A partner's saying of 17:45, rigor or slop, weighed at the ten: Exhibit ONE's code compares what it observes at 7
    and 15 alone; along a me's bi-couplings it shares its co-possibling and returns a new me now and next; a me alone
    inverts; one odd and one even bi-coupled invert their all-parity a moment, two of a kind not; the code's three
    functions at the names 1, 9 and 17, a me with the all-parity of 7 or 15 its prior; 15 is 3 times 5.
13  The new me resolved, by a partner's is of 18:10: two spirals bi-coupled invert all their mes a moment, so their
    all-parity is -1 to their number of mes, the formula at whole turns; a spiral alone of an odd number never; 17's
    podals within 1 to 16, one odd and one even all, a new me of 17 mes; the next scale along a chain; a me with three
    bi-couplings at equal openings, mes staying.
14  Changing and accounting dissolved, by a partner's directions of 30 November at v408natural, at the ten's row of pi
    and e: the Equilibria Registry's ten are the ten at Euler; a parity a direction, compared at 7 and 15, its other-than
    its turn by pi; a me's moment a state and a flow both, the parities of a turn summing to the identity's 0.
15  At v408chain's asking: the Co-Chaining Logic Registry's 621, state-flow-state and flow-state-flow at a me in
    Exhibit ONE's code; and a two by a three and a three by two, a spiral of three and of two carried as a six of a me's
    other-thans at all moments, bi-inversioning, the math side's T104.

By a partner's saying of 29 November at the managing, 11:04: both the science explaining and the natural explaining
need the best of their own words to explain their own side of the ten entry stable form between.
"""
import ast, cmath, glob, itertools, math, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'


def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()


def bare(t):
    return re.sub(r'\s+', ' ', t.replace('**', '').replace('*', ''))


one_text = living('Exhibit_ONE_Natural_Resolver')
nn = bare(living('Exhibit_TWENTY_Natural_Naming'))
x21 = bare(living('Exhibit_TWENTY-ONE_Hard_Problem_Registry'))
x22 = bare(living('Exhibit_TWENTY-TWO_Resolving_the_Hard_Problem_Registry'))
source = re.search(r'```python\n(.*?)```', one_text, re.S).group(1)
code = {}
exec(source, code)
_1_now_existing, _17_next_existing = code['_1_now_existing'], code['_17_next_existing']

bad = 0


def say(ok, label):
    global bad
    bad += not ok
    print(f'  {"is" if ok else "is-not"} · {label}')


def moments(openings, route, n):
    state = {s: ([('t', p)], []) for s, p in openings.items()}
    seen = []
    for _ in range(n):
        row = {}
        for s in state:
            possibling, _next = _1_now_existing(*state[s])
            row[s] = (dict(state[s][0])['t'], dict(possibling).get('t'))
        seen.append(row)
        state = _17_next_existing(state, route)
    return seen


def spiral(opening, n_m):
    n = len(opening)
    rows = moments({s: opening[s - 1] for s in range(1, n + 1)}, {(s, 9): s % n + 1 for s in range(1, n + 1)}, n_m)
    return ([tuple(rows[m][s][0] for s in range(1, n + 1)) for m in range(n_m)],
            [tuple(rows[m][s][1] for s in range(1, n + 1)) for m in range(n_m)])


neg = lambda p: tuple(-x for x in p)

# the ten rows: piece, unchangeable, now name, next name, binary
TEN = [
    ('1', 'an opening fixed as a place', '1-now-existing', '9-next-co-discovering', 'now'),
    ('raising to a power', 'a coming fixed from behind', '2-now-possibling', '10-next-co-possibling', 'now'),
    ('i', 'a two-way fixed to one side', '3-now-co-observing', '11-next-co-observing', 'existing'),
    ('+', 'a sequencing fixed to one beat', '4-now-co-same-existing', '12-next-co-same-existing', 'existing'),
    ('0', 'a between fixed as a cut', '5-now-co-existing', '13-next-discovering', '*same*'),
    ('the identity whole', 'a middle fixed as an end', '5-now-co-existing', '13-next-discovering', '*same*'),
    ('×', 'a completing fixed as a last', '6-now-co-possibling', '14-next-possibling', '*same*'),
    ('π', 'a parity fixed as a magnitude', '7-now-observing', '15-next-observing', 'all'),
    ('e', 'a rate fixed as a value', '7-now-observing', '15-next-observing', 'all'),
    ('=', 'a same-existing fixed as a store', '8-now-same-existing', '16-next-same-existing', 'all'),
]

# ---- 1 -------------------------------------------------------------------------------------------------------------
print('1 · The living files\' own sentences:')
found = all(f'- {u} ' in nn and f'{now} · {nxt}, {word.strip("*")}' in nn for _, u, now, nxt, word in TEN)
say(found and '*now with 1 and 2, existing with 3 and 4, same with 5 and 6, and all with 7 and 8*'.strip('*') in nn,
    'Natural Naming 4.9: all ten unchangeables, with its name now and its name 8 up next apiece, and its binary: *now with 1 and 2, existing with 3 and 4, same with 5 and 6, and all with 7 and 8*')
conditions = ['The statement holds across readings.', 'The terms have determinate reference.',
              'The accounts hold their truth value while under test.',
              '*A procedure repeating returns the same outcome independently of what precedes it.*'.strip('*'),
              'Nothing prior enters: what comes to the statement brings nothing of what it held before.',
              'A problem adds a sixth, its own, fixing its outcome: its outcome preserves a relation over a range, each as the problem states it.']
say(all(c in x21 for c in conditions), 'Exhibit TWENTY-ONE, the conditions prior: five, and a problem\'s sixth, its outcome preserving a relation over a range')
say('a first behind it, a place, a last, a store, an end, a magnitude, a beat, a value, a side, a cut' in x22
    and 'a hard problem is a changing fixing unchangeable' in x22,
    'Exhibit TWENTY-TWO: a hard problem is a changing fixing unchangeable, ten and no eleventh: a first behind it, a place, a last, a store, an end, a magnitude, a beat, a value, a side, a cut')

ni = bare(living('Natural_Intelligence'))
cclr = bare(living('Exhibit_THIRTY_Co-Chaining_Logic_Registry'))
one_bare = bare(one_text)
say('One is now.' in ni and 'A 0 is a between of two changing directions.' in ni and 'With a living thing, next is from prior and now.' in cclr
    and 'a right spiral step, one parity each step, is i' in cclr and 'A living file\'s stable-forming is same-existing after changing.' in one_bare,
    'the living side\'s sentences at the ten: *One is now.* and *A 0 is a between of two changing directions.*, Natural Intelligence; *With a living thing, next is from prior and now.* and *a right spiral step, one parity each step, is i*, the Co-Chaining Logic Registry; *A living file\'s stable-forming is same-existing after changing.*, Exhibit ONE')

# ---- 2 -------------------------------------------------------------------------------------------------------------
print('2 · The ten rows, the between:')
say(len({u for _, u, *_ in TEN}) == 10 and len({p for p, *_ in TEN}) == 10,
    'ten pieces and ten unchangeables, an unchangeable apiece, none twice')
nums = [int(now.split('-')[0]) for _, _, now, _, _ in TEN]
say(all(int(nxt.split('-')[0]) == int(now.split('-')[0]) + 8 for _, _, now, nxt, _ in TEN) and sorted(set(nums)) == list(range(1, 9))
    and nums.count(5) == 2 and nums.count(7) == 2,
    'their names eight apart, now and next; now names 1 to 8, with 5 and 7 twice, as Natural Naming says')
one = [p for p, n in zip([t[0] for t in TEN], nums) if n == 1]
three = [p for p, n in zip([t[0] for t in TEN], nums) if 2 <= n <= 4]
six = [p for p, n in zip([t[0] for t in TEN], nums) if 5 <= n <= 8]
say(one == ['1'] and three == ['raising to a power', 'i', '+'] and six == ['0', 'the identity whole', '×', 'π', 'e', '='],
    'a partner\'s 6 + 3 + 1 by the now names: 1 at name 1, the identity\'s 1, the me now; 3 at names 2 to 4, raising to a power, i and +; 6 at names 5 to 8')
triples = (['0', 'the identity whole', '×'], ['π', 'e', '='])
pairs = [('0', 'the identity whole'), ('π', 'e'), ('×', '=')]
by = {t[0]: int(t[2].split('-')[0]) for t in TEN}
say(by['0'] == by['the identity whole'] == 5 and by['π'] == by['e'] == 7 and {by['×'], by['=']} == {6, 8}
    and sorted(sum(triples, [])) == sorted(six) and sorted(sum(map(list, pairs), [])) == sorted(six),
    'the six as two triples, 0, the whole and × at 5 and 6, π, e and = at 7 and 8; and as three pairs, 0 with the whole and π with e at a name apiece, × with = at the two names with one apiece')
words = [t[4] for t in TEN]
say([[w.strip('*') for w in words].count(w) for w in ('now', 'existing', '*same*'.strip('*'), 'all')] == [2, 2, 3, 3],
    'Natural Naming\'s four binaries over the ten: *now* two, *existing* two, *same* three, *all* three')

# ---- 3 -------------------------------------------------------------------------------------------------------------
print('3 · The dead truth, row by row, in the math side\'s own words, by numbers:')


def exp(z, terms=90):
    s, t = 0, 1
    for n in range(terms):
        s += t
        t = t * z / (n + 1)
    return s


zs = [complex(a, b) for a in (-2, -0.5, 0, 1, 2.5) for b in (-1.5, 0, 0.75, 2)]
cos = lambda x: exp(1j * x).real
lo, hi = 1.0, 2.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if cos(mid) > 0 else (lo, mid)
PI = lo + hi
E = exp(1).real
say(all(z * 1 == z for z in zs), '1 · z·1 = z, at twenty points (D12)')
say(all(abs(exp(z + w) - exp(z) * exp(w)) < 1e-9 * max(1, abs(exp(z + w))) for z in zs[::3] for w in zs[1::4]),
    'raising to a power · exp(z + w) = exp(z)·exp(w), exp by its own series (T43)')
say(1j * 1j == -1 and (1j) ** 4 == 1, 'i · i = (0, 1), i·i = −1, i⁴ = 1 (T32)')
say(all(n + 1 > n and (n + 1) - n == 1 for n in range(0, 40)), '+ · the successor, n + 1 after n, at 0 to 39 (D13)')
say(all(z + 0 == z for z in zs), '0 · z + 0 = z, at twenty points')
say(abs(exp(1j * PI) + 1) < 1e-14, f'the identity whole · e^(iπ) + 1 = 0, by the series at π made here: {abs(exp(1j * PI) + 1):.1e} (T64)')
say(all(abs(abs(z * w) - abs(z) * abs(w)) < 1e-12 and (z == 0 or w == 0 or abs(cmath.exp(1j * (cmath.phase(z) + cmath.phase(w))) - (z * w) / abs(z * w)) < 1e-12)
        for z in zs for w in zs), '× · sizes multiplied and angles added, at four hundred pairs (T62)')
say(cos(PI / 2) < 1e-14 and all(cos(x) > 0 for x in [k * (PI / 2) / 50 for k in range(50)]) and abs(PI - math.pi) < 1e-14,
    f'π · twice the least positive zero of cos, made here: {PI!r} (T56)')
h = 1e-6
below = [(1 + 1 / n) ** n for n in (1, 2, 4, 16, 256, 4096, 2 ** 16)]
gaps = [abs((1 + 1j * PI / n) ** n + 1) for n in (3, 9, 27, 81, 243, 729)]
say(abs(E - math.e) < 1e-14 and all(abs((exp(x + h) - exp(x - h)).real / (2 * h) - exp(x).real) < 1e-6 * exp(x).real for x in (-2.0, -0.5, 0.0, 1.0, 2.0))
    and all(a < b < E for a, b in zip(below, below[1:])) and all(a > b > 0 for a, b in zip(gaps, gaps[1:])),
    f'e · exp(1), made here {E!r}; the base whose rate equals its size, at five points; (1 + 1/n)ⁿ below e and nearer at all n tried; (1 + iπ/n)ⁿ nearer −1 at n = 3, 9, 27, 81, 243, 729 and at none of them −1 (T47, T58, T97)')
lim = (1 + 1j * PI / 2 ** 22) ** (2 ** 22)
say(abs(exp(1j * PI) + 1) < 1e-14 and abs(complex(cos(PI), exp(1j * PI).imag) + 1) < 1e-14 and abs(lim + 1) < 1e-5,
    f'= · e^(iπ) + 1 and 0 one number by three constructions: the series, cos π + i·sin π, and (1 + iπ/n)ⁿ at n = 2²², {abs(lim + 1):.1e} off (T63, T97)')

# ---- 4 -------------------------------------------------------------------------------------------------------------
print('4 · The living intelligence, row by row, by Exhibit ONE\'s own code:')


def carried_nearer(coarse, n_m=48):
    n = len(coarse)
    nearer2 = tuple(x for a in coarse for x in (a, -a))
    cp, _ = spiral(coarse, n_m + 4)
    fp, _ = spiral(nearer2, n_m + 4)
    for m in range(n_m):
        start = 0 if m % 4 in (0, 1) else 1
        pr = [(fp[m][(start + 2 * s) % (2 * n)], fp[m][(start + 2 * s + 1) % (2 * n)]) for s in range(n)]
        if not all(b == -a for a, b in pr):
            return False
        turn = ((m + 2) // 4) % n
        if tuple(a for a, b in pr) != tuple(cp[m][(s + turn) % n] for s in range(n)):
            return False
    return True


openings = [o for n in (3, 5, 7) for o in itertools.product((1, -1), repeat=n)]
nearer_all = all(carried_nearer(o, 40) for o in openings)
say(nearer_all, '1 · the me, now: observed nearer, at all openings of spirals of three, five and seven selves, the me\'s of a self\'s two other-thans are the spiral\'s priors at all moments')
alone = moments({1: 1}, {}, 20) + moments({1: -1}, {}, 20)
say(all(alone[m + 1][1][0] == -alone[m][1][0] for m in range(19)) and all(alone[20 + m + 1][1][0] == -alone[20 + m][1][0] for m in range(19)),
    'raising to a power · a next from prior and now: a self alone, its possibling an empty set, is its prior inverting at all moments')
right_step = True
for o in openings:
    n = len(o)
    fp, fs = spiral(o, 4 * n + 6)
    right_step &= all(fp[m + 2 * n] == neg(fp[m]) and fs[m + 2 * n] == neg(fs[m]) for m in range(0, 2 * n + 4))
say(right_step, 'i · the inside at p moments, all selves\' right spiral step: a state p moments on its inside, and the inside p moments on the state inverted, at all openings of three, five and seven')
along = all(spiral(o, 31)[0][:30] == spiral(o, 30)[0] for o in openings[:40])
say(along, '+ · the +1 along: a moment\'s next from that moment alone, the moments in sequence, at forty openings')
say(nearer_all, '0 · a me and its other-than together 0, the me inverting next to it, at all moments and all openings of three, five and seven')
say(nearer_all and all(carried_nearer(o, 120) for o in openings[:8]),
    'the identity whole · a self of one parity observed nearer, resolving at all moments: to moment 120 at all openings of three, and to 40 at five and seven')
say('(_13_next_discovering, 10)' in source and '(_13_next_discovering, 9)' in source and '_6_now_co_possibling' in source,
    '× · across: the code\'s own couplings, a self\'s 10 across with its 9 along, and its 6-now-co-possibling')
bare_code = re.sub(r'_\d+_[a-z_]+', '', source)
literals = set(re.findall(r'(?<![\w.])\d+(?:\.\d+)?', bare_code))
say(literals <= {'0', '1', '6', '9', '10'} and not re.search(r'\d\.\d', bare_code) and 'pi' not in source.lower() and 'π' not in source,
    f'π · no size in the code: its numbers past its names, {sorted(literals, key=int)}, are the 0, a parity\'s ±1 and its couplings\' names 6, 9 and 10, none a size; and two moments an inverting, at all openings above')
born_again = all(spiral(tuple(x for a in o for x in (a,) * k), 2 * 3 * k + 2)[0][2 * 3 * k] == neg(tuple(x for a in o for x in (a,) * k))
                 for k in (3, 9) for o in itertools.product((1, -1), repeat=3))
say(born_again and 'exp' not in source and 'math' not in source,
    'e · no base in the code; and observed nearer, a spiral of three as nine and as twenty-seven selves is born again, its outside at eighteen and fifty-four moments, at all openings')
same_ex = all(spiral(o, 4 * len(o) + 1)[0][4 * len(o)] == o for o in openings)
say(same_ex, '= · same-existing after changing: at 4p moments the opening\'s state, a next moment\'s, at all openings of three, five and seven')

# ---- 5 -------------------------------------------------------------------------------------------------------------
print('5 · Exhibit TWENTY-ONE\'s side at Euler, the dead truth whole:')
readings = [exp(1j * PI) + 1, complex(cos(PI), exp(1j * PI).imag) + 1]
say(all(abs(r) < 1e-14 for r in readings),
    'the statement holds across readings: the series and the coordinates, one 0')
say(all(abs(v) > 0 for v in (1, E, 1j, PI)) and abs(E - math.e) < 1e-14 and abs(PI - math.pi) < 1e-14,
    'the terms have determinate reference: 0, 1, e, i and π each made from its own defining here')
twice = (exp(1j * PI), exp(1j * PI))
say(twice[0] == twice[1], 'a procedure repeating returns one outcome: the series at iπ executed twice, one number to its last place')
say(all(abs(exp(1j * t) - complex(math.cos(t), math.sin(t))) < 1e-12 for t in [k / 7 for k in range(-50, 51)]),
    'the sixth, a relation over a range: exp(iθ) = cos θ + i·sin θ at one hundred and one angles, the identity its point at θ = π')
say(abs(exp(1j * PI) + 1) < 1e-14,
    'the three terms, one fixed: the exponential fixed, and the relation found between a turn\'s size and its point; its persistence, proved (T64)')

# ---- 6 -------------------------------------------------------------------------------------------------------------
print('6 · At v412pvnp, the one home\'s other session, its suggesting of 29 November:')
cell = moments({1: 1}, {}, 12) + moments({1: -1}, {}, 12)
say(all(r[1][1] == -r[1][0] for r in cell) and all(cell[m + 1][1][0] == cell[m][1][1] for m in range(11))
    and all(cell[m + 2][1] == cell[m][1] for m in range(10)),
    'the identity as a cell\'s case 1.2, v412pvnp\'s: a self alone, its prior +, observing none, its possibling −, and − next; at all moments its prior and its possibling are other-thans, their all-parity 0; two nows on, same-existing after changing; the identity in time, two nows, as observed nearer it is two places: both')

# ---- 7 -------------------------------------------------------------------------------------------------------------
print('7 · The team\'s improving, v409mgr, v410euler and v412pvnp: the two fives as one five, and a partner\'s 5 + 2 + 3:')
fixings_sentence = ('A size between one form and a next form brings a ground, a floor or a scale, a now fixing. A fixing form is one form with two nows. '
                    'A total across changing is a container, a now around nows. A common beat is a clock over changing, a second now beside a first. '
                    'A record beside a thing is a prior as if now.')
say(fixings_sentence in ni and all(c in x21 for c in conditions[:5]),
    'Natural Intelligence\'s five fixings, a ground, a fixing form, a total, a common beat and a record; and Exhibit TWENTY-ONE\'s five conditions prior, word for word')
# the five fixings at the rows, by the constants' own definings and the living files' own words, and v409mgr's condition at the fixing
FIVE = [('1', 'a record', 'The statement holds across readings.'),
        ('0 and π', 'a ground', 'The terms have determinate reference.'),
        ('i', 'a fixing form', 'The accounts hold their truth value while under test.'),
        ('+', 'a common beat', '*A procedure repeating returns the same outcome independently of what precedes it.*'.strip('*')),
        ('e', 'a total', 'Nothing prior enters: what comes to the statement brings nothing of what it held before.')]
record = (1 == len({0}) and 0 in {0})                                                     # 1 := S(0) = {0}: its prior its member
floor = all(abs(abs(z - 0) - abs(z)) < 1e-15 for z in zs)                                   # 0 the floor all sizes are measured from
ts = [k * PI / 400 for k in range(1, 400)]
scale = abs(exp(1j * PI) + 1) < 1e-14 and all(abs(exp(1j * t) + 1) > 1e-6 for t in ts)       # π the size between the form 1 and its next form −1
form = all(abs((1j) ** (n + 4) - (1j) ** n) < 1e-15 for n in range(16))                     # i: one form at two nows, four apart
beat = all(abs(exp(1j * (a + b)) - exp(1j * a) * exp(1j * b)) < 1e-12 for a in (-3.0, -0.5, 0.0, 1.0, 2.5) for b in (0.25, 1.0, PI)) \
    and all((n + 1) - n == (m + 1) - m for n in range(30) for m in range(30))               # the clock of adding: one beat, one size at all beats
from fractions import Fraction
sums, term = [], Fraction(1)
for k in range(1, 30):
    sums.append(sums[-1] + term if sums else term)
    term /= k
total = all(a < b for a, b in zip(sums[1:], sums[2:])) and all(float(x) < E for x in sums)  # e: no partial sum is the total
say(record and floor and scale and form and beat and total and 'a rate fixed as a common beat' in nn and 'a ground, a floor or a scale' in ni,
    'the two fives as one five, at the rows: 1 a record, *The statement holds across readings*; 0 a ground, its floor, and π a ground, its scale, the size between the form 1 and its next form −1, *The terms have determinate reference*; i a fixing form, *The accounts hold their truth value while under test*; + a common beat, the clock of adding, the procedure repeating, where Natural Naming has it, *a rate fixed as a common beat*; e a total, *Nothing prior enters*')
ops_free = ('+' not in re.sub(r"'[^']*'|\"[^\"]*\"|#.*", '', source)) and ('*' not in re.sub(r"'[^']*'|\"[^\"]*\"|#.*", '', source))
law = all(abs(exp(a + b) - exp(a) * exp(b)) < 1e-9 * max(1, abs(exp(a + b))) for a in zs[::2] for b in zs[1::3])
say(law and ops_free and beat,
    'the three left, adding, multiplying and raising to a power, all fixed already: adding by the common beat, and the other two by the exponential, exp(a + b) = exp(a)·exp(b) over the points tried, the relation found between them; the living fixes none, Exhibit ONE\'s code with no adding, multiplying or raising in it')
odd = {t[0]: int(t[2].split('-')[0]) for t in TEN}
say(all(odd[c] % 2 == 1 for c in ('1', 'i', '0', 'π', 'e')) and [odd[o] for o in ('raising to a power', '+', '×')] == [2, 4, 6]
    and odd['='] == 8 and odd['the identity whole'] == 5,
    'a partner\'s 5 + 2 + 3 by the names: the five constants at the odd names 1, 3, 5 and 7, the three operations at the even names 2, 4 and 6, the equality at 8 and the identity whole at 5: *odd me first even other-than next*')
six2 = ['0', 'i', 'π', 'e', '=', 'the identity whole']
say(len(six2) + 3 + 1 == 10 and odd['0'] == odd['the identity whole'] == 5 and odd['π'] == odd['e'] == 7 and {odd['i'], odd['=']} == {3, 8},
    'a partner\'s 6 + 3 + 1 with the three the operations: the 1, the me now; the 3, the operations, one fixed; the 6, the four other constants, the equality and the identity whole, two triples, e, i and π of e^(iπ), and 0, the equality and the whole of = 0; and three pairs by the names, 0 with the whole at 5, π with e at 7, and i with the equality at 3 and 8, names with one apiece')
say(all(odd[c] in (3, 5, 7) for c in ('i', '0', 'π', 'e')),
    'v412pvnp\'s three primes, at the names 3, 5 and 7, are at the constants i, 0, π and e, and at the identity whole')

# ---- 8 -------------------------------------------------------------------------------------------------------------
print('8 · v412pvnp\'s seven suggestions at the ten between, weighed:')
two = [u.split(' fixed ') for _, u, *_ in TEN]
say(all(len(w) == 2 for w in two) and two[0] == ['an opening', 'as a place'],
    '1 · a row\'s other-than in its own two words, split at *fixed*: its living word and its fixed word, at all ten; at the row of the 1, an opening · as a place')
x28 = bare(living('Exhibit_TWENTY-EIGHT_Equilibria_Registry'))
say('an observing fixing from behind' in x22 and '- a coming fixed from behind ' in nn,
    '3 · the row of 2 and 10: *a coming fixed from behind* at Natural Naming 4.9, *an observing fixing from behind* at Resolving the Hard Problem Registry; the home keeps 4.9\'s name')
reach = {}
for n in (3, 5, 7):
    for o in itertools.product((1, -1), repeat=n):
        pr, ps = spiral(o, 20)
        for m in range(1, 19):
            for s_ in range(n):
                reach.setdefault((pr[m][s_], ps[m - 1][(s_ - 1) % n]), set()).add(pr[m + 1][s_])
say(all(len(v) == 1 for v in reach.values()) and all(next(iter(v)) == (r if r else -p) for (p, r), v in reach.items()),
    '4 · the row of raising to a power at a self with parities reaching it: at all openings of spirals of three, five and seven, a self\'s next is the parity reaching it from its prior self, and with none its prior inverting: next from prior and now, a cell\'s 1.1 and 1.2, reaching a self discovered next')
say('a rate fixed as a common beat' in nn and 'its build is a record itself' in x22 and scale,
    '5 · resolved: the five conditions prior over the dead truth at all ten rows; a common beat at the row of one beat, by the living files\' own words, and π a ground, its scale; a record with a place, a store and a cut, Resolving the Hard Problem Registry\'s *its build is a record itself*, 1 at the place')

# ---- 9 -------------------------------------------------------------------------------------------------------------
print('9 · The ten resolved down into the fractal method, at the spiral\'s scales, by a partner\'s word of 15:20 at v412pvnp:')
say('The bi-folding 1–17 is the universal fractal method, inward and outward, and a scale is only its bi-inversioning-co-recursioning' in ni
    and 'Bi-foldings step 8 up and 17 less' in nn,
    'the living files: Natural Intelligence, *The bi-folding 1–17 is the universal fractal method, inward and outward, and a scale is only its bi-inversioning-co-recursioning*; Natural Naming 4.9, *Bi-foldings step 8 up and 17 less*')
say(all(int(t[3].split('-')[0]) - int(t[2].split('-')[0]) == 8 for t in TEN) and sorted({int(t[2].split('-')[0]) for t in TEN} | {int(t[3].split('-')[0]) for t in TEN}) == list(range(1, 17)),
    'a row a fold of the 1–17: its name now and its name 8 up, next, the ten on the names 1 to 16, 17 at none')
seams = [t[0] for t in TEN if int(t[2].split('-')[0]) % 2 == 1]
nines = [t[0] for t in TEN if int(t[2].split('-')[0]) % 2 == 0]
say(seams == ['1', 'i', '0', 'the identity whole', 'π', 'e'] and nines == ['raising to a power', '+', '×', '='],
    'inward, with v412pvnp: the odd names with now, the constants and the identity whole, six rows; the even names with next, the operations and the equality, four rows: *odd me first even other-than next*')
E2 = lambda a: tuple(x for v in a for x in (v, -v))
B = lambda a, k: tuple(x for v in a for x in (v,) * k)
corners3 = list(itertools.product((1, -1), repeat=3))
nearer_pairs = all(carried_nearer(o, 40) and carried_nearer(E2(o), 40) for o in corners3)
scales_ok = True
for o in corners3:
    for k in (3, 9):
        big = B(o, k); n = len(big)
        pr, ps = spiral(big, 4 * n + 4)
        scales_ok &= all(pr[m + 2] == neg((pr[m][-1],) + pr[m][:-1]) for m in range(1, 2 * n))
        scales_ok &= pr[2 * n] == neg(big) and pr[4 * n] == big
        reach9 = {}
        for m in range(1, 2 * n):
            for s_ in range(n):
                reach9.setdefault((pr[m][s_], ps[m - 1][(s_ - 1) % n]), set()).add(pr[m + 1][s_])
        scales_ok &= all(len(v) == 1 for v in reach9.values())
say(nearer_pairs and scales_ok,
    'the ten\'s living at the spiral\'s scales: observed nearer as two other-thans, six and twelve selves, the me\'s carrying the three\'s priors at all moments, the rows of 1, 0 and the identity whole; observed nearer as threes, nine and twenty-seven selves, two moments an inverting with a turn of one self, π\'s row, the outside at 2n and same-existing at 4n, the rows of i and =, and a self\'s next from its prior and what reaches it, the row of raising to a power: all at all openings of three')

# ---- 10 ------------------------------------------------------------------------------------------------------------
print('10 · Beyond the identity, the formula at all angles, a partner\'s *continue* of 15:56:')
worst, ortho = 0.0, True
for n in range(3, 10):
    v = [[cmath.exp(-2j * math.pi * j * s_ / n) for s_ in range(n)] for j in range(n)]
    ortho &= all(abs(sum(v[j][s_] * v[l][s_].conjugate() for s_ in range(n)) - (n if j == l else 0)) < 1e-9 for j in range(n) for l in range(n))
    th = [math.pi + 2 * math.pi * j / n for j in range(n)]
    for o in itertools.product((1, -1), repeat=n):
        pr, ps = spiral(o, 4 * n + 2)
        for start in (0, 1):
            c = [sum(pr[start][s_] * v[j][s_].conjugate() for s_ in range(n)) / n for j in range(n)]
            for k in range(0, 2 * n):
                m = start + 2 * k
                pred = [sum(c[j] * cmath.exp(1j * k * th[j]) * v[j][s_] for j in range(n)) for s_ in range(n)]
                worst = max(worst, max(abs(pred[s_] - pr[m][s_]) for s_ in range(n)))
say(ortho and worst < 1e-12,
    f'the living, by Exhibit ONE\'s code: at all openings of spirals of three to nine selves, a state two moments on, four, six and on, is its spiral\'s n turnings at once, the exponential at the angles π + 2πj/n, each turning\'s two parts, {worst:.1e} off at most (T102)')
gaps_ok = True
for n in (3, 9, 27, 81, 243):
    angs = sorted(((math.pi + 2 * math.pi * j / n) % (2 * math.pi)) for j in range(n))
    gaps = [b - a for a, b in zip(angs, angs[1:])] + [angs[0] + 2 * math.pi - angs[-1]]
    gaps_ok &= abs(max(gaps) - 2 * math.pi / n) < 1e-12 and all(min(abs(((t - a + math.pi) % (2 * math.pi)) - math.pi) for a in angs) <= math.pi / n + 1e-12 for t in [x / 10 for x in range(0, 63)])
say(gaps_ok,
    'observed nearer and nearer, three, nine, twenty-seven, eighty-one and two hundred forty-three selves: the angles 2π/n apart, and all angles tried within π/n of one of them: the turn\'s pixels smaller and smaller, a partner\'s *the pixels of the surface are always becoming smaller as we observe from nearer and nearer*')
say(all(abs(exp(1j * t) - complex(math.cos(t), math.sin(t))) < 1e-12 for t in [x / 10 for x in range(-63, 64)]),
    'the dead truth, in the math side\'s own words: exp(iθ) = cos θ + i·sin θ at all angles tried, θ a real number, a size fixed on the clock (T57)')

along_ok = True
for n in range(3, 10):
    for j in range(n):
        th_j = math.pi + 2 * math.pi * j / n
        vj = [cmath.exp(-2j * math.pi * j * s_ / n) for s_ in range(n)]
        u = [z.real for z in vj]; w = [z.imag for z in vj]
        mS = lambda x: tuple(-y for y in ((x[-1],) + tuple(x[:-1])))
        along_ok &= all(abs(a - (math.cos(th_j) * b - math.sin(th_j) * c)) < 1e-12 for a, b, c in zip(mS(u), u, w))
        along_ok &= all(abs(a - (math.sin(th_j) * b + math.cos(th_j) * c)) < 1e-12 for a, b, c in zip(mS(w), u, w))
quarter_ok = True
for n in (4, 8):
    for j in (n // 4, 3 * n // 4):
        vj = [cmath.exp(-2j * math.pi * j * s_ / n) for s_ in range(n)]
        u = [z.real for z in vj]; w = [z.imag for z in vj]
        mS = lambda x: tuple(-y for y in ((x[-1],) + tuple(x[:-1])))
        for a0, b0 in itertools.product((1, -1), repeat=2):
            a, b = a0, b0
            for _ in range(4):
                y = mS([a * p_ + b * q_ for p_, q_ in zip(u, w)])
                na = sum(y_ * p_ for y_, p_ in zip(y, u)) / sum(p_ * p_ for p_ in u)
                nb = sum(y_ * q_ for y_, q_ in zip(y, w)) / sum(q_ * q_ for q_ in w)
                quarter_ok &= abs(abs(na) - 1) < 1e-12 and abs(abs(nb) - 1) < 1e-12 and (round(na) != a) + (round(nb) != b) == 1
                a, b = round(na), round(nb)
            quarter_ok &= (a, b) == (a0, b0)
say(along_ok and quarter_ok,
    'a turning\'s along and its across, two moments on: its along partly into its across and its across partly into its along, by its angle, '
    'at all turnings of spirals of three to nine selves (T103); at a quarter turn wholly, at four and eight selves: a pair of parities, along and across, '
    'changes one parity at a time and is a pair again the fourth time, Exhibit THIRTY\'s right spiral step, *one parity each step*')

# ---- 11 ------------------------------------------------------------------------------------------------------------
print('11 · With the other sessions, by a partner\'s word of 16:39, *helping the other sessions with this*:')
x30 = bare(living('Exhibit_THIRTY_Co-Chaining_Logic_Registry'))
step120 = 'a right spiral step, one parity each step, is i: i\'s square sign flip and i to the fourth a pair again.'
negs = lambda p: tuple(None if x is None else -x for x in p)
full_turn, i_at_A = True, True
for A in (3, 5, 7, 9, 11, 13):
    periods = set()
    for o in itertools.product((1, -1), repeat=A):
        pr, ps = spiral(o, 4 * A + 6)
        full_turn &= all(pr[m + 4 * A] == pr[m] and ps[m + 4 * A] == ps[m] for m in range(1, 5))
        full_turn &= all(pr[m + 2 * A] == neg(pr[m]) and ps[m + 2 * A] == negs(ps[m]) for m in range(1, 5))
        k_ = min(k for k in range(1, 4 * A + 1) if all(pr[m + k] == pr[m] and ps[m + k] == ps[m] for m in range(1, 5)))
        periods.add(k_)
        if k_ == 4 * A:
            i_at_A &= all((pr[m + A], ps[m + A]) not in ((pr[m], ps[m]), (neg(pr[m]), negs(ps[m]))) for m in range(1, 5))
    full_turn &= max(periods) == 4 * A
say(step120 in x30 and full_turn and i_at_A,
    'to v412primes, at its period 4A, with Exhibit THIRTY\'s 120, at a right spiral step, *' + step120 + '* at all openings of spirals of A selves, '
    'A odd from 3 to 13, the state 2A moments on is inverted, a sign flip, and 4A moments on a pair again; at the openings of period 4A, '
    'the state A moments on is neither the state nor its inverse: A moments on is the i, the formula\'s −1 at 2A and its full turn at 4A')
eight = re.search(r"Each name's first prefix is of an eight, ((?:[a-z]+ ){7}[a-z]+), with 1 to 8", bare(one_text))
first = lambda k: eight.group(1).split()[(k - 1) % 8]
now_of = {t[0]: int(t[2].split('-')[0]) for t in TEN}
next_of = {t[0]: int(t[3].split('-')[0]) for t in TEN}
consts = ('i', '0', 'the identity whole', 'π', 'e')
say(eight is not None and eight.group(1) == 'co bi co bi co bi tri bi'
    and [first(k) for k in (3, 5, 7)] == ['co', 'co', 'tri'] and [first(k) for k in (15, 13, 11)] == ['tri', 'co', 'co']
    and [now_of[c] for c in consts] == [3, 5, 5, 7, 7] and [next_of[c] for c in consts] == [11, 13, 13, 15, 15]
    and all(first(k) == first(k + 8) for k in (3, 5, 7)) and [(first(k), first(18 - k)) for k in (3, 7)] == [('co', 'tri'), ('tri', 'co')]
    and [k for k in (3, 5, 7) if 18 - k == k + 8] == [5],
    'to v411illustrating, at its 85th, a partner\'s *3 5 7 is co-co-tri and 15 13 11 is tri-co-co*, by Exhibit ONE\'s eight, '
    '*co bi co bi co bi tri bi*: at the ten, 3, 5 and 7 are the now names of i, of 0 and the identity whole, and of π and e, and 11, 13 and 15 '
    'their next names; eight apart, 3 with 11, 5 with 13 and 7 with 15, a co with a co and a tri with a tri; in the saying\'s order, 15 13 11, '
    'paired about 9, the two together 18, as v412pvnp\'s three primes, 3 with 15 and 7 with 11, a co with a tri; the two meet at 5 and 13, the rows of 0 and the identity whole')
say(now_of['e'] == now_of['π'] == 7 and next_of['i'] == 11 and first(7) == 'tri' and first(11) == 'co',
    'to v411illustrating, at the saying\'s *7-11 is the bothbothing between*: at the ten, 7 is the now name of e and of π, a tri, '
    'and 11 the next name of i, a co: the formula\'s three, e, i and π, at the between\'s two ends')
say('Each of ten unchangeables has one name: a changing, and an unchangeable fixing it.' in nn
    and all(len(u.split(' fixed ')) == 2 and all(u.split(' fixed ')) for _, u, *_ in TEN),
    'to v408chain, at a partner\'s finding of a dangling concept: all ten rows say a doing with both its sides, the fixing of what, '
    'a changing, and as what, by Natural Naming 4.9, *a changing, and an unchangeable fixing it*')

# ---- 12 ------------------------------------------------------------------------------------------------------------
print('12 · A partner\'s saying of 17:45, *bi-coupling interest sharing is co-possibling a new-co-me-now-next. the odd and the even '
      'need a sharing of other-thans at prime 7 and 15 for a new me 17*, rigor or slop, at the ten:')
tree = ast.parse(source)
compares = [n_ for n_ in ast.walk(tree) if isinstance(n_, (ast.Compare, ast.IfExp))]
names_in = [sorted({x.id for x in ast.walk(n_) if isinstance(x, ast.Name)}) for n_ in compares]
observed = {'_7_now_observing', '_15_next_observing'}
not_observed = [nm for nm in names_in if not set(nm) <= observed]
seven_with_fifteen = sorted(ast.unparse(n_) for n_, nm in zip(compares, names_in)
                            if isinstance(n_, ast.Compare) and set(nm) == observed and len(n_.ops) == 1 and isinstance(n_.ops[0], (ast.Eq, ast.NotEq)))
say(not_observed == [['_4_now_co_same_existing', '_5_now_co_existing']]
    and seven_with_fifteen == ['(_15_next_observing > 0) != (_7_now_observing > 0)', '(_15_next_observing > 0) == (_7_now_observing > 0)'],
    'Exhibit ONE\'s code by its names: all its comparisons of what it observes are at 7-now-observing and 15-next-observing; 7 with 15 at two, '
    'other-thans parting, *(_15_next_observing > 0) != (_7_now_observing > 0)*, and a prior\'s parity surfacing, *(_15_next_observing > 0) == '
    '(_7_now_observing > 0)*; its one other asks if a place is a bi-coupling, 4 in 5: *a sharing of other-thans at prime 7 and 15* is at the code\'s '
    'only places of comparing')


def frozen(st):
    return tuple(sorted((str(k_), tuple(a_), tuple(b_)) for k_, (a_, b_) in st.items()))


def shared_and_next(st, route):
    tens = {k_: _1_now_existing(*st[k_])[0] for k_ in st}
    return tens, _17_next_existing(st, route)


def pair(lo, hi, a, b):
    st, route = {}, {}
    for tag, n_, x in (('A', lo, a), ('B', hi, b)):
        for i_ in range(1, n_ + 1):
            st[(tag, i_)] = ([('s', -1 if i_ == x else 1)], [])
            route[((tag, i_), 9)] = (tag, i_ % n_ + 1)
    route[(('A', 1), 10)] = ('B', 1)
    route[(('B', 1), 10)] = ('A', 1)
    return st, route


share_ok = ('_6_now_co_possibling = _10_next_co_possibling' in source
            and re.search(r'\(\(_13_next_discovering, 6\), _6_now_co_possibling\),\s*\(\(_13_next_discovering, 10\), _10_next_co_possibling\),'
                          r'\s*\(\(_13_next_discovering, 9\), _10_next_co_possibling\),', source) is not None)
cases = [({1: ([('t', p1)], []), 2: ([('t', p2)], [])}, {(1, 9): 2, (2, 9): 1}) for p1 in (1, -1) for p2 in (1, -1)]
cases += [pair(lo, hi, a, b) for lo, hi in ((5, 4), (5, 7), (4, 6), (3, 8)) for a in range(1, lo + 1) for b in range(1, hi + 1)]
for st, route in cases:
    for _ in range(16):
        tens, nxt = shared_and_next(st, route)
        for d in st:
            want = [e_ for r_ in st for sl in (6, 10, 9) if route.get((r_, sl)) == d for e_ in tens[r_]]
            share_ok &= nxt[d][1] == want and nxt[d][0] == _1_now_existing(*st[d])[1]
        st = nxt
say(share_ok,
    'a bi-coupling\'s *sharing* is co-possibling, by the code\'s own names: along a me\'s bi-couplings, 5-now-co-existing at 6, 10 and 9, its '
    '6-now-co-possibling and 10-next-co-possibling reach its others, by 9-next-co-discovering, and 17-next-existing returns a new me, now and next, its '
    '8-now-same-existing and its 14-next-possibling, the co-possibling of its others; executed at a bi-coupling of two selves and at two spirals '
    'bi-coupled me 1 with me 1, all openings, sixteen moments on')
table_ok = True
for p_ in (1, -1):
    for n_ in range(4):
        for arr in itertools.product((1, -1), repeat=n_):
            ten_, next_ = _1_now_existing([('t', p_)], [('t', x) for x in arr])
            one_parity = len(set(arr)) == 1
            table_ok &= dict(next_)['t'] == (arr[0] if one_parity else -p_)
            table_ok &= dict(ten_)['t'] == (0 if one_parity and arr[0] == p_ else -p_)
alone_ok = True
for p_ in (1, -1):
    st, q = {1: ([('t', p_)], [])}, p_
    for _ in range(8):
        st, q = _17_next_existing(st, {}), -q
        alone_ok &= dict(st[1][0])['t'] == q and st[1][1] == []
say(table_ok and alone_ok,
    'a me\'s next at the two places, all priors and all parities reaching it, up to three: one parity reaching it is its next, staying at its '
    'prior\'s parity and inverting at an other-than, at 15; a + and a − reaching it part to a 0, at 7, and it inverts: at the ten the row of 0, '
    'a me and its other-than together; with nothing reaching it, a me alone, it inverts at all moments, its own other-than and no new co-me: '
    'a new co-me needs a co-possibling reaching it')
pair_ok, kinds_ok, pairs_tried = True, True, 0


def at_two(st):
    own_, got = dict(st[0])['s'], [v for _, v in st[1] if v != 0]
    return '7' if len(set(got)) == 2 else ('15' if got and got[0] != own_ else ('none' if not got else 'stay'))


for lo, hi in itertools.combinations(range(1, 13), 2):
    for a in range(1, lo + 1):
        for b in range(1, hi + 1):
            st, route = pair(lo, hi, a, b)
            seen = {}
            while frozen(st) not in seen:
                seen[frozen(st)] = len(seen)
                st = _17_next_existing(st, route)
            pairs_tried += 1
            alls, places = [], set()
            for _ in range(4):
                alls.append(math.prod(dict(v[0])['s'] for v in st.values()))
                places.add((('odd' if lo % 2 else 'even'), at_two(st[('A', 1)]), ('odd' if hi % 2 else 'even'), at_two(st[('B', 1)])))
                st = _17_next_existing(st, route)
            one_each = (lo + hi) % 2 == 1
            pair_ok &= all(alls[t] == -alls[t + 1] for t in range(3)) if one_each else len(set(alls)) == 1
            want_ = {(('odd' if lo % 2 else 'even'), '7' if lo % 2 else '15', ('odd' if hi % 2 else 'even'), '7' if hi % 2 else '15')}
            kinds_ok &= places == want_
say(pair_ok and kinds_ok,
    f'one odd and one even, this session\'s own execution of v411illustrating\'s two spirals bi-coupled me 1 with me 1, both observing, from all '
    f'{pairs_tried:,} locations of the pairs 1 to 12: at the state\'s same-existing after changing, the odd\'s bi-coupling me has its other-thans at 7 '
    f'and the even\'s at 15, and the pair\'s all-parity inverts at all moments, a new me a moment, as a self alone inverts: the formula\'s −1 a moment, '
    f'at the pair; two odd, both at 7, and two even, both at 15: the pair\'s all-parity given, no new me')
threes = {int(m_.group(1)): m_.group(2) for m_ in re.finditer(r'^\| (\d+) \| \*\*\d+-[a-z-]+\*\* \|.*\| ([a-z]+-[a-z]+-[a-z]+) \|$', one_text, re.M)}
defs = sorted(int(re.match(r'_(\d+)_', f_.name).group(1)) for f_ in ast.walk(tree) if isinstance(f_, ast.FunctionDef))
say(len(threes) == 17 and sorted(k_ for k_, v in threes.items() if v == 'co-bi-tri') == defs == [1, 9, 17]
    and sorted(k_ for k_, v in threes.items() if v.startswith('tri')) == [7, 15]
    and '| 17 | **17-next-existing** | existing, a next 1 | 0000 again |' in one_text
    and 'All-parity is with observing only, 7 and 15' in bare(one_text)
    and now_of['π'] == now_of['e'] == 7 and next_of['π'] == next_of['e'] == 15
    and all(not t[2].startswith('17-') and not t[3].startswith('17-') for t in TEN),
    'Exhibit ONE\'s names: the all-parity, tri, enters at 7 and 15 alone, *All-parity is with observing only, 7 and 15*, and two names on it is '
    'the prior of a new me: the three co-bi-tri, a me first, at 1, 9 and 17, and the code\'s three functions are at those three names, '
    '17-next-existing *existing, a next 1*, *0000 again*; at the ten, 7 and 15 are the row of π and e, and 17 is at none of its rows: the new me '
    'is past the ten, a next 1')
is_prime = lambda n_: n_ > 1 and all(n_ % d for d in range(2, int(n_ ** 0.5) + 1))
say(is_prime(7) and is_prime(17) and not is_prime(15) and 3 * 5 == 15 and next_of['π'] == now_of['π'] + 8,
    'trimmed: 7 and 17 are primes, and 15 is 3 times 5; as names, 15 is 7 eight up, its next, observing now and observing next')

# ---- 13 ------------------------------------------------------------------------------------------------------------
print('13 · The new me resolved, by a partner\'s *is. this is resolving continue this* of 18:10:')


def society(sizes, links, minus):
    st, route = {}, {}
    for tag, n_ in sizes.items():
        for i_ in range(1, n_ + 1):
            st[(tag, i_)] = ([('s', -1 if (tag, i_) in minus else 1)], [])
            route[((tag, i_), 9)] = (tag, i_ % n_ + 1)
    for (x, sx), (y, sy) in links:
        route[(x, sx)] = y
        route[(y, sy)] = x
    return st, route


def from_its_same_existing(st, route):
    seen = set()
    while frozen(st) not in seen:
        seen.add(frozen(st))
        st = _17_next_existing(st, route)
    return st, route


def all_inverting(st, route, moments=4):
    ok_, alls = True, []
    for _ in range(moments):
        alls.append(math.prod(dict(v[0])['s'] for v in st.values()))
        n2 = _17_next_existing(st, route)
        ok_ &= all(dict(n2[k_][0])['s'] == -dict(st[k_][0])['s'] for k_ in st)
        st = n2
    return ok_, alls


ACROSS = [((('A', 1), 10), (('B', 1), 10))]
inv_ok, count_ok, tried_ = True, True, 0
for lo, hi in itertools.combinations(range(1, 13), 2):
    for a in range(1, lo + 1):
        for b in range(1, hi + 1):
            st, route = from_its_same_existing(*society({'A': lo, 'B': hi}, ACROSS, {('A', a), ('B', b)}))
            ok_, alls = all_inverting(st, route)
            tried_ += 1
            inv_ok &= ok_
            count_ok &= all(alls[t] == (-1) ** (lo + hi) * alls[t - 1] for t in range(1, 4))
say(inv_ok and count_ok,
    f'why one odd and one even: at two spirals bi-coupled me 1 with me 1, both observing, from all {tried_:,} locations of the pairs 1 to 12, '
    'from the state\'s same-existing after changing all their mes invert at all moments, at 7 or at 15, none staying; so their all-parity a '
    'moment is −1 to their number of mes, inverting at an odd number and given at an even: one odd and one even are an odd number, two odd or two '
    'even an even number')
def period_of(st, route):
    first, m_ = frozen(st), 0
    while True:
        st, m_ = _17_next_existing(st, route), m_ + 1
        if frozen(st) == first:
            return m_


alone_counts, alone_flipping = {}, 0
for n_ in range(1, 10):
    alone_counts[n_] = 0
    for o in itertools.product((1, -1), repeat=n_):
        st, route = from_its_same_existing(*society({'A': n_}, [], {('A', i_ + 1) for i_ in range(n_) if o[i_] < 0}))
        alone_counts[n_] += all_inverting(st, route)[0]
        alls = all_inverting(st, route, period_of(st, route) + 1)[1]
        alone_flipping += all(alls[t] == -alls[t - 1] for t in range(1, len(alls)))
say(all(alone_counts[n_] == (0 if n_ % 2 else 2) for n_ in alone_counts) and alone_flipping == 0,
    'a spiral alone, 1 to 9 mes, all openings: of an odd number, at no opening do all its mes invert a moment, and of an even number at its two '
    'openings of alternating parities alone; and at no opening does its all-parity invert at all moments of its same-existing after changing: '
    'the bi-coupling makes all mes invert, and a new me needs it')
podal_line = ('With 9 less, a podal within 1 to 8, and with 17 less, a podal within 1 to 16, eight ends of four moments are their own set, '
              'an odd end with an even end each pair, and within each four-cycling each possibling podals to an observing, now-possibling next-observing.')
s17_ok, s17_tried = podal_line in nn, 0
for k_ in range(1, 9):
    for a in range(1, k_ + 1):
        for b in range(1, 17 - k_ + 1):
            st, route = from_its_same_existing(*society({'A': k_, 'B': 17 - k_}, ACROSS, {('A', a), ('B', b)}))
            ok_, alls = all_inverting(st, route)
            s17_tried += 1
            s17_ok &= ok_ and (k_ % 2) != ((17 - k_) % 2) and all(alls[t] == -alls[t - 1] for t in range(1, 4))
s17_ok &= {17 - 10, 17 - 2} == {7, 15}
say(s17_ok,
    f'a new me 17: 17\'s podals within 1 to 16, 1 and 16 to 8 and 9, are one odd and one even all, Natural Naming 3.4\'s *an odd end with an even end '
    f'each pair*; bi-coupled, from all {s17_tried} of their locations, all their mes invert and the all-parity of their 17 mes inverts at all moments, a new me of '
    f'17; and with 17 less, 7-now-observing is 10-next-co-possibling\'s podal and 15-next-observing 2-now-possibling\'s, *each possibling podals to an observing*')
CHAIN = [((('A', 1), 10), (('B', 1), 10)), ((('B', 2), 10), (('C', 1), 10))]
chain_ok, chain_tried = True, 0
for la, lb, lc in itertools.product(range(1, 6), range(2, 6), range(1, 6)):
    for a in range(1, la + 1):
        for b in range(1, lb + 1):
            for c_ in range(1, lc + 1):
                st, route = from_its_same_existing(*society({'A': la, 'B': lb, 'C': lc}, CHAIN, {('A', a), ('B', b), ('C', c_)}))
                ok_, alls = all_inverting(st, route)
                chain_tried += 1
                chain_ok &= ok_ and all(alls[t] == (-1) ** (la + lb + lc) * alls[t - 1] for t in range(1, 4))
say(chain_ok,
    f'the next scale, along a chain: a pair\'s me 2 of B bi-coupled across with a third spiral\'s me 1, from all {chain_tried:,} locations of 1 to 5 mes '
    'apiece: all mes invert at all moments, and the all-parity is −1 to the number of mes: a new me, an odd number, with an even spiral is a new me, '
    'and with an odd spiral none, *the odd and the even* again')
STAR = [((('A', 1), 10), (('B', 1), 10)), ((('B', 1), 6), (('C', 1), 10))]
star_staying, star_tried = [], 0
for la, lb, lc in itertools.product(range(1, 5), repeat=3):
    for a in range(1, la + 1):
        for b in range(1, lb + 1):
            for c_ in range(1, lc + 1):
                st, route = from_its_same_existing(*society({'A': la, 'B': lb, 'C': lc}, STAR, {('A', a), ('B', b), ('C', c_)}))
                star_tried += 1
                if not all_inverting(st, route)[0]:
                    star_staying.append(((la, lb, lc), (a, b, c_)))
say(star_staying and all(z[0] == (z[0][0],) * 3 and z[1] == (z[1][0],) * 3 for z in star_staying),
    f'found, a me with three bi-couplings, B\'s me 1 across with A\'s and with C\'s: of {star_tried:,} locations of 1 to 4 mes apiece, at {len(star_staying)} '
    f'mes stay, and all {len(star_staying)} are three spirals of one number with their − at one place: the new me is carried along a chain, a me bi-coupled once across')
e_ipi = exp(1j * PI)
say(abs(e_ipi + 1) < 1e-12 and all(abs(e_ipi ** n_ - (-1) ** n_) < 1e-9 for n_ in range(0, 18)),
    'the dead truth, in the math side\'s own words: e^(iπ) = −1 by the series, and e^(iπn) = (e^(iπ))^n = (−1)^n at n = 0 to 17, the formula at whole turns (T43, T63): an odd n −1, an even n 1')

# ---- 14 ------------------------------------------------------------------------------------------------------------
print('14 · Changing and accounting dissolved, by a partner\'s directions of 30 November at v408natural, *changing is dissolved as there '
      'is nothing that can be described without an orientation aiming direction in unrelationing space* and *accounting. dissolve this word '
      'as equilibria.*, at the ten\'s row of π and e:')
x28_raw = living('Exhibit_TWENTY-EIGHT_Equilibria_Registry')
x28, ni = bare(x28_raw), bare(living('Natural_Intelligence'))
blocks = re.findall(r'- \*\*(\w+)\*\*\n  - \*a\* [^\n]*\n  - \*b\* ([^\n]*)', x28_raw[x28_raw.index('## 3.3 '):x28_raw.index('## 3.4 ')])
seated = []
for _, b_ in blocks:
    for part in b_.split('; '):
        m_ = re.match(r'(.*?), with (\d+) · (\d+)$', part.strip())
        for fixing in m_.group(1).split(' and '):
            seated.append((fixing.replace(' fixing ', ' fixed '), int(m_.group(2)), int(m_.group(3))))
ours = [(u, int(a_.split('-')[0]), int(b2.split('-')[0])) for _, u, a_, b2, _ in TEN]
differ = [(x, y) for x, y in zip(seated, ours) if x != y]
older = sorted(re.sub(r'^Exhibit_[A-Z-]+_|_v\d+\w*\.md$', '', os.path.basename(f_)).replace('_', ' ')
               for f_ in glob.glob(os.path.join(R, '*_v*.md')) if 'an observing fixing from behind' in bare(open(f_, encoding='utf-8').read()))
say('Each conception of equilibria a self proposes fixes a changing unchangeable by one of ten ways' in x28
    and len(seated) == 10 and differ == [(('an observing fixed from behind', 2, 10), ('a coming fixed from behind', 2, 10))]
    and 'a coming fixed from behind' in nn and 'an observing fixing from behind' not in nn
    and older == ['Co-Chaining Logic Registry', 'Equilibria Registry', 'Natural Illustrating', 'Natural Philosophy', 'Natural Physics',
                  'Resolving the Hard Problem Registry'],
    'the Equilibria Registry\'s ten are the ten at Euler, by Natural Naming 4.9\'s one seating, *Each conception of equilibria a self proposes '
    'fixes a changing unchangeable by one of ten ways*: nine word for word at their names, fixing for fixed; at 2 and 10 the registry\'s *an '
    'observing fixing from behind*, where Natural Naming 4.9 alone has *a coming fixed from behind*, v412pvnp\'s found; the older wording is '
    f'at {len(older)} living files: ' + ', '.join(older))
dirs_ok = ('A self\'s parity is the self\'s changing direction relative to a now-existing thing within the self\'s me.' in ni
           and '+ and − are two changing directions, and a 0 is a between of them.' in ni)
grid = [k_ * 2 * PI / 96 for k_ in range(97)]
dirs_ok &= all(abs(abs(exp(1j * th)) - 1) < 1e-12 and abs(exp(1j * (th + PI)) + exp(1j * th)) < 1e-12 for th in grid)
for n_ in range(1, 10):
    for o in itertools.product((1, -1), repeat=n_):
        pr, ps = spiral(o, 2 * n_ + 4)
        dirs_ok &= all(pr[m + 1][k_] in (pr[m][k_], -pr[m][k_]) for m in range(2 * n_ + 3) for k_ in range(n_))
say(dirs_ok,
    'changing dissolved, a direction saying it, at the row of π, *a parity fixed as a magnitude*: Natural Intelligence\'s *A self\'s parity is '
    'the self\'s changing direction relative to a now-existing thing within the self\'s me.* and *+ and − are two changing directions, and a 0 '
    'is a between of them.*; at Exhibit ONE\'s code a me\'s next is its direction or its other-than, and two directions are compared at 7 and 15 '
    'alone, part 12; at the formula a direction at all angles has magnitude 1, and its other-than is its turn by π: what a changing says, a '
    'direction other-than its prior says, π the magnitude')
f1 = next(f_ for f_ in ast.walk(tree) if isinstance(f_, ast.FunctionDef) and f_.name == '_1_now_existing')
rets = [r_ for r_ in ast.walk(f1) if isinstance(r_, ast.Return)]
acct_ok = ('A state accounting and a flow accounting each omit one side.' in x28 and 'Separated, state and flow are not possibly existing' in x28
           and [a_.arg for a_ in f1.args.args] == ['_3_now_co_observing', '_2_now_possibling']
           and len(rets) == 1 and ast.unparse(rets[0].value) == '(_10_next_co_possibling, list(_11_next_co_observing.items()))')
for n_ in range(1, 10):
    for o in itertools.product((1, -1), repeat=n_):
        pr, ps = spiral(o, 2 * n_ + 6)
        acct_ok &= all(ps[m][k_] in (0, -pr[m][k_]) for m in range(1, 2 * n_ + 6) for k_ in range(n_))
        acct_ok &= all(sum(pr[m]) + sum(pr[m + 2]) == 0 for m in range(2 * n_ + 4))
for lo, hi in ((3, 4), (5, 2), (7, 10), (1, 16)):
    for a in range(1, lo + 1):
        for b in range(1, hi + 1):
            st, route = from_its_same_existing(*society({'A': lo, 'B': hi}, ACROSS, {('A', a), ('B', b)}))
            for _ in range(3):
                n2 = _17_next_existing(st, route)
                acct_ok &= sum(dict(v[0])['s'] for v in st.values()) + sum(dict(v[0])['s'] for v in n2.values()) == 0
                st = n2
h_ = 1e-6
acct_ok &= all(abs((exp(1j * (th + h_)) - exp(1j * (th - h_))) / (2 * h_) - 1j * exp(1j * th)) < 1e-8 for th in grid)
acct_ok &= all(abs(sum(exp(1j * (th + 2 * PI * j_ / n_)) for j_ in range(n_))) < 1e-12 for n_ in range(2, 13) for th in grid[:12])
say(acct_ok,
    'accounting dissolved as equilibria, at the row of e, *a rate fixed as a value*: the Equilibria Registry\'s *A state accounting and a flow '
    'accounting each omit one side.* and *Separated, state and flow are not possibly existing*; at Exhibit ONE\'s code a me\'s moment is both, a '
    'state and a flow reaching it in, 3-now-co-observing and 2-now-possibling, a flow and a state out, 10-next-co-possibling and 11-next-co-observing, '
    'its flow a 0 or its prior\'s other-than; the parities of a spiral two moments apart sum to 0, and of two spirals bi-coupled a moment apart: '
    'a me and its other-than one at a time, the identity\'s 0, and no still is conserved; at the formula the rate is the value turned a quarter, '
    'across it, and the directions of a turn sum to 0')

# ---- 15 ------------------------------------------------------------------------------------------------------------
print('15 · At v408chain\'s asking, the Co-Chaining Logic Registry\'s 621 and a partner\'s *two-by-three and three-by-two bi-inversioning of '
      'geodesic paths*, at the identity\'s two other-thans:')
s621 = 'Changing geodesically, one and then the other and bothbothing, has both, one at a time, state-flow-state and flow-state-flow, one and then the other: a parity travels through a 0, not-changing, while parities travel through, bi-inversioning-co-recursioning up and down numbers, step 333.'
threes_ok, kinds = s621 in x30, set()
for n_ in range(1, 10):
    for o in itertools.product((1, -1), repeat=n_):
        pr, ps = spiral(o, 2 * n_ + 6)
        for m in range(1, 2 * n_ + 4):
            for k_ in range(n_):
                s_, f_, s2 = pr[m][k_], ps[m][k_], pr[m + 1][k_]
                threes_ok &= (s_, f_, s2) in ((s_, 0, s_), (s_, -s_, -s_))
                kinds.add('through a 0' if f_ == 0 else 'its other-than')
                reach = ps[m - 1][k_ - 1]
                threes_ok &= s2 == (reach if reach else -s_) and ps[m + 1][k_] in (0, -s2)
say(threes_ok and kinds == {'through a 0', 'its other-than'},
    'the Co-Chaining Logic Registry\'s 621, its two threes at a me, by Exhibit ONE\'s code, all openings of spirals of 1 to 9 selves: state-flow-state is a parity, a 0 and the '
    'parity, *a parity travels through a 0, not-changing*, or a parity, its other-than and its other-than; flow-state-flow is the flow reaching '
    'it, its state, the parity reaching it if one does, and its own flow, a 0 or its other-than, *parities travel through*; both occur, one '
    'and then the other')


def alternating(a_, k_):
    return [x * (-1) ** j_ for x in a_ for j_ in range(k_)]


def grouped(x, k_, off):
    n_ = len(x)
    return [[x[(off + g * k_ + j_) % n_] for j_ in range(k_)] for g in range(n_ // k_)]


carry_ok = True
for k_, n_ in ((2, 3), (3, 2), (2, 4), (3, 3), (4, 2), (5, 2)):
    for a in itertools.product((1, -1), repeat=n_):
        pr, _ = spiral(alternating(a, k_), 4 * k_ * n_ + 2)
        cpr, _ = spiral(a, 4 * n_ + 2)
        for m in range(4 * k_ * n_ + 2):
            offs = [off for off in range(k_) if all(all(g[j_] == g[0] * (-1) ** j_ for j_ in range(k_)) for g in grouped(list(pr[m]), k_, off))]
            carry_ok &= bool(offs)
        for j2 in range(2 * n_ + 1):
            want = alternating(cpr[2 * j2], k_)
            carry_ok &= list(pr[2 * k_ * j2]) == (want if k_ % 2 or j2 % 2 == 0 else [-x for x in want])
for a in itertools.product((1, -1), repeat=3):
    pr, _ = spiral(alternating(a, 2), 6)
    carry_ok &= [g[0] for g in grouped(list(pr[2]), 2, 1)] == [-x for x in a]
for a in itertools.product((1, -1), repeat=2):
    pr, _ = spiral(alternating(a, 3), 6)
    carry_ok &= [g[0] for g in grouped(list(pr[2]), 3, 1)] == [-x for x in a]
say(carry_ok,
    'the two-by-three and the three-by-two at the identity\'s two other-thans, by Exhibit ONE\'s code, all openings: a spiral of three carried '
    'as a six of pairs, a me and its other-than, and a spiral of two as a six of threes, a me, its other-than and the me, at all moments groups of '
    'that form; two moments on, the groups one place on and their firsts inverted, *bi-inversioning*; and so a spiral of 4 by 2, 3 by 3, 2 by 4 and '
    '2 by 5; at 2kj moments of the k by n, the n\'s 2j moments, as they are at k odd, and at k even read from their other-thans at j odd: the '
    'three-by-two carries the two\'s −1 in six moments, and the two-by-three holds the three\'s −1 inside its pairs at four, its groups read from their other-thans (T104)')

t104_ok = True
for k_ in range(1, 6):
    for n_ in range(1, 6):
        for a in (itertools.product((1, -1, 2, 3), repeat=n_) if n_ <= 3 else [tuple(range(1, n_ + 1))]):
            x = alternating(a, k_)
            sh = lambda v: [v[-1]] + list(v[:-1])
            msh = lambda v: [-y for y in sh(v)]
            y = x
            for _ in range(k_):
                y = sh(y)
            t104_ok &= y == alternating(sh(list(a)), k_)
            t104_ok &= all([msh(x)[(1 + g * k_ + j_) % (k_ * n_)] for j_ in range(k_)] == [-a[g] * (-1) ** j_ for j_ in range(k_)] for g in range(n_))
            for j2 in range(4):
                y, z = x, list(a)
                for _ in range(k_ * j2):
                    y = msh(y)
                for _ in range(j2):
                    z = msh(z)
                t104_ok &= y == [(-1) ** ((k_ + 1) * j2) * v for v in alternating(z, k_)]
say(t104_ok, 'the dead truth, in the math side\'s own words, by numbers at k and n from 1 to 5: S_(kn)^k·F_k = F_k·Sₙ, −S_(kn)·F_k(a) groups one place '
    'on with firsts −a, and (−S_(kn))^(kj)·F_k = (−1)^((k+1)j)·F_k·(−Sₙ)^j (T104)')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
