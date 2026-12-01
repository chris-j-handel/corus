/*
 * The longest stretch of consecutive numbers that the lines of the primes
 * p_1 .. p_k cover together with no gap: the largest L for which one residue
 * class per prime covers all of 0 .. L-1.  Jacobsthal's function of the
 * primorial is that L plus 1 (OEIS A048670).
 *
 * Exhaustive branch and bound: primes in increasing order, residues tried by
 * how many uncovered places they reach, pruned when the remaining primes'
 * best reaches cannot cover what is left.  An L is "feasible" when a covering
 * exists; the answer is the largest feasible L.  Exact, no heuristics.
 *
 * Usage: longest_stretch KMAX   (prints k, p_k, L, j = L+1, 2*p_k, node count)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef unsigned __int128 u128;

static int primes[64];
static int K, L;
static u128 masks[64][64];
static long long nodes;
static int witness[64];

static inline int popc(u128 x) {
    return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64));
}

static int dfs(int idx, u128 unc) {
    nodes++;
    if (unc == 0) {
        for (int j = idx; j < K; j++) witness[j] = -1; /* free */
        return 1;
    }
    if (idx == K) return 0;
    int need = popc(unc), sum = 0;
    for (int j = idx; j < K && sum < need; j++) {
        int p = primes[j], best = 0;
        for (int r = 0; r < p; r++) {
            int c = popc(unc & masks[j][r]);
            if (c > best) best = c;
        }
        sum += best;
    }
    if (sum < need) return 0;
    int p = primes[idx];
    int rs[64], cs[64];
    for (int r = 0; r < p; r++) { rs[r] = r; cs[r] = popc(unc & masks[idx][r]); }
    for (int a = 0; a < p; a++)
        for (int b = a + 1; b < p; b++)
            if (cs[b] > cs[a]) {
                int t = cs[a]; cs[a] = cs[b]; cs[b] = t;
                t = rs[a]; rs[a] = rs[b]; rs[b] = t;
            }
    for (int a = 0; a < p; a++) {
        if (cs[a] == 0 && a > 0) break; /* a class reaching nothing: one try is enough */
        witness[idx] = rs[a];
        if (dfs(idx + 1, unc & ~masks[idx][rs[a]])) return 1;
    }
    return 0;
}

static int feasible(int len) {
    L = len;
    for (int i = 0; i < K; i++)
        for (int r = 0; r < primes[i]; r++) {
            u128 m = 0;
            for (int x = r; x < L; x += primes[i]) m |= ((u128)1) << x;
            masks[i][r] = m;
        }
    u128 all = (L == 128) ? ~(u128)0 : ((((u128)1) << L) - 1);
    return dfs(0, all);
}

int main(int argc, char **argv) {
    int kmax = argc > 1 ? atoi(argv[1]) : 12;
    int n = 0;
    for (int c = 2; n < 64; c++) {
        int ok = 1;
        for (int d = 2; d * d <= c; d++) if (c % d == 0) { ok = 0; break; }
        if (ok) primes[n++] = c;
    }
    int len = 1;
    printf("k\tp_k\tlongest\tj=L+1\t2p_k\tnodes\twitness residues\n");
    for (K = 1; K <= kmax; K++) {
        nodes = 0;
        while (len + 1 < 128 && feasible(len + 1)) len++;
        /* re-run at len for a witness */
        long long n_last = nodes;
        feasible(len);
        printf("%d\t%d\t%d\t%d\t%d\t%lld\t", K, primes[K - 1], len, len + 1, 2 * primes[K - 1], n_last);
        for (int i = 0; i < K; i++) printf("%d%s", witness[i], i + 1 < K ? "," : "\n");
        fflush(stdout);
    }
    return 0;
}
