// Search for rigid bad sets with s singles at margin a (N = 2M), in the slice "all singles have even exponent" (forced for s = a + 2 by the
// Galois flip theorem CA19(f)), T = S u D with D antipodal.  S runs over orbit representatives under x -> zeta^b x^u (b even), D over all
// unions of (t - s)/2 classes avoiding the classes of S.  Badness of every line with d even is tested mod P; hits are tested for free points
// mod P (T \ x bad at margin a+1); rigid hits are printed for exact verification.
// usage: rsearch N a s task ntasks
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; typedef uint32_t u32;
#define P 2013265921ULL
static int N, M, A, S_, T_;
static u64 R[128];
static int nl, L1[512], L2[512];
static u64 ES[64];          // e_i(S)
static int scls[16], sexp[16];
static u64 ED[64][64];      // ED[depth][k], D-part e's, depth = number of classes chosen
static u64 hits = 0, rigid = 0, leaves = 0, nondeg = 0, nondeg_untr = 0;
static int availc[64], navail;
static int Sidx;
static inline u64 mm(u64 a, u64 b) { return a * b % P; }
static int rank1(const u64 *e, int t, int a, int c1, int c2) {  // 2 x a window rows e_{p+s}, e_{p-d+s}, rank <= 1 mod P
  int p = t - c1, d = c2 - c1;
  #define EE(k) (((k) >= 0 && (k) <= t) ? e[k] : 0)
  int j0 = -1; for (int s = 0; s < a; s++) if (EE(p + s) || EE(p - d + s)) { j0 = s; break; }
  if (j0 < 0) return 1; u64 x0 = EE(p + j0), y0 = EE(p - d + j0);
  for (int s = j0 + 1; s < a; s++) { u64 x = EE(p + s), y = EE(p - d + s); if (mm(x, y0) != mm(y, x0)) return 0; }
  return 1;
}
static void leaf(u64 dmask) {
  leaves++;
  const u64 *ed = ED[(T_ - S_) / 2];
  u64 e[80]; for (int k = 0; k <= T_; k++) { u64 v = 0; for (int i = 0; i <= S_ && i <= k; i++) if (!((k - i) & 1)) v = (v + mm(ES[i], ed[k - i])) % P; e[k] = v; }
  for (int l = 0; l < nl; l++) {
    if (!rank1(e, T_, A, L1[l], L2[l])) continue;
    hits++;
    // free points: T \ x bad at margin A+1 (size T_-1)
    int isfree = 0;
    u64 pts[80]; int np = 0;
    for (int i = 0; i < S_; i++) pts[np++] = R[sexp[i]];
    for (int c = 0; c < M; c++) if (dmask >> c & 1) { pts[np++] = R[c]; pts[np++] = R[c + M]; }
    for (int q = 0; q < np && !isfree; q++) {
      u64 f[80]; u64 x = pts[q]; f[0] = 1; for (int k = 1; k < T_; k++) f[k] = (e[k] + P - mm(x, f[k - 1])) % P;  // e(T\x) = e(T)/(1+xy)
      if (rank1(f, T_ - 1, A + 1, L1[l], L2[l])) isfree = 1;
    }
    if (!isfree) { rigid++;
      // degenerate: a-1 consecutive columns zero in both rows
      int p = T_ - L1[l], d = L2[l] - L1[l], deg = 0;
      for (int s0 = 0; s0 + A - 1 <= A && !deg; s0++) { int allz = 1; for (int s = s0; s < s0 + A - 1; s++) { u64 x = (p + s >= 0 && p + s <= T_) ? e[p + s] : 0, y = (p - d + s >= 0 && p - d + s <= T_) ? e[p - d + s] : 0; if (x || y) allz = 0; } if (allz) deg = 1; }
      int untr = (L1[l] >= A - 1 && L2[l] <= M - A);
      if (!deg) nondeg++; if (!deg && untr) nondeg_untr++;
      printf("RIGID %s %s line (%d,%d) S", deg ? "DEG" : "NONDEG", untr ? "UNTR" : "TRUNC", L1[l], L2[l]); for (int i = 0; i < S_; i++) printf(" %d", sexp[i]); printf(" Dclasses"); for (int c = 0; c < M; c++) if (dmask >> c & 1) printf(" %d", c); printf("\n"); fflush(stdout); }
  }
}
static void dfs(int depth, int start, u64 dmask) {
  int need = (T_ - S_) / 2 - depth;
  if (!need) { leaf(dmask); return; }
  for (int i = start; i <= navail - need; i++) { int c = availc[i]; u64 w = R[(2 * c) % N];   // factor (1 - w y^2)
    u64 *src = ED[depth], *dst = ED[depth + 1]; int deg = 2 * depth;
    for (int k = 0; k <= deg + 2; k++) dst[k] = src[k]; 
    for (int k = deg + 2; k >= 2; k -= 2) dst[k] = (dst[k] + P - mm(w, src[k - 2])) % P;
    dfs(depth + 1, i + 1, dmask | (1ULL << c)); }
}
static int cmpi(const void *a, const void *b) { return *(int *)a - *(int *)b; }
int main(int argc, char **argv) {
  N = atoi(argv[1]); A = atoi(argv[2]); S_ = atoi(argv[3]); if (S_ < 1 || S_ > 15 || N > 128) return 2; int task = atoi(argv[4]), ntasks = atoi(argv[5]);
  M = N / 2; T_ = M - A;
  u64 g = 1, b = 31, ex = (P - 1) / N; while (ex) { if (ex & 1) g = g * b % P; b = b * b % P; ex >>= 1; }
  R[0] = 1; for (int i = 1; i < N; i++) R[i] = R[i - 1] * g % P; if (R[N / 2] != P - 1) { fprintf(stderr, "root\n"); return 1; }
  nl = 0; for (int c1 = 0; c1 < T_ + A; c1++) for (int c2 = c1 + 1; c2 < T_ + A; c2++) if ((c2 - c1) % 2 == 0) { L1[nl] = c1; L2[nl] = c2; nl++; }
  // enumerate S: s distinct even classes with a sign, canonical under x -> b + u x (b even)
  int ne = M / 2; int cls[16]; for (int i = 0; i < S_; i++) cls[i] = i;
  // store canonical reps in a simple hash of sorted tuples
  static int reps[200000][16]; int nreps = 0;
  static u64 seenkeys[1 << 22]; memset(seenkeys, 0, sizeof seenkeys);
  while (1) {
    for (int sg = 0; sg < (1 << S_); sg++) {
      int ex2[16]; for (int i = 0; i < S_; i++) { int c = 2 * cls[i]; ex2[i] = (sg >> i & 1) ? c + M : c; }
      // canonical form
      int best[16]; int have = 0;
      for (int bb = 0; bb < N; bb += 2) for (int u = 1; u < N; u += 2) {
        int im[16]; for (int i = 0; i < S_; i++) im[i] = (bb + u * ex2[i]) % N; qsort(im, S_, sizeof(int), cmpi);
        if (!have || memcmp(im, best, sizeof(int) * S_) < 0) { memcpy(best, im, sizeof(int) * S_); have = 1; } }
      int same = 1; int tmp[16]; memcpy(tmp, ex2, sizeof(int) * S_); qsort(tmp, S_, sizeof(int), cmpi); if (memcmp(tmp, best, sizeof(int) * S_)) same = 0;
      if (same) { memcpy(reps[nreps], best, sizeof(int) * S_); nreps++; }
    }
    int q = S_ - 1; while (q >= 0 && cls[q] == ne - S_ + q) q--; if (q < 0) break; cls[q]++; for (int r = q + 1; r < S_; r++) cls[r] = cls[r - 1] + 1;
  }
  // dedupe reps (a canonical tuple can arise from several sign patterns only if it equals itself; keep unique)
  int nu = 0; for (int i = 0; i < nreps; i++) { int dup = 0; for (int j = 0; j < nu && !dup; j++) if (!memcmp(reps[i], reps[j], sizeof(int) * S_)) dup = 1; if (!dup) { if (nu != i) memcpy(reps[nu], reps[i], sizeof(int) * S_); nu++; } }
  if (task == 0) fprintf(stderr, "N=%d a=%d s=%d t=%d: %d lines (d even), %d orbit representatives of S\n", N, A, S_, T_, nl, nu);
  for (Sidx = 0; Sidx < nu; Sidx++) {
    if (Sidx % ntasks != task) continue;
    for (int i = 0; i < S_; i++) { sexp[i] = reps[Sidx][i]; scls[i] = sexp[i] % M; }
    for (int k = 0; k <= S_; k++) ES[k] = 0; ES[0] = 1;
    for (int i = 0; i < S_; i++) { u64 x = R[sexp[i]]; for (int k = i + 1; k >= 1; k--) ES[k] = (ES[k] + mm(x, ES[k - 1])) % P; }
    navail = 0; for (int c = 0; c < M; c++) { int used = 0; for (int i = 0; i < S_; i++) if (scls[i] == c) used = 1; if (!used) availc[navail++] = c; }
    memset(ED[0], 0, sizeof ED[0]); ED[0][0] = 1;
    dfs(0, 0, 0);
  }
  fprintf(stderr, "task %d: leaves %llu hits %llu rigid %llu nondegenerate %llu (on untruncated lines %llu)\n", task, (unsigned long long)leaves, (unsigned long long)hits, (unsigned long long)rigid, (unsigned long long)nondeg, (unsigned long long)nondeg_untr);
  return 0;
}
