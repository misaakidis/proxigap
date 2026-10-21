/* Toy prize (notes/TOY16_PRIZE_20261021.md, section 6b): exhaustive count for ONE line on mu_N (N <= 32), rate 1/2, rung a.
 * Syndromes s_j = sum u(x) x^j, j = 1..N/2; terms (j, e) = coefficient zeta_N^e at position j. Prints #bad sets and Lambda at p.
 * Usage: ./toy16_line_count p N a  nu j e ...  nw j e ...
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int64_t i64;
static i64 P;
static inline i64 mm(i64 a, i64 b) { return (i64)((unsigned __int128)a * (unsigned __int128)b % (unsigned __int128)P); }
static i64 pw(i64 b, i64 e) { i64 r = 1; b %= P; if (b < 0) b += P; while (e) { if (e & 1) r = mm(r, b); b = mm(b, b); e >>= 1; } return r; }
static int cmp64(const void *a, const void *b) { i64 x = *(const i64 *)a, y = *(const i64 *)b; return x < y ? -1 : x > y; }
int main(int argc, char **argv) {
    P = atoll(argv[1]); int N = atoi(argv[2]), a = atoi(argv[3]), m = N / 2, t = m - a;
    int k = 4, nu = atoi(argv[k++]), ju[4], eu[4]; for (int q = 0; q < nu; q++) { ju[q] = atoi(argv[k++]); eu[q] = atoi(argv[k++]); }
    int nw = atoi(argv[k++]), jw[4], ew[4]; for (int q = 0; q < nw; q++) { jw[q] = atoi(argv[k++]); ew[q] = atoi(argv[k++]); }
    i64 g = 0; for (i64 h = 2; h < P; h++) { g = pw(h, (P - 1) / N); if (pw(g, N / 2) != 1) break; }
    i64 X[32]; for (int i = 0; i < N; i++) X[i] = pw(g, i);
    i64 cu[4], cw[4]; for (int q = 0; q < nu; q++) cu[q] = pw(g, eu[q]); for (int q = 0; q < nw; q++) cw[q] = pw(g, ew[q]);
    size_t cap = 1 << 20, ng = 0; i64 *gam = malloc(cap * sizeof(i64)); long long nb = 0;
    uint64_t lim = (N == 32) ? (1ULL << 32) : (1ULL << N);
    for (uint64_t v = (1ULL << t) - 1; v < lim;) {
        i64 c[40] = {1}; int len = 1;
        for (int i = 0; i < N; i++) if (v >> i & 1) {
            for (int j = len; j >= 1; j--) c[j] = (c[j - 1] - mm(X[i], c[j]) + P) % P;
            c[0] = (P - mm(X[i], c[0])) % P; len++;
        }
        i64 av[40], bv[40]; int bnz = 0;
        for (int r = 1; r <= a; r++) {
            i64 sa = 0, sb = 0;
            for (int q = 0; q < nu; q++) { int i = ju[q] - r; if (i >= 0 && i <= t) sa = (sa + mm(cu[q], c[i])) % P; }
            for (int q = 0; q < nw; q++) { int i = jw[q] - r; if (i >= 0 && i <= t) sb = (sb + mm(cw[q], c[i])) % P; }
            av[r - 1] = sa % P; bv[r - 1] = sb % P; if (bv[r - 1]) bnz = 1;
        }
        int ok = bnz;
        for (int r = 0; r < a && ok; r++) for (int r2 = r + 1; r2 < a && ok; r2++) if ((mm(av[r], bv[r2]) - mm(av[r2], bv[r]) + P) % P) ok = 0;
        if (ok) {
            int r0 = 0; while (!bv[r0]) r0++;
            if (ng == cap) { cap *= 2; gam = realloc(gam, cap * sizeof(i64)); }
            gam[ng++] = (P - mm(av[r0], pw(bv[r0], P - 2))) % P; nb++;
        }
        uint64_t cc = v & -v, rr = v + cc; v = (((rr ^ v) >> 2) / cc) | rr;   /* Gosper */
    }
    qsort(gam, ng, sizeof(i64), cmp64);
    long long lam = 0; for (size_t i = 0; i < ng; i++) if (!i || gam[i] != gam[i - 1]) lam++;
    printf("p %lld N %d a %d t %d: bad sets %lld, Lambda %lld\n", (long long)P, N, a, t, nb, lam);
    return 0;
}
