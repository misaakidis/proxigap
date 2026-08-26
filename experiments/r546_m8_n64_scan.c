/* R546 — exhaustive m = 8 rigidity scan at n = 64.
 *
 * Pair-free 8-subsets of mu_64 = 8 distinct antipode classes (reps v in [0,32))
 * with one sign each: point = eps * zeta^v.  Global sign fixed (eps_0 = +1);
 * e_j(-U) = (-1)^j e_j so zero-detection is unaffected.
 *
 * Tests e_2 (28 terms), e_3 (56), e_4 (70) exactly in Z[zeta_64] = Z[x]/(x^32+1)
 * via biased-byte packed accumulators (bias 0x80, |acc| <= 70, no byte carry).
 * e_1 != 0 by the antichain; e_5..e_7 reduce by the palindrome.
 *
 * Any (j, class-set, eps) with e_j = 0 is printed.
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>

#define H 32
#define N 64
#define M 8

static int v[M];                 /* class reps, increasing, in [0,32) */
static long long hits = 0, sets = 0;

/* term lists: for each subset of size j, reduced index r in [0,32) and sign */
typedef struct { uint8_t r; int8_t s; uint8_t mask; } term_t;
static term_t t2[28], t3[56], t4[70];
static int n2, n3, n4;

static inline void reduce(int sum, uint8_t *r, int8_t *s) {
    int sign = 1;
    while (sum >= H) { sum -= H; sign = -sign; }
    *r = (uint8_t)sum; *s = (int8_t)sign;
}

static uint64_t acc[3][4];             /* packed 32 biased bytes per j */
static const uint64_t BIAS = 0x8080808080808080ULL;

static inline void addterm(int j, int r, int d) {
    /* d = +1 or -1 */
    acc[j][r >> 3] += (uint64_t)( (d > 0) ? 1ULL : (uint64_t)-1LL ) << ((r & 7) * 8);
}

int main(void) {
    /* iterate over class combinations */
    for (v[0] = 0; v[0] < H - 7; v[0]++)
    for (v[1] = v[0]+1; v[1] < H - 6; v[1]++)
    for (v[2] = v[1]+1; v[2] < H - 5; v[2]++)
    for (v[3] = v[2]+1; v[3] < H - 4; v[3]++)
    for (v[4] = v[3]+1; v[4] < H - 3; v[4]++)
    for (v[5] = v[4]+1; v[5] < H - 2; v[5]++)
    for (v[6] = v[5]+1; v[6] < H - 1; v[6]++)
    for (v[7] = v[6]+1; v[7] < H;     v[7]++) {
        sets++;
        /* build term lists */
        n2 = n3 = n4 = 0;
        for (int i = 0; i < M; i++)
            for (int j = i+1; j < M; j++) {
                reduce(v[i]+v[j], &t2[n2].r, &t2[n2].s);
                t2[n2].mask = (uint8_t)((1<<i)|(1<<j)); n2++;
                for (int k = j+1; k < M; k++) {
                    reduce(v[i]+v[j]+v[k], &t3[n3].r, &t3[n3].s);
                    t3[n3].mask = (uint8_t)((1<<i)|(1<<j)|(1<<k)); n3++;
                    for (int l = k+1; l < M; l++) {
                        reduce(v[i]+v[j]+v[k]+v[l], &t4[n4].r, &t4[n4].s);
                        t4[n4].mask = (uint8_t)((1<<i)|(1<<j)|(1<<k)|(1<<l)); n4++;
                    }
                }
            }
        for (int eps = 0; eps < 128; eps++) {   /* sign bits for points 1..7 */
            int sg = eps << 1;                  /* bit i = sign of point i */
            for (int w = 0; w < 4; w++) acc[0][w]=acc[1][w]=acc[2][w]=BIAS;
            for (int i = 0; i < n2; i++) {
                int d = t2[i].s * ((__builtin_parity(sg & t2[i].mask)) ? -1 : 1);
                addterm(0, t2[i].r, d);
            }
            for (int i = 0; i < n3; i++) {
                int d = t3[i].s * ((__builtin_parity(sg & t3[i].mask)) ? -1 : 1);
                addterm(1, t3[i].r, d);
            }
            for (int i = 0; i < n4; i++) {
                int d = t4[i].s * ((__builtin_parity(sg & t4[i].mask)) ? -1 : 1);
                addterm(2, t4[i].r, d);
            }
            for (int j = 0; j < 3; j++) {
                if (acc[j][0]==BIAS && acc[j][1]==BIAS &&
                    acc[j][2]==BIAS && acc[j][3]==BIAS) {
                    hits++;
                    printf("HIT e_%d = 0: classes", j+2);
                    for (int i = 0; i < M; i++) printf(" %d", v[i]);
                    printf(" signs %02x\n", sg);
                }
            }
        }
    }
    printf("done: %lld class-sets, hits %lld\n", sets, hits);
    return 0;
}
