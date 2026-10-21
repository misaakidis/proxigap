// symcensus32 -- CA25 of notes/CONJECTURE_A_SYMBOLIC_20261021.md (harness experiments/cA19_transfer.py).
// N = 32, rate 1/2, margin 2 (t = 14), every monomial line (c1, c2) = (14 - j', 15 - j) of the window D_{j,j'}.
// Z_2 = exact zero set (hits of enum32 in ../cA_green_20261021, exact check in Z[zeta_32], rotation closure); Z_3 by the link lemma
// (T0 in Z_3 iff all completions lie in Z_2); x in T is free iff T \ x in Z_3, T is rigid iff it has no free point (as in core32.c).
// Each T in Z_2 is classed by its stabilizer in Aff(Z/32) = {x -> u x + r, u odd}:
//   sym       = fixed by some affine map other than the identity and the two flips x -> 17x, x -> 17x + 16;
//   flip-only = fixed by a flip and by no other non-identity affine map;
//   asym      = trivial stabilizer.
// For the asymmetric rigid sets: the histogram of the number of singles, and how many have an affinely symmetric fold at level 16
// (the pair (double classes, single classes) of subsets of Z/16 fixed by one non-identity affine map of Z/16).
// build: gcc -O3 -o symcensus32 symcensus32.c ; run: ./symcensus32 hits_0.bin hits_1.bin hits_2.bin hits_3.bin > symcensus32.txt  (about 2 min)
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
static u32 img(u32 T, int u, int r){ u32 m=0; for(int x=0;x<N;x++) if(T>>x&1) m|=1u<<((u*x+r)%N); return m; }
static u32 img16(u32 T, int u, int r){ u32 m=0; for(int x=0;x<16;x++) if(T>>x&1) m|=1u<<((u*x+r)%16); return m; }
static int foldsym(u32 T){ u32 A=T&rot(T,16), S=T&~A; u32 Dq=A&0xFFFF, Sq=(S|(S>>16))&0xFFFF;
  for(int u=1;u<16;u+=2) for(int r=0;r<16;r++){ if(u==1&&r==0) continue; if(img16(Dq,u,r)==Dq && img16(Sq,u,r)==Sq) return 1; } return 0; }
int main(int argc, char **argv) {
  int nl = 0, LJ[120], LJP[120]; for (int j = 0; j <= 14; j++) for (int jp = j; jp <= 14; jp++) { LJ[nl] = j; LJP[nl] = jp; nl++; }
  for (int l = 0; l < nl; l++) { capc[l] = 1024; cand[l] = malloc(4 * capc[l]); ncand[l] = 0; }
  for (int a = 1; a < argc; a++) { FILE *f = fopen(argv[a], "rb"); u32 rec[2];
    while (fread(rec, 4, 2, f) == 2) { int l = rec[1]; if (ncand[l] == capc[l]) { capc[l] *= 2; cand[l] = realloc(cand[l], 4 * capc[l]); } cand[l][ncand[l]++] = rec[0]; } fclose(f); }
  long G[6]={0};
  for (int l = 0; l < nl; l++) {
    int j = LJ[l], jp = LJP[l]; int c1 = 14 - jp, c2 = 15 - j;
    if (!ncand[l]) continue;
    HS Z2, Z3; Z3.cap = 0; Z3.n = 0;
    hs_init(&Z2, 32 * ncand[l] + 16);
    for (u64 i = 0; i < ncand[l]; i++) { u32 m = cand[l][i]; if (!exact_bad(m, c1, c2)) continue; for (int b = 0; b < N; b++) hs_add(&Z2, rot(m, b)); }
    if (!Z2.n) { free(Z2.k); continue; }
    hs_init(&Z3, Z2.n + 16);
    for (u64 i = 0; i < Z2.cap; i++) { u32 T = Z2.k[i]; if (!T) continue;
      for (int x = 0; x < N; x++) { if (!(T >> x & 1)) continue; u32 T0 = T & ~(1u << x); if (hs_has(&Z3, T0)) continue;
        int all = 1; for (int y = 0; y < N && all; y++) if (!(T0 >> y & 1) && !hs_has(&Z2, T0 | (1u << y))) all = 0;
        if (all) hs_add(&Z3, T0); } }
    // classes: [rigid?][sym class: 0 sym (non-flip), 1 flip-only, 2 asym]
    long C[2][3]; memset(C, 0, sizeof C); long anti = 0; long ash[33]; memset(ash,0,sizeof ash); long afold=0;
    for (u64 i = 0; i < Z2.cap; i++) { u32 T = Z2.k[i]; if (!T) continue;
      int fr = 0; for (int x = 0; x < N && !fr; x++) if ((T >> x & 1) && hs_has(&Z3, T & ~(1u << x))) fr = 1;
      if ((T & ~rot(T, 16)) == 0) anti++;
      int sym = 0, flip = 0;
      for (int u = 1; u < N && !sym; u += 2) for (int r = 0; r < N; r++) { if (u == 1 && r == 0) continue; if (img(T, u, r) != T) continue;
        if (u == 17 && (r == 0 || r == 16)) flip = 1; else { sym = 1; break; } }
      C[fr ? 0 : 1][sym ? 0 : (flip ? 1 : 2)]++;
      if (!fr && !sym && !flip) { ash[popc(T & ~rot(T,16))]++; afold += foldsym(T); } }
    int untr = (c1 >= 1 && c2 <= 14);
    printf("line (%2d,%2d) d=%2d %s |Z2|=%7llu antipodal %6ld | rigid: sym %6ld flip-only %6ld asym %6ld | cylinders: sym %6ld flip-only %6ld asym %7ld\n",
      c1, c2, c2 - c1, untr ? "untr " : "trunc", (unsigned long long)Z2.n, anti, C[1][0], C[1][1], C[1][2], C[0][0], C[0][1], C[0][2]);
    if (C[1][2]) { printf("   asym rigid s-hist:"); for (int k = 0; k < 33; k++) if (ash[k]) printf(" %d:%ld", k, ash[k]); printf("  fold symmetric at level 16: %ld\n", afold); }
    G[0]+=C[1][0]; G[1]+=C[1][1]; G[2]+=C[1][2]; G[3]+=C[0][0]; G[4]+=C[0][1]; G[5]+=C[0][2];
    free(Z2.k); free(Z3.k);
  }
  printf("TOTAL rigid: sym %ld flip-only %ld asym %ld | cylinders: sym %ld flip-only %ld asym %ld\n", G[0], G[1], G[2], G[3], G[4], G[5]);
}
