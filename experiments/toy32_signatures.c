/* Toy prize at N = 32 (notes/TOY32_PRIZE_20261021.md): characteristic-0 count of the rung-2 attack line u = x^31 + x^17, w = x^16.
 * Bad sets: 14-subsets T of mu_32 with product -1 (exponent sum = 16 mod 32); challenge = e_1(T). In Z[zeta_32] (basis zeta^0..zeta^15)
 * e_1(T) = sum c_i zeta^i with c_i = [i in T] - [i+16 in T]; antipodal pairs cancel, so distinct challenges = distinct signatures c that
 * are completable: |supp c| = w even <= 14 and some (14-w)/2 antipodal pairs on the zero positions bring the product to -1.
 * Also counts the bad sets, and the distinct sums at p = 5440012289 under each of the 16 embeddings (minimum printed).
 * Usage: ./toy32_signatures   (about 1 minute)
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
static int cmpu(const void *a, const void *b) { uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b; return x < y ? -1 : x > y; }
static uint16_t reach[1 << 16][9];   /* reach[Z][k]: bitmask of sums mod 16 of k-subsets of Z */
static uint64_t nsub[1 << 16][9][16]; /* number of k-subsets of Z with each sum mod 16 */
int main(void) {
    for (int Z = 0; Z < (1 << 16); Z++) {
        if (!Z) { reach[0][0] = 1; nsub[0][0][0] = 1; continue; }
        int b = __builtin_ctz(Z), Y = Z & (Z - 1);
        for (int k = 0; k <= 8; k++) {
            uint16_t r = reach[Y][k];
            if (k) { uint16_t q = reach[Y][k - 1]; r |= (uint16_t)(((q << b) | (q >> (16 - b))) & 0xFFFF); }
            reach[Z][k] = r;
            for (int s = 0; s < 16; s++) {
                nsub[Z][k][s] = nsub[Y][k][s] + (k ? nsub[Y][k - 1][(s - b + 16) % 16] : 0);
            }
        }
    }
    uint64_t sigs = 0, sets = 0;
    int c[16];
    static uint32_t realizable[6000000];
    for (uint32_t code = 0; code < 43046721u; code++) {   /* 3^16 */
        uint32_t v = code; int w = 0, s = 0, Z = 0;
        for (int i = 0; i < 16; i++) { c[i] = v % 3; v /= 3; if (c[i] == 1) { w++; s += i; } else if (c[i] == 2) { w++; s += i + 16; } else Z |= 1 << i; }
        if (w % 2 || w > 14) continue;
        int k = (14 - w) / 2;
        /* need sum over pairs of (2a + 16) = 16 - s (mod 32), i.e. 2*sum a = 16 - s - 16k (mod 32) */
        int rhs = ((16 - s - 16 * k) % 32 + 32) % 32;
        if (rhs % 2) continue;
        int tgt = (rhs / 2) % 16;   /* sum a = tgt (mod 16) */
        if (reach[Z][k] >> tgt & 1) { realizable[sigs++] = code; sets += nsub[Z][k][tgt]; }
    }
    printf("rung-2 attack line on mu_32: bad sets %llu, distinct challenges (char 0) %llu\n", (unsigned long long)sets, (unsigned long long)sigs);
    /* at p = 5440012289: the bad sets are the same; count distinct sums under each of the 16 embeddings zeta -> g^j (j odd) */
    const uint64_t P = 5440012289ULL;
    uint64_t g = 0;
    for (uint64_t h = 2;; h++) {
        uint64_t b = h, e = (P - 1) / 32, r = 1;
        while (e) { if (e & 1) r = (unsigned __int128)r * b % P; b = (unsigned __int128)b * b % P; e >>= 1; }
        uint64_t q = r; for (int i = 0; i < 4; i++) q = (unsigned __int128)q * q % P;   /* r^16 */
        if (q != 1) { g = r; break; }
    }
    uint64_t *val = malloc(sigs * sizeof(uint64_t)), minlam = sigs;
    for (int j = 1; j < 32; j += 2) {
        uint64_t z[16], zj = 1, gj = 1;
        for (int i = 0; i < j; i++) gj = (unsigned __int128)gj * g % P;
        for (int i = 0; i < 16; i++) { z[i] = zj; zj = (unsigned __int128)zj * gj % P; }
        for (uint64_t n = 0; n < sigs; n++) {
            uint32_t v = realizable[n]; uint64_t acc = 0;
            for (int i = 0; i < 16; i++) { int d = v % 3; v /= 3; if (d == 1) acc = (acc + z[i]) % P; else if (d == 2) acc = (acc + P - z[i]) % P; }
            val[n] = acc;
        }
        qsort(val, sigs, sizeof(uint64_t), cmpu);
        uint64_t lam = 0; for (uint64_t n = 0; n < sigs; n++) if (!n || val[n] != val[n - 1]) lam++;
        if (lam < minlam) minlam = lam;
    }
    printf("at p = %llu, over the 16 embeddings: minimum number of distinct challenges %llu\n", (unsigned long long)P, (unsigned long long)minlam);
    return 0;
}
