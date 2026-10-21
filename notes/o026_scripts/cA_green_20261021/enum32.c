// Enumerate all 14-subsets T of Z/32 containing 0 and record, for every margin-2 window D_{j,j'} = e_j e_j' - e_{j-1} e_{j'+1}
// (0 <= j <= j' <= 14, e_k = e_k(zeta^T)), the sets with D == 0 modulo the prime P (zeta -> R, a primitive 32nd root mod P).
// The zero sets are rotation invariant, so the full zero set is the rotation closure (done in the analysis step, with exact checks).
// usage: enum32 task ntasks out.bin    (tasks split on the second element)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64; typedef uint32_t u32;
#define P 2013265921ULL
static u64 R[32];
static u64 e[15][16];   // e[depth][k]
static int nl; static int LJ[120], LJP[120];
static FILE *fo; static u64 nleaf = 0, nhit = 0;
static void leaf(u32 mask, const u64 *E) {
  nleaf++;
  for (int l = 0; l < nl; l++) {
    int j = LJ[l], jp = LJP[l];
    u64 a = E[j] * E[jp] % P;
    u64 b = (j >= 1 && jp + 1 <= 14) ? E[j - 1] * E[jp + 1] % P : 0;
    if (a == b) { u32 rec[2] = {mask, (u32)l}; fwrite(rec, 4, 2, fo); nhit++; }
  }
}
static void dfs(int depth, int last, u32 mask) {   // depth = number of chosen points, e[depth] valid
  if (depth == 14) { leaf(mask, e[14]); return; }
  int need = 14 - depth;
  for (int s = last + 1; s <= 32 - need; s++) {
    u64 *src = e[depth], *dst = e[depth + 1]; u64 x = R[s];
    dst[0] = 1;
    for (int k = 1; k <= depth + 1; k++) dst[k] = (src[k] + (k - 1 <= depth ? x * src[k - 1] : 0)) % P;
    for (int k = depth + 2; k <= 14; k++) dst[k] = 0;
    dfs(depth + 1, s, mask | (1u << s));
  }
}
int main(int argc, char **argv) {
  int task = atoi(argv[1]), ntasks = atoi(argv[2]); fo = fopen(argv[3], "wb");
  // primitive 32nd root of unity mod P (31 is a primitive root of P)
  u64 g = 1, b = 31, ex = (P - 1) / 32; while (ex) { if (ex & 1) g = g * b % P; b = b * b % P; ex >>= 1; }
  R[0] = 1; for (int i = 1; i < 32; i++) R[i] = R[i - 1] * g % P;
  if (R[16] != P - 1) { fprintf(stderr, "bad root\n"); return 1; }
  nl = 0; for (int j = 0; j <= 14; j++) for (int jp = j; jp <= 14; jp++) { LJ[nl] = j; LJP[nl] = jp; nl++; }
  // point 0 always in T
  for (int k = 0; k <= 14; k++) e[0][k] = 0; e[0][0] = 1;
  e[1][0] = 1; e[1][1] = 1; for (int k = 2; k <= 14; k++) e[1][k] = 0;
  int cnt = 0;
  for (int s = 1; s <= 32 - 13; s++) {
    if ((cnt++) % ntasks != task) continue;
    u64 x = R[s];
    for (int k = 0; k <= 14; k++) e[2][k] = (e[1][k] + (k >= 1 ? x * e[1][k - 1] : 0)) % P;
    dfs(2, s, 1u | (1u << s));
  }
  fclose(fo);
  fprintf(stderr, "task %d leaves %llu hits %llu\n", task, (unsigned long long)nleaf, (unsigned long long)nhit);
  return 0;
}
