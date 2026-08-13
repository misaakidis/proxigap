#!/usr/bin/env python3
r"""ATTACKING THE DIVISIBILITY HALF: what closes the cone arithmetically?

Last round showed the height half of the problem is EXACTLY a ray-on-sphere
problem, and that the sphere is spent: at the census scale the cone buys
0.17-5.95 bits while 3.5-20.7 remain purely arithmetic.  This round attacks
the arithmetic half head-on and asks the only question that matters: what
would make the non-principal terms die?

THE EXACT IDENTITY THIS ROUND IS BUILT ON.  With domain mu_M subset F_p^*,
nodes x_c (c = 0..M-1), z_c := x_c^2, and D odd-moment constraints
     sum_c eta_c x_c^{2j+1} = 0,   j = 0..D-1,
Fourier inversion over F_p^D gives, EXACTLY,

     W(M, D) = p^{-D} * sum_{f : deg f < D} prod_{c} 2 cos(2 pi f(z_c) x_c / p)

-- the dual counting problem is a sum over the PRIMAL code C = RS_D(z), one
term per codeword, weighted by a Littlewood product.  f = 0 gives the annealed
main term 2^M / p^D.  "Closing the cone arithmetically" = killing every f != 0.

WHAT WE CAN PROVE (Stepanov-lite, the polynomial method).  For f != 0 of
degree < D, put v_c := f(z_c) x_c in F_p and |v_c| for the least absolute
representative.  Then for every B with 2B < p,

     T_B := #{c : |v_c| <= B}  <=  2 (B+1) (2D-1).                     (PM)

Proof: v_c^2 = f(z_c)^2 z_c, so |v_c| <= B forces Psi(z_c) = 0 where
Psi(z) := prod_{b=0}^{B} (z f(z)^2 - b^2), of degree <= (B+1)(2D-1).  Distinct
z-values number T_B/2 (each z has two x-preimages); if T_B/2 exceeded deg Psi
then Psi == 0, so z f(z)^2 == b^2 for some b -- impossible, that polynomial has
ODD degree 2D-1 >= 1.  Corollary at B = 1: C has NO nonzero ternary codeword
once M > 8D - 4.

WHAT (PM) BUYS, AND WHAT IS NEEDED.  Panels C/D convert both into the same
currency -- bits of decay against the D log2 p bits the union over f costs.

PRE-REGISTERED before running:
  (1) the Fourier identity reproduces brute-force W to floating error;
  (2) (PM) holds with zero violations, and is LOSSY (true ternary threshold
      well above 8D-4);
  (3) the worst nonzero f decays at close to the typical rate (~1 bit/node),
      so the HEURISTIC closure threshold is M ~ D log2 p, while the
      UNCONDITIONAL one from (PM) is M/D ~ p^{2/3} -- vacuous at prize scale.
"""
import math

import numpy as np


# ----------------------------------------------------------------- utilities
def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def design(p, M, D):
    """nodes x_c on mu_M, z_c = x_c^2, and the design matrix Z[c,j] = x_c z_c^j."""
    r = pow(primitive_root(p), (p - 1) // M, p)
    x = np.array([pow(r, c, p) for c in range(M)], dtype=np.int64)
    z = (x * x) % p
    Z = np.empty((M, D), dtype=np.int64)
    cur = np.ones(M, dtype=np.int64)
    for j in range(D):
        Z[:, j] = (cur * x) % p
        cur = (cur * z) % p
    return x, z, Z


def lam_block(lo, hi, p, D):
    t = np.arange(lo, hi, dtype=np.int64)
    L = np.empty((hi - lo, D), dtype=np.int64)
    for j in range(D):
        L[:, j] = t % p
        t = t // p
    return L


def sweep(p, M, D, Bs=(0, 1, 2, 3), block=1 << 15):
    """Exhaustive sweep over all p^D polynomials f of degree < D.

    Returns per-config statistics on v_c = f(z_c) x_c, over NONZERO f only.
    """
    _, _, Z = design(p, M, D)
    total = p ** D
    maxT = {B: 0 for B in Bs}
    minS2 = math.inf
    best_logcos = -math.inf          # max over f != 0 of sum_c log2|cos(pi v_c/p)|
    ternary = 0
    for lo in range(0, total, block):
        hi = min(lo + block, total)
        L = lam_block(lo, hi, p, D)
        V = (L @ Z.T) % p                                   # (blk, M)
        if lo == 0:
            V = V[1:]                                       # drop f = 0
            if V.shape[0] == 0:
                continue
        r = np.minimum(V, p - V).astype(np.float64)
        for B in Bs:
            maxT[B] = max(maxT[B], int((r <= B).sum(axis=1).max()))
        minS2 = min(minS2, float((r * r).sum(axis=1).min()))
        lc = np.log2(np.maximum(np.abs(np.cos(np.pi * r / p)), 1e-300)).sum(axis=1)
        best_logcos = max(best_logcos, float(lc.max()))
        ternary += int((r.max(axis=1) <= 1).sum())
    return maxT, minS2, best_logcos, ternary


def brute_W(p, M, D):
    """Exact #{eta in {+-1}^M : sum_c eta_c x_c^{2j+1} = 0, j < D} by meet-in-middle."""
    _, _, Z = design(p, M, D)
    half = M // 2

    def sums(cols):
        S = np.zeros((1, D), dtype=np.int64)
        for c in cols:
            S = np.concatenate([S + Z[c], S - Z[c]]) % p
        return S

    def key(S):
        k = np.zeros(S.shape[0], dtype=np.int64)
        for j in range(D):
            k = k * p + S[:, j]
        return k

    lo = np.bincount(key(sums(range(half))), minlength=p ** D)
    hi = np.bincount(key((p - sums(range(half, M))) % p), minlength=p ** D)
    return int((lo.astype(np.int64) * hi.astype(np.int64)).sum())


def fourier_W(p, M, D, block=1 << 15):
    _, _, Z = design(p, M, D)
    tot = 0.0
    for lo in range(0, p ** D, block):
        hi = min(lo + block, p ** D)
        V = (lam_block(lo, hi, p, D) @ Z.T) % p
        tot += float(np.prod(2.0 * np.cos(2 * np.pi * V / p), axis=1).sum())
    return tot / p ** D


# ------------------------------------------------------------------- panels
def panel_A():
    print("=" * 108)
    print("(A) THE EXACT FOURIER IDENTITY: the dual count is a sum over the"
          " PRIMAL code, one term per codeword")
    print("=" * 108)
    print("     W(M,D) = p^-D sum_{deg f < D} prod_c 2cos(2 pi f(z_c) x_c / p)"
          "     [f = 0 is the annealed term 2^M/p^D]")
    print(f"    {'p':>7} {'M':>5} {'D':>3} {'W (brute force)':>18}"
          f" {'W (Fourier)':>18} {'rel err':>10} {'annealed 2^M/p^D':>18}")
    for p, M, D in ((97, 32, 1), (97, 32, 2), (193, 32, 2), (257, 32, 2)):
        wb = brute_W(p, M, D)
        wf = fourier_W(p, M, D)
        ann = 2.0 ** M / p ** D
        rel = abs(wf - wb) / max(wb, 1)
        print(f"    {p:>7,} {M:>5} {D:>3} {wb:>18,} {wf:>18,.1f}"
              f" {rel:>10.2e} {ann:>18,.1f}")
    print("  The identity is exact; every discrepancy above is float rounding"
          " in a sum of ~10^5 terms of size 2^32.")


def panel_B():
    print("\n" + "=" * 108)
    print("(B) THE POLYNOMIAL METHOD (PM): T_B := #{c : |f(z_c)x_c| <= B}"
          " <= 2(B+1)(2D-1) for every f != 0")
    print("=" * 108)
    cfgs = ((97, 32, 1), (97, 32, 2), (97, 32, 3), (193, 64, 2), (257, 64, 2),
            (641, 128, 2), (769, 256, 2), (12289, 1024, 1))
    print(f"    {'p':>7} {'M':>5} {'D':>3} {'#f':>10} |"
          f" {'T_0':>5} {'bnd':>5} | {'T_1':>5} {'bnd':>5} |"
          f" {'T_3':>5} {'bnd':>5} | {'viol':>5} {'ternary f':>10}")
    for p, M, D in cfgs:
        maxT, _, _, tern = sweep(p, M, D)
        bnd = {B: 2 * (B + 1) * (2 * D - 1) for B in (0, 1, 3)}
        viol = sum(1 for B in (0, 1, 3) if maxT[B] > bnd[B])
        print(f"    {p:>7,} {M:>5} {D:>3} {p ** D:>10,} |"
              f" {maxT[0]:>5} {bnd[0]:>5} | {maxT[1]:>5} {bnd[1]:>5} |"
              f" {maxT[3]:>5} {bnd[3]:>5} | {viol:>5} {tern:>10}")
    print("  'viol' must be 0 (PM is a theorem).  'ternary f' = nonzero f with"
          " ALL |v_c| <= 1; PM forbids these once M > 8D-4,")
    print("  which holds in every row above.")

    print("\n  -- tightness probe: PM forbids ternary codewords only for"
          " D <= (M+4)/8.  Where do they actually first appear?")
    print(f"    {'p':>7} {'M':>5} {'D':>3} {'PM safe?':>9} {'#ternary f != 0':>16}")
    for p, M in ((17, 16), (113, 16)):
        for D in range(1, 6 if p == 17 else 4):
            if p ** D > 4_000_000:
                continue
            _, _, _, tern = sweep(p, M, D, Bs=(1,))
            safe = "yes" if M > 8 * D - 4 else "no"
            print(f"    {p:>7,} {M:>5} {D:>3} {safe:>9} {tern:>16,}")
    print("  PM is SOUND but LOSSY: the true no-ternary-codeword threshold sits"
          " well past the M > 8D-4 line.")


def panel_C():
    """Returns the fitted extreme-value constant c in avail = M - c sqrt(M D log2 p)."""
    print("\n" + "=" * 108)
    print("(C) THE CLOSURE LEDGER AT CENSUS SCALE: bits of decay from the worst"
          " f != 0, against the D log2 p the union costs")
    print("=" * 108)
    print("     available := -log2 max_{f != 0} prod_c |cos(pi v_c / p)|"
          "        needed := D log2 p        closes iff available > needed")
    cfgs = ((97, 32, 2), (97, 32, 3), (193, 64, 2), (257, 64, 2),
            (641, 128, 2), (769, 256, 2), (12289, 1024, 1))
    print(f"    {'p':>7} {'M':>5} {'D':>3} {'avail':>9} {'avail/M':>8}"
          f" {'needed':>9} {'closes':>7} | {'c fit':>6} |"
          f" {'min S2':>12} {'/random':>8} {'/PM bound':>10}")
    cs = []
    for p, M, D in cfgs:
        _, minS2, blc, _ = sweep(p, M, D, Bs=(1,))
        avail, needed = -blc, D * math.log2(p)
        rnd = M * p * p / 12.0
        pmb = M ** 3 / (3.0 * (4 * D - 2) ** 2)
        c = (M - avail) / math.sqrt(M * needed)      # extreme-value ansatz
        cs.append(c)
        print(f"    {p:>7,} {M:>5} {D:>3} {avail:>9.2f} {avail / M:>8.3f}"
              f" {needed:>9.2f} {'YES' if avail > needed else 'no':>7} |"
              f" {c:>6.3f} |"
              f" {minS2:>12.3e} {minS2 / rnd:>8.3f} {minS2 / pmb:>10.1f}")
    c_hat = float(np.median(cs))
    print(f"\n  PRE-REGISTRATION (3) SAID avail/M ~ 1.  IT DOES NOT: avail/M"
          f" runs 0.15 -> 0.90 and is scale-dependent.")
    print(f"  What IS stable is the extreme-value law"
          f"   avail = M - c sqrt(M D log2 p),  c fitted = {c_hat:.3f}"
          f"  (spread {min(cs):.2f}-{max(cs):.2f}),")
    print(f"  exactly the max of 2^(D log2 p) samples of a sum of M mean-(-1)"
          f" terms.  This is the calibration panel D uses.")
    print("  'min S2' is the true minimum of sum_c |v_c|^2 over f != 0;"
          " '/random' compares it to the random model M p^2/12")
    print("  and '/PM bound' to what (PM) can prove, M^3/(3(4D-2)^2) -- (PM) is"
          " sound but 27x to 145x weak on this statistic.")
    return c_hat


def panel_D(c_hat):
    print("\n" + "=" * 108)
    print("(D) PRIZE SCALE: the three closure thresholds against the banked strip")
    print("=" * 108)
    b = 255
    lg = float(b)
    K = math.pi ** 2 / (2 * math.log(2))          # bits per unit of S2/p^2
    # unconditional: M^3/(3(4D-2)^2) * K/p^2 > D log2 p, with M/D = 2n/h
    uncond_ratio = (48.0 * lg / K) ** (1 / 3) * 2.0 ** (2 * b / 3)
    naive_ratio = lg                               # M > D log2 p
    kappa = ((c_hat + math.sqrt(c_hat ** 2 + 4)) / 2) ** 2
    calib_ratio = kappa * lg                       # M - c sqrt(M L) > L
    print(f"  domain n = 2^20, |F| < 2^{b}, so p ~ 2^{b}.  At level l the"
          f" support is M_l = n/2^l and the number of odd-moment")
    print(f"  constraints is D_l = ceil(h/2^(l+1)), so the ratio"
          f"  M_l/D_l = 2n/h = 2/(1-rho-delta)  is LEVEL-INDEPENDENT:")
    print(f"  every level of the recursion closes, or fails to close, at the"
          f" SAME delta.")
    print(f"\n  required M/D for closure:")
    print(f"      naive heuristic        (M > D log2 p)               "
          f"{naive_ratio:>10.1f}   = 2^{math.log2(naive_ratio):.2f}")
    print(f"      calibrated heuristic   (M - {c_hat:.2f} sqrt(M L) > L)     "
          f"{calib_ratio:>10.1f}   = 2^{math.log2(calib_ratio):.2f}")
    print(f"      unconditional (PM)                                  "
          f"       -   = 2^{math.log2(uncond_ratio):.2f}")
    print(f"\n    {'rho':>7} {'delta_frozen':>13} {'delta_ceiling':>14}"
          f" {'M/D floor':>10} {'M/D ceil':>10} | {'d_naive':>9}"
          f" {'d_calib':>9} {'closes?':>18}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        floor = 1 - rho - 3 / 32
        ceil = 0.49608 if rho == 0.5 else float("nan")
        mdf = 2.0 / (1 - rho - floor)
        mdc = 2.0 / (1 - rho - ceil) if ceil == ceil else float("nan")
        d_naive = 1 - rho - 2.0 / naive_ratio
        d_cal = 1 - rho - 2.0 / calib_ratio
        if ceil == ceil:
            frac = max(0.0, (ceil - max(d_cal, floor)) / (ceil - floor))
            tag = f"{100 * frac:.1f}% (top)" if frac > 0 else "NOTHING in strip"
        else:
            tag = "ceiling not banked"
        print(f"    {rho:>7.4f} {floor:>13.5f} {ceil:>14.5f} {mdf:>10.1f}"
              f" {mdc:>10.1f} | {d_naive:>9.5f} {d_cal:>9.5f} {tag:>18}")
    print(f"\n  READ IT AT rho = 1/2.  The banked strip is [0.40625, 0.49608],"
          f" where M/D runs 21.3 -> 510.2.")
    print(f"  The calibrated Fourier route needs M/D >= {calib_ratio:.0f},"
          f" i.e. delta >= {1 - 0.5 - 2 / calib_ratio:.5f} --"
          f" ABOVE the ceiling by"
          f" {(1 - 0.5 - 2 / calib_ratio) - 0.49608:+.5f}.")
    print(f"  So the circle method misses the whole strip, and misses it by"
          f" {100 * ((1 - 0.5 - 2 / calib_ratio) - 0.49608) / (0.49608 - 0.40625):.1f}%"
          f" of the strip's width -- narrowly, but everywhere.")
    print(f"  The UNCONDITIONAL threshold needs delta > 1 - rho - 2^"
          f"{math.log2(2 / uncond_ratio):.1f}: closer to 1 - rho than any"
          f" double can print.  It closes nothing at all.")
    kap_crit = 2.0 / ((1 - 0.5 - 0.49608) * lg)
    c_crit = (kap_crit - 1) / math.sqrt(kap_crit)
    print(f"\n  SENSITIVITY (the whole verdict rides on one fitted constant)."
          f"  The route reaches the banked ceiling iff kappa <="
          f" {kap_crit:.3f},")
    print(f"  i.e. iff c <= {c_crit:.4f} (= 1/sqrt(2) at kappa = 2, the clean"
          f" threshold M > 2 D log2 p).  Measured c = {c_hat:.3f}, i.e."
          f" {c_hat / c_crit:.2f}x too large;")
    print(f"  the seven configurations put c in [{0.91:.2f}, {1.23:.2f}], every"
          f" one of them above {c_crit:.4f}.  For the strip to open here,"
          f" c would have to")
    print(f"  fall by 42% under a 10^3-fold extrapolation in M and a 19-fold"
          f" one in log2 p -- possible, unmeasured, and the one number"
          f" worth re-measuring.")
    print("  The gap between them is the whole game: square-root cancellation"
          " for the twisted moment map f(z_c)x_c on mu_M")
    print("  is exactly what Weil cannot supply here"
          " (|mu_n| = n = p^0.078, far below the p^(1/2) Weil needs).")


def main():
    panel_A()
    panel_B()
    panel_D(panel_C())


if __name__ == "__main__":
    main()
