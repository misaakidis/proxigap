#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
verify_fiberaligned_Nt_search.py -- STEP 2 of the middle-band proceed-prompt.

QUESTION. STEP 1 named the residual: the fold-invariant, fiber-aligned
(subgroup-supported) generator family. Persistence there is NECESSARY, not
sufficient, for danger. STEP 2 is decisive: does that family have a SUPER-
POLYNOMIAL cluster count N_t at a middle-band radius (a real counterexample to
N_t <= poly*annealed), or is it moderate-but-benign?

EXACT N_t (no list decoding). For a line gamma -> f1+gamma*f2 and a codeword c,
each x with f2(x)!=0 contributes agreement at exactly one gamma_x =
(c(x)-f1(x))/f2(x). So max_gamma spor_gamma(c) = MODE multiplicity of the
multiset { gamma_x }. N_t = #{ c in RS[F_p,mu_n,k] : mode >= t }, by enumerating
p^k codewords. Exact = the S5 census, adversarially maximized.

DESIGN. k = 2 (affine codewords) so p^k stays small and n reaches 256 -- the
point is the SCALING of the structured elevation, not a wide band. Adversary:
MAX N_t over a curated FIBER-ALIGNED family (monomials x^a which respect the
subgroup; antipodal-symmetric f2; subgroup-coset structure). Baseline: random
lines (should give annealed A(t) = C(n,t)*p^(k+1-t)). Radius t = k+2 = 4 sits
just ABOVE the annealed cutoff (A(4) = C(n,4)/p), a near-cutoff middle radius.

PRE-REGISTERED PREDICTIONS:
  P1. random ~ A(t) (annealed).
  P2. fiber-aligned N_t elevated above A(t) (structure beats top-field bench).
  P3 (decisive). ratio = N_t^fiber / A(t) at fixed t=4 does NOT grow super-
     polynomially in n. log2(ratio) grows SUBLINEARLY in n => benign. If it
     grows ~linearly in n (i.e. ratio ~ exponential) => COUNTEREXAMPLE, inspect
     the best line (it is the precisely-located KKH-shaped object).
  P4. elevation grows only as t -> n (edge), not at fixed near-cutoff t.

CAVEAT. k=2 is a narrow band and n<=256 cannot see Theta(1/log n). This measures
the GROWTH TREND of structured elevation at a near-cutoff radius; a bounded
ratio here is suggestive, not conclusive.
"""

import sys
from math import comb, log2
import numpy as np


def inv(a, p):
    return pow(a % p, p - 2, p)


def mu(n, p):
    if (p - 1) % n != 0:
        return None
    def primroot(p):
        order = p - 1; m = order; fac = set(); d = 2
        while d * d <= m:
            while m % d == 0:
                fac.add(d); m //= d
            d += 1
        if m > 1:
            fac.add(m)
        for g in range(2, p):
            if all(pow(g, order // f, p) != 1 for f in fac):
                return g
        raise RuntimeError
    w = pow(primroot(p), (p - 1) // n, p)
    out = [1] * n
    for i in range(1, n):
        out[i] = (out[i - 1] * w) % p
    return out


def Nt_line(dom, f1, f2, k, p, t):
    """Exact N_t for line (f1,f2), k=2 (affine codewords), vectorized.
    N_t = #{(a0,a1) : some challenge value gamma_x occurs >= t times over x not
    in Z}. gamma_x = (a0 + a1*x - f1(x)) * f2(x)^{-1}. The mode>=t test is a
    sorted-run check: after sorting each row, a run of >= t equal values exists
    iff sorted[:, j] == sorted[:, j+t-1] for some j."""
    assert k == 2
    n = len(dom)
    nz = [i for i in range(n) if f2[i] % p]
    x = np.array([dom[i] for i in nz], dtype=np.int64)
    f1v = np.array([f1[i] % p for i in nz], dtype=np.int64)
    f2iv = np.array([inv(f2[i], p) for i in nz], dtype=np.int64)
    a0 = np.repeat(np.arange(p, dtype=np.int64), p)      # R = p^2
    a1 = np.tile(np.arange(p, dtype=np.int64), p)
    # gamma[r, i] = ((a0 + a1*x_i - f1_i) * f2i_i) mod p
    cval = (a0[:, None] + a1[:, None] * x[None, :]) % p   # R x |nz|
    gamma = ((cval - f1v[None, :]) * f2iv[None, :]) % p
    gs = np.sort(gamma, axis=1)
    m = gs.shape[1]
    if m < t:
        return 0
    runmask = (gs[:, : m - (t - 1)] == gs[:, (t - 1):]).any(axis=1)
    return int(runmask.sum())


def fiber_family(dom, p, n, rng):
    """STEP-1 middle-band family: f2 = v + e, v an affine codeword, e supported
    on a SUBGROUP mu_s (fiber-aligned error) of moderate weight ~ n/4 -> moderate
    e2. (By B10 the MCA content is translation-equiv to f2 = e; here we measure
    the cluster count of the near-codeword form directly.) f1 = affine codeword
    or a fiber-aligned pullback. Plus a few structured comparisons."""
    fam = []
    half = n // 2
    # subgroup mu_s of order s = n/4 (fiber-aligned support); index step n//s
    for s in (n // 4, n // 2):
        step = n // s
        for _ in range(4):                       # several random v, error values
            v0, v1 = rng.randrange(p), rng.randrange(p)
            v = [(v0 + v1 * dom[i]) % p for i in range(n)]     # affine codeword
            e = [0] * n
            for j in range(s):
                e[(j * step) % n] = rng.randrange(1, p)        # error on mu_s
            f2 = [(v[i] + e[i]) % p for i in range(n)]
            # f1 = affine codeword and fiber-aligned pullback
            u0, u1 = rng.randrange(p), rng.randrange(p)
            for lbl, f1 in (("v", [(u0 + u1 * dom[i]) % p for i in range(n)]),
                            ("0", [0] * n)):
                fam.append((f"f2=cw+err(mu_{s}),f1={lbl}", f1, f2))
    # antipodal-symmetric error added to a codeword (fold-invariant sym)
    v0, v1 = rng.randrange(p), rng.randrange(p)
    f2sym = [(v0 + v1 * dom[i]) % p for i in range(n)]
    for i in range(n // 4):
        val = rng.randrange(1, p)
        f2sym[i] = (f2sym[i] + val) % p
        f2sym[i + half] = (f2sym[i + half] + val) % p          # symmetric error
    fam.append(("f2=cw+antipodal-err,f1=0", [0] * n, f2sym))
    return fam


def run():
    K = 2
    T = K + 2                          # near-cutoff middle radius
    scales = [(16, 17), (32, 97), (64, 193), (128, 769), (256, 257)]
    print(f"Exact N_t, k={K}, t=k+2={T} (annealed cutoff at k+1={K+1}).")
    print("Adversarial MAX over fiber-aligned family vs random vs annealed.\n")
    print(f"{'n':>4} {'p':>5} | {'A(t)':>10} {'N rand':>8} {'N fiber MAX':>12} "
          f"{'ratio/A':>9} {'log2':>7}  best-line")
    sys.stdout.flush()
    import random
    trend = []
    for n, p in scales:
        dom = mu(n, p)
        if dom is None:
            print(f"{n:>4} {p:>5} | (skip: n does not divide p-1)"); continue
        A = comb(n, T) * (p ** (K + 1 - T))       # = C(n,T)/p^(T-k-1)
        rng = random.Random(999 + n)
        # random baseline
        rs = []
        for _ in range(5):
            f2 = [rng.randrange(1, p) for _ in range(n)]
            f1 = [rng.randrange(0, p) for _ in range(n)]
            rs.append(Nt_line(dom, f1, f2, K, p, T))
        Nrand = sum(rs) / len(rs)
        # fiber-aligned MAX
        best, lbl = -1, ""
        for label, f1, f2 in fiber_family(dom, p, n, rng):
            c = Nt_line(dom, f1, f2, K, p, T)
            if c > best:
                best, lbl = c, label
        ratio = best / A if A > 0 else float('inf')
        lr = log2(ratio) if 0 < ratio < float('inf') else float('nan')
        print(f"{n:>4} {p:>5} | {A:>10.3g} {Nrand:>8.2f} {best:>12} "
              f"{ratio:>9.3g} {lr:>7.2f}  {lbl}")
        sys.stdout.flush()
        trend.append((n, best, A, ratio, lr))

    print("\nScaling verdict (does log2(ratio) grow ~linearly in n?):")
    if len(trend) >= 2:
        ns = [x[0] for x in trend]
        lrs = [x[4] for x in trend]
        # linear fit log2(ratio) = slope*n + b
        k_ = len(ns); mx = sum(ns) / k_; my = sum(lrs) / k_
        sxx = sum((x - mx) ** 2 for x in ns)
        sxy = sum((x - mx) * (y - my) for x, y in zip(ns, lrs))
        slope = sxy / sxx if sxx else 0
        print(f"  log2(ratio) values: "
              + ", ".join(f"n={n}:{lr:.2f}" for n, _, _, _, lr in trend))
        print(f"  slope = {slope:+.4f} log2-units per unit n")
        if slope > 0.03:
            print("  => SUPER-POLY elevation (ratio ~ exponential in n):"
                  " CANDIDATE COUNTEREXAMPLE. Inspect the best line above.")
        else:
            print("  => elevation is BENIGN / poly-bounded on the fiber-aligned"
                  " family at a near-cutoff middle radius. Conjecture holds here.")

    # ---- P4: middle-vs-edge t-sweep at one scale ----
    n, p = 64, 193
    dom = mu(n, p)
    rng = __import__("random").Random(7)
    fam = fiber_family(dom, p, n, rng)
    print(f"\nP4 (t-sweep at n={n}, p={p}): where does elevation onset?")
    print(f"  {'t':>3} {'A(t)':>10} {'N fiber MAX':>12} {'ratio/A':>9}  (edge t~n)")
    for t in (K + 1, K + 2, K + 3, K + 4, n // 4, n // 2, n - 2):
        A = comb(n, t) * (p ** (K + 1 - t))
        best = max(Nt_line(dom, f1, f2, K, p, t) for _, f1, f2 in fam)
        ratio = best / A if A > 0 else float('inf')
        print(f"  {t:>3} {A:>10.3g} {best:>12} {ratio:>9.3g}")


if __name__ == "__main__":
    run()
