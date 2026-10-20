// canonical forms of explicit slice zeros under G0 = {k -> u k + b : u odd, b even} on Z/64; input lines "P|W me mo"
// output: canonical mask (u64) and stabiliser order, one line per distinct orbit, plus a count of input sets per orbit
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static u64 TAB[1024][8][256];
typedef struct { u64 c; int stab; long cnt; char typ; } rec;
static int cmpr(const void *a, const void *b) { u64 x = ((const rec *)a)->c, y = ((const rec *)b)->c; return x < y ? -1 : x > y; }
int main(int argc, char **argv) {
  int g = 0;
  for (int u = 1; u < 64; u += 2) for (int b = 0; b < 64; b += 2, g++)
    for (int i = 0; i < 8; i++) for (int v = 0; v < 256; v++) { u64 m = 0; for (int t = 0; t < 8; t++) if (v >> t & 1) m |= 1ULL << ((u * (8 * i + t) + b) % 64); TAB[g][i][v] = m; }
  FILE *f = fopen(argv[1], "r"); char t; unsigned me, mo; long n = 0, cap = 1 << 22; rec *R = malloc(sizeof(rec) * cap);
  while (fscanf(f, " %c %u %u", &t, &me, &mo) == 3) {
    if (t == 'F') continue;
    u64 T = 0; for (int a = 0; a < 32; a++) { if (me >> a & 1) T |= 1ULL << (2 * a); if (mo >> a & 1) T |= 1ULL << (2 * a + 1); }
    u64 best = ~0ULL; int stab = 0;
    for (int k = 0; k < 1024; k++) { u64 im = 0; for (int i = 0; i < 8; i++) im |= TAB[k][i][(T >> (8 * i)) & 255]; if (im < best) best = im; if (im == T) stab++; }
    if (n == cap) { cap *= 2; R = realloc(R, sizeof(rec) * cap); }
    R[n].c = best; R[n].stab = stab; R[n].cnt = 1; R[n].typ = t; n++;
  }
  qsort(R, n, sizeof(rec), cmpr);
  long orb = 0;
  for (long i = 0; i < n; ) { long j = i; while (j < n && R[j].c == R[i].c) j++; printf("%llu %d %ld %c\n", (unsigned long long)R[i].c, R[i].stab, j - i, R[i].typ); orb++; i = j; }
  fprintf(stderr, "sets %ld orbits %ld\n", n, orb);
  return 0;
}
