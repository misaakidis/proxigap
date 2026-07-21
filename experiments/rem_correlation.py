#!/usr/bin/env python3
"""
rem_correlation.py -- Two-point correlation of the fibre landscape G(z), z in F_p^2,
and the truncated-second-moment / circularity test.

Setup: mu_n < F_p^* of order n = 2^v.  For M subset mu_n with |M| = m,
E_2(M) = (e_1(M), e_2(M)) in F_p^2.  G(z) = #{M : |M| = m, E_2(M) = z}.

KEY POINT (why this is fast and EXACT -- no subset enumeration):
adding a new element x to a set S updates the elementary symmetric functions by
    e_1(S u {x}) = e_1(S) + x
    e_2(S u {x}) = e_2(S) + x*e_1(S)
so the generating count dp[k][a][b] = #{k-subsets with e1=a, e2=b} obeys an exact
DP over the n elements with state space (m+1) x p x p.  Cost O(n*m*p^2) integer ops.
This reaches n=32, p=193 (C(32,16) = 6.0e8 subsets) instantly and in ~10 MB.
The DP is validated against brute-force enumeration for small cases.

Everything reported from the DP is EXACT integer arithmetic (int64; no overflow --
totals are at most C(32,16) = 6.0e8).

JOB 1: autocorrelation C(delta) = Cov(G(z), G(z+delta)) / Var(G) over additive shifts
       delta in F_p^2, computed exactly by direct convolution (small p) / FFT (checked).
JOB 2: exact N_L = #{z : G(z) >= L}, model E[N_L], truncated vs full second moment.
"""

import numpy as np
from itertools import combinations
from math import comb, log, sqrt


# ----------------------------------------------------------------- subgroup

def mu(n, p):
    """The multiplicative subgroup of order n in F_p^*, as a sorted numpy array."""
    assert (p - 1) % n == 0, f"n={n} does not divide p-1={p-1}"
    e = (p - 1) // n
    g = None
    for cand in range(2, p):
        # find a generator of F_p^*
        seen, x, ok = set(), 1, True
        order = 1
        x = cand % p
        y = x
        while y != 1:
            y = (y * cand) % p
            order += 1
        if order == p - 1:
            g = cand
            break
    assert g is not None
    h = pow(g, e, p)
    S = sorted({pow(h, i, p) for i in range(n)})
    assert len(S) == n
    return np.array(S, dtype=np.int64)


# ----------------------------------------------------------------- exact DP

def fibre_table(n, p, m, elems=None):
    """Exact table G[a,b] = #{M subset mu_n, |M|=m, e1(M)=a, e2(M)=b} over F_p.

    DP over elements; state (k, e1, e2).  Returns int64 array of shape (p, p).
    """
    if elems is None:
        elems = mu(n, p)
    ar = np.arange(p)
    # dp[k] is a p x p int64 array
    dp = [np.zeros((p, p), dtype=np.int64) for _ in range(m + 1)]
    dp[0][0, 0] = 1
    for xi, x in enumerate(elems):
        x = int(x)
        kmax = min(m - 1, xi)
        # column index used to realise  b -> b + a*x  (a shift of row a by a*x)
        cols = (ar[None, :] - ar[:, None] * x) % p        # cols[a, b] = b - a*x
        rows_dst = (ar + x) % p
        for k in range(kmax, -1, -1):
            D = dp[k]
            if not D.any():
                continue
            R = D[ar[:, None], cols]                      # R[a,b] = D[a, b-a*x]
            dp[k + 1][rows_dst, :] += R
    return dp[m]


def fibre_table_bruteforce(n, p, m):
    """Independent check by explicit enumeration of all m-subsets."""
    elems = mu(n, p)
    G = np.zeros((p, p), dtype=np.int64)
    for S in combinations([int(x) for x in elems], m):
        e1 = 0
        e2 = 0
        for x in S:
            e2 = (e2 + x * e1) % p
            e1 = (e1 + x) % p
        G[e1, e2] += 1
    return G


# ----------------------------------------------------- JOB 1: correlations

def autocorr(G):
    """Exact normalised autocorrelation C[d1,d2] = Cov(G(z), G(z+d)) / Var(G),
    averaged over z in F_p^2, with the cyclic (additive) shift on F_p x F_p.

    Uses the Wiener-Khinchin identity via FFT, then rounds: the underlying
    quantity  sum_z G(z)G(z+d)  is an integer, so we can and do verify integrality.
    """
    p = G.shape[0]
    N = p * p
    F = np.fft.fft2(G.astype(float))
    R = np.fft.ifft2(np.abs(F) ** 2).real / 1.0            # R[d] = sum_z G(z)G(z+d)
    Rint = np.rint(R)
    err = np.abs(R - Rint).max()
    mean = G.sum() / N
    cov = Rint / N - mean * mean
    var = cov[0, 0]
    return cov / var, Rint, err, mean, var


def radial_profile(C, p):
    """Group the correlation by the two natural 'distances' requested:
       (i)  delta = (d1, 0)  : only e_1 differs
       (ii) delta = (0, d2)  : only e_2 differs
       (iii) both differ     : average over all d with d1 != 0 and d2 != 0,
                               binned by min(|d1|, p-|d1|).
    """
    out = {}
    d = np.arange(p)
    dist = np.minimum(d, p - d)
    out["e1_only"] = [(int(dist[i]), float(C[i, 0])) for i in range(1, p)]
    out["e2_only"] = [(int(dist[j]), float(C[0, j])) for j in range(1, p)]
    both = C[1:, 1:]
    out["both_mean"] = float(both.mean())
    out["both_max"] = float(both.max())
    out["both_min"] = float(both.min())
    out["offdiag_mean"] = float((C.sum() - C[0, 0]) / (p * p - 1))
    return out


def orbit_symmetry_check(G, n, p):
    """G is EXACTLY invariant under the mu_n-scaling action
           (e1, e2)  ->  (c*e1, c^2*e2),   c in mu_n
    because M -> cM permutes the m-subsets of mu_n.  Verify, and report the
    resulting exact long-range correlation structure (orbit sizes)."""
    elems = mu(n, p)
    ar = np.arange(p)
    ok = True
    for c in elems:
        c = int(c)
        Gc = G[(ar[:, None] * c) % p, (ar[None, :] * c * c) % p]
        if not np.array_equal(Gc, G):
            ok = False
            break
    # orbit sizes of the action on F_p^2
    lab = -np.ones((p, p), dtype=np.int64)
    sizes = {}
    oid = 0
    for a in range(p):
        for b in range(p):
            if lab[a, b] >= 0:
                continue
            orb = {((a * int(c)) % p, (b * int(c) * int(c)) % p) for c in elems}
            for (u, v) in orb:
                lab[u, v] = oid
            sizes[oid] = len(orb)
            oid += 1
    return ok, lab, sizes


# ----------------------------------------------- JOB 2: truncation / moments

def poisson_model_ENL(G_total, p, w, L):
    """E[N_L] in the annealed model: C(n,m) balls thrown uniformly into p^w cells,
    E[N_L] = p^w * P(Bin(T, 1/p^w) >= L).  Computed with the exact binomial tail
    via a stable Poisson approximation with lambda = A (T huge, 1/p^w tiny);
    both are reported."""
    cells = p ** w
    A = G_total / cells
    # Poisson tail P(X >= L) with mean A, in log space
    from math import lgamma
    # sum_{k>=L} e^-A A^k / k!  -- sum until terms negligible
    tot = 0.0
    k = L
    while True:
        lt = -A + k * log(A) - lgamma(k + 1)
        t = np.exp(lt)
        tot += t
        if k > A and t < 1e-18 * max(tot, 1e-300):
            break
        k += 1
        if k > L + 20000:
            break
    return cells * tot, A


def job2(G, n, p, w, m, labels=None, sizes=None):
    p2 = p ** w
    T = int(G.sum())
    assert T == comb(n, m)
    A = T / p2
    flat = G.ravel()
    S_full = int((flat.astype(object) ** 2).sum())     # exact sum_z G(z)^2
    Gmax = int(flat.max())
    rows = []
    # ladder of thresholds near the max
    cand = sorted(set([Gmax, Gmax - 1, Gmax - 2,
                       int(np.ceil(A + 3 * sqrt(max(A, 1e-9)))),
                       int(np.ceil(A + 2 * sqrt(max(A, 1e-9)))),
                       int(np.ceil(A + sqrt(max(A, 1e-9)))),
                       max(1, int(np.ceil(A)))]))
    cand = [c for c in cand if c >= 1 and c <= Gmax]
    for L in cand:
        NL = int((flat >= L).sum())
        S_trunc = int((flat[flat >= L].astype(object) ** 2).sum())
        ENL, _ = poisson_model_ENL(T, p, w, L)
        # number of distinct mu_n-orbits represented in the tail
        northo = None
        if labels is not None:
            northo = len(set(labels.ravel()[flat >= L].tolist()))
        rows.append(dict(L=L, N_L=NL, S_trunc=S_trunc, S_full=S_full,
                         frac=S_trunc / S_full, E_NL=ENL, orbits=northo))
    return dict(T=T, A=A, Gmax=Gmax, S_full=S_full, rows=rows)


# ----------------------------------------------------------------- driver

CASES = [
    # (n, p, m)
    (16, 17, 8), (16, 17, 10), (16, 17, 6), (16, 17, 11), (16, 17, 12),
    (16, 97, 8), (16, 97, 10), (16, 97, 6),
    (32, 97, 10), (32, 97, 12), (32, 97, 16), (32, 97, 8),
    (32, 193, 16), (32, 193, 10), (32, 193, 12),
]


def validate():
    print("=== DP validation against brute-force enumeration ===")
    for (n, p, m) in [(16, 17, 4), (16, 17, 5), (16, 97, 4), (8, 17, 3), (16, 97, 5)]:
        a = fibre_table(n, p, m)
        b = fibre_table_bruteforce(n, p, m)
        ok = np.array_equal(a, b)
        print(f"  n={n:3d} p={p:4d} m={m:2d}  C(n,m)={comb(n,m):>10d}  "
              f"DP==bruteforce: {ok}  total={int(a.sum())}")
        assert ok
    print()


def run(n, p, m, w=2, do_orbits=True):
    print(f"===== n={n}  p={p}  m={m}  w={w} =====")
    G = fibre_table(n, p, m)
    T = int(G.sum())
    assert T == comb(n, m), (T, comb(n, m))
    A = T / p ** w
    print(f"  C(n,m) = {T}   cells p^w = {p**w}   A = {A:.4f}   "
          f"max G = {int(G.max())}   min G = {int(G.min())}   zeros = {int((G==0).sum())}")

    C, R, err, mean, var = autocorr(G)
    print(f"  mean G = {mean:.4f}  var G = {var:.4f}  (FFT integrality err {err:.2e})")
    prof = radial_profile(C, p)
    print(f"  C(0,0) = {C[0,0]:.6f}  (by construction 1)")
    print(f"  mean of C over all delta != 0 : {prof['offdiag_mean']:.6e}")
    print(f"  delta=(d1,0), d1!=0 : mean {np.mean([v for _,v in prof['e1_only']]):.6e} "
          f" max {max(v for _,v in prof['e1_only']):.6e}"
          f"  min {min(v for _,v in prof['e1_only']):.6e}")
    print(f"  delta=(0,d2), d2!=0 : mean {np.mean([v for _,v in prof['e2_only']]):.6e} "
          f" max {max(v for _,v in prof['e2_only']):.6e}"
          f"  min {min(v for _,v in prof['e2_only']):.6e}")
    print(f"  both differ         : mean {prof['both_mean']:.6e} "
          f" max {prof['both_max']:.6e}  min {prof['both_min']:.6e}")
    # correlation vs log-distance test on the e1 axis
    ds = np.array([d for d, _ in prof['e1_only']], dtype=float)
    vs = np.array([v for _, v in prof['e1_only']], dtype=float)
    sel = ds > 0
    if sel.sum() > 3:
        cc = np.corrcoef(np.log(ds[sel]), vs[sel])[0, 1]
        print(f"  corr( C(d,0), -log d ) = {-cc:+.4f}   (log-correlated would be ~ +1)")

    lab = sz = None
    if do_orbits:
        ok, lab, szs = orbit_symmetry_check(G, n, p)
        from collections import Counter
        cnt = Counter(szs.values())
        print(f"  mu_{n}-scaling symmetry (e1,e2)->(c e1, c^2 e2) exact: {ok}"
              f"   orbit-size histogram {dict(sorted(cnt.items()))}")

    res = job2(G, n, p, w, m, labels=lab)
    print(f"  --- JOB 2 --- full second moment sum_z G^2 = {res['S_full']}"
          f"   (annealed p^w*A^2+... = {p**w * A * A:.3e})")
    print(f"      {'L':>8} {'N_L (exact)':>13} {'E[N_L] model':>14} "
          f"{'orbits':>7} {'S_trunc':>16} {'S_trunc/S_full':>15}")
    for r in res['rows']:
        print(f"      {r['L']:>8} {r['N_L']:>13} {r['E_NL']:>14.4g} "
              f"{str(r['orbits']):>7} {r['S_trunc']:>16} {r['frac']:>15.4e}")
    print()
    return G, C, res


# ------------------------------------------ deeper structural analysis pass

def deep(n, p, m, w=2):
    """Second pass: dispersion, argmax location, moment-bound ladder, orbit-resolved
    correlation.  All EXACT integer arithmetic except the printed floats."""
    G = fibre_table(n, p, m)
    T = int(G.sum())
    cells = p ** w
    A = T / cells
    Gmax = int(G.max())
    Go = G.astype(object)
    S2 = int((Go ** 2).sum())
    P_off = S2 - T                       # ordered pairs M != M' with equal (e1,e2)
    P_ann = T * (T - 1) / cells          # annealed expectation of P_off
    var = S2 / cells - A * A
    D = var / A                          # index of dispersion (Poisson => 1)

    where = np.argwhere(G == Gmax)
    at_zero = bool(G[0, 0] == Gmax)
    # is the max at the symmetry fixed point z=0?
    G00 = int(G[0, 0])

    print(f"--- n={n} p={p} m={m} w={w} ---")
    print(f"  T=C(n,m)={T}  cells={cells}  A={A:.4f}  Gmax={Gmax}  G(0,0)={G00}"
          f"  argmax count={len(where)}  max at z=0: {at_zero}")
    print(f"  Var={var:.4f}   index of dispersion D=Var/A = {D:.4f}"
          f"   (Poisson=1; D<1 = better-than-random equidistribution)")
    print(f"  off-diagonal coincident pairs P_off = {P_off}   annealed {P_ann:.4g}"
          f"   ratio {P_off/P_ann:.6f}   (D = 1 + (P_off-P_ann)/T = "
          f"{1 + (P_off - P_ann)/T:.4f})")

    # moment-bound ladder: Gmax - A <= (cells * mu_k)^(1/k) for even k
    dev = Go - int(round(A)) if float(A).is_integer() else None
    Gf = G.astype(float)
    print(f"  moment ladder: bound B_k = A + (cells * mu_k)^(1/k), mu_k = k-th central moment")
    print(f"      {'k':>4} {'B_k':>14} {'B_k/Gmax':>10}")
    Ac = A
    for k in [2, 4, 6, 8, 12, 16, 24, 32, 48, 64]:
        mu_k = float(np.mean((Gf - Ac) ** k))
        if mu_k <= 0:
            continue
        Bk = Ac + (cells * mu_k) ** (1.0 / k)
        print(f"      {k:>4} {Bk:>14.2f} {Bk/Gmax:>10.4f}")

    # orbit-resolved correlation on the two axes
    C, R, err, mean, varc = autocorr(G)
    elems = mu(n, p)
    sq = sorted({(int(c) * int(c)) % p for c in elems})
    # classes of nonzero d1 under d1 -> c*d1 ; of nonzero d2 under d2 -> c^2*d2
    def classes(acts):
        seen, out = set(), []
        for d in range(1, p):
            if d in seen:
                continue
            orb = sorted({(d * a) % p for a in acts})
            seen |= set(orb)
            out.append(orb)
        return out
    c1 = classes([int(c) for c in elems])
    c2 = classes(sq)
    print(f"  e1-axis: {len(c1)} symmetry classes of nonzero delta; "
          f"C(delta1,0) per class: "
          + ", ".join(f"{C[o[0],0]:+.4f}" for o in c1))
    print(f"  e2-axis: {len(c2)} symmetry classes; C(0,delta2) per class: "
          + ", ".join(f"{C[0,o[0]]:+.4f}" for o in c2))
    ndiag = C[1:, 1:]
    print(f"  generic (both coords differ): mean {ndiag.mean():+.3e}  "
          f"rms {float(np.sqrt((ndiag**2).mean())):.3e}  "
          f"|max| {np.abs(ndiag).max():.3e}   [1/sqrt(cells) = {1/sqrt(cells):.3e}]")
    print()
    return G


# ============================================================ JOB A
# The fixed point z=(0,0) and the other short orbits of the mu_n-dilation action.
#
# Stabiliser of z=(e1,e2) under (e1,e2) -> (c e1, c^2 e2), c in mu_n:
#   e1 != 0        : c*e1 = e1 => c = 1.  Orbit size n.               (generic)
#   e1 = 0, e2 != 0: c^2 = 1   => c = +-1. Orbit size n/2.            (SHORT)
#   e1 = e2 = 0    : all c.     Orbit size 1.                          (SHORT, fixed point)
# So the short orbits are EXACTLY {0} and the (p-1)/(n/2) orbits on the punctured
# line e1 = 0.  This is a complete, finite classification -- Job A(3) is a check of
# that line plus the origin, nothing else.

def char0_p1p2(n, m):
    """Exact char-0 count of M subset mu_n (n = 2^v), |M| = m, with p1(M) = p2(M) = 0.
    By Lam-Leung (prime-power 2), a 0/1 vanishing sum of n-th roots of unity is a union
    of antipodal pairs {x,-x}.  Applying that twice:
        p1 = 0        <=> M is a union of antipodal pairs  <=> C(n/2, m/2) choices
        p1 = p2 = 0   <=> ... twice ...                    <=> C(n/4, m/4) choices
    Verified by brute force against explicit cyclotomic reduction for n = 8, 16 (all m)."""
    if m % 4 != 0:
        return 0
    return comb(n // 4, m // 4)


def char0_p1(n, m):
    if m % 2 != 0:
        return 0
    return comb(n // 2, m // 2)


def fixed_point_stats(n, p, m, G=None):
    """All Job-A quantities for one (n, p, m).  Exact int64 (total is asserted == C(n,m),
    which also certifies no overflow occurred)."""
    if G is None:
        G = fibre_table(n, p, m)
    T = int(G.sum())
    assert T == comb(n, m), f"OVERFLOW or DP error at n={n},p={p},m={m}"
    cells = p * p
    A = T / cells
    G00 = int(G[0, 0])
    line = G[0, 1:]                       # e1 = 0, e2 != 0   (the short orbits)
    bulk = G[1:, :]                       # e1 != 0           (the full-size orbits)
    Gline = int(line.max())
    Gbulk = int(bulk.max())
    var = float(G.astype(float).var())
    s = sqrt(var) if var > 0 else float('nan')
    return dict(n=n, p=p, m=m, T=T, A=A, G00=G00, ratio=G00 / A if A > 0 else float('nan'),
                Gline=Gline, Gbulk=Gbulk, Gmax=int(G.max()),
                line_ratio=Gline / A if A > 0 else float('nan'),
                bulk_ratio=Gbulk / A if A > 0 else float('nan'),
                sig0=(G00 - A) / s, sigline=(Gline - A) / s, sigbulk=(Gbulk - A) / s,
                c0_p1p2=char0_p1p2(n, m), c0_p1=char0_p1(n, m),
                R0=int(G[0, :].sum()), A1=T / p, s=s, var=var)


def jobA(cases):
    hdr = (f"{'n':>4}{'p':>5}{'m':>4} {'C(n,m)':>20} {'A':>13} "
           f"{'G(0,0)':>12} {'G(0)/A':>8} {'max line':>12} {'line/A':>8} "
           f"{'max bulk':>12} {'bulk/A':>8} {'sig0':>7} {'sigline':>8} {'sigbulk':>8}")
    print(hdr)
    out = []
    for (n, p, m) in cases:
        if (p - 1) % n != 0:
            print(f"  skip n={n} p={p}: n does not divide p-1")
            continue
        r = fixed_point_stats(n, p, m)
        out.append(r)
        print(f"{r['n']:>4}{r['p']:>5}{r['m']:>4} {r['T']:>20} {r['A']:>13.2f} "
              f"{r['G00']:>12} {r['ratio']:>8.4f} {r['Gline']:>12} {r['line_ratio']:>8.4f} "
              f"{r['Gbulk']:>12} {r['bulk_ratio']:>8.4f} "
              f"{r['sig0']:>7.2f} {r['sigline']:>8.2f} {r['sigbulk']:>8.2f}")
    return out


def ap_count(n, p, m):
    """Exact #{S subset mu_{n/2} : |S| = m/2, sum(S) = 0 mod p}.

    This counts the M subset mu_n that are UNIONS OF ANTIPODAL PAIRS (hence p1(M) = 0
    identically, in char 0) and additionally have p2(M) = 0 mod p: writing M as the union
    of the pairs indexed by S subset mu_{n/2} (via {x,-x} <-> x^2), p2(M) = 2*sum(S).
    So this is the 'char-0-structured' part of the fixed-point count G(0,0)."""
    if m % 2:
        return 0
    k, j = n // 2, m // 2
    els = mu(k, p)
    dp = np.zeros((j + 1, p), dtype=np.int64)
    dp[0, 0] = 1
    ar = np.arange(p)
    for xi, x in enumerate(els):
        x = int(x)
        for t in range(min(j - 1, xi), -1, -1):
            dp[t + 1, (ar + x) % p] += dp[t]
    assert int(dp[j].sum()) == comb(k, j)
    return int(dp[j, 0])


def g00_m4(n, p):
    """EXACT G(0,0) for m = 4, in O(n^2) hash ops + O(n^3) correction -- no p^2 table.

    For a disjoint union, (e1, e2) compose as e1 = s1+s2, e2 = q1+q2+s1*s2.  So with
    H[s,q] = #{2-subsets with (e1,e2) = (s,q)} (supported on only C(n,2) points, stored
    sparsely), the ordered pairs (P1,P2) of 2-subsets with e1 = e2 = 0 satisfy s2 = -s1 and
    q2 = s1^2 - q1, giving  N_all = sum_{(s1,q1)} H[s1,q1] * H[-s1, s1^2-q1].
    Each 4-set arises from 3 unordered splits x 2 orders = 6 ordered pairs; pairs sharing
    exactly one element are subtracted; P1 = P2 is impossible (needs s=q=0, i.e. a+b=ab=0).

    This lets the m=4 crossover be reached at n = 512 where the p^2 DP is hopeless.
    Validated against fibre_table() at (n,p) = (64,193), (128,257), (128,641), (128,769)."""
    from collections import defaultdict
    e = mu(n, p).astype(np.int64)
    I, J = np.triu_indices(n, 1)
    s = (e[I] + e[J]) % p
    q = (e[I] * e[J]) % p
    H = defaultdict(int)
    for a, b in zip(s.tolist(), q.tolist()):
        H[(a, b)] += 1
    N_all = 0
    for (s1, q1), c in H.items():
        N_all += c * H.get(((-s1) % p, (s1 * s1 - q1) % p), 0)
    N_sh = 0
    for a in e.tolist():
        b = e[:, None]
        c = e[None, :]
        ok = (((2 * a + b + c) % p == 0) & ((a * a + 2 * a * b + 2 * a * c + b * c) % p == 0)
              & (b != a) & (c != a) & (b != c))
        N_sh += int(ok.sum())
    assert (N_all - N_sh) % 6 == 0
    return (N_all - N_sh) // 6


def jobB(cases):
    """The two-part bound.  Reports Lambda_max^gen and G(0) both normalised by
    max(A, char0), plus the standardised generic height against the Gaussian-EV
    level sqrt(2 ln N_orb) that a union bound over orbit representatives would need."""
    print(f"{'n':>4}{'p':>5}{'m':>3} {'A':>13} {'c0':>6} {'maxBULK':>14} "
          f"{'bulk/max(A,c0)':>14} {'G(0)/max(A,c0)':>14} {'sigbulk':>8} "
          f"{'sqrt(2lnNorb)':>13} {'ratio':>6}")
    mb = m0 = 0.0
    for (n, p, m) in cases:
        if (p - 1) % n != 0:
            continue
        r = fixed_point_stats(n, p, m)
        A, c0 = r['A'], r['c0_p1p2']
        d = max(A, c0, 1e-99)
        Norb = (p * p - p) / n                 # full-size orbits (e1 != 0)
        g = sqrt(2 * log(Norb))
        rb, r0 = r['Gbulk'] / d, r['G00'] / d
        mb, m0 = max(mb, rb), max(m0, r0)
        print(f"{n:>4}{p:>5}{m:>3} {A:>13.3f} {c0:>6} {r['Gbulk']:>14} "
              f"{rb:>14.4f} {r0:>14.4f} {r['sigbulk']:>8.2f} {g:>13.2f} "
              f"{r['sigbulk']/g:>6.2f}")
    print(f"\nMAX: Lambda_max^gen / max(A,c0) = {mb:.3f}   G(0)/max(A,c0) = {m0:.3f}")


def summary():
    """Compact table: dispersion, z=0 enhancement, moment ladder depth, EV model error."""
    print(f"{'n':>3} {'p':>4} {'m':>3} {'C(n,m)':>10} {'cells':>6} {'A':>10} "
          f"{'Gmax':>7} {'G(0,0)':>7} {'max z!=0':>8} {'D=Var/A':>8} "
          f"{'k*(1%)':>7} {'B2/Gmax':>8} {'E[N_Gmax]':>11} {'N_Gmax':>7}")
    for (n, p, m) in CASES:
        G = fibre_table(n, p, m)
        T = int(G.sum()); cells = p * p; A = T / cells
        Gmax = int(G.max()); G00 = int(G[0, 0])
        Gc = G.copy(); Gc[0, 0] = -1
        gmax_nz = int(Gc.max())
        Gf = G.astype(float)
        var = float(Gf.var())
        D = var / A
        s = sqrt(var)
        u = (Gf - A) / s                       # standardised, keeps powers in range
        kstar = None
        B2 = None
        for k in range(2, 129, 2):
            mu_k = float(np.mean(u ** k))
            if mu_k <= 0:
                continue
            Bk = A + s * (cells * mu_k) ** (1.0 / k)
            if k == 2:
                B2 = Bk
            if Bk / Gmax <= 1.01 and kstar is None:
                kstar = k
        ENL, _ = poisson_model_ENL(T, p, 2, Gmax)
        NL = int((G >= Gmax).sum())
        z0 = (G00 - A) / s
        zg = (gmax_nz - A) / s
        print(f"{n:>3} {p:>4} {m:>3} {T:>10} {cells:>6} {A:>10.3f} "
              f"{Gmax:>7} {G00:>7} {gmax_nz:>8} {D:>8.4f} "
              f"{str(kstar):>7} {B2/Gmax:>8.3f} {ENL:>11.3e} {NL:>7}"
              f" {z0:>7.2f} {zg:>7.2f}")


# ============================================================ JOB A'' -- N_sp
# N_sp(n,m,p) := (G(0,0) - Lambda_0)/n, the number of mu_n-orbits of m-subsets with
# e1 = e2 = 0 that are NOT char-0 solutions.  Integer in every case measured.

def sqrt_mod(D, p):
    """All square roots of D mod p (Tonelli-Shanks). [] if D is a non-residue."""
    if D == 0:
        return [0]
    if pow(D, (p - 1) // 2, p) != 1:
        return []
    if p % 4 == 3:
        r = pow(D, (p + 1) // 4, p)
    else:
        q, s = p - 1, 0
        while q % 2 == 0:
            q //= 2
            s += 1
        z = 2
        while pow(z, (p - 1) // 2, p) != p - 1:
            z += 1
        M, c0, t, r = s, pow(z, q, p), pow(D, q, p), pow(D, (q + 1) // 2, p)
        while t != 1:
            i, tt = 0, t
            while tt != 1:
                tt = tt * tt % p
                i += 1
            b2 = pow(c0, 1 << (M - i - 1), p)
            M, c0 = i, b2 * b2 % p
            t = t * c0 % p
            r = r * b2 % p
    return [r, (-r) % p]


def nsp_m4(n, p):
    """N_sp at m = 4, in O(n log p) -- no p^2 table, reaches n = 2^14 easily.

    Normalising a = 1, an orbit is (b,c,d) in mu_n^3 with 1+b+c+d = 0 and
    1+b^2+c^2+d^2 = 0.  Eliminating d = -1-b-c from the second equation gives the
    PLANE CONIC     b^2 + b c + c^2 + b + c + 1 = 0,
    absolutely irreducible, 6 monomials (so NOT a torsion translate of a subtorus,
    hence only finitely many torsion points in char 0 by Lang's theorem).  Its only
    char-0 point set in mu_{2^v} is the mu_4 coset {i,-1,-i}, contributing T = 6.
    Returns (N_sp, T) with G(0,0) = n*T/24 and N_sp = (T-6)/24."""
    els = mu(n, p)
    S = set(els.tolist())
    inv2 = (p + 1) // 2
    T = 0
    for b in els.tolist():
        for rt in set(sqrt_mod((-3 * b * b - 2 * b - 3) % p, p)):
            c = (-(b + 1) + rt) * inv2 % p
            d = (-1 - b - c) % p
            if c not in S or d not in S:
                continue
            if len({1, b, c, d}) != 4:
                continue
            T += 1
    assert (T - 6) % 24 == 0, (n, p, T)
    return (T - 6) // 24, T


def g00_charsum(n, p, m):
    """G(0,0) for ANY m, in O(p^2 m) -- no p^2 table, so it reaches (n,m,p) = (64,8,7489)
    where the DP would need 2.6 GB.  Since p1, p2 are ADDITIVE over elements,

        G(0,0) = (1/p^2) sum_{s,t in F_p}  e_m({ e_p(s x + t x^2) : x in mu_n })

    where e_m is the m-th elementary symmetric function of n unimodular numbers
    (cost O(nm) by the standard recursion).  The dilation symmetry (s,t) -> (c s, c^2 t)
    leaves the multiset invariant, so only (p-1)/n * p + O(p) evaluations are needed.
    Validated to ~1e-14 against the exact DP at (32,97,8), (32,449,8), (32,577,8),
    (32,641,8), (16,97,8)."""
    from sympy import factorint
    f = list(factorint(p - 1).keys())
    g = 2
    while not all(pow(g, (p - 1) // q, p) != 1 for q in f):
        g += 1
    h = pow(g, (p - 1) // n, p)
    els = [pow(h, i, p) for i in range(n)]
    E = np.exp(2j * np.pi * np.arange(p) / p)
    tot = 0.0 + 0j
    t = np.arange(p, dtype=np.int64)
    Ek = np.zeros((m + 1, p), dtype=np.complex128)
    Ek[0] = 1.0
    for x in els:                                    # s = 0 sector, weight 1
        w = E[(t * (x * x % p)) % p]
        for k in range(m, 0, -1):
            Ek[k] += Ek[k - 1] * w
    tot += Ek[m].sum()
    u = np.arange(p, dtype=np.int64)
    for j in range((p - 1) // n):                    # s != 0, orbit size n
        s0 = pow(g, j, p)
        s0sq = s0 * s0 % p
        Ek = np.zeros((m + 1, p), dtype=np.complex128)
        Ek[0] = 1.0
        for x in els:
            w = E[(s0 * x + u * (s0sq * (x * x % p) % p)) % p]
            for k in range(m, 0, -1):
                Ek[k] += Ek[k - 1] * w
        tot += n * Ek[m].sum()
    return tot.real / (p * p)


# ==================================================== STEP 1 -- the coding bound
# SEPARATION LEMMA.  If M != M' are m-subsets of mu_n with the same (e_1..e_w) then
# |M \ M'| >= w+1, so d_Hamming(M,M') >= 2(w+1).
#   Proof: f_M - f_{M'} = f_C * (f_S - f_{S'}) with C = M and M', S = M\M', S' = M'\M.
#   The left side has degree <= m-w-1 (top w+1 coefficients agree); deg f_C = m-|S| and
#   f_S - f_{S'} is nonzero, so m-|S| <= m-w-1, i.e. |S| >= w+1.
# Hence every fibre is a binary constant-weight code (length n, weight m, distance >= 2(w+1)),
# and the Plotkin/Johnson bound applies.

def johnson_bound(n, m, w):
    """Plotkin/Johnson bound on EVERY fibre: Lambda <= (w+1)n / ((w+1)n - m(n-m)).
    Returns None when the denominator is <= 0 (bound vacuous below the Plotkin point
    gamma = rho(1-rho)).  Verified against exact fibre maxima in ~60 cases, 0 failures."""
    den = (w + 1) * n - m * (n - m)
    return None if den <= 0 else (w + 1) * n / den


def stabiliser_orbit_size(z, n):
    """Orbit size of a fibre label z = (e_1,...,e_w) under the dilation e_j -> c^j e_j.
    Stab(z) = mu_{gcd(n, g)} with g = gcd{j : e_j != 0} (g = 0, gcd = n, when z = 0)."""
    from math import gcd
    g = 0
    for j, ej in enumerate(z, start=1):
        if ej != 0:
            g = gcd(g, j)
    return 1 if g == 0 else n // gcd(n, g)


def d0_of(w):
    """Least power of 2 exceeding w.  Char-0 solutions are unions of mu_{d0}-cosets,
    so Lambda_0 = C(n/d0, m/d0) when d0 | m (else 0).  At w = gamma*n this is O(1)."""
    d = 1
    while d <= w:
        d *= 2
    return d


def gv_constant_weight(n, m, t):
    """Gilbert-Varshamov lower bound  A(n, 2t, m) >= C(n,m) / sum_{i<t} C(m,i)C(n-m,i).

    Asymptotic exponent  R_GV(mu,gamma) = H(mu) - max_{xi<=gamma}[mu H(xi/mu)+(1-mu)H(xi/(1-mu))].
    PROPOSITION: R_GV(mu, mu(1-mu)) = 0 exactly -- put xi = mu(1-mu), then xi/mu = 1-mu and
    xi/(1-mu) = mu, so the bracket is mu H(1-mu) + (1-mu) H(mu) = H(mu).  Hence the GV threshold
    COINCIDES EXACTLY with the Plotkin/Johnson threshold gamma = mu(1-mu): combinatorics is sharp
    up to Johnson and exponential immediately beyond.  This is the barrier of note section 22."""
    den = sum(comb(m, i) * comb(n - m, i) for i in range(t))
    return comb(n, m) / den


if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["summary"]:
        summary()
        raise SystemExit
    if sys.argv[1:2] == ["deep"]:
        for (n, p, m) in CASES:
            deep(n, p, m)
        raise SystemExit
    validate()
    which = sys.argv[1:] if len(sys.argv) > 1 else None
    for (n, p, m) in CASES:
        if which and f"{n},{p},{m}" not in which:
            continue
        run(n, p, m)
