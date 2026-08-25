/* R512: dump the rung-4 family at n=32, pencil j=5 (conditions e5=e6=e7=0, cert e8) */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define N 32
#define H 16
#define M 12
#define TOP 9
static int32_t e[TOP][H];
static int src[N][H], sgn[N][H];
static uint32_t curmask = 0;
static FILE *out;
static void leaf(void) {
    const int32_t *v1 = e[5], *v2 = e[6], *v3 = e[7];
    int32_t z = 0;
    for (int k = 0; k < H; k++) z |= v1[k] | v2[k] | v3[k];
    if (z) return;
    fwrite(&curmask, 4, 1, out);
    fwrite(e[8], 4, H, out);
}
static void dfs(int pos, int chosen) {
    if (chosen == M) { leaf(); return; }
    if (N - pos < M - chosen) return;
    dfs(pos + 1, chosen);
    int d = chosen + 1, top = d < TOP-1 ? d : TOP-1;
    const int *s = src[pos], *g = sgn[pos];
    for (int i = top; i >= 1; i--)
        for (int k = 0; k < H; k++) e[i][k] += g[k] * e[i-1][s[k]];
    curmask |= (1u << pos);
    dfs(pos + 1, d);
    curmask &= ~(1u << pos);
    for (int i = 1; i <= top; i++)
        for (int k = 0; k < H; k++) e[i][k] -= g[k] * e[i-1][s[k]];
}
int main(void) {
    for (int c = 0; c < N; c++)
        for (int k = 0; k < H; k++) {
            int j = ((k - c) % N + N) % N;
            if (j < H) { src[c][k] = j;     sgn[c][k] = 1;  }
            else       { src[c][k] = j - H; sgn[c][k] = -1; }
        }
    memset(e, 0, sizeof e);
    e[0][0] = 1;
    out = fopen("r512_fam.bin", "wb");
    dfs(0, 0);
    fclose(out);
    return 0;
}
