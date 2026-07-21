#!/usr/bin/env python3
"""
Growth rate of the characteristic-zero max fibre Lambda_0 in the interior band -- EXACT, no enumeration.

Classification (char0_general_mw.md, Thm 1): for n = 2^v and d_0 = least power of 2 EXCEEDING w,
char-0 collisions are exactly mu_{d_0}-coset exchanges, and
    Lambda_0(M) = C(A+B, A),   A = #full mu_{d_0}-cosets in M,  B = #full mu_{d_0}-cosets in M^c.
Maximised over M (one split coset when d_0 nmid m; otherwise fully divisible):
    Lambda_0^max(n,m,w) = max over valid packings of C(A+B, A),   A+B <= n/d_0.
Fully-divisible case (d_0 | m): Lambda_0^max = C(n/d_0, m/d_0).

Validated against exact enumeration: n=16 m=11 w=3 -> 3; n=32 m=10 w=2 -> 21; n=32 m=11 w=3 -> 21.

Parameters.  rate rho = k/n, agreement m = k+w, gap gamma = 1 - delta - rho = w/n.
Key scaling: d_0 in (w, 2w] so n/d_0 in [1/(2gamma), 1/gamma); with fraction rho of cosets chosen,
    Lambda_0^max ~ C(1/gamma, rho/gamma) = 2^{(1/gamma) H(rho) (1+o(1))},   H = binary entropy.
So Lambda_0 ~ n^{H(rho)/(c)} when gamma = c/log2(n)  (POLY, degree H(rho)/c),
   and O(1) (<= 2^{1/gamma}) when gamma is a fixed constant.
"""
import sys, math
from math import comb, log2


def d0(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def lam0_max(n, m, w):
    """Exact max of C(A+B,A) over valid mu_{d_0}-coset packings of an m-subset of mu_n."""
    if w <= 0:
        return 1
    d = d0(w)
    if n % d:
        return None                       # d_0 must divide n = 2^v (always true for n=2^v, w<n)
    ncos = n // d
    best = 1
    for A in range(0, ncos + 1):
        rem = m - A*d
        if rem < 0:
            break
        split = 0 if rem == 0 else 1
        B = ncos - A - split
        if B < 0:
            continue
        if B*d + (d - rem if split else 0) == n - m:
            best = max(best, comb(A + B, A))
    return best



from math import lgamma
def log2C(a, b):
    if b < 0 or b > a: return -1e18
    return (lgamma(a+1)-lgamma(b+1)-lgamma(a-b+1))/math.log(2)


def log2_lam0_max(n, m, w):
    """log2 of the exact max C(A+B,A) over packings, via lgamma (for large n)."""
    if w <= 0: return 0.0
    d = d0(w)
    if n % d: return None
    ncos = n // d
    best = 0.0
    for A in range(0, ncos + 1):
        rem = m - A*d
        if rem < 0: break
        split = 0 if rem == 0 else 1
        B = ncos - A - split
        if B < 0: continue
        if B*d + (d - rem if split else 0) == n - m:
            best = max(best, log2C(A + B, A))
    return best


def band_ms(v, rho):
    """interior-band agreements m: Johnson (m < n sqrt(rho)) down to just above capacity (m>k)."""
    n = 1 << v
    k = int(round(rho*n))
    lo = k + 1
    hi = math.floor(n*math.sqrt(rho))
    return n, k, list(range(lo, hi + 1))


def main():
    print("="*100)
    print("Lambda_0^max = C(A+B,A)  EXACT across the interior band  (validated vs enumeration)")
    print("="*100)

    # (1) fixed-rate tables; report log2(Lambda_0)/log2(n) = the polynomial DEGREE
    for rho in (0.25, 0.5):
        print(f"\n[rho = {rho}]  interior band m in (k, n*sqrt(rho));  entry = log2(Lambda_0^max)/log2(n) (= poly degree)")
        vs = list(range(6, 25, 2))
        # choose gaps gamma = w/n at a few fixed values AND the boundary gamma=c/log2 n
        header = "  gap gamma\\v " + "".join(f"{v:>7}" for v in vs)
        print(header)
        for gamma in (0.25, 0.125, 0.0625):
            row = []
            for v in vs:
                n = 1 << v
                w = max(1, int(round(gamma*n)))
                m = int(round(rho*n)) + w
                l2 = log2_lam0_max(n, m, w)
                row.append((l2/log2(n)) if (l2 and l2 > 0) else 0.0)
            print(f"  gamma={gamma:<6}" + "".join(f"{x:>7.3f}" for x in row))
        # boundary gap gamma = c / log2(n)
        for c in (1.0, 0.5):
            row = []
            for v in vs:
                n = 1 << v
                gamma = c/log2(n)
                w = max(1, int(round(gamma*n)))
                m = int(round(rho*n)) + w
                l2 = log2_lam0_max(n, m, w)
                row.append((l2/log2(n)) if (l2 and l2 > 0) else 0.0)
            print(f"  c/log2n c={c:<3}" + "".join(f"{x:>7.3f}" for x in row))
        print(f"    prediction: fixed gamma -> degree ->0 (O(1)); gamma=c/log2 n -> degree -> H(rho)/c "
              f"[H({rho})={-rho*log2(rho)-(1-rho)*log2(1-rho):.3f}]")

    # (2) the poly/superpoly threshold: sweep gamma, find where log2(Lambda_0)/log2(n) stops being bounded
    print("\n" + "="*100)
    print("(2) POLY vs SUPER-POLY THRESHOLD at rho=1/2:  degree = log2(Lambda_0)/log2(n) as gamma shrinks")
    print("="*100)
    print(f"  {'gamma form':>16} " + "".join(f"v={v:>2}   " for v in (10, 14, 18, 22)))
    for label, gf in [("1/8 (const)", lambda n: 0.125),
                      ("1/log2 n", lambda n: 1.0/log2(n)),
                      ("1/(log2 n)^1.5", lambda n: 1.0/log2(n)**1.5),
                      ("1/(log2 n)^2", lambda n: 1.0/log2(n)**2),
                      ("2/n^0.5", lambda n: 2.0/n**0.5)]:
        row = []
        for v in (10, 14, 18, 22):
            n = 1 << v
            gamma = gf(n)
            w = max(1, int(round(gamma*n)))
            m = n//2 + w
            l2 = log2_lam0_max(n, m, w)
            deg = (l2/log2(n)) if (l2 and l2 > 0) else 0.0
            row.append(deg)
        print(f"  {label:>16} " + "".join(f"{x:>7.3f}" for x in row))
    print("  READ: a COLUMN-constant degree => poly(n) of that degree; a GROWING degree => super-poly.")

    # (3) reconcile with KKH: at gap eta, Lambda_0 ~ 2^{c(rho)/eta}; check the exponent
    print("\n" + "="*100)
    print("(3) KKH RECONCILIATION at rho=1/2:  KKH predict list = 2^{Omega(1/eta)} at gap eta.")
    print("    Compare log2(Lambda_0) to 1/eta  (ratio -> H(rho) if Lambda_0 saturates KKH).")
    print("="*100)
    n = 1 << 22
    print(f"  n=2^22; {'eta=w/n':>10} {'w':>7} {'1/eta':>8} {'log2(Lambda_0)':>15} {'ratio log2L*eta':>16}")
    for w in (4, 8, 16, 32, 64, 128, 256, 512):
        eta = w/n
        m = n//2 + w
        l2 = log2_lam0_max(n, m, w) or 0.0
        print(f"  {'':>10} {eta:>10.2e} {w:>7} {1/eta:>8.0f} {l2:>15.1f} {l2*eta:>16.4f}")
    print(f"    H(1/2) = 1.000 ; KKH exponent match iff ratio -> a positive constant (~H(rho)).")


if __name__ == "__main__":
    main()
