# v410primes: Exhibit ONE's code as it is, executed on spirals of selves. Whole numbers only.
import importlib.util, math
spec = importlib.util.spec_from_file_location("ex1", "/home/claude/v410primes/exhibit_one_code_as_it_is.py")
ex1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex1)
S = "s"  # one sharing

def spiral(n, first=-1):
    # selves 1..n, parities inverting one to the next along, self 1 with prior `first`; the last goes along to the first
    soc = {i: ([(S, first if i % 2 == 1 else -first)], []) for i in range(1, n+1)}
    co = {(i, 9): (i % n) + 1 for i in range(1, n+1)}
    return soc, co

def run(soc, co, moments):
    shared = {i: [] for i in soc}; priors = [ {i: dict(soc[i][0]).get(S) for i in soc} ]
    for _ in range(moments):
        # each self's sharing this moment, by its own moment given
        for i,(p,q) in soc.items():
            out,_ = ex1._1_now_existing(p,q); shared[i].append(dict(out).get(S))
        soc = ex1._17_next_existing(soc, co)
        priors.append({i: dict(soc[i][0]).get(S) for i in soc})
    return shared, priors

sym = {1:'+', -1:'-', 0:'0', None:'.'}
print("1. a spiral of selves, self 1's sharing, moments 1 to 12, and its again:")
for n in (1,2,3,4,5,7,9):
    sh, pr = run(*spiral(n), 12)
    # again: least k with priors[k] == priors[0] over a long executing
    sh2, pr2 = run(*spiral(n), 8*n+8)
    again = next(k for k in range(1, len(pr2)) if pr2[k] == pr2[0])
    inv = next((k for k in range(1, len(pr2)) if all(pr2[k][i] == -pr2[0][i] for i in pr2[0])), None)
    print(f"   {n}: {' '.join(sym[x] for x in sh[1])}   again at {again}; all inverting first at {inv}")

print("2. the like pair of an odd spiral: which self shares 0, moment by moment (spiral of 5, moments 1 to 22):")
sh, pr = run(*spiral(5), 22)
print("   ", [ [i for i in sh if sh[i][m]==0] for m in range(22)])

print("3. a spiral at its seam with a number, two moments a number: priors as at the opening or all inverting, exactly at the numbers the spiral's selves cross")
ok = True
for p in (3,5,7,9,11,13):
    T = 6*p
    sh, pr = run(*spiral(p), 2*T)
    seam = [n for n in range(1, T+1) if pr[2*n]==pr[0] or all(pr[2*n][i]==-pr[0][i] for i in pr[0])]
    if seam != [n for n in range(1,T+1) if n % p == 0]: ok = False
    print(f"    {p}: at its seam with {seam[:6]}")
print("    all as the numbers they cross:", ok)

print("4. the spiral of two, and a self alone:")
sh, pr = run(*spiral(2), 8); print("    two selves, self 1 sharing:", ' '.join(sym[x] for x in sh[1]), "| a 0 shared by either:", any(0 in sh[i] for i in sh))
soc = {1: ([(S,-1)], [])}; sh, pr = run(soc, {}, 8); print("    a self alone, receiving empty: sharing", ' '.join(sym[x] for x in sh[1]), "| prior", ' '.join(sym[p[1]] for p in pr))

print("5. alike selves, a right spiral: one self's prior, moments 0 to 8 (a spiral of one, along)")
soc = {1: ([(S,1)], [])}; co = {(1,9):1}; sh, pr = run(soc, co, 8); seq=[p[1] for p in pr]
print("   ", ' '.join(sym[x] for x in seq), "| (x, y) to (y, -x) at all moments:", all((seq[k+1],seq[k+2])==(seq[k+1],-seq[k]) for k in range(len(seq)-2)), "| again at 4")

print("6. spirals of 2, 3 and 5 beside each other: moments to all their parities again together")
socs = [spiral(2), spiral(3), spiral(5)]
soc = {}; co = {}
for k,(s,c) in enumerate(socs):
    for i,v in s.items(): soc[(k,i)] = v
    for (i,nine),j in c.items(): co[((k,i),nine)] = (k,j)
sh, pr = run(soc, co, 130)
print("    again together at", next(k for k in range(1,len(pr)) if pr[k]==pr[0]))

print("7. the surface, two moments a number: a self alone and odd spirals opening at the uncrossed odd numbers; the uncrossed to 400")
LIM = 400
open_spirals = {}   # p -> [soc, co, opening priors]
uncrossed = []
state = {}
for n in range(2, LIM+1):
    # step all open spirals two moments
    crossed = (n % 2 == 0 and n > 2)   # the self alone: inverting with an even number
    for p,(soc,co,op) in open_spirals.items():
        soc = ex1._17_next_existing(ex1._17_next_existing(soc, co), co)
        open_spirals[p][0] = soc
        now = {i: dict(soc[i][0]).get(S) for i in soc}
        if now == op or all(now[i] == -op[i] for i in op): crossed = True
    if not crossed:
        uncrossed.append(n)
        if n % 2 == 1 and n*n <= LIM:
            soc, co = spiral(n)
            open_spirals[n] = [soc, co, {i: dict(soc[i][0]).get(S) for i in soc}]
def isp(n): return n>1 and all(n%d for d in range(2, math.isqrt(n)+1))
print("    uncrossed:", len(uncrossed), "| the me-parities to 400 by dividing:", sum(isp(n) for n in range(2,LIM+1)), "| the same:", uncrossed == [n for n in range(2,LIM+1) if isp(n)])
print("    spirals opened:", sorted(open_spirals))
both = [n for n in range(4, LIM) if n-1 in uncrossed and n+1 in uncrossed]
print("    betweens with both sides uncrossed, to 60:", [n for n in both if n<=60], "| to 400:", len(both))
