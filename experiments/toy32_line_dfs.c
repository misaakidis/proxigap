/* Toy prize (notes/TOY32_PRIZE_20261021.md): exhaustive count for a few lines on mu_N (N <= 32, rate 1/2) at one rung, depth-first
 * with the locator updated incrementally (one pass over the t-subsets serves all lines given).
 * Line syntax: "nu j e ... nw j e ..." (coefficient zeta_N^e at syndrome position j), lines separated by ':'.
 * Prints, per line, the number of bad sets and Lambda (distinct challenges) at p; with OUTSETS=1 also every (gamma, T) as a bitmask.
 * Usage: ./toy32_line_dfs p N a  nu j e .. nw j e ..  [: nu j e .. nw j e ..] ...
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int64_t i64; typedef uint64_t u64;
static i64 P; static int N, T, A, M;
static inline i64 mm(i64 a, i64 b) { return (i64)((unsigned __int128)a * (unsigned __int128)b % (unsigned __int128)P); }
static i64 pw(i64 b, i64 e) { i64 r = 1; b %= P; if (b < 0) b += P; while (e) { if (e & 1) r = mm(r, b); b = mm(b, b); e >>= 1; } return r; }
#define MAXLINES 64
static int NLn, nu[MAXLINES], nw[MAXLINES], ju[MAXLINES][16], jw[MAXLINES][16];
static i64 cu[MAXLINES][16], cw[MAXLINES][16];
static u64 *gb[MAXLINES]; static size_t gl[MAXLINES], gc[MAXLINES]; static long long nb[MAXLINES];
static i64 X[32], sig[40][40];
static int outsets; static uint32_t curmask;
static inline i64 S(const i64 *s, int k) { return (k < 0 || k > T) ? 0 : s[k]; }
static void leaf(const i64 *s) {
    for (int L = 0; L < NLn; L++) {
        i64 av[40], bv[40];
        for (int r = 1; r <= A; r++) {
            i64 a = 0, b = 0;
            for (int q = 0; q < nu[L]; q++) { i64 v = S(s, ju[L][q] - r); if (v) a = (a + mm(cu[L][q], v)) % P; }
            for (int q = 0; q < nw[L]; q++) { i64 v = S(s, jw[L][q] - r); if (v) b = (b + mm(cw[L][q], v)) % P; }
            av[r - 1] = a; bv[r - 1] = b;
            if (r >= 2 && (mm(av[0], bv[r - 1]) + P - mm(av[r - 1], bv[0])) % P) goto next;
        }
        {
            int bnz = 0; for (int r = 0; r < A; r++) if (bv[r]) bnz = 1;
            if (!bnz) goto next;
            for (int r = 0; r < A; r++) for (int r2 = r + 1; r2 < A; r2++) if ((mm(av[r], bv[r2]) + P - mm(av[r2], bv[r])) % P) goto next;
            int r0 = 0; while (!bv[r0]) r0++;
            u64 g = (u64)((P - mm(av[r0], pw(bv[r0], P - 2))) % P);
            if (gl[L] == gc[L]) { gc[L] = gc[L] ? 2 * gc[L] : 64; gb[L] = realloc(gb[L], gc[L] * sizeof(u64)); }
            gb[L][gl[L]++] = g; nb[L]++;
            if (outsets) printf("SET %d %llu %u\n", L, (unsigned long long)g, curmask);
        }
        next:;
    }
}
static void dfs(int d, int start) {
    if (d == T) { leaf(sig[d]); return; }
    for (int x = start; x <= N - (T - d); x++) {
        const i64 *c = sig[d]; i64 *n = sig[d + 1];
        n[d + 1] = c[d];
        for (int k = d; k >= 1; k--) n[k] = (c[k - 1] + P - mm(X[x], c[k])) % P;
        n[0] = (P - mm(X[x], c[0])) % P;
        curmask |= 1u << x;
        dfs(d + 1, x + 1);
        curmask &= ~(1u << x);
    }
}
static int cmpu(const void *a, const void *b) { u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y; }
int main(int argc, char **argv) {
    P = atoll(argv[1]); N = atoi(argv[2]); A = atoi(argv[3]); M = N / 2; T = M - A;
    outsets = getenv("OUTSETS") && atoi(getenv("OUTSETS"));
    i64 g = 0; for (i64 h = 2; h < P; h++) { g = pw(h, (P - 1) / N); if (pw(g, N / 2) != 1) break; }
    for (int i = 0; i < N; i++) X[i] = pw(g, i);
    int k = 4;
    while (k < argc) {
        int L = NLn++;
        nu[L] = atoi(argv[k++]); for (int q = 0; q < nu[L]; q++) { ju[L][q] = atoi(argv[k++]); cu[L][q] = X[atoi(argv[k++]) % N]; }
        nw[L] = atoi(argv[k++]); for (int q = 0; q < nw[L]; q++) { jw[L][q] = atoi(argv[k++]); cw[L][q] = X[atoi(argv[k++]) % N]; }
        if (k < argc && argv[k][0] == ':') k++;
    }
    sig[0][0] = 1;
    dfs(0, 0);
    for (int L = 0; L < NLn; L++) {
        qsort(gb[L], gl[L], sizeof(u64), cmpu);
        size_t lam = 0; for (size_t q = 0; q < gl[L]; q++) if (!q || gb[L][q] != gb[L][q - 1]) lam++;
        printf("line %d: p %lld N %d a %d t %d bad sets %lld Lambda %zu\n", L, (long long)P, N, A, T, nb[L], lam);
    }
    return 0;
}
