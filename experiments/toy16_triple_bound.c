/* Toy prize at N = 16 (notes/TOY16_PRIZE_20261021.md, section 4): kmax(tau) for the triple bound at rung 3.
 *
 * Modulo V_tau the syndrome space is F[z]_{<=4}^* (functionals x*sigma_tau(x)*g(x), deg g <= 4), and for D_i, D_j two
 * 2-subsets of Omega = mu_16 \ tau the condition S in V_{tau+D_i+D_j} reads: S-bar is killed by sigma_{D_i u D_j}*F[z]_{<=4-|D_i u D_j|}.
 * kmax(tau) = max #family {D_i} with  Phi = sum_{i<j} sigma_{D_i u D_j} F[z]_{<=4-|D_i u D_j|}  of dim <= 4  and
 *             sigma_{D_i} F[z]_{<=2} not inside Phi for every i.
 * Usage: ./toy16_triple_bound p g a b c   (tau = {a,b,c} as exponents of g, g a primitive 16th root mod p)
 * Prints kmax, the number of maximal families found and one of them.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef int64_t i64;
static i64 P;
static i64 pw(i64 b, i64 e) { i64 r = 1; b %= P; if (b < 0) b += P; while (e) { if (e & 1) r = r * b % P; b = b * b % P; e >>= 1; } return r; }

static int nD;
static int Dpt[80][2];
static i64 sigD[80][3];            /* sigma_D coefficients z^0..z^2 */
static i64 Lperp[80][3][5];        /* sigma_D * z^e, e = 0..2 */
static int npair[80][80];
static i64 pairv[80][80][2][5];    /* generators of sigma_{D u E} F[z]_{<=4-|DuE|} */
static i64 X[16];

typedef struct { int rank; int piv[5]; i64 row[5][5]; } Basis;

static int reduce_vec(const Basis *B, i64 *v) {   /* reduce v in place, return 1 if nonzero remains */
    for (int r = 0; r < B->rank; r++) {
        i64 c = v[B->piv[r]];
        if (c) for (int k = 0; k < 5; k++) v[k] = ((v[k] - c * B->row[r][k]) % P + P) % P;
    }
    for (int k = 0; k < 5; k++) if (v[k]) return 1;
    return 0;
}
static void insert_vec(Basis *B, const i64 *src) {
    i64 v[5]; memcpy(v, src, sizeof v);
    if (!reduce_vec(B, v)) return;
    int pv = 0; while (!v[pv]) pv++;
    i64 inv = pw(v[pv], P - 2);
    for (int k = 0; k < 5; k++) v[k] = v[k] * inv % P;
    for (int r = 0; r < B->rank; r++) {
        i64 c = B->row[r][pv];
        if (c) for (int k = 0; k < 5; k++) B->row[r][k] = ((B->row[r][k] - c * v[k]) % P + P) % P;
    }
    B->piv[B->rank] = pv; memcpy(B->row[B->rank], v, sizeof v); B->rank++;
}
static int contains_Lperp(const Basis *B, int d) {
    for (int e = 0; e < 3; e++) { i64 v[5]; memcpy(v, Lperp[d][e], sizeof v); if (reduce_vec(B, v)) return 0; }
    return 1;
}

static int best, nbest, bestfam[16], fam[16];
static long long nodes;

static void dfs(int k, const Basis *B, int start) {
    nodes++;
    if (k > best) { best = k; nbest = 0; memcpy(bestfam, fam, sizeof fam); }
    if (k == best) nbest++;
    for (int d = start; d < nD; d++) {
        Basis nb = *B; int bad = 0;
        for (int i = 0; i < k && !bad; i++) {
            int e = fam[i];
            for (int q = 0; q < npair[e][d]; q++) insert_vec(&nb, pairv[e][d][q]);
            if (nb.rank > 4) bad = 1;
        }
        if (bad) continue;
        fam[k] = d;
        for (int i = 0; i <= k && !bad; i++) if (contains_Lperp(&nb, fam[i])) bad = 1;
        if (bad) continue;
        dfs(k + 1, &nb, d + 1);
    }
}

static void polymul_roots(const int *pts, int n, i64 *out) { /* out[0..n] */
    i64 c[8] = {1};
    int len = 1;
    for (int t = 0; t < n; t++) {
        i64 r = X[pts[t]], nc[8] = {0};
        for (int j = 0; j <= len; j++) {
            i64 a = (j >= 1 ? c[j - 1] : 0), b = (j < len ? c[j] : 0);
            nc[j] = ((a - r * b) % P + P) % P;
        }
        len++; memcpy(c, nc, sizeof c);
    }
    memcpy(out, c, (n + 1) * sizeof(i64));
}

int main(int argc, char **argv) {
    P = atoll(argv[1]); i64 g = atoll(argv[2]);
    int tau[3] = {atoi(argv[3]), atoi(argv[4]), atoi(argv[5])};
    for (int i = 0; i < 16; i++) X[i] = pw(g, i);
    int om[16], no = 0;
    for (int i = 0; i < 16; i++) if (i != tau[0] && i != tau[1] && i != tau[2]) om[no++] = i;
    nD = 0;
    for (int a = 0; a < no; a++) for (int b = a + 1; b < no; b++) { Dpt[nD][0] = om[a]; Dpt[nD][1] = om[b]; nD++; }
    for (int d = 0; d < nD; d++) {
        polymul_roots(Dpt[d], 2, sigD[d]);
        for (int e = 0; e < 3; e++) { memset(Lperp[d][e], 0, sizeof Lperp[d][e]); for (int j = 0; j < 3; j++) Lperp[d][e][j + e] = sigD[d][j]; }
    }
    for (int d = 0; d < nD; d++) for (int f = 0; f < nD; f++) {
        if (d == f) { npair[d][f] = 0; continue; }
        int U[4], nu = 0;
        U[nu++] = Dpt[d][0]; U[nu++] = Dpt[d][1];
        for (int q = 0; q < 2; q++) if (Dpt[f][q] != Dpt[d][0] && Dpt[f][q] != Dpt[d][1]) U[nu++] = Dpt[f][q];
        i64 s[5]; polymul_roots(U, nu, s);
        npair[d][f] = 5 - nu;  /* deg sigma_U = nu, multipliers z^0..z^{4-nu} */
        for (int e = 0; e < 5 - nu; e++) { memset(pairv[d][f][e], 0, sizeof pairv[d][f][e]); for (int j = 0; j <= nu; j++) pairv[d][f][e][j + e] = s[j]; }
    }
    Basis B0; B0.rank = 0;
    best = 0; nbest = 0; nodes = 0;
    dfs(0, &B0, 0);
    printf("tau %d %d %d kmax %d nmax %d nodes %lld family", tau[0], tau[1], tau[2], best, nbest, nodes);
    for (int i = 0; i < best; i++) printf(" {%d,%d}", Dpt[bestfam[i]][0], Dpt[bestfam[i]][1]);
    printf("\n");
    return 0;
}
