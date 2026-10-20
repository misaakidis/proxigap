// Orbit-reduced exhaustive census of the zero sets of the monomial lines x^{k+c1}, x^{k+c2} on mu_N (N = 16 or 32), margins a = 2, 3.
// Convention (o026uv claim 5, section 187(c)): error set T, |T| = t, k = N - t - a >= 1, locator Lambda_T(z) = prod (z - x) = sum lam_i z^i;
// T is bad (incl. correlated agreement and gamma = inf) iff the a x 2 matrix [lam_{c1-j}, lam_{c2-j}]_{j<a} has rank <= 1, 0 <= c1 < c2 <= t+a-1.
// At a = 2 this is the single minor e_{t-c1} e_{t+1-c2} - e_{t-c1+1} e_{t-c2} (up to sign), the DFT minor with rows [0,t+2) \ {c1,c2}.
// The zero set of every line is invariant under G = {x -> zeta^b x^u} (u odd), |G| = N^2/2: enumerate t-sets up to G (canonical rep =
// least integer mask in the orbit), weight |G|/|Stab|.  Zeros are detected at two 61-bit primes and each verified exactly in Z[zeta_N].
// Each zero is classified: maxM = largest M in {2,..,N/2} such that the maximal mu_M-coset union C_M inside T is itself bad for the same
// line (same syndrome space, margin a + t - |C_M|): type (i) iff maxM > 0 (padding: C bad => C u Y bad pointwise).  Evenly spread: T meets
// every class mod 2^i in floor/ceil(t/2^i) points.
// usage: zeros N task ntasks outprefix
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128; typedef uint64_t u64; typedef int64_t i64;
static const u64 P[2] = {2305843009213689601ULL, 2305843009213694017ULL};
static int N, H, TMAX; static u64 full; static u64 zp[2][64];
static inline u64 mulm(u64 a, u64 b, u64 q) { return (u64)((u128)a * b % q); }
static u64 powm(u64 b, u64 e, u64 q) { u64 r = 1; b %= q; while (e) { if (e & 1) r = mulm(r, b, q); b = mulm(b, b, q); e >>= 1; } return r; }
static inline u64 rot(u64 m, int b) { b %= N; if (!b) return m; return ((m << b) | (m >> (N - b))) & full; }
static u64 permtab[64][8][256]; static int units[64], nu;
static inline u64 perm(u64 m, int ui) { u64 r = 0; for (int byte = 0; byte < N / 8; byte++) r |= permtab[ui][byte][(m >> (8 * byte)) & 255]; return r; }
static void locator(u64 m, int pi, u64 *lam, int *tt) {   // lam[0..t], monic: prod (z - x)
  u64 q = P[pi]; int t = 0; lam[0] = 1;
  for (int s = 0; s < N; s++) if (m >> s & 1) { u64 x = zp[pi][s]; lam[t + 1] = lam[t];
    for (int i = t; i >= 1; i--) lam[i] = (lam[i - 1] + q - mulm(x, lam[i], q)) % q;
    lam[0] = (q - mulm(x, lam[0], q)) % q; t++; }
  *tt = t; }
static inline u64 L(const u64 *lam, int t, int i) { return (i < 0 || i > t) ? 0 : lam[i]; }
static int rank_le1(const u64 *lam, int t, int c1, int c2, int rows, u64 q) {
  int j0 = -1; for (int j = 0; j < rows; j++) if (L(lam, t, c1 - j) || L(lam, t, c2 - j)) { j0 = j; break; }
  if (j0 < 0) return 1; u64 a0 = L(lam, t, c1 - j0), b0 = L(lam, t, c2 - j0);
  for (int j = j0 + 1; j < rows; j++) { u64 a = L(lam, t, c1 - j), b = L(lam, t, c2 - j); if (mulm(a, b0, q) != mulm(b, a0, q)) return 0; }
  return 1; }
// exact Z[zeta_N] arithmetic, vectors of length H, zeta^H = -1
static void zmono_mul(const i64 *v, int s, i64 *out) { s %= N; for (int i = 0; i < H; i++) out[i] = 0;
  for (int i = 0; i < H; i++) { int k = i + s; i64 c = v[i]; while (k >= H) { k -= H; c = -c; } if (k >= H) { k -= H; c = -c; } out[k] += c; } }
static void zmul(const i64 *a, const i64 *b, i64 *c) { for (int i = 0; i < H; i++) c[i] = 0;
  for (int i = 0; i < H; i++) if (a[i]) for (int j = 0; j < H; j++) if (b[j]) { int k = i + j; if (k >= H) c[k - H] -= a[i] * b[j]; else c[k] += a[i] * b[j]; } }
static i64 ex[40][32];
static void exact_locator(u64 m, int *tt) { int t = 0; memset(ex, 0, sizeof ex); ex[0][0] = 1; i64 tmp[32];
  for (int s = 0; s < N; s++) if (m >> s & 1) { memcpy(ex[t + 1], ex[t], sizeof(i64) * H);
    for (int i = t; i >= 1; i--) { zmono_mul(ex[i], s, tmp); for (int k = 0; k < H; k++) ex[i][k] = ex[i - 1][k] - tmp[k]; }
    zmono_mul(ex[0], s, tmp); for (int k = 0; k < H; k++) ex[0][k] = -tmp[k]; t++; }
  *tt = t; }
static const i64 *EL(int t, int i) { static i64 z[32]; return (i < 0 || i > t) ? z : ex[i]; }
static int exact_rank_le1(int t, int c1, int c2, int rows) {   // all 2x2 minors zero
  i64 p1[32], p2[32];
  for (int j = 0; j < rows; j++) for (int jj = j + 1; jj < rows; jj++) {
    zmul(EL(t, c1 - j), EL(t, c2 - jj), p1); zmul(EL(t, c2 - j), EL(t, c1 - jj), p2);
    for (int k = 0; k < H; k++) if (p1[k] != p2[k]) return 0; }
  return 1; }
static int evenly(u64 m, int t) { for (int d = 2; d <= N; d *= 2) { int lo = t / d, hi = (t + d - 1) / d;
    for (int r = 0; r < d; r++) { int c = 0; for (int s = r; s < N; s += d) c += m >> s & 1; if (c < lo || c > hi) return 0; } } return 1; }
#define AMAX 3
static u64 zo[AMAX + 1][34][36][36], zs[AMAX + 1][34][36][36], no[AMAX + 1][34][36][36], ns[AMAX + 1][34][36][36];
static u64 orbits_t[34], sets_t[34], mismatch = 0, even_zero = 0, stabhist_non[600], maxMhist[AMAX + 1][64];
int main(int argc, char **argv) {
  N = atoi(argv[1]); int task = atoi(argv[2]), ntasks = atoi(argv[3]); char *pre = argv[4]; H = N / 2; full = (N == 64) ? ~0ULL : ((1ULL << N) - 1);
  for (int pi = 0; pi < 2; pi++) { u64 q = P[pi], g = 0; for (u64 x = 2;; x++) { g = powm(x, (q - 1) / N, q); if (powm(g, N / 2, q) == q - 1) break; }
    zp[pi][0] = 1; for (int s = 1; s < N; s++) zp[pi][s] = mulm(zp[pi][s - 1], g, q); }
  nu = 0; for (int u = 1; u < N; u += 2) units[nu++] = u;
  for (int ui = 0; ui < nu; ui++) for (int byte = 0; byte < N / 8; byte++) for (int v = 0; v < 256; v++) { u64 r = 0;
    for (int b = 0; b < 8; b++) if (v >> b & 1) r |= 1ULL << ((units[ui] * (8 * byte + b)) % N); permtab[ui][byte][v] = r; }
  int G = N * nu; TMAX = N - 3;
  char fn[512]; snprintf(fn, sizeof fn, "%s_nontype1_%d.txt", pre, task); FILE *fr = fopen(fn, "w");
  u64 lam[2][40], lamC[2][6][40]; int tC[6];
  for (u64 m = task; m <= full; m += ntasks) {
    int t = __builtin_popcountll(m); if (t < 1 || t > TMAX) { if (m == full) break; continue; }
    int ok = 1; for (int b = 1; b < N; b++) if (rot(m, b) < m) { ok = 0; break; }
    if (!ok) { if (m == full) break; continue; }
    int stab = 0, rstab = 0; u64 umask = 0;
    for (int ui = 0; ui < nu && ok; ui++) { u64 im = perm(m, ui);
      for (int b = 0; b < N; b++) { u64 r = rot(im, b); if (r < m) { ok = 0; break; } if (r == m) { stab++; umask |= 1ULL << ui; if (ui == 0) rstab++; } } }
    if (!ok) { if (m == full) break; continue; }
    u64 w = G / stab; orbits_t[t]++; sets_t[t] += w;
    int have2 = 0, haveC = 0, haveX = 0, tt; locator(m, 0, lam[0], &tt);
    for (int a = 2; a <= AMAX; a++) { if (t > N - a - 1) continue; int D = t + a;
      for (int c1 = 0; c1 < D; c1++) for (int c2 = c1 + 1; c2 < D; c2++) {
        if (!rank_le1(lam[0], t, c1, c2, a, P[0])) continue;
        if (!have2) { locator(m, 1, lam[1], &tt); have2 = 1; }
        if (!rank_le1(lam[1], t, c1, c2, a, P[1])) continue;
        if (!haveX) { exact_locator(m, &tt); haveX = 1; }
        if (!exact_rank_le1(t, c1, c2, a)) { mismatch++; continue; }
        zo[a][t][c1][c2]++; zs[a][t][c1][c2] += w;
        if (!haveC) { for (int e = 1, M = 2; M <= N / 2; M *= 2, e++) { u64 C = m; for (int j = 1; j < M; j++) C &= rot(m, j * (N / M));
              tC[e] = -1; if (C) { locator(C, 0, lamC[0][e], &tC[e]); locator(C, 1, lamC[1][e], &tC[e]); } } haveC = 1; }
        int maxM = 0;
        for (int e = 1, M = 2; M <= N / 2; M *= 2, e++) { if (tC[e] < 0) continue; int rows = a + t - tC[e];
          if (rank_le1(lamC[0][e], tC[e], c1, c2, rows, P[0]) && rank_le1(lamC[1][e], tC[e], c1, c2, rows, P[1])) maxM = M; }
        maxMhist[a][maxM] += w;
        int ev = evenly(m, t); if (ev) even_zero++;
        if (!maxM) { no[a][t][c1][c2]++; ns[a][t][c1][c2] += w; if (a == 2) stabhist_non[stab]++;
          fprintf(fr, "%d %d %d %d %llu %d %d %llu %d\n", a, t, c1, c2, (unsigned long long)m, stab, rstab, (unsigned long long)umask, ev); }
      } }
    if (m == full) break; }
  fclose(fr);
  snprintf(fn, sizeof fn, "%s_counts_%d.txt", pre, task); FILE *fc = fopen(fn, "w");
  fprintf(fc, "MISMATCH %llu EVENZERO %llu\n", (unsigned long long)mismatch, (unsigned long long)even_zero);
  for (int t = 1; t <= TMAX; t++) fprintf(fc, "T %d %llu %llu\n", t, (unsigned long long)orbits_t[t], (unsigned long long)sets_t[t]);
  for (int a = 2; a <= AMAX; a++) for (int t = 1; t <= TMAX; t++) for (int c1 = 0; c1 < 36; c1++) for (int c2 = 0; c2 < 36; c2++)
    if (zo[a][t][c1][c2]) fprintf(fc, "Z %d %d %d %d %llu %llu %llu %llu\n", a, t, c1, c2, (unsigned long long)zo[a][t][c1][c2], (unsigned long long)zs[a][t][c1][c2],
                                  (unsigned long long)no[a][t][c1][c2], (unsigned long long)ns[a][t][c1][c2]);
  for (int a = 2; a <= AMAX; a++) for (int M = 0; M < 64; M++) if (maxMhist[a][M]) fprintf(fc, "M %d %d %llu\n", a, M, (unsigned long long)maxMhist[a][M]);
  for (int s = 0; s < 600; s++) if (stabhist_non[s]) fprintf(fc, "S %d %llu\n", s, (unsigned long long)stabhist_non[s]);
  fclose(fc); return 0; }
