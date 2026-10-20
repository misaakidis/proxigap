// Minimal error supports of lines on mu_N (rate 1/2, L = N/2 syndrome coordinates j = 1..L, nu(x) = (x^1..x^L)).
// E (|E| <= tmax) is a support of the line (su, sw) iff span(su, sw) meets span nu(E), iff the (L-|E|) x 2 window
// [W_E su | W_E sw] has rank <= 1, W_E[r][j] = (-1)^k e_k(E), k = |E| + r + 1 - j (0 <= k <= |E|).
// Minimal: support and no E \ {x} is a support.  Exactness: every positive at prime P1 is re-checked at prime P2.
// usage: minsup N tmax linesfile out mode jobs job     mode 0 = all subsets, 1 = subsets containing index 0 (rotation-invariant lines)
// linesfile: nlines; per line: ku (j c m)*ku kw (j c m)*kw    coefficient = c * zeta^m   (j in 1..L)
// out records (binary, 16 bytes): u64 mask, u16 line, u8 size, u8 flags (bit0 extendable to a rank-one size-tmax set,
// bit1 rank-one direction is sw alone = gamma infinite), u32 gamma mod P1 (s_u + gamma s_w killed)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef uint32_t u32;
#define P1 2013265921ULL
#define P2 998244353ULL
#define MAXL 192
static int N, L, TMAX, MODE, JOBS, JOB, NL;
static u64 z1, z2, pw1[64], pw2[64];
typedef struct { int ku, kw; int ju[3], jw[3]; u64 cu1[3], cw1[3], cu2[3], cw2[3]; } line_t;
static line_t LN[MAXL];
static u64 E1[40][40];           // records at P1 per depth
static int elems[40];
static FILE *fo; static u64 nodes, nrec, nsup[MAXL], nmin[MAXL];

static int monomial[MAXL];
static inline int fast_mono(const line_t *ln, const u64 *e, int s) {   // -1 fail, >= 0 support (rank <= 1), at P1
  int p = s + 1 - ln->ju[0], q = s + 1 - ln->jw[0], ap = L - s;
  int lo = -p > 0 ? -p : 0; if (-q > 0 && -q < lo) lo = -q; if (lo < 0) lo = 0;
  int hi = ap - 1; int h2 = s - q > s - p ? s - q : s - p; if (h2 < hi) hi = h2;
  u64 x0 = 0, y0 = 0; int have = 0;
  for (int r = lo; r <= hi; r++) {
    int kp = p + r, kq = q + r;
    u64 x = (kp >= 0 && kp <= s) ? e[kp] : 0, y = (kq >= 0 && kq <= s) ? e[kq] : 0;
    if (!x && !y) continue;
    if (!have) { x0 = x; y0 = y; have = 1; continue; }
    if ((x * y0) % P1 != (x0 * y) % P1) return -1;
  }
  return have;
}
static u64 powm(u64 b, u64 e, u64 q) { u64 r = 1; b %= q; while (e) { if (e & 1) r = r * b % q; b = b * b % q; e >>= 1; } return r; }
static u64 root(u64 q) { for (u64 x = 2;; x++) { u64 g = powm(x, (q - 1) / N, q); if (powm(g, N / 2, q) == q - 1) return g; } }
static void records(const int *el, int s, u64 q, const u64 *pw, u64 *e) {
  e[0] = 1; for (int k = 1; k <= s; k++) e[k] = 0;
  for (int i = 0; i < s; i++) { u64 x = pw[el[i]]; for (int k = i + 1; k >= 1; k--) e[k] = (e[k] + x * e[k - 1]) % q; }
}
// rank test: returns -1 not support, 0 rank zero, 1 rank one (gamma in *g, *inf set if direction sw alone)
static int test(const line_t *ln, const u64 *e, int s, u64 q, int which, u64 *g, int *inf) {
  int ap = L - s; u64 cu0 = 0, cw0 = 0; int r0 = -1;
  const u64 *cu = which ? ln->cu2 : ln->cu1, *cw = which ? ln->cw2 : ln->cw1;
  for (int r = 0; r < ap; r++) {
    u64 a = 0, b = 0;
    for (int t = 0; t < ln->ku; t++) { int k = s + r + 1 - ln->ju[t]; if (k < 0 || k > s) continue; u64 v = e[k] * cu[t] % q; a = (k & 1) ? (a + q - v) % q : (a + v) % q; }
    for (int t = 0; t < ln->kw; t++) { int k = s + r + 1 - ln->jw[t]; if (k < 0 || k > s) continue; u64 v = e[k] * cw[t] % q; b = (k & 1) ? (b + q - v) % q : (b + v) % q; }
    if (r0 < 0) { if (a || b) { r0 = r; cu0 = a; cw0 = b; } }
    if (r0 >= 0 && r != r0) { if ((a * cw0) % q != (cu0 * b) % q) return -1; }
  }
  if (r0 < 0) return 0;
  if (g) { if (cw0) { *g = (q - cu0) % q * powm(cw0, q - 2, q) % q; *inf = 0; } else { *g = q; *inf = 1; } }
  return 1;
}
static int support_exact(int l, const int *el, int s) {   // both primes, from scratch
  u64 e[40]; records(el, s, P1, pw1, e); if (test(&LN[l], e, s, P1, 0, 0, 0) < 0) return 0;
  records(el, s, P2, pw2, e); return test(&LN[l], e, s, P2, 1, 0, 0) >= 0;
}
static u64 rng = 88172645463325252ULL;
static u64 xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static int extendable(int l, const int *el, int s) {
  if (s == TMAX) return 1;
  int T[40]; u64 e[40];
  for (int tries = 0; tries < 60; tries++) {
    u64 m = 0; for (int i = 0; i < s; i++) { T[i] = el[i]; m |= 1ULL << el[i]; }
    int n = s; while (n < TMAX) { int x = xr() % N; if (m >> x & 1) continue; m |= 1ULL << x; T[n++] = x; }
    records(T, n, P1, pw1, e); if (test(&LN[l], e, n, P1, 0, 0, 0) != 1) continue;
    records(T, n, P2, pw2, e); if (test(&LN[l], e, n, P2, 1, 0, 0) == 1) return 1;
  }
  return 0;
}
static void visit(int s, u64 *alive, u64 *alive_child) {
  memcpy(alive_child, alive, sizeof(u64) * 3);
  u64 *e = E1[s];
  for (int l = 0; l < NL; l++) {
    if (!(alive[l >> 6] >> (l & 63) & 1)) continue;
    u64 g = 0; int inf = 0; int t;
    if (monomial[l]) { if (fast_mono(&LN[l], e, s) < 0) continue; }
    t = test(&LN[l], e, s, P1, 0, &g, &inf);
    if (t < 0) continue;
    if (!support_exact(l, elems, s)) continue;
    nsup[l]++;
    alive_child[l >> 6] &= ~(1ULL << (l & 63));
    if (t == 0) continue;                         // rank zero: never minimal
    int minimal = 1; int sub[40];
    for (int x = 0; x < s && minimal; x++) {
      int n = 0; for (int i = 0; i < s; i++) if (i != x) sub[n++] = elems[i];
      if (support_exact(l, sub, n)) minimal = 0;
    }
    if (!minimal) continue;
    nmin[l]++;
    u64 mask = 0; for (int i = 0; i < s; i++) mask |= 1ULL << elems[i];
    unsigned short ll = l; unsigned char ss = s, fl = (extendable(l, elems, s) ? 1 : 0) | (inf ? 2 : 0); u32 gg = (u32)g;
    fwrite(&mask, 8, 1, fo); fwrite(&ll, 2, 1, fo); fwrite(&ss, 1, 1, fo); fwrite(&fl, 1, 1, fo); fwrite(&gg, 4, 1, fo); nrec++;
  }
}
static void dfs(int s, int start, u64 *alive) {
  nodes++;
  u64 ac[3];
  if (s >= 1) { visit(s, alive, ac); if (!(ac[0] | ac[1] | ac[2])) return; } else memcpy(ac, alive, sizeof ac);
  if (s == TMAX) return;
  for (int x = start; x < N; x++) {
    if (MODE == 1 && s == 1 && (x % JOBS) != JOB) continue;
    if (MODE == 0 && s == 0 && (x % JOBS) != JOB) continue;
    u64 xv = pw1[x]; u64 *src = E1[s], *dst = E1[s + 1];
    dst[0] = 1; for (int k = 1; k <= s + 1; k++) dst[k] = (src[k] + xv * src[k - 1]) % P1;
    elems[s] = x; dfs(s + 1, x + 1, ac);
  }
}
int main(int argc, char **argv) {
  if (argc < 8) { fprintf(stderr, "usage: minsup N tmax lines out mode jobs job\n"); return 1; }
  N = atoi(argv[1]); L = N / 2; TMAX = atoi(argv[2]); MODE = atoi(argv[5]); JOBS = atoi(argv[6]); JOB = atoi(argv[7]);
  z1 = root(P1); z2 = root(P2);
  for (int k = 0; k < N; k++) { pw1[k] = powm(z1, k, P1); pw2[k] = powm(z2, k, P2); }
  FILE *f = fopen(argv[3], "r"); if (fscanf(f, "%d", &NL) != 1 || NL > MAXL) return 2;
  for (int l = 0; l < NL; l++) {
    line_t *ln = &LN[l]; int c, m;
    fscanf(f, "%d", &ln->ku);
    for (int t = 0; t < ln->ku; t++) { fscanf(f, "%d %d %d", &ln->ju[t], &c, &m);
      ln->cu1[t] = (c >= 0 ? (u64)c : P1 - (u64)(-c)) * pw1[((m % N) + N) % N] % P1; ln->cu2[t] = (c >= 0 ? (u64)c : P2 - (u64)(-c)) * pw2[((m % N) + N) % N] % P2; }
    fscanf(f, "%d", &ln->kw);
    for (int t = 0; t < ln->kw; t++) { fscanf(f, "%d %d %d", &ln->jw[t], &c, &m);
      ln->cw1[t] = (c >= 0 ? (u64)c : P1 - (u64)(-c)) * pw1[((m % N) + N) % N] % P1; ln->cw2[t] = (c >= 0 ? (u64)c : P2 - (u64)(-c)) * pw2[((m % N) + N) % N] % P2; }
  }
  fclose(f);
  for (int l = 0; l < NL; l++) monomial[l] = (LN[l].ku == 1 && LN[l].kw == 1 && LN[l].cu1[0] == 1 && LN[l].cw1[0] == 1);
  fo = fopen(argv[4], "wb");
  u64 alive[3] = {0, 0, 0}; for (int l = 0; l < NL; l++) alive[l >> 6] |= 1ULL << (l & 63);
  E1[0][0] = 1;
  if (MODE == 1) { E1[1][0] = 1; E1[1][1] = pw1[0]; elems[0] = 0; dfs(1, 1, alive); }
  else dfs(0, 0, alive);
  fclose(fo);
  printf("nodes %llu records %llu\n", (unsigned long long)nodes, (unsigned long long)nrec);
  for (int l = 0; l < NL; l++) printf("line %d supports_visited %llu minimal %llu\n", l, (unsigned long long)nsup[l], (unsigned long long)nmin[l]);
  return 0;
}
