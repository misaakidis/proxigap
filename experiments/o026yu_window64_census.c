/* o026yu census (round note section 237): N = 64, t = 30, window e_15, four singles S, 13 pairs over U subset mu_32.
   Run 2026-11-14 (about 20 min, count-only output): see the harness experiments/o026yu_window64_four_singles.py.
   Usage: ./o026yu_window64_census P G  with P = 2305843009213692737, G = 472627668455216993 (order 64 mod P). */
/* N = 64, t = 30, 4 singles S + 13 pairs over U subset mu_32. Odd codimension-three windows (e_15, e_j, e_{30-j}),
   j = 2m+1, m = 1..6. With R_S = e_1(S) + e_3(S) w, e_{2k+1}(T) = e_1(S) q_k + e_3(S) q_{k-1}, q_k = (-1)^k e_k(U).
   Window zero (q_6 != 0) <=> D_m(U) = q_7 q_{m-1} - q_m q_6 = 0 and e_3(S)/e_1(S) = -q_7/q_6, S classes disjoint from U.
   Prints counts and up to 40 sample matches per m ("S m Umask Sindex"); mod p, exact check done separately. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
typedef uint64_t u64;
static u64 P, G;
static u64 mulm(u64 a, u64 b) { return (u64)((u128)a * b % P); }
static u64 addm(u64 a, u64 b) { u64 c = a + b; return c >= P ? c - P : c; }
static u64 subm(u64 a, u64 b) { return a >= b ? a - b : a + P - b; }
static u64 powm(u64 a, u64 e) { u64 r = 1; while (e) { if (e & 1) r = mulm(r, a); a = mulm(a, a); e >>= 1; } return r; }
static u64 invm(u64 a) { return powm(a, P - 2); }
static u64 gp[64];
typedef struct { u64 key; int idx; uint32_t cls; int onepar; } KS;
static KS *keys; static int nkeys = 0;
static int cmpk(const void *a, const void *b) { u64 x = ((KS *)a)->key, y = ((KS *)b)->key; return x < y ? -1 : x > y; }
static long long nU[7][2], nMatch[7][2][2], nSample[7], dgap[2] = {0, 0}, leaves = 0;
static u64 E[14][8];
static void dfs(int start, int depth, uint32_t mask) {
    if (depth == 13) {
        leaves++;
        u64 q[8];
        for (int k = 0; k < 8; k++) q[k] = (k & 1) ? (E[13][k] ? P - E[13][k] : 0) : E[13][k];
        int pf = ((mask & (mask >> 16)) & 0xFFFFu) == 0;   /* U pair-free at level 32 */
        if (q[6] == 0) { if (q[7] == 0) dgap[pf]++; return; }
        int any = 0, hit[7] = {0};
        for (int m = 1; m <= 6; m++) {
            u64 Dm = subm(mulm(q[7], q[m - 1]), mulm(q[m], q[6]));
            if (Dm == 0) { hit[m] = 1; any = 1; nU[m][pf]++; }
        }
        if (!any) return;
        u64 key = mulm(P - q[7], invm(q[6]));
        int lo = 0, hi = nkeys;
        while (lo < hi) { int mid = (lo + hi) / 2; if (keys[mid].key < key) lo = mid + 1; else hi = mid; }
        for (int k = lo; k < nkeys && keys[k].key == key; k++) {
            if (keys[k].cls & mask) continue;                 /* singles' classes must avoid the pairs */
            for (int m = 1; m <= 6; m++) if (hit[m]) {
                nMatch[m][pf][keys[k].onepar]++;
                if (nSample[m] < 40) { printf("S %d %u %d %d\n", m, mask, keys[k].idx, pf); nSample[m]++; }
            }
        }
        return;
    }
    for (int u = start; u <= 32 - (13 - depth); u++) {
        u64 h = gp[(2 * u) % 64];
        u64 *src = E[depth], *dst = E[depth + 1];
        dst[0] = 1;
        for (int k = 1; k <= 7; k++) dst[k] = addm(src[k], mulm(h, src[k - 1]));
        dfs(u + 1, depth + 1, mask | (1u << u));
    }
}
int main(int argc, char **argv) {
    P = strtoull(argv[1], 0, 10); G = strtoull(argv[2], 0, 10);
    gp[0] = 1; for (int i = 1; i < 64; i++) gp[i] = mulm(gp[i - 1], G);
    keys = malloc(sizeof(KS) * 600000);
    int idx = 0;
    for (int c1 = 0; c1 < 32; c1++) for (int c2 = c1 + 1; c2 < 32; c2++) for (int c3 = c2 + 1; c3 < 32; c3++) for (int c4 = c3 + 1; c4 < 32; c4++)
        for (int sg = 0; sg < 16; sg++, idx++) {
            int s[4] = {c1 + 32 * (sg & 1), c2 + 32 * ((sg >> 1) & 1), c3 + 32 * ((sg >> 2) & 1), c4 + 32 * ((sg >> 3) & 1)};
            u64 e1 = 0, e3 = 0;
            for (int a = 0; a < 4; a++) e1 = addm(e1, gp[s[a]]);
            for (int a = 0; a < 4; a++) for (int b = a + 1; b < 4; b++) for (int c = b + 1; c < 4; c++) e3 = addm(e3, gp[(s[a] + s[b] + s[c]) % 64]);
            if (e1 == 0) continue;
            keys[nkeys].key = mulm(e3, invm(e1)); keys[nkeys].idx = idx;
            keys[nkeys].cls = (1u << c1) | (1u << c2) | (1u << c3) | (1u << c4);
            keys[nkeys].onepar = ((s[0] ^ s[1]) & 1) == 0 && ((s[0] ^ s[2]) & 1) == 0 && ((s[0] ^ s[3]) & 1) == 0;
            nkeys++;
        }
    qsort(keys, nkeys, sizeof(KS), cmpk);
    memset(E, 0, sizeof(E)); E[0][0] = 1;
    dfs(0, 0, 0);
    printf("# S keys %d, U leaves %lld, double-gap U: pair-free %lld, with pairs %lld\n", nkeys, leaves, dgap[1], dgap[0]);
    for (int m = 1; m <= 6; m++)
        printf("# window (e_15, e_%d, e_%d): D_m = 0 U pair-free %lld / with pairs %lld; matches pair-free U: one-parity S %lld mixed S %lld; U with pairs: one-parity S %lld mixed S %lld\n",
               2 * m + 1, 29 - 2 * m, nU[m][1], nU[m][0], nMatch[m][1][1], nMatch[m][1][0], nMatch[m][0][1], nMatch[m][0][0]);
    return 0;
}
