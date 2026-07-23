#!/usr/bin/env python3
"""fold_radius_check.py -- does the FRI fold act like Jo's shortening as a
'move the radius past Johnson' reduction?  (2026-07-23, Track-A, for
notes/fold_as_shortening.md.)

Jo's shortening (Thm 3.2/3.4): removing t coordinates INCREASES the rate
((K-t)/(n-t) > K/n), bringing a fixed past-Johnson budget WITHIN the shortened
code's Johnson boundary; step size O(1/n) per coordinate (fine control),
t=Theta(h) coords to reach h steps.

The FRI fold mu_n -> mu_{n/2} sends RS_<K -> RS_<K/2, child rate = (K/2)/(n/2)
= K/n = SAME rate (rate-PRESERVING).  So the fold canNOT bring a budget within
Johnson by raising the rate.  What it does instead: by the peel
fold_g(c+e)=fold_g(c)+(e_e+g e_o) the child error is the folded error, weight
<= wt(e); relative child error delta' in [~delta, 2*delta].  So one fold ~DOUBLES
the relative error at FIXED rate (same Johnson boundary delta_J=1-sqrt(rho)).

This script measures the parent->child relative-error map delta -> delta' on
smooth mu_n exactly (exhaustive nearest-codeword), for parents at/near Johnson
and across the covered strip (delta_J, delta_J+gamma_J), gamma_J=sqrt(rho)-rho.
CRUX: does delta' land INSIDE the covered strip (fold = fine reduction, route
plausible) or OVERSHOOT past delta_J+gamma_J and past capacity 1-rho (fold too
coarse; recursion child is saturated => vacuous)?

Reuses the machine-cross-validated open_family_gamma core.  n<=32: exact, small.
Run: python3 experiments/fold_radius_check.py
"""
import sys, os, random
from math import sqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from open_family_gamma import mu_n, nearest_codeword, rand_codeword_fast

def pr(*a, **k): print(*a, **k); sys.stdout.flush()

def fold(fvals, g, n, p, gamma):
    """fold_gamma(f) on child domain [g2^0..g2^{n/2-1}], g2=g^2 (order n/2)."""
    N2 = n // 2; inv2 = pow(2, -1, p)
    child = []
    for s in range(N2):
        y = pow(g, s, p); yneg = pow(g, s + N2, p)   # -y
        fy = fvals[s % n]; fyn = fvals[(s + N2) % n]
        fe = (fy + fyn) * inv2 % p
        fo = ((fy - fyn) * inv2 % p) * pow(y, -1, p) % p
        child.append((fe + gamma * fo) % p)
    return child

def cell(n, k, seed=1):
    rho = k / n
    dJ = 1 - sqrt(rho)                 # Johnson error radius (relative)
    gJ = sqrt(rho) - rho               # covered-strip width (gap-to-capacity coordinate)
    cap = 1 - rho                      # capacity (covering-radius-ish)
    # need mu_n AND mu_{n/2}: prime with n | p-1 (=> n/2 | p-1 too)
    from open_family_gamma import find_prime_1modn
    p = find_prime_1modn(n, 2**16)
    g = None
    from open_family_gamma import primefactors
    for cand in range(2, p):
        h = pow(cand, (p-1)//n, p)
        if pow(h, n, p) == 1 and all(pow(h, n//q, p) != 1 for q in primefactors(n)):
            g = h; break
    dom = [pow(g, i, p) for i in range(n)]
    g2 = pow(g, 2, p)
    N2 = n // 2; k2 = max(1, k // 2)
    dom2 = [pow(g2, s, p) for s in range(N2)]
    rnd = random.Random(seed)
    pr("#"*92)
    pr(f"# CELL n={n} k={k} rho={rho:.3f}  Johnson dJ={dJ:.3f}  strip=(dJ,{dJ+gJ:.3f}) "
       f"width gJ={gJ:.3f}  capacity={cap:.3f}")
    pr(f"#   child: n/2={N2} k/2={k2} child-rho={k2/N2:.3f} child-dJ={1-sqrt(k2/N2):.3f} "
       f"(SAME-ish Johnson: fold PRESERVES rate)")
    pr("#"*92)
    pr(f"  {'target d':>9} {'w=err':>6} | {'parent d':>9} | {'child d2':>9} | "
       f"{'d2/d':>6} | landing")
    # parents at a grid of target relative errors spanning Johnson & the strip & beyond
    targets = [dJ*0.6, dJ, (dJ+gJ*0.5), (dJ+gJ), cap*0.95]
    for td in sorted(set(round(t, 3) for t in targets if 0 < t < 1)):
        w = max(1, min(n-1, round(td * n)))
        # parent = random codeword + weight-w error (=> parent delta ~ td, high-degree)
        cw = rand_codeword_fast(dom, k, p, rnd)
        par = list(cw)
        for x in rnd.sample(range(n), w):
            par[x] = (par[x] + rnd.randrange(1, p)) % p
        _, agr = nearest_codeword(dom, k, p, par, use_obj=(p.bit_length() > 30))
        pdelta = (n - agr) / n
        # fold once (random challenge), measure child distance to RS_<k2 on mu_{n/2}
        child = fold(par, g, n, p, rnd.randrange(p))
        _, cagr = nearest_codeword(dom2, k2, p, child, use_obj=(p.bit_length() > 30))
        cdelta = (N2 - cagr) / N2
        ratio = cdelta / pdelta if pdelta > 0 else 0
        # NB: strip-top = dJ+gJ = 1-rho = capacity = covering radius (refuted/saturated edge).
        if cdelta >= cap - 1.0/N2:
            land = "AT strip-TOP = capacity=cover.radius (REFUTED/saturated)"
        elif cdelta >= dJ:
            land = f"strip interior (jumped {(cdelta-pdelta)/gJ:.1f}x strip-widths)"
        else:
            land = "still within Johnson"
        pr(f"  {td:>9.3f} {w:>6} | {pdelta:>9.3f} | {cdelta:>9.3f} | {ratio:>6.2f} | {land}")
    pr(f"  READ: if a parent at δ≈δ_J={dJ:.3f} folds to child δ' > strip-top {dJ+gJ:.3f} "
       f"(esp. > capacity {cap:.3f}),")
    pr(f"        the fold OVERSHOOTS the covered strip (width {gJ:.3f}) in ONE step "
       f"=> too coarse to be a fine radius-reduction; child bad-count saturates.\n")

if __name__ == "__main__":
    pr("FOLD-AS-SHORTENING radius check: does one fold overshoot the covered strip?\n")
    cell(16, 4)      # rho=1/4
    cell(16, 2)      # rho=1/8
    cell(32, 4)      # rho=1/8, larger n (parent C(32,4)=35960, child C(16,2)=120)
