/* Toy prize at N = 32 (notes/TOY32_PRIZE_20261021.md): census of every pull-back-direction pencil at one rung.
 *
 * Code RS[F_p, mu_32, 16], syndromes s_j = sum u(x) x^j, j = 1..16. Lines: w = x^16 (s_w = e_16) and s_u = e_i (monomial, 1 <= i <= 15)
 * or s_u = e_i + zeta^e e_j (1 <= i < j <= 15, e in Z/32): 3375 lines. At rung a (t = 16 - a) the window of s_w is (0, ..., 0, 1), so T is
 * bad iff A_r = sigma[i-r] + zeta^e sigma[j-r] = 0 for r = 1..a-1 (sigma[k] = 0 outside 0..t), and then gamma = -A_a.
 * Every t-subset of mu_32 is enumerated once (depth-first, locator updated incrementally) and tested against all lines; the
 * filter for a binomial line uses sigma[k]^32 (the ratio of two coefficients is a 32nd root of unity iff their 32nd powers agree).
 * Output: one line "i j e nsets Lambda" per line with a bad set (e = -1 for monomials).
 * Usage: ./toy32_pullback_census p t > out
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int64_t i64; typedef uint64_t u64;
static i64 P; static int T, A;
static inline i64 mm(i64 a, i64 b) { return (i64)((unsigned __int128)a * (unsigned __int128)b % (unsigned __int128)P); }
static i64 pw(i64 b, i64 e) { i64 r = 1; b %= P; if (b < 0) b += P; while (e) { if (e & 1) r = mm(r, b); b = mm(b, b); e >>= 1; } return r; }
static i64 X[32], Zt[32];
#define NL (15 + 105 * 32)
static u64 *buf[NL]; static size_t len[NL], cap[NL];
static void push(int L, u64 g) {
    if (len[L] == cap[L]) { cap[L] = cap[L] ? 2 * cap[L] : 16; buf[L] = realloc(buf[L], cap[L] * sizeof(u64)); }
    buf[L][len[L]++] = g;
}
static int pairidx[16][16];
static int ztab_e(i64 v) { for (int e = 0; e < 32; e++) if (Zt[e] == v) return e; return -1; }
static i64 sig[20][20];  /* sig[d][k]: locator coefficients at depth d */

static inline i64 S(const i64 *s, int k) { return (k < 0 || k > T) ? 0 : s[k]; }

static void leaf(const i64 *s) {
    i64 Q[17];
    for (int k = 0; k <= 15; k++) { i64 v = S(s, k); if (!v) { Q[k] = 0; continue; } i64 q = v; for (int c = 0; c < 5; c++) q = mm(q, q); Q[k] = q; }
    /* monomials */
    for (int i = 1; i <= 15; i++) {
        int ok = 1; for (int r = 1; r <= A - 1 && ok; r++) if (S(s, i - r)) ok = 0;
        if (ok) push(i - 1, (u64)((P - S(s, i - A)) % P));
    }
    for (int i = 1; i <= 15; i++) for (int j = i + 1; j <= 15; j++) {
        /* find the first row where (sigma[i-r], sigma[j-r]) != (0,0) */
        int r = 1; while (r <= A - 1 && !S(s, i - r) && !S(s, j - r)) r++;
        if (r > A - 1) {  /* every omega satisfies all rows */
            for (int e = 0; e < 32; e++) push(15 + pairidx[i][j] * 32 + e, (u64)((P - (S(s, i - A) + mm(Zt[e], S(s, j - A))) % P) % P));
            continue;
        }
        i64 a = S(s, i - r), b = S(s, j - r);
        if (!a || !b) continue;
        if (Q[i - r] != Q[j - r]) continue;
        i64 om = mm((P - a) % P, pw(b, P - 2));
        int e = ztab_e(om); if (e < 0) continue;
        int ok = 1;
        for (int r2 = r + 1; r2 <= A - 1 && ok; r2++) if ((S(s, i - r2) + mm(om, S(s, j - r2))) % P) ok = 0;
        if (ok) push(15 + pairidx[i][j] * 32 + e, (u64)((P - (S(s, i - A) + mm(om, S(s, j - A))) % P) % P));
    }
}

static void dfs(int d, int start) {
    if (d == T) { leaf(sig[d]); return; }
    for (int x = start; x <= 32 - (T - d); x++) {
        const i64 *c = sig[d]; i64 *n = sig[d + 1];
        n[d + 1] = c[d];
        for (int k = d; k >= 1; k--) n[k] = (c[k - 1] - mm(X[x], c[k]) + P) % P;
        n[0] = (P - mm(X[x], c[0])) % P;
        dfs(d + 1, x + 1);
    }
}
static int cmpu(const void *a, const void *b) { u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y; }

int main(int argc, char **argv) {
    P = atoll(argv[1]); T = atoi(argv[2]); A = 16 - T;
    i64 g = 0; for (i64 h = 2; h < P; h++) { g = pw(h, (P - 1) / 32); if (pw(g, 16) != 1) break; }
    for (int i = 0; i < 32; i++) { X[i] = pw(g, i); Zt[i] = X[i]; }
    int n = 0; for (int i = 1; i <= 15; i++) for (int j = i + 1; j <= 15; j++) pairidx[i][j] = n++;
    sig[0][0] = 1;
    dfs(0, 0);
    for (int L = 0; L < NL; L++) {
        if (!len[L]) continue;
        qsort(buf[L], len[L], sizeof(u64), cmpu);
        size_t lam = 0; for (size_t q = 0; q < len[L]; q++) if (!q || buf[L][q] != buf[L][q - 1]) lam++;
        int i, j, e;
        if (L < 15) { i = L + 1; j = 0; e = -1; }
        else { int pi = (L - 15) / 32; e = (L - 15) % 32; for (i = 1; i <= 15; i++) for (j = i + 1; j <= 15; j++) if (pairidx[i][j] == pi) goto found; found:; }
        printf("%d %d %d %zu %zu\n", i, j, e, len[L], lam);
    }
    fprintf(stderr, "p %lld t %d a %d done\n", (long long)P, T, A);
    return 0;
}
