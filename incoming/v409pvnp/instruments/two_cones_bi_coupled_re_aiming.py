"""Two cones travelling together, bi-coupled into a me-parity, re-aiming on the wiring that names no way.

Each cone is a society of the wiring's places, all living, by the twelve lines as they are.
A self observes its cone's coupling, the wiring's word for its place at its cone's opening, and the same place of the other cone.
A universe opens cone A at an opening by a fold, and cone B at its all-other-than: both-both. No limit to universes.
Counted, for each marked opening p: openings stood at, by both cones together, until either stands at p.

    python3 -I incoming/v409pvnp/instruments/two_cones_bi_coupled_re_aiming.py .
"""
import statistics
from pathlib import Path
src = (Path(__file__).resolve().parent / "two_me_parities_on_a_surface_of_the_neither.py").read_text()
exec(src[src.index("NOT_BOTH = "):src.index("PLUS, MINUS, NEITHER")])
PLUS, MINUS, NEITHER = (True, False), (False, True), (False, False)

def the_word(state): return [MINUS if s == PLUS else PLUS for s in state]     # the unmet clause at an unmarked opening

def walk(n, L, universes, coupling):
    seen = []
    for u in range(universes):
        g = u ^ (u >> 1)
        A = [PLUS if g >> j & 1 else MINUS for j in range(n)]
        B = [MINUS if s == PLUS else PLUS for s in A]
        la, lb = [NEITHER] * n, [NEITHER] * n
        for t in range(L):
            seen.append(tuple(s == PLUS for s in A)); seen.append(tuple(s == PLUS for s in B))
            wa, wb = the_word(A), the_word(B)
            na = [now_and_same_existing_me_parity(A[i], [la[j] for j in coupling(i, n)] + [wa[i], lb[i]]) for i in range(n)]
            nb = [now_and_same_existing_me_parity(B[i], [lb[j] for j in coupling(i, n)] + [wb[i], la[i]]) for i in range(n)]
            la, A = [g for g, _ in na], [m for _, m in na]
            lb, B = [g for g, _ in nb], [m for _, m in nb]
    return seen

def spiral(i, n): return [(i - 1) % n]
def round_both(i, n): return [(i - 1) % n, (i + 1) % n]

print(f"{'places':>6} {'coupling':>11} {'openings':>9} {'p reached':>13} {'new openings a universe':>24} {'stood at, mean over p':>22} {'going through, mean':>20}")
for n in (4, 6, 8, 10):
    N = 1 << n
    for name, c in (("a co-chain", spiral), ("both ways", round_both)):
        L = 4 * n
        seq = walk(n, L, N, c)
        first = {}
        for t, q in enumerate(seq, 1): first.setdefault(q, t)
        per_universe = statistics.mean(len(set(seq[u * 2 * L:(u + 1) * 2 * L])) for u in range(N))
        print(f"{n:>6} {name:>11} {N:>9,} {len(first):>6,} of {N:<5,} {per_universe:>24.1f} {statistics.mean(first.values()):>22,.1f} {(N + 1) / 2:>20,.1f}", flush=True)
