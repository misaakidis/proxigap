/* ROUND 470: per-stratum fibre census, n = 32, middle pencil j = 7, rung a = 2.
 *
 * Question: is the certificate's collapse (average fibre 45.5, R453) spread over the
 * strata, or concentrated at the cell-closed end?  Equivalently: where does BINDING
 * (fibre = g = gcd(j+1,n) = 8) hold, and where does ABUNDANCE (fibre >> g) hold?
 *
 * Exhaustive and exact in Z[zeta_32] = Z[x]/(x^16+1): all T subset Z/32 with |T| = 14
 * and e_7(T) = 0; record (t, e_8(T)) with t = 7 - #full antipodal cells.
 * Reports per stratum: |F^{(t)}|, #distinct certificates, fibre; plus the global
 * distinct count (must reproduce 15,900) and the cross-stratum sharing.
 *
 * Build: gcc -O3 -march=native -o pr470 prize_round470_stratum_fibres.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef N
#define N 32
#endif
#define H (N/2)
#define M (H-2)           /* rung a = 2 */
#define JF (M/2)          /* middle pencil */
#define TOP (JF+2)        /* maintain e_0..e_{JF+1} */
#define NT (M/2+1)

static int32_t e[TOP][H];
static int src[N][H], sgn[N][H];
static uint32_t curmask = 0;
static long long leaves = 0;

typedef struct { int32_t c[H]; uint8_t t; } rec;
static rec *recs;
static long long nrec = 0, cap = 0;
static long long fam_t[NT];

static void leaf(void) {
    leaves++;
    const int32_t *v = e[JF];
    int32_t z = 0;
    for (int k = 0; k < H; k++) z |= v[k];
    if (z) return;
    uint32_t lo = curmask & ((1u << H) - 1), hi = curmask >> H;
    int full = __builtin_popcount(lo & hi);
    int t = M/2 - full;
    fam_t[t]++;
    if (nrec == cap) { cap = cap ? cap*2 : (1<<20); recs = realloc(recs, cap*sizeof(rec)); }
    memcpy(recs[nrec].c, e[JF+1], H*sizeof(int32_t));
    recs[nrec].t = (uint8_t)t;
    nrec++;
}

static void dfs(int pos, int chosen) {
    if (chosen == M) { leaf(); return; }
    if (N - pos < M - chosen) return;
    dfs(pos + 1, chosen);
    int d = chosen + 1, top = d < TOP-1 ? d : TOP-1;
    const int *s = src[pos], *g = sgn[pos];
    for (int i = top; i >= 1; i--)
        for (int k = 0; k < H; k++)
            e[i][k] += g[k] * e[i-1][s[k]];
    curmask |= (1u << pos);
    dfs(pos + 1, d);
    curmask &= ~(1u << pos);
    for (int i = 1; i <= top; i++)
        for (int k = 0; k < H; k++)
            e[i][k] -= g[k] * e[i-1][s[k]];
}

static int gcd(int a,int b){while(b){int r=a%b;a=b;b=r;}return a;}

static int cmp_cert(const void *A, const void *B) {
    return memcmp(((const rec*)A)->c, ((const rec*)B)->c, H*sizeof(int32_t));
}

int main(void) {
    for (int c = 0; c < N; c++)
        for (int k = 0; k < H; k++) {
            int j = ((k - c) % N + N) % N;
            if (j < H) { src[c][k] = j;      sgn[c][k] = 1;  }
            else       { src[c][k] = j - H;  sgn[c][k] = -1; }
        }
    memset(e, 0, sizeof e);
    e[0][0] = 1;
    dfs(0, 0);
    printf("n = %d  h = %d  m = %d  j = %d   leaves = %lld\n", N, H, M, JF, leaves);
    printf("|F_j|  = %lld\n\n", nrec);

    /* global distinct */
    qsort(recs, nrec, sizeof(rec), cmp_cert);
    long long distinct = 0;
    for (long long i = 0; i < nrec; i++)
        if (i == 0 || cmp_cert(&recs[i], &recs[i-1])) distinct++;
    printf("global |Bad| = %lld   fibre = %.3f   g = gcd(j+1,n) = %d\n\n", distinct, (double)nrec/distinct, gcd(JF+1,N));

    /* cross-stratum sharing: for each certificate class, which strata appear */
    long long only_t[NT]; memset(only_t, 0, sizeof only_t);
    long long shared = 0, classes = 0;
    long long img_t[NT]; memset(img_t, 0, sizeof img_t);
    long long i = 0;
    while (i < nrec) {
        long long j2 = i;
        int seen = 0;
        while (j2 < nrec && cmp_cert(&recs[j2], &recs[i]) == 0) { seen |= 1 << recs[j2].t; j2++; }
        classes++;
        for (int t = 0; t < NT; t++) if (seen >> t & 1) img_t[t]++;
        if (__builtin_popcount(seen) == 1) only_t[__builtin_ctz(seen)]++;
        else shared++;
        i = j2;
    }
    printf(" t   |F^(t)|      image^(t)   fibre_t    classes only at t\n");
    for (int t = 0; t < NT; t++)
        printf("%2d  %10lld  %10lld  %8.3f   %10lld\n",
               t, fam_t[t], img_t[t], img_t[t] ? (double)fam_t[t]/img_t[t] : 0.0, only_t[t]);
#ifdef DUMP
    /* dump distinct certificates of stratum DUMP (small strata only) */
    printf("DUMP t=%d\n", DUMP);
    i = 0;
    while (i < nrec) {
        long long j2 = i; int seen = 0;
        while (j2 < nrec && cmp_cert(&recs[j2], &recs[i]) == 0) { seen |= 1 << recs[j2].t; j2++; }
        if (seen >> DUMP & 1) {
            printf("C");
            for (int k = 0; k < H; k++) printf(" %d", recs[i].c[k]);
            printf("\n");
        }
        i = j2;
    }
#endif
    printf("\nclasses = %lld   shared across >1 stratum = %lld (%.2f%%)\n",
           classes, shared, 100.0*shared/classes);
    long long sum_img = 0; for (int t = 0; t < NT; t++) sum_img += img_t[t];
    printf("sum_t image^(t) = %lld   vs |Bad| = %lld  (overcount %.3fx)\n",
           sum_img, distinct, (double)sum_img/distinct);
    return 0;
}
