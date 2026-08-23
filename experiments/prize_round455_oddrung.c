/* ROUND 455: the ODD-RUNG census, exact in Z[zeta_n] = Z[x]/(x^{n/2}+1).
 * Measures F_r = the rung-(r+1) family (r consecutive vanishings) and its
 * certificate image, at n = 16 and n = 32, for the pencils the digital
 * theorem leaves alive.  Tests CHAIN_PAPER 48b: an odd rung's census is a
 * level-down count, hence exponentially smaller than the even rung below it.
 * Build: gcc -O3 -march=native -o pr455 prize_round455_oddrung.c
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>

static int N, H, M, TOP;
static int src[64][32], sgn[64][32];
static int32_t e[24][32];
static int JS[8], NJ, R;               /* pencils to test, and r = #conditions */
static uint64_t *img[8]; static long long nimg[8], cap[8], fam[8];

static uint64_t hashvec(const int32_t *v){   /* polynomial hash + splitmix64 finalizer */
    uint64_t x = 0;
    for (int i = 0; i < H; i++)
        x = x*0x9E3779B97F4A7C15ULL + (uint64_t)(int64_t)v[i] + 0x165667B19E3779F9ULL;
    x = (x ^ (x >> 30)) * 0xBF58476D1CE4E5B9ULL;
    x = (x ^ (x >> 27)) * 0x94D049BB133111EBULL;
    return x ^ (x >> 31);
}
static void leaf(void){
    for (int q = 0; q < NJ; q++){
        int j = JS[q]; int ok = 1;
        for (int c = 0; c < R && ok; c++){
            const int32_t *v = e[j+c];
            for (int i = 0; i < H; i++) if (v[i]) { ok = 0; break; }
        }
        if (!ok) continue;
        fam[q]++;
        if (nimg[q] == cap[q]) { cap[q] = cap[q] ? cap[q]*2 : 1024;
            img[q] = realloc(img[q], cap[q]*sizeof(uint64_t)); }
        img[q][nimg[q]++] = hashvec(e[j+R]);
    }
}
static void dfs(int pos, int chosen){
    if (chosen == M) { leaf(); return; }
    if (N - pos < M - chosen) return;
    dfs(pos + 1, chosen);
    int d = chosen + 1, top = d < TOP ? d : TOP;
    const int *s = src[pos], *g = sgn[pos];
    for (int i = top; i >= 1; i--) for (int k = 0; k < H; k++) e[i][k] += g[k]*e[i-1][s[k]];
    dfs(pos + 1, d);
    for (int i = 1; i <= top; i++) for (int k = 0; k < H; k++) e[i][k] -= g[k]*e[i-1][s[k]];
}
static int cmp64(const void *a, const void *b){
    uint64_t x = *(const uint64_t*)a, y = *(const uint64_t*)b;
    return (x > y) - (x < y);
}
static void run(int n, int m, int r, int *js, int nj){
    N = n; H = n/2; M = m; R = r; NJ = nj;
    int mx = 0; for (int q = 0; q < nj; q++){ JS[q] = js[q]; if (js[q]+r > mx) mx = js[q]+r; }
    TOP = mx;
    for (int c = 0; c < N; c++) for (int k = 0; k < H; k++){
        int j = ((k - c) % N + N) % N;
        if (j < H) { src[c][k] = j;     sgn[c][k] = 1; }
        else       { src[c][k] = j - H; sgn[c][k] = -1; }
    }
    memset(e, 0, sizeof e); e[0][0] = 1;
    for (int q = 0; q < nj; q++){ fam[q] = nimg[q] = cap[q] = 0; img[q] = NULL; }
    dfs(0, 0);
    printf("  n=%2d  m=%2d  rung=%d (r=%d conditions)\n", n, m, r+1, r);
    for (int q = 0; q < nj; q++){
        qsort(img[q], nimg[q], sizeof(uint64_t), cmp64);
        long long u = 0;
        for (long long i = 0; i < nimg[q]; i++) if (!i || img[q][i] != img[q][i-1]) u++;
        printf("     j=%2d : family = %-10lld  image = %-10lld  fibre = %.2f\n",
               JS[q], fam[q], u, u ? (double)fam[q]/u : 0.0);
        free(img[q]); img[q] = NULL;
    }
}
int main(void){
    int a[1], b[3];
    printf("EVEN RUNG (rung 2, r=1) — the reference:\n");
    a[0] = 3; run(16, 6, 1, a, 1);
    printf("ODD RUNG (rung 3, r=2) — pencils alive by the digital theorem:\n");
    a[0] = 2; run(16, 5, 2, a, 1);
    b[0] = 2; b[1] = 6; b[2] = 10; run(32, 13, 2, b, 3);
    printf("NEXT EVEN RUNG (rung 4, r=3):\n");
    b[0] = 2; b[1] = 5; b[2] = 6; run(32, 12, 3, b, 3);
    return 0;
}
