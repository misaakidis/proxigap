// Exhaustive enumeration of the pin-admissible mixed Klein certificates of the ns1011 T2 line at n = 64 (N = 32, rung 3, t = 29).
// Each leaf: a Klein-profiled 29-set T (O0 type, orbits carrying mirror pairs with a sheet, antipodal pairs with a sign satisfying
// the pin, full orbits).  The certificate test is Def. 4.3 as in the harness (U, W proportional after removing T, W != 0);
// gamma = -U/W mod q1.  Records (gamma, skeleton id) go to 128 bucket files by the top 7 bits of gamma; 1 % of leaves get gamma
// recomputed from scratch at q2 and written as (gamma1, gamma2) pairs.
// usage: enum <input> <type 0..3> <kind of orbit 1: 0..3> <outdir>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 Q1, Q2, G1, G2; static int n, D, A, K, TT;
static int orb[16][4]; static u64 pt1[64], pt2[64], su1[64], sw1[64], su2[64], sw2[64];
static u64 U[40][64], Wv[40][64];
static int kind[16];            // 0 empty, 1 mirror, 2 antipodal, 3 full
static int o0type, o0pts[4], no0, cc, rho2;
static int ao[16], na, mo[16], nm, fo[16], nf;
static int reach[17][64];       // reach[j][x]: can antipodal orbits j.. bring partial sum x to cc
static int pts[40], npts;
static FILE *bk[128], *samp; static u64 nleaf = 0, ncert = 0, nnoncert = 0, ndeg = 0, nskel = 0, nadm = 0;
static u64 skelid;
static inline u64 mulm(u64 a, u64 b, u64 q) { return (u64)((u128)a * b % q); }
static u64 invm(u64 x, u64 q) { u64 r = 1, e = q - 2, b = x % q; while (e) { if (e & 1) r = mulm(r, b, q); b = mulm(b, b, q); e >>= 1; } return r; }
static inline void addpt(int d, int x) { int L = D - d; u64 xv = pt1[x]; u64 *u = U[d], *w = Wv[d], *u2 = U[d + 1], *w2 = Wv[d + 1];
  for (int j = 0; j < L - 1; j++) { u2[j] = (u[j + 1] + mulm(Q1 - xv, u[j], Q1)) % Q1; w2[j] = (w[j + 1] + mulm(Q1 - xv, w[j], Q1)) % Q1; } }
static u64 gamma_q2(void) {       // from scratch at q2 over pts[0..TT-1]
  static u64 u[64], w[64]; memcpy(u, su2, sizeof(u64) * D); memcpy(w, sw2, sizeof(u64) * D); int L = D;
  for (int i = 0; i < TT; i++) { u64 xv = pt2[pts[i]];
    for (int j = 0; j < L - 1; j++) { u[j] = (u[j + 1] + mulm(Q2 - xv, u[j], Q2)) % Q2; w[j] = (w[j + 1] + mulm(Q2 - xv, w[j], Q2)) % Q2; } L--; }
  int j0 = -1; for (int j = 0; j < A; j++) if (w[j]) { j0 = j; break; } if (j0 < 0) return ~0ULL;
  for (int j = 0; j < A; j++) if (j != j0 && mulm(u[j], w[j0], Q2) != mulm(u[j0], w[j], Q2)) return ~0ULL - 1;
  return mulm((Q2 - u[j0]) % Q2, invm(w[j0], Q2), Q2); }
static void leaf(void) { nleaf++; u64 *u = U[TT], *w = Wv[TT]; int j0 = -1;
  for (int j = 0; j < A; j++) if (w[j]) { j0 = j; break; } if (j0 < 0) { ndeg++; return; }
  for (int j = 0; j < A; j++) if (j != j0 && mulm(u[j], w[j0], Q1) != mulm(u[j0], w[j], Q1)) { nnoncert++; return; }
  u64 g = mulm((Q1 - u[j0]) % Q1, invm(w[j0], Q1), Q1); ncert++;
  u64 rec[2] = { g, skelid }; fwrite(rec, 8, 2, bk[g >> 54]);
  if (nleaf % 100 == 0) { u64 g2 = gamma_q2(); u64 r2[2] = { g, g2 }; fwrite(r2, 8, 2, samp); } }
static void rec_mirror(int i, int d) { if (i == nm) { leaf(); return; } int *O = orb[mo[i]];
  pts[d] = O[0]; pts[d + 1] = O[1]; addpt(d, O[0]); addpt(d + 1, O[1]); rec_mirror(i + 1, d + 2);
  pts[d] = O[2]; pts[d + 1] = O[3]; addpt(d, O[2]); addpt(d + 1, O[3]); rec_mirror(i + 1, d + 2); }
static void rec_anti(int i, int d, int x) { if (i == na) { rec_mirror(0, d); return; } int *O = orb[ao[i]];
  int u0 = (2 * O[0] - 1) % n, u1 = (2 * O[1] - 1) % n;
  if (reach[i + 1][(x + u0) % n]) { pts[d] = O[0]; pts[d + 1] = O[2]; addpt(d, O[0]); addpt(d + 1, O[2]); rec_anti(i + 1, d + 2, (x + u0) % n); }
  if (reach[i + 1][(x + u1) % n]) { pts[d] = O[1]; pts[d + 1] = O[3]; addpt(d, O[1]); addpt(d + 1, O[3]); rec_anti(i + 1, d + 2, (x + u1) % n); } }
static void skeleton(void) { nskel++;
  // pin DP
  memset(reach, 0, sizeof reach); reach[na][cc] = 1;
  for (int j = na - 1; j >= 0; j--) { int *O = orb[ao[j]]; int u0 = (2 * O[0] - 1) % n, u1 = (2 * O[1] - 1) % n;
    for (int x = 0; x < n; x++) reach[j][x] = reach[j + 1][(x + u0) % n] || reach[j + 1][(x + u1) % n]; }
  if (!reach[0][0]) return; nadm++;
  skelid = (u64)o0type; for (int i = 1; i < K; i++) skelid |= (u64)kind[i] << (2 * i);
  int d = 0; for (int i = 0; i < no0; i++) { pts[d] = o0pts[i]; addpt(d, o0pts[i]); d++; }
  for (int i = 0; i < nf; i++) for (int k = 0; k < 4; k++) { pts[d] = orb[fo[i]][k]; addpt(d, orb[fo[i]][k]); d++; }
  rec_anti(0, d, 0); }
static int r_budget, mmin;
static void rec_skel(int i, int used, int m, int a, int f) { if (used > r_budget) return;
  if (i == K) { if (used != r_budget || a < 1 || m < mmin) return; nm = na = nf = 0;
    for (int j = 1; j < K; j++) { if (kind[j] == 1) mo[nm++] = j; else if (kind[j] == 2) ao[na++] = j; else if (kind[j] == 3) fo[nf++] = j; }
    skeleton(); return; }
  int lo = 0, hi = 3; if (i == 1) { lo = hi = kind[1]; }
  for (int k = lo; k <= hi; k++) { kind[i] = k; int add = k == 0 ? 0 : (k == 3 ? 4 : 2); rec_skel(i + 1, used + add, m + (k == 1), a + (k == 2), f + (k == 3)); } }
int main(int argc, char **argv) { FILE *in = fopen(argv[1], "r"); o0type = atoi(argv[2]); kind[1] = atoi(argv[3]); char *od = argv[4];
  if (fscanf(in, "%d %d %d %llu %llu %llu %llu %d", &n, &D, &A, (unsigned long long *)&Q1, (unsigned long long *)&G1, (unsigned long long *)&Q2, (unsigned long long *)&G2, &K) != 8) return 1;
  TT = D - A; for (int i = 0; i < K; i++) for (int k = 0; k < 4; k++) fscanf(in, "%d", &orb[i][k]);
  for (int j = 0; j < D; j++) fscanf(in, "%llu", (unsigned long long *)&su1[j]); for (int j = 0; j < D; j++) fscanf(in, "%llu", (unsigned long long *)&sw1[j]);
  for (int j = 0; j < D; j++) fscanf(in, "%llu", (unsigned long long *)&su2[j]); for (int j = 0; j < D; j++) fscanf(in, "%llu", (unsigned long long *)&sw2[j]);
  pt1[0] = pt2[0] = 1; for (int i = 1; i < n; i++) { pt1[i] = mulm(pt1[i - 1], G1, Q1); pt2[i] = mulm(pt2[i - 1], G2, Q2); }
  memcpy(U[0], su1, sizeof(u64) * D); memcpy(Wv[0], sw1, sizeof(u64) * D);
  int h = n / 2, c = h + 1;   // O0 types: 0 B {c} cc0 ; 1 L {h} cc1 ; 2 A {c,h,1} cc0 ; 3 X {0,c,h} cc1   (harness o0_types order B, L, A, X)
  if (o0type == 0) { no0 = 1; o0pts[0] = c; cc = 0; mmin = 2; } else if (o0type == 1) { no0 = 1; o0pts[0] = h; cc = 1; mmin = 3; }
  else if (o0type == 2) { no0 = 3; o0pts[0] = c; o0pts[1] = h; o0pts[2] = 1; cc = 0; mmin = 3; } else { no0 = 3; o0pts[0] = 0; o0pts[1] = c; o0pts[2] = h; cc = 1; mmin = 2; }
  r_budget = TT - no0; char fn[512];
  for (int b = 0; b < 128; b++) { snprintf(fn, sizeof fn, "%s/t%d_%d_b%03d.bin", od, o0type, kind[1], b); bk[b] = fopen(fn, "wb"); if (!bk[b]) { perror(fn); return 2; } setvbuf(bk[b], NULL, _IOFBF, 1 << 20); }
  snprintf(fn, sizeof fn, "%s/t%d_%d_sample.bin", od, o0type, kind[1]); samp = fopen(fn, "wb");
  kind[0] = 0; rec_skel(1, 0, 0, 0, 0);
  for (int b = 0; b < 128; b++) fclose(bk[b]); fclose(samp);
  printf("task type %d kind1 %d: skeletons %llu admissible %llu leaves %llu certificates %llu non-certificates %llu degenerate %llu\n",
    o0type, kind[1], (unsigned long long)nskel, (unsigned long long)nadm, (unsigned long long)nleaf, (unsigned long long)ncert, (unsigned long long)nnoncert, (unsigned long long)ndeg);
  return 0; }
