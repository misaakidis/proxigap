// N = 32: from the exact margin-2 zero sets (hits of enum32, rotation closure, exact check) derive Z_a for a = 3..15 by the link lemma
// (T0 in Z_{a+1} iff all N - |T0| completions are in Z_a), then test per line:
//  (D) distance theorem: T, T' in Z_a with |T \ T'| = k <= a-1  =>  T & T' in Z_{a+k};
//  (C) unique core: R = T \ F(T) (F = free points, x free iff T \ x in Z_{a+1}) lies in Z_{a+|F|} and is rigid there;
//  (F) count formula |Z_a| = sum_k C(N - |T| + k, k) |Rigid_{a+k}|.
// usage: core32 hits_0.bin ... > out.txt
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef int64_t i64; typedef uint32_t u32; typedef uint64_t u64;
#define N 32
#define H 16
#define M 16
static void zmono(const i64 *v, int s, i64 *out) { s = ((s % N) + N) % N; memset(out, 0, sizeof(i64) * H);
  for (int i = 0; i < H; i++) { if (!v[i]) continue; int k = i + s; i64 c = v[i]; while (k >= H) { k -= H; c = -c; } out[k] += c; } }
static void zmul(const i64 *a, const i64 *b, i64 *c) { memset(c, 0, sizeof(i64) * H);
  for (int i = 0; i < H; i++) if (a[i]) for (int j = 0; j < H; j++) if (b[j]) { int k = i + j; if (k >= H) c[k - H] -= a[i] * b[j]; else c[k] += a[i] * b[j]; } }
static void evec(u32 m, i64 E[][H], int *tt) { int t = 0; memset(E, 0, sizeof(i64) * H * 33); E[0][0] = 1; i64 tmp[H];
  for (int s = 0; s < N; s++) if (m >> s & 1) { for (int k = t + 1; k >= 1; k--) { zmono(E[k - 1], s, tmp); for (int i = 0; i < H; i++) E[k][i] += tmp[i]; } t++; } *tt = t; }
static const i64 *EK(i64 E[][H], int t, int k) { static i64 z[H]; return (k < 0 || k > t) ? z : E[k]; }
static int iszero(const i64 *v) { for (int i = 0; i < H; i++) if (v[i]) return 0; return 1; }
static int popc(u32 x) { return __builtin_popcount(x); }
// exact: is set m bad at margin a (= M - |m|) for line (c1,c2): 2 x a window rows e_{p+s}, e_{p-d+s}, all 2x2 minors zero
static int exact_bad(u32 m, int c1, int c2) { static i64 E[33][H]; int t; evec(m, E, &t); int a = M - t; int p = t - c1, d = c2 - c1;
  i64 p1[H], p2[H];
  for (int s = 0; s < a; s++) for (int s2 = s + 1; s2 < a; s2++) { zmul(EK(E, t, p + s), EK(E, t, p - d + s2), p1); zmul(EK(E, t, p + s2), EK(E, t, p - d + s), p2);
      for (int i = 0; i < H; i++) if (p1[i] != p2[i]) return 0; }
  return 1; }
static inline u32 rot(u32 m, int b) { b &= 31; return b ? (m << b) | (m >> (32 - b)) : m; }
typedef struct { u32 *k; u64 cap; u64 n; } HS;
static void hs_init(HS *h, u64 cap) { h->cap = 1; while (h->cap < 2 * cap + 16) h->cap <<= 1; h->k = calloc(h->cap, 4); h->n = 0; }
static inline u64 hh(u32 x) { u64 z = x * 0x9E3779B97F4A7C15ULL; return z ^ (z >> 29); }
static int hs_add(HS *h, u32 x) { u64 i = hh(x) & (h->cap - 1); while (h->k[i]) { if (h->k[i] == x) return 0; i = (i + 1) & (h->cap - 1); } h->k[i] = x; h->n++; return 1; }
static inline int hs_has(const HS *h, u32 x) { if (!h->cap) return 0; u64 i = hh(x) & (h->cap - 1); while (h->k[i]) { if (h->k[i] == x) return 1; i = (i + 1) & (h->cap - 1); } return 0; }
static u32 *cand[120]; static u64 ncand[120], capc[120];
static HS Z[17];   // Z[a] for a = 2..15
typedef struct { u32 c, t; } PR;
static int cmppr(const void *x, const void *y) { const PR *a = x, *b = y; if (a->c != b->c) return a->c < b->c ? -1 : 1; return a->t < b->t ? -1 : (a->t > b->t); }
static double binom(int n, int k) { if (k < 0 || k > n) return 0; double r = 1; for (int i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }
int main(int argc, char **argv) {
  int nl = 0, LJ[120], LJP[120]; for (int j = 0; j <= 14; j++) for (int jp = j; jp <= 14; jp++) { LJ[nl] = j; LJP[nl] = jp; nl++; }
  for (int l = 0; l < nl; l++) { capc[l] = 1024; cand[l] = malloc(4 * capc[l]); ncand[l] = 0; }
  for (int a = 1; a < argc; a++) { FILE *f = fopen(argv[a], "rb"); u32 rec[2];
    while (fread(rec, 4, 2, f) == 2) { int l = rec[1]; if (ncand[l] == capc[l]) { capc[l] *= 2; cand[l] = realloc(cand[l], 4 * capc[l]); } cand[l][ncand[l]++] = rec[0]; } fclose(f); }
  u64 tot_dviol = 0, tot_dviol_cond = 0, tot_cviol = 0;
  for (int l = 0; l < nl; l++) {
    int j = LJ[l], jp = LJP[l]; int c1 = 14 - jp, c2 = 15 - j;
    if (!ncand[l]) continue;
    for (int a = 2; a <= 15; a++) Z[a].cap = 0;
    hs_init(&Z[2], 32 * ncand[l] + 16);
    for (u64 i = 0; i < ncand[l]; i++) { u32 m = cand[l][i]; if (!exact_bad(m, c1, c2)) continue; for (int b = 0; b < N; b++) hs_add(&Z[2], rot(m, b)); }
    if (!Z[2].n) { free(Z[2].k); continue; }
    int amax = 2;
    for (int a = 2; a < 15; a++) {   // Z[a+1] from Z[a]
      if (!Z[a].n) break;
      hs_init(&Z[a + 1], Z[a].n + 16);
      for (u64 i = 0; i < Z[a].cap; i++) { u32 T = Z[a].k[i]; if (!T) continue;
        for (int x = 0; x < N; x++) { if (!(T >> x & 1)) continue; u32 T0 = T & ~(1u << x); if (hs_has(&Z[a + 1], T0)) continue;
          int all = 1; for (int y = 0; y < N && all; y++) if (!(T0 >> y & 1) && !hs_has(&Z[a], T0 | (1u << y))) all = 0;
          if (all) hs_add(&Z[a + 1], T0); } }
      if (Z[a + 1].n) amax = a + 1; else { free(Z[a + 1].k); Z[a + 1].cap = 0; break; }
    }
    printf("line (%d,%d) d=%d:", c1, c2, c2 - c1);
    for (int a = 2; a <= amax; a++) printf(" Z%d=%llu", a, (unsigned long long)Z[a].n);
    printf("\n");
    // spot exact check: every derived set at margin a >= 3 is exactly bad (first 2000 per margin)
    for (int a = 3; a <= amax; a++) { u64 c = 0; for (u64 i = 0; i < Z[a].cap && c < 2000; i++) if (Z[a].k[i]) { c++; if (!exact_bad(Z[a].k[i], c1, c2)) { printf("  DERIVED NOT EXACT a=%d %08x\n", a, Z[a].k[i]); } } }
    // (C) unique core and (F) formula
    u64 rig[17] = {0};
    for (int a = 2; a <= amax; a++) for (u64 i = 0; i < Z[a].cap; i++) { u32 T = Z[a].k[i]; if (!T) continue; int fr = 0;
        for (int x = 0; x < N; x++) if ((T >> x & 1) && a + 1 <= amax && hs_has(&Z[a + 1], T & ~(1u << x))) fr = 1;
        if (!fr) rig[a]++; }
    for (int a = 2; a <= amax; a++) {
      u64 cviol = 0; u64 corehist[17] = {0};
      for (u64 i = 0; i < Z[a].cap; i++) { u32 T = Z[a].k[i]; if (!T) continue; u32 F = 0;
        for (int x = 0; x < N; x++) if ((T >> x & 1) && a + 1 <= amax && hs_has(&Z[a + 1], T & ~(1u << x))) F |= 1u << x;
        int k = popc(F); u32 R = T & ~F; corehist[k]++;
        if (k) { if (a + k > amax || !hs_has(&Z[a + k], R)) cviol++;
          else for (int y = 0; y < N; y++) if ((R >> y & 1) && a + k + 1 <= amax && hs_has(&Z[a + k + 1], R & ~(1u << y))) { cviol++; break; } } }
      double pred = 0; int t = M - a; for (int k = 0; a + k <= amax; k++) pred += binom(N - t + k, k) * rig[a + k];
      printf("  a=%d |Z|=%llu rigid=%llu  formula sum_k C(N-t+k,k) rigid_{a+k} = %.0f  core violations %llu  free-count hist:", a, (unsigned long long)Z[a].n,
             (unsigned long long)rig[a], pred, (unsigned long long)cviol);
      for (int k = 0; k < 17; k++) if (corehist[k]) printf(" %d:%llu", k, (unsigned long long)corehist[k]);
      printf("\n"); tot_cviol += cviol;
    }

    // (S) singles: for T in Z_a with s <= a singles, every single is free; rigid sets: single statistics
    for (int a = 2; a <= amax; a++) {
      u64 fewS = 0, fewS_bad = 0, rig_anti = 0, rig_non = 0, gal_viol = 0; int mins = 99; u64 shist[33] = {0};
      for (u64 i = 0; i < Z[a].cap; i++) { u32 T = Z[a].k[i]; if (!T) continue; u32 S = T & ~rot(T, 16); int s = popc(S);
        u32 F = 0; for (int x = 0; x < N; x++) if ((T >> x & 1) && a + 1 <= amax && hs_has(&Z[a + 1], T & ~(1u << x))) F |= 1u << x;
        if (s <= a) { fewS++; if ((S & ~F) != 0) fewS_bad++; }
        if (!F) { shist[s]++; if (!s) rig_anti++; else { rig_non++; if (s < mins) mins = s; }
          int so = popc(S & 0xAAAAAAAAu), se = popc(S & 0x55555555u);
          if ((so >= 1 && so <= a - 1) || (se >= 1 && se <= a - 1)) gal_viol++; } }
      printf("  singles a=%d: sets with s<=a %llu (with a non-free single %llu); rigid antipodal %llu, rigid with singles %llu (min s %d), Galois violations %llu; rigid s-hist:",
             a, (unsigned long long)fewS, (unsigned long long)fewS_bad, (unsigned long long)rig_anti, (unsigned long long)rig_non, mins == 99 ? -1 : mins, (unsigned long long)gal_viol);
      for (int k = 0; k < 33; k++) if (shist[k]) printf(" %d:%llu", k, (unsigned long long)shist[k]);
      printf("\n"); }
    // (D) distance theorem for k = 2..a-1 (k = 1 is isolation)
    for (int a = 3; a <= amax; a++) for (int k = 2; k <= a - 1; k++) {
      int t = M - a; if (t - k < 0) continue;
      u64 n = Z[a].n; int nsub = 0; { double b = binom(t, k); nsub = (int)b; }
      PR *pr = malloc(sizeof(PR) * n * (u64)nsub); u64 np = 0;
      for (u64 i = 0; i < Z[a].cap; i++) { u32 T = Z[a].k[i]; if (!T) continue; int idx[16], c = 0; for (int x = 0; x < N; x++) if (T >> x & 1) idx[c++] = x;
        // enumerate k-subsets A of T: C = T \ A
        int comb[16]; for (int q = 0; q < k; q++) comb[q] = q;
        while (1) { u32 A = 0; for (int q = 0; q < k; q++) A |= 1u << idx[comb[q]]; pr[np].c = T & ~A; pr[np].t = T; np++;
          int q = k - 1; while (q >= 0 && comb[q] == t - k + q) q--; if (q < 0) break; comb[q]++; for (int r = q + 1; r < k; r++) comb[r] = comb[r - 1] + 1; } }
      qsort(pr, np, sizeof(PR), cmppr);
      u64 groups_disjoint = 0, viol = 0;
      for (u64 s = 0; s < np;) { u64 e = s; while (e < np && pr[e].c == pr[s].c) e++;
        if (e - s >= 2) { u32 C = pr[s].c; int inZ = (a + k <= amax) && hs_has(&Z[a + k], C);
          int found = 0; for (u64 x = s; x < e && !found; x++) for (u64 y = x + 1; y < e && !found; y++) if (((pr[x].t & ~C) & (pr[y].t & ~C)) == 0) found = 1;
          if (found) { groups_disjoint++; if (!inZ) viol++; } }
        s = e; }
      int cond = (c1 >= a - 1 - k) || (a - 1 - k <= c2 && c2 <= M - a + k);
      printf("  distance a=%d k=%d: pair-cores %llu, violations %llu (line condition %s)\n", a, k, (unsigned long long)groups_disjoint, (unsigned long long)viol, cond ? "holds" : "fails");
      tot_dviol += viol; if (cond) tot_dviol_cond += viol;
      free(pr);
    }
    fflush(stdout);
    for (int a = 2; a <= amax; a++) if (Z[a].cap) free(Z[a].k);
  }
  printf("TOTAL distance violations %llu (on lines meeting the condition %llu), core violations %llu\n", (unsigned long long)tot_dviol,
         (unsigned long long)tot_dviol_cond, (unsigned long long)tot_cviol);
  return 0;
}
