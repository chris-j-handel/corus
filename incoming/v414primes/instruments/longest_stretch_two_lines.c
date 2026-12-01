/*
 * The two-line stretch at the break of v412primes: an even n, its two zeros
 * 0 and n, and the primes p <= P.  A place x is covered by p when x = 0 or
 * x = n (mod p): 2 has one line (n is even), an odd prime has two lines (one
 * when p divides n).  Over all n and all places, the two lines of an odd prime
 * are any two residues, so the largest covered stretch over all n is the
 * largest L for which [0, L) is covered by one class of 2 and two classes of
 * each odd prime <= P.  That largest L bounds the stretch at every n.
 *
 * If it is below p*p - 3 at P = p, every even n with p*p <= n < q*q (q the next
 * prime) has a place x in 2 .. n-2 with x and n - x both prime: a Goldbach
 * pair.  Exact branch and bound, as in longest_stretch.c, on 512-place sets.
 *
 * Usage: longest_stretch_two_lines KMAX
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#ifndef W
#define W 8
#endif
typedef struct { uint64_t w[W]; } set_t;

static int primes[64];
static int K, L;
static set_t masks[64][64];
static long long nodes, node_cap;
static int wit_a[64], wit_b[64];

static inline int popc(const set_t *s) {
    int c = 0;
    for (int i = 0; i < W; i++) c += __builtin_popcountll(s->w[i]);
    return c;
}
static inline int popc_and(const set_t *a, const set_t *b) {
    int c = 0;
    for (int i = 0; i < W; i++) c += __builtin_popcountll(a->w[i] & b->w[i]);
    return c;
}
static inline int is_zero(const set_t *s) {
    for (int i = 0; i < W; i++) if (s->w[i]) return 0;
    return 1;
}
static inline void andnot(set_t *out, const set_t *a, const set_t *b) {
    for (int i = 0; i < W; i++) out->w[i] = a->w[i] & ~b->w[i];
}

/* lines per prime: 1 for 2, 2 for odd primes */
static int lines(int idx) { return primes[idx] == 2 ? 1 : 2; }

/* best reach of a prime's lines on unc: top-2 classes for odd primes (an upper bound) */
static int best_reach(int idx, const set_t *unc) {
    int p = primes[idx], b1 = 0, b2 = 0;
    for (int r = 0; r < p; r++) {
        int c = popc_and(unc, &masks[idx][r]);
        if (c > b1) { b2 = b1; b1 = c; } else if (c > b2) b2 = c;
    }
    return lines(idx) == 1 ? b1 : b1 + b2;
}

static int dfs(int idx, const set_t *unc) {
    nodes++;
    if (node_cap && nodes > node_cap) return -1;
    if (is_zero(unc)) { for (int j = idx; j < K; j++) wit_a[j] = wit_b[j] = -1; return 1; }
    if (idx == K) return 0;
    int need = popc(unc), sum = 0;
    for (int j = idx; j < K && sum < need; j++) sum += best_reach(j, unc);
    if (sum < need) return 0;
    int p = primes[idx];
    if (lines(idx) == 1) {
        int rs[64], cs[64];
        for (int r = 0; r < p; r++) { rs[r] = r; cs[r] = popc_and(unc, &masks[idx][r]); }
        for (int a = 0; a < p; a++) for (int b = a + 1; b < p; b++)
            if (cs[b] > cs[a]) { int t = cs[a]; cs[a] = cs[b]; cs[b] = t; t = rs[a]; rs[a] = rs[b]; rs[b] = t; }
        for (int a = 0; a < p; a++) {
            if (cs[a] == 0 && a > 0) break;
            set_t nx; andnot(&nx, unc, &masks[idx][rs[a]]);
            wit_a[idx] = rs[a]; wit_b[idx] = -1;
            int r = dfs(idx + 1, &nx);
            if (r) return r;
        }
        return 0;
    }
    /* two lines: all pairs r < s, tried by joint reach */
    int np = 0;
    static int pa[64][2080], pb[64][2080], pc[64][2080];
    for (int r = 0; r < p; r++)
        for (int s = r + 1; s < p; s++) {
            set_t u; for (int i = 0; i < W; i++) u.w[i] = masks[idx][r].w[i] | masks[idx][s].w[i];
            pa[idx][np] = r; pb[idx][np] = s; pc[idx][np] = popc_and(unc, &u); np++;
        }
    /* sort by reach, descending (insertion sort; p <= 61 gives <= 1830 pairs) */
    for (int a = 1; a < np; a++) {
        int ka = pa[idx][a], kb = pb[idx][a], kc = pc[idx][a], b = a - 1;
        while (b >= 0 && pc[idx][b] < kc) { pa[idx][b+1] = pa[idx][b]; pb[idx][b+1] = pb[idx][b]; pc[idx][b+1] = pc[idx][b]; b--; }
        pa[idx][b+1] = ka; pb[idx][b+1] = kb; pc[idx][b+1] = kc;
    }
    for (int a = 0; a < np; a++) {
        if (pc[idx][a] == 0 && a > 0) break;
        set_t u, nx;
        for (int i = 0; i < W; i++) u.w[i] = masks[idx][pa[idx][a]].w[i] | masks[idx][pb[idx][a]].w[i];
        andnot(&nx, unc, &u);
        wit_a[idx] = pa[idx][a]; wit_b[idx] = pb[idx][a];
        int r = dfs(idx + 1, &nx);
        if (r) return r;
    }
    return 0;
}

static int feasible(int len) {
    L = len;
    for (int i = 0; i < K; i++)
        for (int r = 0; r < primes[i]; r++) {
            memset(&masks[i][r], 0, sizeof(set_t));
            for (int x = r; x < L; x += primes[i]) masks[i][r].w[x >> 6] |= 1ULL << (x & 63);
        }
    set_t all; memset(&all, 0, sizeof all);
    for (int x = 0; x < L; x++) all.w[x >> 6] |= 1ULL << (x & 63);
    nodes = 0;
    return dfs(0, &all);
}

int main(int argc, char **argv) {
    int kmax = argc > 1 ? atoi(argv[1]) : 8;
    node_cap = argc > 2 ? atoll(argv[2]) : 0;
    int n = 0;
    for (int c = 2; n < 64; c++) {
        int ok = 1;
        for (int d = 2; d * d <= c; d++) if (c % d == 0) { ok = 0; break; }
        if (ok) primes[n++] = c;
    }
    int len = 1;
    printf("k\tP\ttwo-line longest\tP*P-3\tnodes(last no)\n");
    for (K = 1; K <= kmax; K++) {
        long long last = 0; int capped = 0;
        for (;;) {
            if (len + 1 >= W * 64) { capped = 2; break; }
            int r = feasible(len + 1);
            if (r == 1) { len++; continue; }
            last = nodes;
            if (r == -1) capped = 1;
            break;
        }
        printf("%d\t%d\t%d%s\t%d\t%lld\n", K, primes[K - 1], len,
               capped == 1 ? " (search capped: a lower bound)" : capped == 2 ? " (window full)" : "",
               primes[K - 1] * primes[K - 1] - 3, last);
        fflush(stdout);
        if (capped) break;
    }
    return 0;
}
