// Bucket counter: reads all (gamma, skelid) 16-byte records of one bucket (several task files), sorts by (gamma, skelid), prints
// records, distinct gamma, histogram of certificates per gamma (up to 64, then "more"), histogram of distinct skeletons per gamma.
// usage: count <file>...   ; output one line: "records distinct | certhist: k:c ... | skelhist: k:c ..."
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; typedef struct { u64 g, s; } rec;
static int cmp(const void *a, const void *b) { const rec *x = a, *y = b; if (x->g != y->g) return x->g < y->g ? -1 : 1; if (x->s != y->s) return x->s < y->s ? -1 : 1; return 0; }
int main(int argc, char **argv) { size_t cap = 0, nr = 0; rec *R = NULL;
  for (int i = 1; i < argc; i++) { FILE *f = fopen(argv[i], "rb"); if (!f) continue; fseek(f, 0, SEEK_END); size_t sz = ftell(f) / 16; fseek(f, 0, SEEK_SET);
    if (nr + sz > cap) { cap = (nr + sz) * 11 / 10 + 1024; R = realloc(R, cap * sizeof(rec)); } nr += fread(R + nr, 16, sz, f); fclose(f); }
  qsort(R, nr, sizeof(rec), cmp);
  u64 ch[66] = {0}, sh[66] = {0}, nd = 0; size_t i = 0;
  while (i < nr) { size_t j = i; u64 ns = 0; while (j < nr && R[j].g == R[i].g) { if (j == i || R[j].s != R[j - 1].s) ns++; j++; }
    u64 m = j - i; ch[m > 64 ? 65 : m]++; sh[ns > 64 ? 65 : ns]++; nd++; i = j; }
  printf("%zu %llu | certhist:", nr, (unsigned long long)nd); for (int k = 1; k < 66; k++) if (ch[k]) printf(" %s%d:%llu", k == 65 ? ">" : "", k == 65 ? 64 : k, (unsigned long long)ch[k]);
  printf(" | skelhist:"); for (int k = 1; k < 66; k++) if (sh[k]) printf(" %s%d:%llu", k == 65 ? ">" : "", k == 65 ? 64 : k, (unsigned long long)sh[k]); printf("\n"); return 0; }
