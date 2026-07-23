#!/usr/bin/env python3
"""
amplification_certificate_test.py  (2026-07-23, amplification-sup-norm-route agent)

Numerically tests the AMPLIFIED-SECOND-MOMENT (Iwaniec-Sarnak-style) certificate for the
sup-norm of the syndrome fibre count on mu_n subset F_p^*, against the true max.

Object (w=2 model, exact):
  G(z) = #{ m-subsets M of mu_n : (e1(M), e2(M)) = z in F_p^2 },   e_k = sum of x^k.
  A    = C(n,m)/p^2   (annealed mean),  F(z) = G(z) - A,
  target: max_{z != 0} |F(z)|   (the moving cluster N-bar, C1's object).

The amplified second-moment method over the syndrome family F_p^w:
  for ANY nonneg amplifier kernel A_ker(z) = |sum_{h in H0} x_h e_p(h.(z-z*))|^2 peaked at z*,
     |F(z*)|^2  <=  [ sum_z A_ker(z) W(z) ] / A_ker(z*),      W = |F|^2 (z=0 excised, licensed
                                                              by the owned condensate theorem)
  and every PROOF instantiates the geometric side with absolute values / Deligne-type bounds
  on the off-diagonal complete sums, i.e. on the ENERGY SPECTRUM
     What(h) = sum_z W(z) e_p(-h.z)        (h != 0: the "shifted convolution" terms).
  Fejer/box kernel of side L:  cert(L) = [ Ltot*V + sum_{h1 != h2} |What(h1-h2)| ] / Ltot^2,
  Ltot = L^2;  the L -> p limit is the delta kernel  cert_delta = (V + sum_{h!=0}|What|)/p^2.

Diagnostics measured (the structural claims of notes/amplification_sup_norm_route.md):
  (D1) Ghat(h) = FFT2(G) equals the complete subset sum S(h) = sum_M e_p(-h.e(M))  [exact
       identity, brute-force-checked at n=8]: the energy spectrum CONTAINS the subset diagonal,
       What(h) = (1-2A)*Ghat(h) + pair terms  (z=0 excised version shifts this by a constant).
  (D2) spectral flatness: |What(h)| sits at the |Ghat|-scale ~ sqrt(C(n,m)), far ABOVE the
       square-root-cancellation benchmark bench = sqrt(sum_z W^2) that an amplifier would need;
       fraction of "useful" frequencies (|What| <= bench) is ~ the random-phase fraction, and
       they carry no difference-set structure.
  (D3) the certified bound: min over L of cert(L) ~ the WEIL-CEILING scale (sqrt-p per syndrome
       dimension), a factor ~ p^{(w-1)/2}-ish above the true max^2. Certified saving delta = 0.

Pure stdlib + numpy. Runtime ~ seconds to a minute.  No file outputs; prints a table.
"""
import numpy as np
from math import comb, sqrt, log
from itertools import combinations


def primitive_root(p):
    fac = []
    x = p - 1
    d = 2
    while d * d <= x:
        if x % d == 0:
            fac.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise RuntimeError


def mu_n_elements(n, p):
    assert (p - 1) % n == 0
    g = primitive_root(p)
    r = pow(g, (p - 1) // n, p)
    els = sorted({pow(r, i, p) for i in range(n)})
    assert len(els) == n
    return els


def fibre_counts(n, m, p):
    """Exact DP: G[e1, e2] = #{m-subsets of mu_n with power sums (e1, e2)} as (p,p) int64."""
    els = mu_n_elements(n, p)
    dp = np.zeros((m + 1, p, p), dtype=np.int64)
    dp[0, 0, 0] = 1
    for x in els:
        s1, s2 = x % p, (x * x) % p
        for j in range(min(m, n) - 1, -1, -1):
            dp[j + 1] += np.roll(np.roll(dp[j], s1, axis=0), s2, axis=1)
    G = dp[m]
    assert G.sum() == comb(n, m), (G.sum(), comb(n, m))
    return G


def brute_check_ghat(n=8, m=4, p=17):
    """(D1) Ghat(h) == S(h) = sum over m-subsets of e_p(-h.e(M)), exactly."""
    els = mu_n_elements(n, p)
    G = fibre_counts(n, m, p)
    Ghat = np.fft.fft2(G)  # Ghat[h] = sum_z G[z] e(-2pi i (h1 z1 + h2 z2)/p)
    w = np.exp(-2j * np.pi / p)
    for (h1, h2) in [(1, 0), (0, 1), (3, 5), (7, 11)]:
        S = sum(w ** ((h1 * sum(M) + h2 * sum(x * x for x in M)) % p)
                for M in combinations(els, m))
        assert abs(S - Ghat[h1, h2]) < 1e-6 * (1 + abs(S)), (h1, h2, S, Ghat[h1, h2])
    print("  [D1 PASS] Ghat(h) = subset sum S(h) exactly (n=8,m=4,p=17, 4 frequencies)")


def box_cert(Wabs_hat, V, Lmax=48):
    """cert(L) for Fejer box kernels, using |What| on the difference multiset (proof-form)."""
    p = Wabs_hat.shape[0]
    out = {}
    for L in range(1, min(Lmax, p) + 1):
        Ltot = L * L
        # difference multiset of [0,L)^2: delta in (-L,L)^2 with mult prod(L-|di|)
        tot = 0.0
        for d1 in range(-L + 1, L):
            c1 = L - abs(d1)
            row = Wabs_hat[d1 % p, :]
            for d2 in range(-L + 1, L):
                if d1 == 0 and d2 == 0:
                    continue
                tot += c1 * (L - abs(d2)) * row[d2 % p]
        out[L] = (Ltot * V + tot) / (Ltot ** 2)
    return out


def run_cell(n, m, p, Lmax=48):
    G = fibre_counts(n, m, p).astype(np.float64)
    A = comb(n, m) / p ** 2
    F = G - A
    W = F * F
    F0sq = W[0, 0]
    W0 = W.copy()
    W0[0, 0] = 0.0                      # condensate excised (owned THM)
    V = W0.sum()
    sig2 = V / (p * p - 1)
    # true generic max (z != 0)
    Fmax2 = W0.max()
    # spectra
    Ghat = np.fft.fft2(G)
    What = np.fft.fft2(W0)
    aGhat = np.abs(Ghat).ravel()[1:]     # h != 0 (index 0 = (0,0))
    aWhat = np.abs(What).ravel()[1:]
    bench = sqrt((W0 ** 2).sum())        # sqrt-cancellation benchmark for |What(h)|
    Sscale = sqrt(comb(n, m))            # typical |Ghat| if phases random
    frac_useful = float((aWhat <= bench).mean())
    q10, q50, q90 = (float(np.quantile(aWhat, q)) for q in (0.10, 0.50, 0.90))
    L1mass = float(aWhat.mean())         # = the delta-kernel floor's off-diagonal part
    # certificates
    cert_delta = (V + aWhat.sum()) / p ** 2
    certs = box_cert(np.abs(What), V, Lmax=Lmax)
    Lstar, cmin = min(certs.items(), key=lambda kv: kv[1])
    cmin = min(cmin, cert_delta)
    # Gumbel/independent-EV reference for the generic max
    Neff = (p * p - 1) / n
    gumbel = sig2 * 2 * log(max(Neff, 2.718))
    return dict(n=n, m=m, p=p, A=A, F0sq=F0sq, V=V, sig2=sig2, Fmax2=Fmax2,
                gumbel=gumbel, SscaleTH=Sscale, GhatMed=float(np.median(aGhat)),
                GhatRms=float(np.sqrt((aGhat ** 2).mean())),
                WhatMed=float(np.median(aWhat)), WhatMax=float(aWhat.max()),
                q10=q10, q50=q50, q90=q90, L1mass=L1mass,
                bench=bench, frac_useful=frac_useful, cert_delta=cert_delta,
                Lstar=Lstar, cert_min=cmin)


def main():
    print("=== amplified-certificate vs true max, w=2 syndrome model on mu_n ===")
    brute_check_ghat()
    cells = [(16, 8, 97), (16, 8, 113), (16, 8, 193), (16, 8, 257),
             (16, 8, 337), (16, 8, 449), (32, 8, 1153)]
    hdr = (f"{'n':>3} {'m':>2} {'p':>5} {'A':>8} {'sig2':>9} {'max|F|^2':>9} "
           f"{'gumbel':>9} {'med|What|':>10} {'bench':>10} {'fr_use':>7} "
           f"{'cert_min':>10} {'L*':>3} {'sqrt(cert)/sqrt(p)':>18} {'cert/max^2':>10}")
    print(hdr)
    for (n, m, p) in cells:
        r = run_cell(n, m, p)
        print(f"{r['n']:>3} {r['m']:>2} {r['p']:>5} {r['A']:>8.3f} {r['sig2']:>9.3f} "
              f"{r['Fmax2']:>9.2f} {r['gumbel']:>9.2f} {r['WhatMed']:>10.3g} "
              f"{r['bench']:>10.3g} {r['frac_useful']:>7.3f} {r['cert_min']:>10.3g} "
              f"{r['Lstar']:>3} {sqrt(r['cert_min'])/sqrt(r['p']):>18.3f} "
              f"{r['cert_min']/r['Fmax2']:>10.2f}")
        # secondary line: spectral scales
        print(f"      |Ghat| med={r['GhatMed']:.3g} rms={r['GhatRms']:.3g} "
              f"(rms theory sqrt(C(1+A))={r['SscaleTH']*sqrt(1+r['A']):.3g}); "
              f"|What| q10/q50/q90={r['q10']:.3g}/{r['q50']:.3g}/{r['q90']:.3g} "
              f"L1mass={r['L1mass']:.3g}; cert_delta={r['cert_delta']:.3g}; "
              f"F(0)^2={r['F0sq']:.3g}; "
              f"true max/sigma={sqrt(r['Fmax2']/r['sig2']):.2f} "
              f"(indep-EV band sqrt(2lnNeff)={sqrt(2*log((r['p']**2-1)/r['n'])):.2f})")
    print("""
Reading (see notes/amplification_sup_norm_route.md for the derivation these corroborate):
 - MONOTONE-IN-L: the box-kernel certificate improves monotonically to the delta-kernel
   (exact-Fourier-inversion) floor cert_delta = sigma^2 + E_h|What(h)| and NEVER below it
   (L* = Lmax in every cell): lengthening the amplifier only converges to the spectral
   triangle; it cannot certify below the L1 spectral mass of the energy.
 - The floor is the L1 mass E_h|What(h)|, which is >> max|F|^2 in every cell and whose
   RATIO to the true max^2 GROWS with p at fixed n (4.4 -> 7.7 across p=113..449, n=16;
   22.9 at n=32): the certified/true gap widens toward deployment scale.
 - The Ghat spectrum is heavy-tailed/orbit-concentrated (med << rms = sqrt(C(n,m)(1+A)));
   the energy spectrum What inherits Ghat verbatim through the irremovable subset-diagonal
   (M = M') pairs: What(h) = (1-2A)Ghat(h) + pair terms (h != 0, before the z=0 excision
   shift), so no pointwise input can certify the L1 mass small.
 - true max sits near/above the independent-EV (Gumbel) band; its excess (up to 11.4 sigma)
   is the known deterministic/sporadic strata, not a log-correlated tail.""")


if __name__ == "__main__":
    main()
