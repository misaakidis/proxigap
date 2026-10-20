// N = 64, line (1,17): bad sets = 30-subsets T of mu_64 with e_15(T) = 0.  Slice |T_o| = s (odd-index points), |T_e| = 30 - s.
// T_e = {eta^a : a in S_e}, T_o = zeta {eta^b : b in S_o}, eta = zeta^2; e_15(T) = sum_i zeta^i e_i(S_o) e_{15-i}(S_e) = A + zeta B,
// A = sum_{i even} eta^{i/2} e_i(S_o) e_{15-i}(S_e), B = sum_{i odd} eta^{(i-1)/2} e_i(S_o) e_{15-i}(S_e)  (both in Z[zeta_32]).
// e_m(S_e) = (-1)^m h_m(R), R = Z/32 \ S_e (complement duality, m < 32).  Hash join on B (two or three terms; for s <= 4 B has two
// terms: e_1(S_o) e_14 + eta e_3(S_o) e_12), then A; every hit re-checked at the second prime.
// usage: n64slice s out.txt
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static const u64 PR[2] = {2013265921ULL, 998244353ULL};
static u64 eta[2][32];
static u64 powm(u64 b, u64 e, u64 q) { u64 r = 1; b %= q; while (e) { if (e & 1) r = r * b % q; b = b * b % q; e >>= 1; } return r; }
static u64 inv(u64 x, u64 q) { return powm(x, q - 2, q); }
static int S;
typedef struct { u64 key; uint32_t mask; u64 e[6]; } ent;
static int cmp(const void *a, const void *b) { u64 x = ((const ent *)a)->key, y = ((const ent *)b)->key; return x < y ? -1 : x > y; }
static void eo_of(uint32_t m, int p, u64 *e) {   // e_0..e_S of S_o
  u64 q = PR[p]; for (int i = 0; i <= S; i++) e[i] = 0; e[0] = 1; int n = 0;
  for (int b = 0; b < 32; b++) if (m >> b & 1) { u64 x = eta[p][b]; n++; for (int i = n; i >= 1; i--) e[i] = (e[i] + x * e[i - 1]) % q; }
}
static void ee_of(uint32_t m, int p, u64 *e) {   // e_m(S_e), m = 0..15, from the complement R
  u64 q = PR[p]; u64 c[16]; c[0] = 1; for (int i = 1; i < 16; i++) c[i] = 0;
  for (int b = 0; b < 32; b++) if (!(m >> b & 1)) { u64 x = eta[p][b]; for (int i = 1; i < 16; i++) c[i] = (c[i] + q - x * c[i - 1] % q) % q; }
  for (int i = 0; i < 16; i++) e[i] = c[i];      // 1/E_R(z) = sum (-1)^m h_m z^m = sum e_m(S_e) z^m
}
static int exact_zero(uint32_t me, uint32_t mo) {
  for (int p = 0; p < 2; p++) {
    u64 q = PR[p], eo[8], ee[16]; eo_of(mo, p, eo); ee_of(me, p, ee);
    u64 A = 0, B = 0;
    for (int i = 0; i <= S; i++) {
      u64 t = eo[i] * ee[15 - i] % q;
      if (i % 2 == 0) A = (A + eta[p][i / 2] * t) % q; else B = (B + eta[p][(i - 1) / 2] * t) % q;
    }
    if (A || B) return 0;
  }
  return 1;
}
int main(int argc, char **argv) {
  S = atoi(argv[1]); FILE *fo = fopen(argv[2], "w");
  for (int p = 0; p < 2; p++) { u64 q = PR[p], z = 0;
    for (u64 x = 2;; x++) { z = powm(x, (q - 1) / 64, q); if (powm(z, 32, q) == q - 1) break; }
    for (int k = 0; k < 32; k++) eta[p][k] = powm(z, 2 * k, q); }
  u64 q = PR[0], INF = PR[0];
  // S_o side
  int no = 0, cap = 1 << 20; ent *O = malloc(sizeof(ent) * cap); uint32_t *wo = malloc(4 * 4096); int nwo = 0;
  { int id[16]; for (int i = 0; i < S; i++) id[i] = i;
    while (1) {
      uint32_t m = 0; for (int i = 0; i < S; i++) m |= 1u << id[i];
      u64 e[8]; eo_of(m, 0, e); u64 a = e[1], b = eta[0][1] * e[3] % q;
      if (!a && !b) { wo[nwo++] = m; }
      else { O[no].key = b ? a * inv(b, q) % q : INF; O[no].mask = m; for (int t = 0; t <= S; t++) O[no].e[t] = e[t]; no++; }
      int i = S - 1; while (i >= 0 && id[i] == 32 - S + i) i--; if (i < 0) break; id[i]++; for (int j = i + 1; j < S; j++) id[j] = id[j - 1] + 1;
    } }
  qsort(O, no, sizeof(ent), cmp);
  fprintf(stderr, "S_o: %d keyed, %d wildcard\n", no, nwo);
  // S_e side: complements R of size 32 - (30 - S) = S + 2
  int r = S + 2; long nhit = 0, ncand = 0, ne = 0, nwe = 0, nfree = 0;
  int idx[16]; for (int i = 0; i < r; i++) idx[i] = i;
  while (1) {
    uint32_t R = 0; for (int i = 0; i < r; i++) R |= 1u << idx[i];
    uint32_t me = ~R; ne++;
    u64 ee[16]; ee_of(me, 0, ee);
    u64 a = ee[12], b = (q - ee[14]) % q;
    if (!a && !b) {   // wildcard S_e: B vanishes for every S_o; test A at P1 inline, then exactly
      nwe++; long cnt = 0; uint32_t *buf = malloc(4 * (no + 1)); int nb = 0;
      int allfree = 1;                     // e_{15-t}(S_e) = 0 for every even t <= S, at both primes => every S_o is a partner
      { u64 e2[16]; ee_of(me, 1, e2); for (int t = 0; t <= S; t++) if (ee[15 - t] || e2[15 - t]) allfree = 0; }
      if (allfree) { fprintf(fo, "F %u %d\n", me, no); nhit += no; nfree++; free(buf); goto wild_o; }
      for (int k = 0; k < no; k++) {
        u64 A = ee[15];
        for (int t = 2; t <= S; t += 2) A = (A + eta[0][t / 2] * (O[k].e[t] * ee[15 - t] % q)) % q;
        if (A) continue; ncand++;
        if (exact_zero(me, O[k].mask)) { cnt++; buf[nb++] = O[k].mask; }
      }
      for (int k = 0; k < nb; k++) { fprintf(fo, "P %u %u\n", me, buf[k]); nhit++; }
      free(buf);
    } else {
      u64 key = b ? a * inv(b, q) % q : INF;
      int lo = 0, hi = no;
      while (lo < hi) { int mid = (lo + hi) / 2; if (O[mid].key < key) lo = mid + 1; else hi = mid; }
      for (int k = lo; k < no && O[k].key == key; k++) { ncand++; if (exact_zero(me, O[k].mask)) { fprintf(fo, "P %u %u\n", me, O[k].mask); nhit++; } }
    }
    wild_o:
    for (int k = 0; k < nwo; k++) { ncand++; if (exact_zero(me, wo[k])) { fprintf(fo, "W %u %u\n", me, wo[k]); nhit++; } }
    int i = r - 1; while (i >= 0 && idx[i] == 32 - r + i) i--; if (i < 0) break; idx[i]++; for (int j = i + 1; j < r; j++) idx[j] = idx[j - 1] + 1;
  }
  fclose(fo);
  fprintf(stderr, "S_e: %ld (%ld wildcard, %ld free over every S_o); candidate pairs %ld; exact zeros %ld\n", ne, nwe, nfree, ncand, nhit);
  return 0;
}
