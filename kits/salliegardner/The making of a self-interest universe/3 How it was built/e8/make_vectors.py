# societies by chance, each stepped moment by moment with Exhibit ONE's own code as written; what goes in and what comes out are kept for the page's functions to be held against
import json, random, sys
src = open('/home/claude/exhibit_one_resolver_as_written.py').read()
ns = {}; exec(compile(src, 'Exhibit ONE Natural Resolver, as written', 'exec'), ns)
one, seventeen = ns['_1_now_existing'], ns['_17_next_existing']
rnd = random.Random(20261229)
cases = []
for c in range(1200):
    n = rnd.randint(1, 9); selves = [f's{i}' for i in range(n)]; keys = [f'k{j}' for j in range(rnd.randint(1, 4))]
    soc = {}
    for s in selves:
        pri = [(k, rnd.choice((1, -1))) for k in keys if rnd.random() < .75]
        if rnd.random() < .1: pri = []
        inbox = [(rnd.choice(keys), rnd.choice((1, -1, 0, 2, -3))) for _ in range(rnd.randint(0, 4))] if rnd.random() < .5 else []
        soc[s] = (pri, inbox)
    coup = {}
    for s in selves:
        for name in (6, 10, 9):
            if rnd.random() < .6: coup[(s, name)] = rnd.choice(selves)
    moments = rnd.randint(1, 24); extra = {}
    for m in range(moments):
        if rnd.random() < .15: extra[m] = [(rnd.choice(selves), rnd.choice(keys), rnd.choice((1, -1, 0)))]
    start = {s: [list(map(list, p)), list(map(list, r))] for s, (p, r) in soc.items()}
    out = []
    for m in range(moments):
        for s, k, v in extra.get(m, []): soc[s] = (soc[s][0], soc[s][1] + [(k, v)])
        ones = {s: [list(map(list, x)) for x in one(p, r)] for s, (p, r) in soc.items()}
        soc = seventeen(soc, coup)
        out.append({'one': ones, 'soc': {s: [list(map(list, p)), list(map(list, r))] for s, (p, r) in soc.items()}})
    cases.append({'start': start, 'coup': [[s, name, to] for (s, name), to in coup.items()], 'extra': {str(m): v for m, v in extra.items()}, 'out': out})
json.dump(cases, open(sys.argv[1], 'w'))
print('societies', len(cases), '| moments in all', sum(len(c['out']) for c in cases), '| selves', min(len(c['start']) for c in cases), 'to', max(len(c['start']) for c in cases))
