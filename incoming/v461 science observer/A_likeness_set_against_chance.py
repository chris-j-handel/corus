# A likeness set against chance.
# Reads the rows of the sheet me-now-interest: me-now-interest_whole.csv, given as the one argument.
# Lays its 118 rows as 59 pairs three ways: side by side, row k with row 119 less k, row k with row 120 less k.
# Each pairing is set beside 4,000 pairings drawn at random, by the rare words two sentences both have.
# It reads the file and changes nothing. As first run on 29 December, and again on 30 December with
# each number the same: rows side by side had
# four times what random pairs have, rows two apart as much, and pairs across the ring no more than random.
import csv, re, math, random, sys, statistics as st
with open(sys.argv[1], encoding='utf-8', newline='') as f:
    raw = list(csv.reader(f))
body = {int(r[0]): r[1:7] for r in raw[1:] if r and r[0].strip().isdigit()}
N = len(body); assert N == 118
STOP = set('''the a an of and or to in on at by for with from as is are was were be been being it its this that these those there here which who whom whose what when where why how not no nor so than then too very can could may might must shall should will would do does did done has have had having one two each every all any both either neither other others another such same more most less least much many few some only own also just into onto over under above below between among through across along about after before again once still yet if but because while until upon out up down off per i we you he she they them their our us me my your his her itself themselves ourselves said says say'''.split())
def toks(s):
    return {w for w in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", s.lower()) if w not in STOP and len(w) > 1}
def build(cols):
    T = {n: toks(' '.join(body[n][c] for c in cols)) for n in body}
    df = {}
    for n in T:
        for w in T[n]: df[w] = df.get(w, 0) + 1
    idf = {w: math.log(N / d) for w, d in df.items()}
    norm = {n: math.sqrt(sum(idf[w] ** 2 for w in T[n])) or 1.0 for n in T}
    def sim(i, j): return sum(idf[w] ** 2 for w in T[i] & T[j]) / (norm[i] * norm[j])
    return T, idf, sim
def mean_sim(pairs, sim): return sum(sim(i, j) for i, j in pairs) / len(pairs)
odd_even = [(k, k + 1) for k in range(1, 118, 2)]
even_odd = [(k, k + 1) for k in range(2, 118, 2)]
def mirror(c): return [(k, c - k) for k in range(1, 119) if k < c - k <= 118]
random.seed(20261229)
for label, cols in (('the sentence alone (column Durable co-prior)', (0,)), ('the sentence with its two nows (Durable co-prior, Now universe, Now interest)', (0, 2, 3))):
    T, idf, sim = build(cols)
    rows = list(range(1, 119)); rnd = []
    for _ in range(4000):
        random.shuffle(rows); rnd.append(mean_sim(list(zip(rows[0::2], rows[1::2])), sim))
    mu, sd = st.mean(rnd), st.pstdev(rnd)
    print('==', label)
    print('   59 pairs drawn at random, 4000 times: mean %.4f, spread %.4f' % (mu, sd))
    for nm, pr in (('rows side by side, odd then even (1-2, 3-4 ...)', odd_even), ('rows side by side, even then odd (2-3, 4-5 ...)', even_odd), ('row k with row 119 less k', mirror(119)), ('row k with row 120 less k', mirror(120))):
        m = mean_sim(pr, sim); print('   %-48s %2d pairs: mean %.4f | %+.1f spreads from random | pairs sharing no word: %d' % (nm, len(pr), m, (m - mu) / sd, sum(1 for i, j in pr if not (T[i] & T[j]))))
    lag = {d: mean_sim([(k, k + d) for k in range(1, 119 - d)], sim) for d in (1, 2, 3, 5, 10, 30, 59)}
    print('   rows d apart, mean:', {d: round(v, 4) for d, v in lag.items()})
    mc = {c: mean_sim(mirror(c), sim) for c in range(105, 134)}
    order = sorted(mc, key=lambda c: -mc[c])
    print('   mirrors about other sums, 105 to 133: 119 is %d of %d, 120 is %d of %d | best: %s | least: %s' % (order.index(119) + 1, len(order), order.index(120) + 1, len(order), [(c, round(mc[c], 4)) for c in order[:3]], [(c, round(mc[c], 4)) for c in order[-2:]]))
    if cols == (0,):
        for nm, pr in (('row k with row 119 less k', mirror(119)), ('row k with row 120 less k', mirror(120)), ('rows side by side, odd then even', odd_even)):
            top = sorted(pr, key=lambda p: -sim(*p))[:5]
            print('   strongest pairs,', nm)
            for i, j in top:
                sh = sorted(T[i] & T[j], key=lambda w: -idf[w])[:6]
                print('      rows %d and %d: %.3f | shared: %s' % (i, j, sim(i, j), ', '.join(sh)))
T, idf, sim = build((0,))
print('\nrows side by side, the first words of each sentence:')
for k in range(1, 118, 2):
    a, b = body[k][0], body[k + 1][0]
    print('  %3d %-44s | %3d %-44s | %.2f' % (k, a[:44], k + 1, b[:44], sim(k, k + 1)))
