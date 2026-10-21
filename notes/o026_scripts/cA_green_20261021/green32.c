// Analysis of the margin-2 zero sets at N = 32, t = 14 (hits from enum32, sets containing 0, mod-P candidates).
// For each window D_{j,j'}: exact check in Z[zeta_32], rotation closure, then the Johnson-graph structure of Z:
//   T0 = T \ {x} is free iff all 19 completions T0 u {y} (y not in T0) are in Z (link lemma: else at most 2 are);
//   T is rigid iff no T \ {x} is free; neighbours of T = bad completions T0 u {y}, y != x, over all x in T.
// For rigid non-antipodal T also: partner 0 (gamma = 0) and the (1-zeta)-adic valuation v(gamma) - v(alpha) of a genuine partner.
// For rigid T, the Vieta partner of x: q(z) = alpha z^2 + beta z + gamma with alpha = D_{j-1,j'-1}(T0), beta = D_{j,j'-1}(T0) + D_{j-1,j'}(T0),
// gamma = D_{j,j'}(T0); class INF (alpha = 0), DOUBLE (partner = x), INSIDE (partner in T0), NBR (partner in mu_32 \ T), NONUNIT (partner not in mu_32).
// usage: green32 hits_0.bin ... > out.txt
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef int64_t i64; typedef uint32_t u32; typedef uint64_t u64;
#define N 32
#define H 16
#define T_ 14
static int LJ[120], LJP[120], nl;
static void zmono(const i64 *v, int s, i64 *out) { s = ((s % N) + N) % N; memset(out, 0, sizeof(i64) * H);
  for (int i = 0; i < H; i++) { if (!v[i]) continue; int k = i + s; i64 c = v[i]; while (k >= H) { k -= H; c = -c; } out[k] += c; } }
static void zmul(const i64 *a, const i64 *b, i64 *c) { memset(c, 0, sizeof(i64) * H);
  for (int i = 0; i < H; i++) if (a[i]) for (int j = 0; j < H; j++) if (b[j]) { int k = i + j; if (k >= H) c[k - H] -= a[i] * b[j]; else c[k] += a[i] * b[j]; } }
static void evec(u32 m, i64 E[][H], int *tt) {   // e_k of {zeta^s : s in m}, k = 0..|m|
  int t = 0; memset(E, 0, sizeof(i64) * H * 33); E[0][0] = 1; i64 tmp[H];
  for (int s = 0; s < N; s++) if (m >> s & 1) { for (int k = t + 1; k >= 1; k--) { zmono(E[k - 1], s, tmp); for (int i = 0; i < H; i++) E[k][i] += tmp[i]; } t++; }
  *tt = t; }
static const i64 *EK(i64 E[][H], int t, int k) { static i64 z[H]; return (k < 0 || k > t) ? z : E[k]; }
static void Dwin(i64 E[][H], int t, int j, int jp, i64 *out) {   // e_j e_j' - e_{j-1} e_{j'+1}
  i64 p1[H], p2[H]; zmul(EK(E, t, j), EK(E, t, jp), p1); zmul(EK(E, t, j - 1), EK(E, t, jp + 1), p2);
  for (int i = 0; i < H; i++) out[i] = p1[i] - p2[i]; }
static int iszero(const i64 *v);
static int val(const i64 *v0) { i64 v[H]; memcpy(v, v0, sizeof v); int n = 0; if (iszero(v)) return 99;
  for (;;) { i64 s = 0; for (int i = 0; i < H; i++) s += v[i]; if (s & 1) return n; i64 w[H]; w[H-1] = s / 2; w[0] = v[0] - w[H-1];
    for (int i = 1; i < H - 1; i++) w[i] = w[i-1] + v[i]; memcpy(v, w, sizeof v); n++; } }
static int iszero(const i64 *v) { for (int i = 0; i < H; i++) if (v[i]) return 0; return 1; }
static int eq(const i64 *a, const i64 *b) { for (int i = 0; i < H; i++) if (a[i] != b[i]) return 0; return 1; }
static inline u32 rot(u32 m, int b) { b &= 31; return b ? (m << b) | (m >> (32 - b)) : m; }
// hash set
typedef struct { u32 *k; u64 cap; u64 n; } HS;
static void hs_init(HS *h, u64 cap) { h->cap = 1; while (h->cap < 2 * cap + 16) h->cap <<= 1; h->k = calloc(h->cap, 4); h->n = 0; }
static inline u64 hh(u32 x) { u64 z = x * 0x9E3779B97F4A7C15ULL; return z ^ (z >> 29); }
static int hs_add(HS *h, u32 x) { u64 i = hh(x) & (h->cap - 1); while (h->k[i]) { if (h->k[i] == x) return 0; i = (i + 1) & (h->cap - 1); } h->k[i] = x; h->n++; return 1; }
static inline int hs_has(HS *h, u32 x) { u64 i = hh(x) & (h->cap - 1); while (h->k[i]) { if (h->k[i] == x) return 1; i = (i + 1) & (h->cap - 1); } return 0; }
// per-line candidate lists
static u32 *cand[120]; static u64 ncand[120], capc[120];
int main(int argc, char **argv) {
  nl = 0; for (int j = 0; j <= 14; j++) for (int jp = j; jp <= 14; jp++) { LJ[nl] = j; LJP[nl] = jp; nl++; }
  for (int l = 0; l < nl; l++) { capc[l] = 1024; cand[l] = malloc(4 * capc[l]); ncand[l] = 0; }
  for (int a = 1; a < argc; a++) { FILE *f = fopen(argv[a], "rb"); u32 rec[2];
    while (fread(rec, 4, 2, f) == 2) { int l = rec[1]; if (ncand[l] == capc[l]) { capc[l] *= 2; cand[l] = realloc(cand[l], 4 * capc[l]); } cand[l][ncand[l]++] = rec[0]; }
    fclose(f); }
  static i64 E[33][H], E0[33][H];
  u64 falsepos = 0;
  for (int l = 0; l < nl; l++) {
    int j = LJ[l], jp = LJP[l]; int c1 = T_ - jp, c2 = T_ + 1 - j;
    int untr = (j >= 1 && jp <= T_ - 1);
    HS Z; hs_init(&Z, 32 * ncand[l] + 16);
    for (u64 i = 0; i < ncand[l]; i++) { u32 m = cand[l][i]; int t; evec(m, E, &t); i64 D[H]; Dwin(E, t, j, jp, D);
      if (!iszero(D)) { falsepos++; continue; }
      for (int b = 0; b < N; b++) hs_add(&Z, rot(m, b)); }
    if (!Z.n) { free(Z.k); continue; }
    u64 nz = Z.n, nanti = 0, nrig_a = 0, nrig_o = 0, ncyl = 0, link_viol = 0, nbr_rig_a = 0, nbr_rig_o = 0;
    u64 vieta_a[5] = {0}, vieta_o[5] = {0}, qfail = 0;   // INF, DOUBLE, INSIDE, NBR, NONUNIT
    u64 rig_o_example = 0; u64 vz = 0, vh[81] = {0};
    for (u64 i = 0; i < Z.cap; i++) { u32 T = Z.k[i]; if (!T) continue;
      int anti = (rot(T, 16) == T); nanti += anti;
      int rigid = 1, nb = 0; int cntx[32];
      for (int x = 0; x < N; x++) { if (!(T >> x & 1)) continue; u32 T0 = T & ~(1u << x); int c = 0;
        for (int y = 0; y < N; y++) if (!(T0 >> y & 1)) c += hs_has(&Z, T0 | (1u << y));
        cntx[x] = c; if (c == N - (T_ - 1)) rigid = 0; else { if (c > 2) link_viol++; nb += c - 1; } }
      if (!rigid) { ncyl++; continue; }
      if (anti) { nrig_a++; nbr_rig_a += nb; } else { nrig_o++; nbr_rig_o += nb; if (!rig_o_example) rig_o_example = T; }
      // Vieta classes
      for (int x = 0; x < N; x++) { if (!(T >> x & 1)) continue; u32 T0 = T & ~(1u << x); int t; evec(T0, E0, &t);
        i64 al[H], be[H], be2[H], ga[H]; Dwin(E0, t, j - 1, jp - 1, al); Dwin(E0, t, j, jp - 1, be); Dwin(E0, t, j - 1, jp, be2); Dwin(E0, t, j, jp, ga);
        for (int k = 0; k < H; k++) be[k] += be2[k];
        // q(x) = 0 check
        i64 t1[H], t2[H], s[H]; zmono(al, 2 * x, t1); zmono(be, x, t2); for (int k = 0; k < H; k++) s[k] = t1[k] + t2[k] + ga[k];
        if (!iszero(s)) qfail++;
        int cls;
        if (iszero(al)) cls = 0;
        else { int found = -1; for (int m = 0; m < N; m++) { zmono(al, x + m, t1); if (eq(t1, ga)) { found = m; break; } }
          if (found < 0) cls = 4; else if (found == x) cls = 1; else if (T0 >> found & 1) cls = 2; else cls = 3; }
        if (anti) vieta_a[cls]++; else { vieta_o[cls]++; int va = val(al), vb = val(be), vg = val(ga);
          if (cls == 4 && iszero(ga)) vz++; if (cls == 4 && !iszero(ga)) { int dv = vg - va; if (dv < -40) dv = -40; if (dv > 40) dv = 40; vh[dv + 40]++; } (void)vb; } }
    }
    printf("line (c1,c2)=(%d,%d) D_{%d,%d} d=%d %s: zeros %llu antipodal %llu cylinders %llu rigid antipodal %llu (nbrs %llu) rigid other %llu (nbrs %llu) linkviol %llu qfail %llu"
           " | vieta antipodal INF %llu DOUBLE %llu INSIDE %llu NBR %llu NONUNIT %llu | vieta other INF %llu DOUBLE %llu INSIDE %llu NBR %llu NONUNIT %llu | example %08x\n",
           c1, c2, j, jp, c2 - c1, untr ? "untruncated" : "truncated", (unsigned long long)nz, (unsigned long long)nanti, (unsigned long long)ncyl,
           (unsigned long long)nrig_a, (unsigned long long)nbr_rig_a, (unsigned long long)nrig_o, (unsigned long long)nbr_rig_o, (unsigned long long)link_viol, (unsigned long long)qfail,
           (unsigned long long)vieta_a[0], (unsigned long long)vieta_a[1], (unsigned long long)vieta_a[2], (unsigned long long)vieta_a[3], (unsigned long long)vieta_a[4],
           (unsigned long long)vieta_o[0], (unsigned long long)vieta_o[1], (unsigned long long)vieta_o[2], (unsigned long long)vieta_o[3], (unsigned long long)vieta_o[4], (unsigned)rig_o_example);
    if (nrig_o) { printf("   rigid other faces: partner 0 %llu; v(gamma)-v(alpha) for genuine partners:", (unsigned long long)vz); for (int i = 0; i < 81; i++) if (vh[i]) printf(" %d:%llu", i - 40, (unsigned long long)vh[i]); printf("\n"); }
    fflush(stdout);
    free(Z.k);
  }
  fprintf(stderr, "false positives %llu\n", (unsigned long long)falsepos);
  return 0;
}
