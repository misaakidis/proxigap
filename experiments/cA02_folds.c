/* cA02 helper: the characteristic-2 descent criterion for two-column windows, rate 1/2, margin 2.
 * Usage: cA02_folds N samples   (samples = 0: all folds; N <= 32 for exhaustive, N <= 128 sampled)
 * For each odd window D_{j,j'} = e_j e_{j'} - e_{j-1} e_{j'+1}, with (j,j') = (t+1-c2, t-c1), t = N/2 - 2, prints
 *   j j' kappa1 kappa2 passing tested
 * where "passing" counts folds with at least one single whose reduction Dbar vanishes in F_2[Z/(N/2)].
 * A fold is a multiset on Z/(N/2) with multiplicities in {0,1,2} (the image of T under x -> x mod antipodes).
 * Arithmetic: F_2[Z/M] as M-bit words, g^r = rotation by r.  See notes/CONJECTURE_A_SYMBOLIC_20261021.md, CA6. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int M; static uint64_t MASK;
static inline uint64_t rot(uint64_t a, int r) { r %= M; if (r < 0) r += M; if (!r) return a; return ((a << r) | (a >> (M - r))) & MASK; }
static inline uint64_t mul(uint64_t a, uint64_t b) { uint64_t r = 0; while (b) { int i = __builtin_ctzll(b); r ^= rot(a, i); b &= b - 1; } return r; }
static int binom2(int n, int k) { if (k < 0 || k > n || n < 0) return 0; return ((k & ~n) == 0); }
static uint64_t rng = 88172645463325252ULL;
static inline uint64_t xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
int main(int argc, char **argv) {
  int N = atoi(argv[1]); long long samples = atoll(argv[2]);
  M = N / 2; MASK = (M == 64) ? ~0ULL : ((1ULL << M) - 1); int t = M - 2;
  for (int c1 = 0; c1 < t + 2; c1++) for (int c2 = c1 + 1; c2 < t + 2; c2++) {
    int j = t + 1 - c2, jp = t - c1; if (((j + jp) & 1) == 0) continue;
    int k1 = (binom2(t-1, j-2) & binom2(t-1, jp+1)) ^ (binom2(t-1, j) & binom2(t-1, jp-1));
    int k2 = (binom2(t-2, j-2) & binom2(t-2, jp+1)) ^ (binom2(t-2, j) & binom2(t-2, jp-1))
           ^ (binom2(t-2, j-3) & binom2(t-2, jp)) ^ (binom2(t-2, j-1) & binom2(t-2, jp-2));
    long long passing = 0, tested = 0; uint64_t E[140]; int fold[64];
    uint64_t tot = 1; int exh = (samples == 0); if (exh) for (int i = 0; i < M; i++) tot *= 3;
    for (uint64_t it = 0; exh ? it < tot : (long long)it < samples; it++) {
      int sz = 0, d = 0;
      if (exh) { uint64_t c = it; for (int i = 0; i < M; i++) { fold[i] = c % 3; c /= 3; sz += fold[i]; if (fold[i] == 1) d++; }
                 if (sz != t || d == 0) continue; }
      else { int d0; do { d0 = 2 + 2 * (int)(xr() % (t / 2)); } while (d0 + (t - d0) / 2 > M);
             int perm[64]; for (int i = 0; i < M; i++) perm[i] = i;
             for (int i = M - 1; i > 0; i--) { int k = xr() % (i + 1); int x = perm[i]; perm[i] = perm[k]; perm[k] = x; }
             for (int i = 0; i < M; i++) fold[i] = 0;
             for (int i = 0; i < d0; i++) fold[perm[i]] = 1;
             for (int i = d0; i < d0 + (t - d0) / 2; i++) fold[perm[i]] = 2; }
      tested++;
      memset(E, 0, sizeof(E)); E[0] = 1; int deg = 0;
      for (int r = 0; r < M; r++) {
        if (fold[r] == 1) { for (int k = deg + 1; k >= 1; k--) E[k] ^= rot(E[k-1], r); deg++; }
        else if (fold[r] == 2) { for (int k = deg + 2; k >= 2; k--) E[k] ^= rot(E[k-2], 2 * r); deg += 2; }
      }
      uint64_t a = (j >= 0) ? E[j] : 0, b = E[jp], c = (j - 1 >= 0) ? E[j-1] : 0, dd = (jp + 1 <= t) ? E[jp+1] : 0;
      if ((mul(a, b) ^ mul(c, dd)) == 0) passing++;
    }
    printf("%d %d %d %d %lld %lld\n", j, jp, k1, k2, passing, tested);
  }
  return 0;
}
