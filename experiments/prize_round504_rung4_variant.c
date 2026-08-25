/* ROUND 504: the capacity-equation test.  Bad(3, 32) =? units * Bad(2, 16), per alive pencil.
 * Rung 3 at n=32: m = 13; conditions e_j = e_{j+1} = 0; cert e_{j+2}; alive j in {1, 5, 9}.
 * Copy prediction (R484, u=1 stratum): pencil j <-> rung-2 pencil j/2 at n=16 (cert = +-e_{j/2+1}).
 * Exact in Z[zeta_32] = Z[x]/(x^16+1).  Reports per-pencil: family, per-u strata, distinct certs,
 * and set comparison with the embedded (y -> x^2) rung-2 certs at n=16 (up to global sign).
 * Build: gcc -O3 -march=native -o pr504 prize_round504_capacity_eq.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#define N 32
#define H 16
#define M 12
#define TOP 13            /* maintain e_1..e_12 */

static int32_t e[TOP][H];
static int src[N][H], sgn[N][H];
static uint32_t curmask = 0;
static long long leaves = 0;
static const int JS[3] = {1, 5, 9};

typedef struct { int32_t c[H]; uint8_t u; } rec;
static rec *recs[3];
static long long nrec[3] = {0,0,0}, cap[3] = {0,0,0};
static long long fam_u[3][15];

static void leaf(void) {
    leaves++;
    for (int p = 0; p < 3; p++) {
        int j = JS[p];
        const int32_t *v1 = e[j], *v2 = e[j+1], *v3 = e[j+2];
        int32_t z = 0;
        for (int k = 0; k < H; k++) z |= v1[k] | v2[k] | v3[k];
        if (z) continue;
        uint32_t lo = curmask & 0xFFFFu, hi = curmask >> 16;
        int full = __builtin_popcount(lo & hi);
        int u = M - 2*full;   /* M even: u even */
        fam_u[p][u]++;
        if (nrec[p] == cap[p]) { cap[p] = cap[p] ? cap[p]*2 : (1<<14); recs[p] = realloc(recs[p], cap[p]*sizeof(rec)); }
        memcpy(recs[p][nrec[p]].c, e[j+3], H*sizeof(int32_t));
        recs[p][nrec[p]].u = (uint8_t)u;
        nrec[p]++;
    }
}

static void dfs(int pos, int chosen) {
    if (chosen == M) { leaf(); return; }
    if (N - pos < M - chosen) return;
    dfs(pos + 1, chosen);
    int d = chosen + 1, top = d < TOP-1 ? d : TOP-1;
    const int *s = src[pos], *g = sgn[pos];
    for (int i = top; i >= 1; i--)
        for (int k = 0; k < H; k++) e[i][k] += g[k] * e[i-1][s[k]];
    curmask |= (1u << pos);
    dfs(pos + 1, d);
    curmask &= ~(1u << pos);
    for (int i = 1; i <= top; i++)
        for (int k = 0; k < H; k++) e[i][k] -= g[k] * e[i-1][s[k]];
}

static int cmp_rec(const void *A, const void *B) {
    return memcmp(((const rec*)A)->c, ((const rec*)B)->c, H*sizeof(int32_t));
}

/* ---- small side computation: rung-2 censuses at n=16, per pencil j1, in Z[y]/(y^8+1) ---- */
#define N2 16
#define H2 8
#define M2 6
static int32_t e2[8][H2];
static int src2[N2][H2], sgn2[N2][H2];
static int32_t (*certs2)[H2];
static long long ncert2;
static int cur_j1;
static void leaf2(void) {
    const int32_t *v = e2[cur_j1];
    int32_t z = 0;
    for (int k = 0; k < H2; k++) z |= v[k];
    if (z) return;
    memcpy(certs2[ncert2], e2[cur_j1+1], H2*sizeof(int32_t));
    ncert2++;
}
static void dfs2(int pos, int chosen) {
    if (chosen == M2) { leaf2(); return; }
    if (N2 - pos < M2 - chosen) return;
    dfs2(pos + 1, chosen);
    int d = chosen + 1, top = d < 7 ? d : 7;
    const int *s = src2[pos], *g = sgn2[pos];
    for (int i = top; i >= 1; i--)
        for (int k = 0; k < H2; k++) e2[i][k] += g[k] * e2[i-1][s[k]];
    dfs2(pos + 1, d);
    for (int i = 1; i <= top; i++)
        for (int k = 0; k < H2; k++) e2[i][k] -= g[k] * e2[i-1][s[k]];
}

int main(void) {
    for (int c = 0; c < N; c++)
        for (int k = 0; k < H; k++) {
            int j = ((k - c) % N + N) % N;
            if (j < H) { src[c][k] = j;     sgn[c][k] = 1;  }
            else       { src[c][k] = j - H; sgn[c][k] = -1; }
        }
    memset(e, 0, sizeof e);
    e[0][0] = 1;
    dfs(0, 0);
    printf("leaves = %lld (C(32,12) = 225792840)\n\n", leaves);
    for (int c = 0; c < N2; c++)
        for (int k = 0; k < H2; k++) {
            int j = ((k - c) % N2 + N2) % N2;
            if (j < H2) { src2[c][k] = j;      sgn2[c][k] = 1;  }
            else        { src2[c][k] = j - H2; sgn2[c][k] = -1; }
        }
    certs2 = malloc(10000*sizeof(*certs2));
    for (int p = 0; p < 3; p++) {
        int j = JS[p];
        /* rung-3 distinct certs */
        qsort(recs[p], nrec[p], sizeof(rec), cmp_rec);
        long long distinct = 0;
        for (long long i = 0; i < nrec[p]; i++)
            if (i == 0 || cmp_rec(&recs[p][i], &recs[p][i-1])) distinct++;
        /* per-u images */
        printf("pencil j=%2d: |F(3)| = %lld, strata u:", j, nrec[p]);
        for (int u = 1; u <= M; u += 2) if (fam_u[p][u]) printf(" %d:%lld", u, fam_u[p][u]);
        printf("\n  distinct certs = %lld\n", distinct);
        /* rung-2 census at n=16, pencil j1 = j/2 */
        cur_j1 = (j+1)/2;
        memset(e2, 0, sizeof e2); e2[0][0] = 1; ncert2 = 0;
        dfs2(0, 0);
        /* distinct level-down certs */
        /* embed y -> x^2 into Z[x]/(x^16+1): coefficient k -> position 2k */
        /* compare value SETS up to global sign */
        long long nd2 = 0;
        /* sort small array */
        for (long long i = 0; i < ncert2; i++) {
            int dup = 0;
            for (long long q = 0; q < i && !dup; q++)
                if (!memcmp(certs2[i], certs2[q], H2*sizeof(int32_t))) dup = 1;
            if (!dup) nd2++;
        }
        printf("  rung-2 (n=16, j1=%d): |F(2)| = %lld, distinct certs = %lld\n", (j+1)/2, ncert2, nd2);
        /* containment: every rung-3 cert equals +-embed(some rung-2 cert)? and conversely? */
        long long match = 0, nomatch = 0;
        for (long long i = 0; i < nrec[p]; i++) {
            if (i && !cmp_rec(&recs[p][i], &recs[p][i-1])) continue;
            int ok = 0;
            for (long long q = 0; q < ncert2 && !ok; q++) {
                int eq1 = 1, eq2 = 1;
                for (int k = 0; k < H2; k++) {
                    if (recs[p][i].c[2*k] !=  certs2[q][k]) eq1 = 0;
                    if (recs[p][i].c[2*k] != -certs2[q][k]) eq2 = 0;
                }
                for (int k = 1; k < H; k += 2) if (recs[p][i].c[k]) { eq1 = eq2 = 0; }
                if (eq1 || eq2) ok = 1;
            }
            if (ok) match++; else nomatch++;
        }
        printf("  rung-3 certs matching +-embedded rung-2 certs: %lld ; NOT matching: %lld\n\n", match, nomatch);
    }
    return 0;
}
