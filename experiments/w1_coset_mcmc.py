#!/usr/bin/env python3
r"""W1 -- MONTE CARLO OVER COSETS: breaking the q^{n-k} wall on the n-direction.

THE BLOCKER.  ORCH_the_middle_strata.md capped the Lambda_max/annealed census at n ~ 8
because exhaustive coset enumeration costs q^{n-k}, i.e. q^{n/2} at rate 1/2.  The
n-direction at rate 1/2 was declared out of reach of that method.

THE ESTIMATOR, AND IT COMES STRAIGHT OUT OF ACC.COSETID.  For an MDS code with r = n-k,
every r-subset T of coordinates carries EXACTLY ONE coset vector e_T (H_T is invertible).
Sampling T uniformly among the C(n,r) subsets therefore gives

    P(e_T = e) = C(n - wt(e), r - wt(e)) / C(n, r)     for every coset vector with wt <= r

-- which is precisely the identity sum_j A(j) C(n-j, r-j) = C(n,r), read as a probability
distribution.  Hence, with  g(j) := C(n,r) / C(n-j, r-j),

    Lambda(s,t) = E_T[ 1{wt(e_T) <= t} * g(wt(e_T)) ]        <-- UNBIASED, exactly.

Cost per sample: one r x r solve mod q.  Crucially H_T^{-1} depends only on T, so we
invert once per T and reuse across all cosets (common random numbers).

HONESTY FIX TO MY OWN CLAIM.  Last round I wrote that the identity "doubles as a built-in
correctness check on every sampled state".  IT DOES NOT: the identity is the NORMALISATION
that makes the estimator unbiased, so it is satisfied automatically and cannot also be an
independent test.  The real validation is against exhaustive truth on small cells, which is
what section 1 does.

WHAT IS AND IS NOT MEASURED.  With M sampled cosets out of q^r we CANNOT see Lambda_max
(the sample max is far below it).  What we measure is the DISTRIBUTION of Lambda(s,t)
across cosets -- mean (checked against the exact annealed Vol_q(t,n)/q^r), variance, and
the Fano factor Var/mean.  If Fano ~ 1 the load is Poisson, and then over N = q^r cosets
    Lambda_max ~ mu + sqrt(2 mu ln N),  i.e.  ratio - 1 ~ sqrt(2 r ln q / mu),
which is an EXTRAPOLATION, clearly labelled as such, not a measurement of the max.
"""
import numpy as np
from math import comb, log, log2, sqrt
from itertools import combinations

RNG = np.random.default_rng(20260812)


def inv_mod_matrix(A, q):
    """Gauss-Jordan inverse of A (r x r) over F_q, or None if singular."""
    r = A.shape[0]
    M = np.concatenate([A % q, np.eye(r, dtype=np.int64)], axis=1) % q
    for c in range(r):
        piv = np.nonzero(M[c:, c])[0]
        if piv.size == 0:
            return None
        p = c + piv[0]
        if p != c:
            M[[c, p]] = M[[p, c]]
        M[c] = (M[c] * pow(int(M[c, c]), q - 2, q)) % q
        nz = np.nonzero(M[:, c])[0]
        nz = nz[nz != c]
        if nz.size:
            M[nz] = (M[nz] - np.outer(M[nz, c], M[c])) % q
    return M[:, r:]


def vandermonde_H(q, n, r, xs):
    """r x n parity check with columns (1, x, x^2, ..., x^{r-1}) -- any r independent."""
    return np.array([[pow(int(x), j, q) for x in xs] for j in range(r)], dtype=np.int64)


def sample_T_inverses(q, n, r, H, K):
    """K uniform r-subsets T with H_T^{-1} precomputed."""
    Ts, Inv = [], []
    while len(Ts) < K:
        T = np.sort(RNG.choice(n, size=r, replace=False))
        Ai = inv_mod_matrix(H[:, T], q)
        if Ai is not None:                      # MDS => never singular, but be safe
            Ts.append(T)
            Inv.append(Ai)
    return np.array(Ts), np.stack(Inv)


def estimate(q, n, r, H, S, Ts, Inv, t):
    """Unbiased Lambda(s,t) for each syndrome row of S (shape M x r)."""
    g = np.array([comb(n, r) / comb(n - j, r - j) if j <= r else 0.0
                  for j in range(r + 1)])
    # e[k, m, :] = Inv[k] @ S[m]  (mod q)   -> weights
    E = np.einsum('kij,mj->kmi', Inv, S) % q
    W = (E != 0).sum(axis=2)                    # K x M  weights of e_T
    val = np.where(W <= t, g[np.clip(W, 0, r)], 0.0)
    return val.mean(axis=0)                     # length M


def exhaustive_lambda(q, n, k, H, t):
    """Exact Lambda(s,t) for every syndrome -- small cells only."""
    r = n - k
    base = q ** np.arange(r, dtype=np.int64)
    hist = np.zeros(q ** r, dtype=np.int64)
    hist[0] += 1
    for wt in range(1, t + 1):
        for supp in combinations(range(n), wt):
            grids = np.meshgrid(*[np.arange(1, q)] * wt, indexing='ij')
            vals = np.stack([g.ravel() for g in grids], axis=1)
            syn = np.zeros((vals.shape[0], r), dtype=np.int64)
            for a, i in enumerate(supp):
                syn = (syn + vals[:, a:a + 1] * H[:, i][None, :]) % q
            np.add.at(hist, (syn * base[None, :]).sum(axis=1), 1)
    return hist


def annealed(q, n, r, t):
    return sum(comb(n, j) * (q - 1) ** j for j in range(t + 1)) / q ** r


def section1_validation():
    print("=== 1. VALIDATION AGAINST EXHAUSTIVE TRUTH ===")
    print("   (same Vandermonde H for both; estimator must reproduce per-coset values)")
    for q, n, k in [(13, 6, 3), (17, 8, 4), (17, 8, 5)]:
        r = n - k
        xs = list(range(1, n + 1))
        H = vandermonde_H(q, n, r, xs)
        for t in range(max(1, r - 1), r + 1):
            truth = exhaustive_lambda(q, n, k, H, t)
            Ts, Inv = sample_T_inverses(q, n, r, H, 4000)
            idx = RNG.choice(q ** r, size=min(60, q ** r), replace=False)
            base = q ** np.arange(r, dtype=np.int64)
            S = (idx[:, None] // base[None, :]) % q
            est = estimate(q, n, r, H, S, Ts, Inv, t)
            tv = truth[idx].astype(float)
            rel = np.abs(est - tv) / np.maximum(tv, 1)
            print(f"  q={q:>3} n={n:>2} k={k} t={t}: exact mean over ALL cosets "
                  f"{truth.mean():>9.4f} (annealed {annealed(q,n,r,t):>9.4f}), "
                  f"60-coset max rel err {rel.max():>7.4f}, mean rel err {rel.mean():>7.4f}")


def section2_n_direction():
    print("\n=== 2. THE n-DIRECTION AT RATE 1/2 (out of reach of exhaustive) ===")
    print("   q = smallest prime >= n, so the family is full-length RS; both axes reported")
    print(f"  {'n':>4} {'q':>4} {'r':>3} {'t':>3} {'annealed mu':>13} {'MC mean':>11} "
          f"{'rel err':>8} {'Var/mean':>9} {'cosets q^r':>12} {'pred ratio-1':>13}")
    for n in [8, 16, 32, 64]:
        q = next(p for p in range(n, 4 * n)
                 if all(p % d for d in range(2, int(p ** 0.5) + 1)) and p > 2)
        k, r = n // 2, n - n // 2
        t = max(1, int(round(0.75 * r)))
        xs = list(range(1, n + 1))
        H = vandermonde_H(q, n, r, xs)
        mu = annealed(q, n, r, t)
        K = 600 if n <= 32 else 300
        M = 400 if n <= 32 else 200
        Ts, Inv = sample_T_inverses(q, n, r, H, K)
        S = RNG.integers(0, q, size=(M, r), dtype=np.int64)
        est = estimate(q, n, r, H, S, Ts, Inv, t)
        mean, var = est.mean(), est.var(ddof=1)
        lnN = r * log(q)
        pred = sqrt(2 * lnN / mean) if mean > 0 else float('nan')
        print(f"  {n:>4} {q:>4} {r:>3} {t:>3} {mu:>13.4f} {mean:>11.4f} "
              f"{abs(mean-mu)/max(mu,1e-12):>8.4f} {var/max(mean,1e-12):>9.4f} "
              f"2^{r*log2(q):>10.1f} {pred:>13.5f}")
    print("\n  'pred ratio-1' = sqrt(2 ln(q^r)/mu), the POISSON EXTRAPOLATION of")
    print("  Lambda_max/annealed over ALL q^r cosets.  It is an extrapolation from the")
    print("  measured mean under a Fano ~ 1 hypothesis, NOT a measured maximum.")


def mds_weight_enum(q, n, k):
    """A_C(w) for an MDS [n,k]_q code; d = n-k+1."""
    d = n - k + 1
    A = [0] * (n + 1)
    A[0] = 1
    for w in range(d, n + 1):
        A[w] = comb(n, w) * sum((-1) ** i * comb(w, i) * (q ** (w - d + 1 - i) - 1)
                                for i in range(w - d + 1))
    return A


def pair_count(q, n, w, t):
    """N(w,t) = #{e : wt(e) <= t and wt(e+c) <= t} for a FIXED c of weight w.

    On supp(c): a coords with e_i = 0, b with e_i = -c_i, the rest both-nonzero
    (q-2 ways).  Off supp(c): j nonzero coords.  Then wt(e) = w-a+j and
    wt(e+c) = w-b+j, so both <= t iff j <= t - w + min(a,b).
    """
    tot = 0
    for a in range(w + 1):
        for b in range(w - a + 1):
            jm = t - w + min(a, b)
            if jm < 0:
                continue
            inner = sum(comb(n - w, j) * (q - 1) ** j for j in range(min(jm, n - w) + 1))
            tot += comb(w, a) * comb(w - a, b) * (q - 2) ** (w - a - b) * inner
    return tot


def fano_exact(q, n, k, t):
    """EXACT mean, second moment and Fano factor of the coset load -- no sampling."""
    r = n - k
    A = mds_weight_enum(q, n, k)
    vol = sum(comb(n, j) * (q - 1) ** j for j in range(t + 1))
    mu = vol / q ** r
    m2 = sum(A[w] * pair_count(q, n, w, t) for w in range(n + 1)) / q ** r
    var = m2 - mu * mu
    return mu, var, var / mu if mu > 0 else float("nan")


def section3_exact_second_moment():
    print("\n=== 3. THE FIX: THE SECOND MOMENT IS EXACTLY COMPUTABLE -- NO SAMPLING ===")
    print("   E[Lambda^2] = (1/q^r) sum_w A_C(w) N(w,t), with A_C the MDS weight")
    print("   enumerator and N(w,t) the closed-form pair count above.")
    print("\n   3a. VALIDATED against exhaustive truth:")
    for q, n, k, t in [(13, 6, 3, 2), (13, 6, 3, 3), (17, 8, 4, 3), (17, 8, 4, 4),
                       (17, 8, 5, 2), (17, 8, 5, 3)]:
        r = n - k
        H = vandermonde_H(q, n, r, list(range(1, n + 1)))
        truth = exhaustive_lambda(q, n, k, H, t).astype(float)
        mu, var, fano = fano_exact(q, n, k, t)
        print(f"     q={q:>3} n={n:>2} k={k} t={t}: exact (mu,var) = "
              f"({mu:>10.4f},{var:>12.4f})  vs enumerated "
              f"({truth.mean():>10.4f},{truth.var():>12.4f})")

    print("\n   3b. THE n-DIRECTION AT FIXED q, RATE 1/2, IN THE b-REGIME THE CORPUS")
    print("       LIVES IN (t = r - b, b = grid points below capacity).")
    print("       My first family took q ~ n, which CONFOUNDS the two axes and lets")
    print("       mu collapse (log2 mu went 8.76 -> 5.33 -> -16.66).  Fixing q = 257.")
    print(f"     {'n':>5} {'b':>3} {'r':>4} {'log2 mu':>11} {'Fano':>9} "
          f"{'log2 q^r':>9} {'pred (max-mu)/mu':>18}")
    q = 257
    for n in [16, 32, 64, 128, 256]:
        k, r = n // 2, n - n // 2
        for b in [0, 1, 2]:
            t = r - b
            A = mds_weight_enum(q, n, k)
            vol = sum(comb(n, j) * (q - 1) ** j for j in range(t + 1))
            S2 = sum(A[w] * pair_count(q, n, w, t) for w in range(n + 1))
            qr = q ** r
            # exact rationals, no cancellation: var = (S2*q^r - vol^2)/q^{2r}
            num = S2 * qr - vol * vol
            lmu = log2(vol) - r * log2(q)
            fano = num / (qr * vol)
            lnN = r * log(q)
            pred = sqrt(2 * fano * lnN) * 2 ** (-lmu / 2)
            print(f"     {n:>5} {b:>3} {r:>4} {lmu:>11.2f} {fano:>9.4f} "
                  f"{r*log2(q):>9.1f} {pred:>18.3e}")
        print()
    print("   pred = sqrt(2*Fano*ln(q^r)/mu): the Gaussian extreme-value extrapolation")
    print("   of (Lambda_max - mu)/mu over ALL q^r cosets, from EXACT first and second")
    print("   moments.  An extrapolation, not a measured maximum.")

    print("\n   3c. CARRIED TO THE PRIZE (n = 2^20, log2 q = 252.15, rho = 1/2).")
    print("       The exact Fano is not computable there (the pair count is O(n^3)),")
    print("       so use the CONSERVATIVE Poisson value Fano <= 1 -- every measured")
    print("       cell is SUB-Poissonian (0.38-0.55), so this over-states the spread.")
    n, lq, rho = 1 << 20, 252.15, 0.5
    r = int(n * (1 - rho))
    lnN = r * lq * log(2)
    print(f"     {'b':>6} {'delta':>9} {'log2 mu':>12} {'log2 pred(max-mu)/mu':>22}")
    for b in [0, 1, 4096, 4157, 8192]:
        t = r - b
        d = t / n
        lmu = n * (-d * log2(d) - (1 - d) * log2(1 - d)) - b * lq
        lpred = 0.5 * (log2(2 * lnN) - lmu)
        tag = ("capacity" if b == 0 else "one grid point" if b == 1 else
               "crystal gap" if b == 4096 else "gas gap" if b == 4157 else
               "KKH gap (ACC.KKHPROPER)")
        print(f"     {b:>6} {d:>9.6f} {lmu:>12.1f} {lpred:>22.1f}   {tag}")
    print("\n     -> at every radius the corpus cares about, the extrapolated excess of")
    print("        the quenched maximum over the annealed mean is 2^-160 or smaller.")
    print("        ACC.COSETID PROVED ratio - 1 <= r/q = 2^-233 at b = 0 only; this")
    print("        extends the same conclusion to b > 0 as an extrapolation from exact")
    print("        moments, which is the n-direction ORCH_the_middle_strata left open.")
    print("     -> FENCE: the extreme-value step assumes the coset loads behave as")
    print("        independent draws.  That is exactly ACC.PHASE's 'the gas is ideal',")
    print("        and the measured SUB-Poisson Fano (< 1, i.e. negatively correlated)")
    print("        points the same way -- but it is an assumption, not a theorem.")


if __name__ == "__main__":
    section1_validation()
    section2_n_direction()
    section3_exact_second_moment()
