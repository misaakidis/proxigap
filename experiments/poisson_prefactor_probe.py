#!/usr/bin/env python3
"""DEEP's dispatched falsifier: exact fibre counts vs the local-CLT/theta prefactor.

DEEP.BIRTHDAY.PREFACTOR says the prize is a PREFACTOR question, that every exponent-level
tool is structurally blind by construction, and names four prefactor-sensitive tools with
"none tried": saddle-point/local-CLT, POISSON SUMMATION OVER THE DIVISOR LATTICE, theta
identities, and the syzygy jumping locus.  Its own dispatched falsifier is "sub-leading
corrections to exact fibre counts at small n vs theta/local-CLT predictions".  This runs
it.

THE SETUP.  p == 1 mod n so mu_n < F_p^*.  For an m-subset S of mu_n write the syndrome
        sigma(S) = (p_1(S), p_2(S)) in F_p^2,   p_k(S) = sum_{x in S} x^k
and let N_m(z) = #{S : |S| = m, sigma(S) = z}.  The prize-side target is
max_z N_m(z) <= poly(n) for block-free S.

WHY POISSON IS THE RIGHT TOOL, and it is one line.  Character orthogonality on F_p^2 gives
        N_m(z) = C(n,m)/p^2  +  (1/p^2) * sum_{r != 0} E_m(r) e_p(-<r,z>),
        E_m(r) = sum_{|S|=m} e_p(r_1 p_1(S) + r_2 p_2(S)).
THE FIRST TERM IS THE ANNEALED AVERAGE.  THE WHOLE PRIZE IS THE SECOND TERM.  So
max_z N_m(z) - average <= (1/p^2) sum_{r != 0} |E_m(r)|, an L^1 bound on the Fourier
transform of the syndrome distribution -- exactly a prefactor, never an exponent.  This is
the same Poisson/comb duality banked in CRYSTAL.IS.A.FREQUENCY.COMB: a periodic
configuration has a comb transform, and here the "period" is whatever arithmetic structure
makes a syndrome popular.

METHOD.  Exact, no sampling, no fitting.
  * N_m(z) for ALL z at once by a DP over F_p^2: dp[k][a][b] = #k-subsets with p_1 = a,
    p_2 = b, updated element by element with a 2D roll.  Cost n*m*p^2, not C(n,m).
  * E_m(r) is then exactly the 2D DFT of the histogram, so one FFT gives every exponential
    sum, and Parseval cross-checks the DP.
  * BLOCK-FREE variant: the same DP run over ANTIPODAL PAIRS {x, -x}, taking at most one
    from each pair, so no subset contains a full 2-block.  (The corpus's exact block-free
    convention is being confirmed separately; both variants are reported so the comparison
    does not depend on it.)

WHAT WOULD FALSIFY WHAT.  If max_z N_m(z) tracks the local-CLT / Poisson-max prediction,
the deviation is generic fluctuation, the L^1 bound is the whole story, and poly(n) is
cheap.  If max_z sits far ABOVE that prediction and does so at ARITHMETICALLY SPECIAL z,
then the excess is structural, the crystal/block sector is what carries it, and the
prefactor is an arithmetic object rather than a Gaussian one -- which is what the theta
route would have to compute.

BIT-GAIN ON harith: reported honestly at the end, and it is zero unless a bound moves.
"""

import numpy as np
from math import comb, gcd, log, sqrt


def legal_primes(n, lo=None, hi=None):
    """p == 1 mod n in [n^2, 4n^2] (SA.TARGET.REDUCED's window)."""
    lo = lo if lo else n * n
    hi = hi if hi else 4 * n * n
    out = []
    for p in range(max(lo, 2), hi + 1):
        if p % n != 1:
            continue
        if all(p % d for d in range(2, int(p ** 0.5) + 1)):
            out.append(p)
    return out


def mu_n(n, p):
    """The n-th roots of unity in F_p^*, as a numpy array."""
    g = None
    for cand in range(2, p):
        if pow(cand, (p - 1) // 2, p) != 1:
            # a non-residue is a generator candidate; verify order
            if all(pow(cand, (p - 1) // q, p) != 1
                   for q in set(prime_factors(p - 1))):
                g = cand
                break
    assert g is not None, "no generator found"
    z = pow(g, (p - 1) // n, p)
    xs = [pow(z, j, p) for j in range(n)]
    assert len(set(xs)) == n, "mu_n degenerate"
    return np.array(xs, dtype=np.int64)


def prime_factors(x):
    f, d = [], 2
    while d * d <= x:
        while x % d == 0:
            f.append(d)
            x //= d
        d += 1
    if x > 1:
        f.append(x)
    return f


def histogram_all_subsets(n, p, m, xs):
    """dp[k] = exact count of k-subsets by (p_1, p_2) in F_p^2. Cost n*m*p^2."""
    dp = np.zeros((m + 1, p, p), dtype=np.int64)
    dp[0, 0, 0] = 1
    for x in xs:
        x2 = (x * x) % p
        for k in range(min(m, len(xs)), 0, -1):
            dp[k] += np.roll(np.roll(dp[k - 1], int(x), axis=0), int(x2), axis=1)
    return dp[m]


def histogram_block_free(n, p, m, xs):
    """Same, but over ANTIPODAL PAIRS: at most one of {x, -x}, so no full 2-block."""
    seen, pairs = set(), []
    for x in xs:
        nx = (-int(x)) % p
        if int(x) in seen or nx in seen:
            continue
        seen.add(int(x))
        seen.add(nx)
        pairs.append((int(x), nx))
    dp = np.zeros((m + 1, p, p), dtype=np.int64)
    dp[0, 0, 0] = 1
    for a, b in pairs:
        a2, b2 = (a * a) % p, (b * b) % p
        for k in range(min(m, len(pairs)), 0, -1):
            src = dp[k - 1]
            dp[k] += np.roll(np.roll(src, a, axis=0), a2, axis=1)
            dp[k] += np.roll(np.roll(src, b, axis=0), b2, axis=1)
    return dp[m], len(pairs)


def poisson_max_prediction(lam, cells):
    """Expected max of cells iid Poisson(lam): largest k with cells*P(X>=k) >= 1."""
    if lam <= 0:
        return 0
    # walk up the tail
    logfact, k, logp = 0.0, 0, -lam
    tail = []
    while k < 10000:
        tail.append(logp)
        k += 1
        logfact += log(k)
        logp = -lam + k * log(lam) - logfact
        if k > lam + 1 and logp < log(1e-18 / max(cells, 1)):
            break
    # survival from the top down
    best = 0
    acc = 0.0
    for kk in range(len(tail) - 1, -1, -1):
        acc += np.exp(tail[kk])
        if cells * acc >= 1.0:
            best = kk
            break
    return best


def quadratic_gauss_spread(n, p, xs):
    """|G(r)| for G(r) = sum_{x in mu_n} e_p(r1 x + r2 x^2): the sqrt-cancellation test."""
    r = np.arange(p)
    x = xs[None, :]
    x2 = (xs * xs) % p
    # G(r1, r2) for all pairs would be p^2*n; sample r2 rows to keep it cheap
    rows = r if p <= 400 else np.linspace(0, p - 1, 400).astype(int)
    mags = []
    for r2 in rows:
        ph = np.exp(2j * np.pi * ((r[:, None] * x + int(r2) * x2[None, :]) % p) / p)
        mags.append(np.abs(ph.sum(axis=1)))
    M = np.concatenate(mags)
    return M


def run(n, m, p, do_blockfree=True):
    xs = mu_n(n, p)
    tot = comb(n, m)
    H = histogram_all_subsets(n, p, m, xs)
    assert H.sum() == tot, f"DP wrong: {H.sum()} != {tot}"
    lam = tot / p ** 2
    mx = int(H.max())
    where = np.argwhere(H == mx)
    at_origin = any(a == 0 and b == 0 for a, b in where)
    pred = poisson_max_prediction(lam, p ** 2)

    # exponential sums, exactly, by one FFT; Parseval cross-check
    E = np.fft.fft2(H.astype(np.float64))
    par = np.abs((np.abs(E) ** 2).sum() / p ** 2 - (H.astype(float) ** 2).sum())
    absE = np.abs(E)
    L1 = (absE.sum() - absE[0, 0]) / p ** 2          # the Poisson deviation bound
    rand_heur = sqrt(tot)                              # random-phase |E_m(r)| ~ sqrt(C(n,m))

    print(f"  n={n:3d} m={m} p={p:5d}   C(n,m)={tot:>12d}  lambda={lam:9.4f}")
    print(f"      max_z N = {mx:>6d}   at origin: {str(at_origin):>5s}"
          f"   #argmax = {len(where):>4d}")
    print(f"      Poisson-max prediction = {pred:>6d}"
          f"   excess factor = {mx/max(pred,1):>7.3f}")
    print(f"      L1 deviation bound (1/p^2)sum|E| = {L1:>10.3f}"
          f"   max_z-lambda = {mx-lam:>9.3f}   tightness = {(mx-lam)/L1:>6.4f}")
    print(f"      max_{{r!=0}}|E_m(r)| = {np.sort(absE.ravel())[-2]:>12.1f}"
          f"   vs sqrt(C(n,m)) = {rand_heur:>12.1f}"
          f"   ratio = {np.sort(absE.ravel())[-2]/rand_heur:>7.3f}")
    print(f"      Parseval residual = {par:.3e}")

    out = dict(n=n, m=m, p=p, tot=tot, lam=lam, mx=mx, pred=pred, L1=L1,
               at_origin=at_origin, maxE=float(np.sort(absE.ravel())[-2]))

    if do_blockfree:
        Hb, npairs = histogram_block_free(n, p, m, xs)
        totb = Hb.sum()
        lamb = totb / p ** 2
        mxb = int(Hb.max())
        whereb = np.argwhere(Hb == mxb)
        at_originb = any(a == 0 and b == 0 for a, b in whereb)
        predb = poisson_max_prediction(lamb, p ** 2)
        print(f"      BLOCK-FREE (no antipodal pair, {npairs} pairs): "
              f"count={totb:>12d}  lambda={lamb:8.4f}")
        print(f"         max_z N = {mxb:>6d}   at origin: {str(at_originb):>5s}"
              f"   Poisson pred = {predb:>5d}   excess = {mxb/max(predb,1):>7.3f}")
        out.update(mxb=mxb, predb=predb, lamb=lamb, at_originb=at_originb, totb=int(totb))
    return out


if __name__ == "__main__":
    print("=" * 78)
    print("EXACT FIBRE COUNTS vs LOCAL-CLT PREDICTION  (DEEP's dispatched falsifier)")
    print("N_m(z) = #{S subset mu_n : |S|=m, (p_1,p_2)=z};  max_z vs annealed C(n,m)/p^2")
    print("=" * 78)

    print("\n[A] THE VALIDATED RUNG m=4, where N_sp(n,4,p) <= (n-3)/12 is a THM")
    rows_a = []
    for n in (8, 16, 32):
        ps = legal_primes(n)
        for p in ps[:2]:
            rows_a.append(run(n, 4, p))

    print("\n[B] THE TARGET RUNG m=8")
    rows_b = []
    for n in (16, 32):
        ps = legal_primes(n)
        for p in ps[:2]:
            rows_b.append(run(n, 8, p))

    print("\n[C] SQRT-CANCELLATION IN THE ONE-ELEMENT QUADRATIC SUM")
    print("    G(r) = sum_{x in mu_n} e_p(r1 x + r2 x^2); random-phase heuristic |G| ~ sqrt(n)")
    for n in (8, 16, 32):
        p = legal_primes(n)[0]
        M = quadratic_gauss_spread(n, p, mu_n(n, p))
        print(f"    n={n:3d} p={p:5d}: mean|G| = {M.mean():7.4f}  vs sqrt(n) = {sqrt(n):7.4f}"
              f"   ratio = {M.mean()/sqrt(n):6.4f}   max|G| = {M.max():8.4f} (trivial n = {n})")

    print("\n[D] SCALING OF THE EXCESS OVER THE LOCAL-CLT PREDICTION")
    print(f"    {'n':>4} {'m':>3} {'p':>6} {'lambda':>10} {'max_z':>7} {'CLT':>6}"
          f" {'excess':>8} {'bf max':>7} {'bf CLT':>7} {'bf excess':>10}")
    for r in rows_a + rows_b:
        bf = f"{r.get('mxb','-'):>7} {r.get('predb','-'):>7}"
        bfx = (r['mxb'] / max(r['predb'], 1)) if 'mxb' in r else float('nan')
        print(f"    {r['n']:>4} {r['m']:>3} {r['p']:>6} {r['lam']:>10.4f} {r['mx']:>7}"
              f" {r['pred']:>6} {r['mx']/max(r['pred'],1):>8.3f} {bf} {bfx:>10.3f}")
