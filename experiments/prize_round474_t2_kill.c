/* ROUND 474: test the width-2 digital kill.
 * Claim: at symmetry type t = 2 (four half-used cells, p = (m-4)/2 full pairs), the
 * condition forces v_q(W_{rho-1}) = v_q(W_rho); by the digital theorem e_i(S) = C(p,i) mod q,
 * so the stratum is EMPTY unless C(p,k) = C(p,k+1) mod 2, where k = (j-3)/2.
 * Prints |F_j^{(t)}| for all odd j and all t, exhaustive and exact in Z[zeta_n].
 * Build: gcc -O3 -march=native -DN=32 -o pr474 prize_round474_t2_kill.c
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>

#ifndef N
#define N 32
#endif
#define H (N/2)
#define M (H-2)
#define TOP (M+1)
#define NT (M/2+1)

static int32_t e[TOP][H];
static int src[N][H], sgn[N][H];
static uint32_t curmask = 0;
static long long cnt[TOP][NT];

static void leaf(void) {
    uint32_t lo = curmask & ((1u << H) - 1), hi = curmask >> H;
    int t = M/2 - __builtin_popcount(lo & hi);
    for (int j = 1; j < M; j += 2) {
        const int32_t *v = e[j];
        int32_t z = 0;
        for (int k = 0; k < H; k++) z |= v[k];
        if (!z) cnt[j][t]++;
    }
}

static void dfs(int pos, int chosen) {
    if (chosen == M) { leaf(); return; }
    if (N - pos < M - chosen) return;
    dfs(pos + 1, chosen);
    int d = chosen + 1, top = d < M ? d : M;
    const int *s = src[pos], *g = sgn[pos];
    for (int i = top; i >= 1; i--)
        for (int k = 0; k < H; k++) e[i][k] += g[k] * e[i-1][s[k]];
    curmask |= (1u << pos);
    dfs(pos + 1, d);
    curmask &= ~(1u << pos);
    for (int i = 1; i <= top; i++)
        for (int k = 0; k < H; k++) e[i][k] -= g[k] * e[i-1][s[k]];
}

static int oddbinom(int a, int b) {   /* C(a,b) mod 2, by Kummer: b submask of a */
    if (b < 0 || b > a) return 0;
    return (b & ~a) == 0;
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
    int p = (M - 4) / 2;
    printf("n = %d  m = %d   t=2 has p = (m-4)/2 = %d full pairs\n\n", N, M, p);
    printf("  j |");
    for (int t = 0; t < NT; t++) printf(" t=%-8d", t);
    printf("|  k=(j-3)/2  C(p,k),C(p,k+1) parity   PREDICT t=2\n");
    for (int j = 1; j < M; j += 2) {
        printf("%3d |", j);
        for (int t = 0; t < NT; t++) printf(" %-10lld", cnt[j][t]);
        int k = (j - 3) / 2;
        int o1 = oddbinom(p, k), o2 = oddbinom(p, k + 1);
        /* j=1 and j=13-style out-of-range cases are covered by the same parity rule */
        printf("|  %4d      %s,%s%s   %s\n", k,
               o1 ? "odd " : "even", o2 ? "odd" : "even",
               (j - 3) % 2 ? " (*)" : "    ",
               (o1 != o2) ? "EMPTY" : "may be nonempty");
    }
    printf("\nverdict per pencil:\n");
    int bad = 0;
    for (int j = 1; j < M; j += 2) {
        int k = (j - 3) / 2;
        int pred_empty = (oddbinom(p,k) != oddbinom(p,k+1));
        int is_empty = (cnt[j][2] == 0);
        const char *v = (pred_empty == is_empty) ? "OK" : "MISMATCH";
        if (pred_empty != is_empty) bad++;
        printf("  j=%2d: predicted %-15s measured |F^{(2)}| = %-10lld  %s\n",
               j, pred_empty ? "EMPTY" : "may be nonempty", cnt[j][2], v);
    }
    printf("\n%s\n", bad ? "*** THEOREM FALSIFIED ***" : "all pencils agree with the theorem");
    return 0;
}
