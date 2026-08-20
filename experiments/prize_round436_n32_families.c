/* ROUND 436 experiment 3: n = 32 exhaustive, exact in Z[zeta_32] = Z[x]/(x^16+1).
 * Enumerates T with 0 in T (13 more from 1..31); full counts = (32/14) * these
 * (rotation orbits hit 0 in exactly 14/32 of each orbit, any stabilizer).
 * Outputs: counts per (j, t-grade); records (j, mask, e_{j+1}) for odd j to file.
 * Build: gcc -O3 -march=native -o pr436 prize_round436_n32_families.c
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>

#define N 32
#define H 16
#define M 14
#define TOP 15            /* maintain e_0..e_14 */

static int32_t e[TOP][H];
static int src[N][H], sgn[N][H];
static long long cnt_all[TOP], cnt_t[TOP][9], leaves = 0;
static FILE *out;
static uint32_t curmask = 1u;   /* address 0 included */

static void leaf(void) {
    leaves++;
    uint32_t lo = curmask & 0xFFFFu, hi = curmask >> 16;
    int full = __builtin_popcount(lo & hi);
    int t = M/2 - full;
    for (int j = 1; j <= 13; j++) {
        const int32_t *v = e[j];
        int32_t z = 0;
        for (int k = 0; k < H; k++) z |= v[k];
        if (z == 0) {
            cnt_all[j]++; cnt_t[j][t]++;
            if (j & 1) {
                uint8_t jb = (uint8_t)j;
                fwrite(&jb, 1, 1, out);
                fwrite(&curmask, 4, 1, out);
                fwrite(e[j+1], 4, H, out);
            }
        }
    }
}

static void dfs(int pos, int chosen) {
    if (chosen == M) { leaf(); return; }
    if (N - pos < M - chosen) return;
    dfs(pos + 1, chosen);                       /* exclude pos */
    /* include pos */
    int d = chosen + 1, top = d < 14 ? d : 14;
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

int main(void) {
    for (int c = 0; c < N; c++)
        for (int k = 0; k < H; k++) {
            int j = ((k - c) % N + N) % N;
            if (j < H) { src[c][k] = j;      sgn[c][k] = 1;  }
            else       { src[c][k] = j - H;  sgn[c][k] = -1; }
        }
    memset(e, 0, sizeof e);
    e[0][0] = 1;
    /* push address 0: e_1 = x^0 */
    e[1][0] = 1;
    out = fopen("/tmp/claude-1000/pr436_n32.bin", "wb");
    if (!out) { perror("open"); return 1; }
    dfs(1, 1);
    fclose(out);
    printf("leaves(with 0) = %lld   (C(31,13) = 206253075)\n", leaves);
    printf(" j  cnt_with0   full|F_j|(x32/14)   strata t:cnt_with0\n");
    for (int j = 1; j <= 13; j++) {
        long long full = cnt_all[j] * 32 / 14;
        printf("%2d  %9lld  %12lld   ", j, cnt_all[j], full);
        for (int t = 0; t <= 8; t++)
            if (cnt_t[j][t]) printf("t%d:%lld ", t, cnt_t[j][t]);
        printf("\n");
    }
    return 0;
}
