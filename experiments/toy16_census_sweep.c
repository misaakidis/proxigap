/* Toy prize at N = 16 (notes/TOY16_PRIZE_20261021.md, section 3): the binomial-pencil census at every prime p = 1 mod 16.
 *
 * Reads the 2780 orbit representatives and their characteristic-0 values (lines_ref.txt, written from census_binomial.json) and,
 * for every prime p = 1 mod 16 in [lo, hi) assigned to this worker, recomputes Lambda_p for every line, rung 2..6 and all 8
 * embeddings zeta -> g^j (the 8 primes above p). Output, one line per prime and rung:
 *   p a  maxLambda argmaxLine  nLinesDiffering  nEvents(extra sets) nEvents(lost sets) nEvents(merge only)  maxDelta minDelta
 * where an event is a (line, embedding) whose bad-set count or challenge count differs from characteristic 0.
 * Usage: ./toy16_census_sweep lines_ref.txt lo hi worker nworkers > out
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef int64_t i64;
static i64 P;
static i64 pw(i64 b, i64 e) { i64 r = 1; b %= P; if (b < 0) b += P; while (e) { if (e & 1) r = r * b % P; b = b * b % P; e >>= 1; } return r; }
static int isprime(i64 n) { if (n < 2) return 0; for (i64 d = 2; d * d <= n; d++) if (n % d == 0) return 0; return 1; }

#define MAXL 3000
static int nl, nu[MAXL], nw[MAXL], ju[MAXL][2], eu[MAXL][2], jw[MAXL][2], ew[MAXL][2];
static int ref_sets[MAXL][9], ref_lam[MAXL][9];
static int nT[9]; static unsigned short *Tm[9];
static i64 *SIG[9];   /* SIG[t][T*(t+1)+i] */
static i64 X[16], Z[16];

static int cmp64(const void *a, const void *b) { i64 x = *(const i64 *)a, y = *(const i64 *)b; return x < y ? -1 : x > y; }

int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r");
    i64 lo = atoll(argv[2]), hi = atoll(argv[3]); int wk = atoi(argv[4]), nwk = atoi(argv[5]);
    nl = 0;
    while (fscanf(f, "%d", &nu[nl]) == 1) {
        for (int q = 0; q < nu[nl]; q++) fscanf(f, "%d %d", &ju[nl][q], &eu[nl][q]);
        fscanf(f, "%d", &nw[nl]);
        for (int q = 0; q < nw[nl]; q++) fscanf(f, "%d %d", &jw[nl][q], &ew[nl][q]);
        for (int a = 2; a <= 6; a++) fscanf(f, "%d %d", &ref_sets[nl][a], &ref_lam[nl][a]);
        nl++;
    }
    fclose(f);
    for (int t = 2; t <= 6; t++) {
        nT[t] = 0; Tm[t] = malloc(sizeof(unsigned short) * 9000); SIG[t] = malloc(sizeof(i64) * 9000 * (t + 1));
        for (int m = 0; m < (1 << 16); m++) if (__builtin_popcount(m) == t) Tm[t][nT[t]++] = m;
    }
    static i64 A[9000][7], B[9000][7], gam[9000];
    int pidx = 0;
    for (i64 p = lo + ((1 - lo) % 16 + 16) % 16; p < hi; p += 16) {
        if (!isprime(p)) continue;
        if (pidx++ % nwk != wk) continue;
        P = p;
        i64 g = 0;
        for (i64 h = 2; h < p; h++) { g = pw(h, (p - 1) / 16); if (pw(g, 8) != 1) break; }
        int maxlam[9] = {0}, arg[9] = {0}, ndiff[9] = {0}, nextra[9] = {0}, nlost[9] = {0}, nmerge[9] = {0}, maxd[9] = {0}, mind[9] = {0};
        static char diffline[9][MAXL]; memset(diffline, 0, sizeof diffline);
        for (int j = 1; j < 16; j += 2) {
            i64 z = pw(g, j);
            for (int i = 0; i < 16; i++) X[i] = pw(z, i);
            for (int e = 0; e < 16; e++) Z[e] = pw(z, e);
            for (int t = 2; t <= 6; t++) for (int n = 0; n < nT[t]; n++) {
                i64 c[8] = {1}; int len = 1;
                for (int i = 0; i < 16; i++) if (Tm[t][n] >> i & 1) {
                    i64 nc[8] = {0};
                    for (int k = 0; k <= len; k++) { i64 a = k ? c[k - 1] : 0, b = k < len ? c[k] : 0; nc[k] = ((a - X[i] * b) % P + P) % P; }
                    len++; memcpy(c, nc, sizeof c);
                }
                memcpy(&SIG[t][n * (t + 1)], c, sizeof(i64) * (t + 1));
            }
            for (int a = 2; a <= 6; a++) {
                int t = 8 - a;
                for (int L = 0; L < nl; L++) {
                    int nb = 0, ng = 0;
                    i64 cu[2], cw[2];
                    for (int q = 0; q < nu[L]; q++) cu[q] = Z[eu[L][q] & 15];
                    for (int q = 0; q < nw[L]; q++) cw[q] = Z[ew[L][q] & 15];
                    for (int n = 0; n < nT[t]; n++) {
                        const i64 *s = &SIG[t][n * (t + 1)];
                        i64 av[7], bv[7]; int bnz = 0;
                        /* rows computed lazily: the first 2x2 minor rejects almost every set */
                        for (int r = 1; r <= a; r++) {
                            i64 sa = 0, sb = 0;
                            for (int q = 0; q < nu[L]; q++) { int i = ju[L][q] - r; if (i >= 0 && i <= t) sa += cu[q] * s[i]; }
                            for (int q = 0; q < nw[L]; q++) { int i = jw[L][q] - r; if (i >= 0 && i <= t) sb += cw[q] * s[i]; }
                            av[r - 1] = sa % P; bv[r - 1] = sb % P; if (bv[r - 1]) bnz = 1;
                            if (r == 2 && (av[0] * bv[1] - av[1] * bv[0]) % P) break;
                        }
                        if ((av[0] * bv[1] - av[1] * bv[0]) % P) continue;
                        if (!bnz) continue;
                        int ok = 1;
                        for (int r = 0; r < a && ok; r++) for (int r2 = r + 1; r2 < a && ok; r2++)
                            if ((av[r] * bv[r2] - av[r2] * bv[r]) % P) ok = 0;
                        if (!ok) continue;
                        int r0 = 0; while (!bv[r0]) r0++;
                        gam[ng++] = (P - av[r0] * pw(bv[r0], P - 2) % P) % P;
                        nb++;
                    }
                    qsort(gam, ng, sizeof(i64), cmp64);
                    int lam = 0; for (int i = 0; i < ng; i++) if (i == 0 || gam[i] != gam[i - 1]) lam++;
                    if (lam > maxlam[a]) { maxlam[a] = lam; arg[a] = L; }
                    if (nb != ref_sets[L][a] || lam != ref_lam[L][a]) {
                        diffline[a][L] = 1;
                        if (nb > ref_sets[L][a]) nextra[a]++; else if (nb < ref_sets[L][a]) nlost[a]++; else nmerge[a]++;
                        int d = lam - ref_lam[L][a]; if (d > maxd[a]) maxd[a] = d; if (d < mind[a]) mind[a] = d;
                    }
                }
            }
        }
        for (int a = 2; a <= 6; a++) {
            for (int L = 0; L < nl; L++) ndiff[a] += diffline[a][L];
            printf("%lld %d %d %d %d %d %d %d %d %d\n", (long long)p, a, maxlam[a], arg[a], ndiff[a], nextra[a], nlost[a], nmerge[a], maxd[a], mind[a]);
        }
        fflush(stdout);
    }
    return 0;
}
