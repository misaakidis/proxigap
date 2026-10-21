// All 15-subsets U of Z/32 containing 0 with at least two vanishing e_k(zeta^U), 1 <= k <= 14 (mod-P filter; exact check later).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64; typedef uint32_t u32;
#define P 2013265921ULL
#define S 15
static u64 R[32], e[S + 1][S + 1]; static FILE *fo; static u64 nleaf = 0, nhit = 0;
static void dfs(int depth, int last, u32 mask) {
  if (depth == S) { nleaf++; int z = 0; u32 fl = 0; for (int k = 1; k <= 14; k++) if (!e[S][k]) { z++; fl |= 1u << k; }
    if (z >= 2) { u32 rec[2] = {mask, fl}; fwrite(rec, 4, 2, fo); nhit++; } return; }
  int need = S - depth;
  for (int s = last + 1; s <= 32 - need; s++) { u64 *src = e[depth], *dst = e[depth + 1]; u64 x = R[s]; dst[0] = 1;
    for (int k = 1; k <= depth + 1; k++) dst[k] = (src[k] + x * src[k - 1]) % P;
    dfs(depth + 1, s, mask | (1u << s)); }
}
int main(int argc, char **argv) {
  int task = atoi(argv[1]), ntasks = atoi(argv[2]); fo = fopen(argv[3], "wb");
  u64 g = 1, b = 31, ex = (P - 1) / 32; while (ex) { if (ex & 1) g = g * b % P; b = b * b % P; ex >>= 1; }
  R[0] = 1; for (int i = 1; i < 32; i++) R[i] = R[i - 1] * g % P;
  for (int k = 0; k <= S; k++) e[1][k] = 0; e[1][0] = 1; e[1][1] = 1;
  int cnt = 0;
  for (int s = 1; s <= 32 - (S - 1); s++) { if ((cnt++) % ntasks != task) continue; u64 x = R[s];
    for (int k = 0; k <= S; k++) e[2][k] = (e[1][k] + (k >= 1 ? x * e[1][k - 1] : 0)) % P;
    dfs(2, s, 1u | (1u << s)); }
  fclose(fo); fprintf(stderr, "task %d leaves %llu hits %llu\n", task, (unsigned long long)nleaf, (unsigned long long)nhit); return 0;
}
