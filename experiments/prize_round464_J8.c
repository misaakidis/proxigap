/* ROUND 464: J_8(32,15) = #{ e_8(P) : P subset mu_32, |P| = 15 } exactly in Z[x]/(x^16+1).
 * The 4th link of the root-side telescope (J_1(4,1)=4, J_2(8,3)=20, J_4(16,7)=2004, ?).
 * C(32,15) = 565,722,720 leaves; e_0..e_8 maintained incrementally; distinct values counted
 * by open-addressing hash set (polynomial hash + splitmix64 finalizer, validated in R455).
 * Build: gcc -O3 -march=native -o pr464 prize_round464_J8.c
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>

#define N 32
#define H 16
#define M 15
#define TOP 8

static int src[N][H], sgn[N][H];
static int32_t e[TOP+1][H];
static uint64_t *tab; static uint64_t mask; static long long nkeys, cap;
static long long leaves = 0;

static uint64_t hashvec(const int32_t *v){
    uint64_t x = 0;
    for (int i = 0; i < H; i++)
        x = x*0x9E3779B97F4A7C15ULL + (uint64_t)(int64_t)v[i] + 0x165667B19E3779F9ULL;
    x = (x ^ (x >> 30)) * 0xBF58476D1CE4E5B9ULL;
    x = (x ^ (x >> 27)) * 0x94D049BB133111EBULL;
    return x ^ (x >> 31);
}
static void grow(void);
static inline void insert(uint64_t k){
    if (!k) k = 1;                       /* 0 reserved for empty */
    uint64_t i = k & mask;
    while (tab[i]) { if (tab[i] == k) return; i = (i + 1) & mask; }
    tab[i] = k; nkeys++;
    if (nkeys * 10 > cap * 6) grow();
}
static void grow(void){
    long long oc = cap; uint64_t *ot = tab;
    cap *= 2; mask = (uint64_t)cap - 1;
    tab = calloc(cap, sizeof(uint64_t));
    if (!tab) { fprintf(stderr, "OOM at cap=%lld\n", cap); exit(1); }
    nkeys = 0;
    for (long long i = 0; i < oc; i++) if (ot[i]) {
        uint64_t k = ot[i], j = k & mask;
        while (tab[j]) j = (j + 1) & mask;
        tab[j] = k; nkeys++;
    }
    free(ot);
    fprintf(stderr, "  [grew table to %lld slots, %lld keys, %lld leaves]\n", cap, nkeys, leaves);
}
static void dfs(int pos, int chosen){
    if (chosen == M) { leaves++; insert(hashvec(e[TOP])); return; }
    if (N - pos < M - chosen) return;
    dfs(pos + 1, chosen);
    int d = chosen + 1, top = d < TOP ? d : TOP;
    const int *s = src[pos], *g = sgn[pos];
    for (int i = top; i >= 1; i--) for (int k = 0; k < H; k++) e[i][k] += g[k]*e[i-1][s[k]];
    dfs(pos + 1, d);
    for (int i = 1; i <= top; i++) for (int k = 0; k < H; k++) e[i][k] -= g[k]*e[i-1][s[k]];
}
int main(void){
    for (int c = 0; c < N; c++) for (int k = 0; k < H; k++){
        int j = ((k - c) % N + N) % N;
        if (j < H) { src[c][k] = j;     sgn[c][k] = 1; }
        else       { src[c][k] = j - H; sgn[c][k] = -1; }
    }
    memset(e, 0, sizeof e); e[0][0] = 1;
    cap = 1LL << 24; mask = (uint64_t)cap - 1; tab = calloc(cap, sizeof(uint64_t));
    dfs(0, 0);
    printf("leaves = %lld  (C(32,15) = 565722720)\n", leaves);
    printf("J_8(32,15) = %lld\n", nkeys);
    return 0;
}
