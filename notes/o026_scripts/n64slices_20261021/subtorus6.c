// For each input set T (30 indices mod 64, one set per line), search one-parameter subtori x_i -> x_i y^{v_i}, v in {-1,0,1}^T with
// support |M| <= KMAX (every sign pattern on M; v and -v are the same subtorus), along which e_15 stays identically 0.
// Test: e_15(B u {x_i y^{v_i}}) at 3 random y at P1, confirmed at 13 further points (degree span <= 2*KMAX) and at P2.
// usage: subtorus6 KMAX < sets.txt   ->  per line: number of subtori found, and the first one (moved indices with signs)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static const u64 PR[2] = {2013265921ULL, 998244353ULL};
static u64 pw[2][64];
static u64 powm(u64 b, u64 e, u64 q) { u64 r = 1; b %= q; while (e) { if (e & 1) r = r * b % q; b = b * b % q; e >>= 1; } return r; }
#define J 15
static int T[64], n, KMAX;
static u64 eT[2][J + 1];
static void deflate(u64 *e, u64 x, u64 q) { for (int m = 1; m <= J; m++) e[m] = (e[m] + q - x * e[m - 1] % q) % q; }
static void inflate(u64 *e, u64 w, u64 q) { for (int m = J; m >= 1; m--) e[m] = (e[m] + w * e[m - 1]) % q; }
static int test(int p, const int *M, const int *sg, int k, u64 y, u64 yi, const u64 *eB) {
  u64 q = PR[p], e[J + 1]; memcpy(e, eB, sizeof e);
  for (int i = 0; i < k; i++) inflate(e, pw[p][T[M[i]]] * (sg[i] > 0 ? y : yi) % q, q);
  return e[J] == 0;
}
int main(int argc, char **argv) {
  KMAX = atoi(argv[1]);
  for (int p = 0; p < 2; p++) { u64 q = PR[p], z = 0;
    for (u64 x = 2;; x++) { z = powm(x, (q - 1) / 64, q); if (powm(z, 32, q) == q - 1) break; }
    for (int k = 0; k < 64; k++) pw[p][k] = powm(z, k, q); }
  u64 ys[2][16], yis[2][16];
  for (int p = 0; p < 2; p++) for (int i = 0; i < 16; i++) { ys[p][i] = 1234567 + 7919 * i * (p + 3) + 11; yis[p][i] = powm(ys[p][i], PR[p] - 2, PR[p]); }
  char line[4096];
  while (fgets(line, sizeof line, stdin)) {
    n = 0; char *s = line; int v; int off;
    while (sscanf(s, "%d%n", &v, &off) == 1) { T[n++] = v; s += off; }
    if (n == 0) continue;
    for (int p = 0; p < 2; p++) { u64 q = PR[p]; memset(eT[p], 0, sizeof eT[p]); eT[p][0] = 1; for (int i = 0; i < n; i++) inflate(eT[p], pw[p][T[i]], q); }
    long found = 0; int fM[8], fs[8], fk = 0;
    for (int k = 1; k <= KMAX; k++) {
      int M[8]; for (int i = 0; i < k; i++) M[i] = i;
      while (1) {
        u64 eB[2][J + 1];
        for (int p = 0; p < 2; p++) { memcpy(eB[p], eT[p], sizeof eB[p]); for (int i = 0; i < k; i++) deflate(eB[p], pw[p][T[M[i]]], PR[p]); }
        for (int sgn = 0; sgn < (1 << (k - 1)); sgn++) {        // first sign fixed to +1 (v ~ -v)
          int sg[8]; sg[0] = 1; for (int i = 1; i < k; i++) sg[i] = (sgn >> (i - 1) & 1) ? -1 : 1;
          int ok = 1;
          for (int t = 0; t < 3 && ok; t++) ok = test(0, M, sg, k, ys[0][t], yis[0][t], eB[0]);
          if (!ok) continue;
          for (int t = 3; t < 16 && ok; t++) ok = test(0, M, sg, k, ys[0][t], yis[0][t], eB[0]);
          for (int t = 0; t < 16 && ok; t++) ok = test(1, M, sg, k, ys[1][t], yis[1][t], eB[1]);
          if (ok) { if (!found) { fk = k; for (int i = 0; i < k; i++) { fM[i] = T[M[i]]; fs[i] = sg[i]; } } found++; }
        }
        int i = k - 1; while (i >= 0 && M[i] == n - k + i) i--; if (i < 0) break; M[i]++; for (int j = i + 1; j < k; j++) M[j] = M[j - 1] + 1;
      }
    }
    printf("%ld", found); for (int i = 0; i < fk; i++) printf(" %c%d", fs[i] > 0 ? '+' : '-', fM[i]); printf("\n"); fflush(stdout);
  }
  return 0;
}
