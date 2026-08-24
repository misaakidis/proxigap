/* ROUND 475: the width-2 condition as an IDEAL/NORM law.
 * Claim: (eps_1)(W_{rho-1}) = sigma_{-1}((eps_1))(W_rho) as ideals, hence N(W_{rho-1}) = N(W_rho);
 * and since W is self-inversive, N(e_i) = N(e_{p-i}), so the condition is FREE exactly at the
 * self-conjugate index 2*rho = p + t - 1 and a genuine norm coincidence elsewhere.
 * n = 32, t = 2: p = 5 full cells, U = 4 points in 4 distinct free cells.
 * Direct (P,U) enumeration in Z[x]/(x^16+1); must reproduce R474's counts.
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <complex.h>

#define N 32
#define H 16          /* Z[zeta_32] = Z[x]/(x^16+1) */
#define P 5           /* full cells */
#define M 14

static int32_t Wc[P+1][H];        /* W_i as elements of Z[zeta_32], i = 0..P */
static int cells[P], freec[16], nfree;

/* multiply elt by x^s in Z[x]/(x^16+1), accumulate into out with sign sg */
static inline void acc_shift(int32_t *out, const int32_t *a, int s, int sg) {
    for (int k = 0; k < H; k++) {
        if (!a[k]) continue;
        int i = k + s, t = sg;
        while (i >= H) { i -= H; t = -t; }
        out[i] += t * a[k];
    }
}

static double norm16(const int32_t *a) {   /* |N_{Q(zeta_32)/Q}(a)| , a in Z[x]/(x^16+1) */
    double lg = 0;
    for (int k = 1; k < 32; k += 2) {
        double complex z = 0, w = cexp(2i * M_PI * k / 32.0), pw = 1;
        for (int e = 0; e < H; e++) { z += a[e] * pw; pw *= w; }
        lg += log(cabs(z) + 1e-300);
    }
    return exp(lg);
}

int main(void) {
    long long cnt3 = 0, cnt7 = 0, unit_ok = 0, unit_bad = 0;
    long long nP_unit = 0, nP_tot = 0;
    /* iterate over 5-subsets P of Z/16 (the full cells) */
    for (int mask = 0; mask < (1 << 16); mask++) {
        if (__builtin_popcount(mask) != P) continue;
        nP_tot++;
        int np = 0; nfree = 0;
        for (int c = 0; c < 16; c++) { if (mask >> c & 1) cells[np++] = c; else freec[nfree++] = c; }
        /* W(y) = prod (y - zeta_16^c);  coefficients W_i, embed zeta_16 = x^2 */
        memset(Wc, 0, sizeof Wc);
        Wc[0][0] = 1;                       /* running: W_i after adding some roots */
        int deg = 0;
        for (int i = 0; i < P; i++) {
            int s = 2 * cells[i];           /* zeta_16^c = x^{2c} */
            for (int d = deg + 1; d >= 1; d--) {
                /* newW_{d} = W_{d-1} - root * W_d  ... build monic ascending */
                for (int k = 0; k < H; k++) Wc[d][k] = Wc[d][k];
            }
            /* do it properly: W <- W * (y - r) */
            static int32_t tmp[P+1][H];
            memset(tmp, 0, sizeof tmp);
            for (int d = 0; d <= deg; d++) {
                for (int k = 0; k < H; k++) tmp[d+1][k] += Wc[d][k];      /* y * W_d */
                acc_shift(tmp[d], Wc[d], s, -1);                          /* -r * W_d */
            }
            memcpy(Wc, tmp, sizeof Wc);
            deg++;
        }
        /* norm test: is e_1 a unit?  W_{P-1} = -e_1 */
        double nn = norm16(Wc[P-1]);
        int isunit = (fabs(nn - 1.0) < 1e-6);
        if (isunit) nP_unit++;
        /* enumerate U: 4 distinct free cells, 2 point choices each */
        for (int a = 0; a < nfree; a++)
        for (int b = a+1; b < nfree; b++)
        for (int c = b+1; c < nfree; c++)
        for (int d = c+1; d < nfree; d++)
        for (int sgm = 0; sgm < 16; sgm++) {
            int u[4] = { freec[a] + 16*(sgm&1), freec[b] + 16*((sgm>>1)&1),
                         freec[c] + 16*((sgm>>2)&1), freec[d] + 16*((sgm>>3)&1) };
            int32_t e1[H], e3[H];
            memset(e1,0,sizeof e1); memset(e3,0,sizeof e3);
            int32_t one[H]; memset(one,0,sizeof one); one[0]=1;
            for (int i = 0; i < 4; i++) acc_shift(e1, one, u[i], 1);
            for (int i = 0; i < 4; i++) {          /* e3 = sum over triples */
                int s = 0;
                for (int q = 0; q < 4; q++) if (q != i) s += u[q];
                acc_shift(e3, one, s % 32, 1);
            }
            /* j = 3 -> rho = 5 ; j = 7 -> rho = 3 */
            for (int which = 0; which < 2; which++) {
                int rho = which ? 3 : 5;
                if (rho > P || rho < 1) continue;
                int32_t acc[H]; memset(acc, 0, sizeof acc);
                /* eps1 * W_{rho-1} + eps3 * W_rho */
                for (int k = 0; k < H; k++) if (e1[k]) acc_shift(acc, Wc[rho-1], k, e1[k]);
                for (int k = 0; k < H; k++) if (e3[k]) acc_shift(acc, Wc[rho], k, e3[k]);
                int z = 0; for (int k = 0; k < H; k++) z |= acc[k];
                if (!z) {
                    if (which) cnt7++;
                    else { cnt3++; if (isunit) unit_ok++; else unit_bad++; }
                }
            }
        }
    }
    printf("5-subsets of mu_16: %lld total, %lld with e_1 a UNIT (%.2f%%)\n",
           nP_tot, nP_unit, 100.0*nP_unit/nP_tot);
    printf("j = 3 (rho=5): solutions = %lld   (R474 measured 6528)\n", cnt3);
    printf("j = 7 (rho=3): solutions = %lld   (R474 measured 299648)\n", cnt7);
    printf("j = 3 solutions with N(e_1) = 1 : %lld   with N(e_1) != 1 : %lld\n", unit_ok, unit_bad);
    printf("\n%s\n", (unit_bad == 0) ? "NORM LAW HOLDS at j=3: every solution has e_1 a unit"
                                     : "*** NORM LAW FALSIFIED ***");
    return 0;
}
