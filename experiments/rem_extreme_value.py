#!/usr/bin/env python3
"""
REM / log-correlated extreme-value route to the max-fibre bound.

Two landscapes:
  (II) FIBRE landscape  G(z) = fibre size at z=(e_1,...,e_w)  (the gas; max = open target).
  (I)  FREQUENCY landscape X(t,u) = |W(t,u)|^2 / n  over the (t,u)-plane (max ~ ln(p^2/n), known).

Decisive questions (lead with these):
 (2) TRUNCATED 2nd moment: N_L = #{z : G(z) >= L}.  P(max>=L) <= E[N_L]; success (REM) iff
     E[N_L^2] <= (1+o(1)) E[N_L]^2.  Is E[N_L^2] Fubini-equal to R_3?  R_3 = sum_z G(z)^2 reweights
     by size; N_L is an indicator above L.  Measure BOTH and their ratio to R_3 as L climbs the tail.
 (1) TWO-POINT CORRELATION C(z,z') of the fibre landscape vs a natural fibre distance; short-range /
     log-correlated => REM-universal; long-range => glassy.
 (3) is X=|W|^2 log-correlated (FHK signature)?

Exact enumeration of fibres; the ensemble is over the choice of prime p (per-p landscape) AND, for
correlation, over the fibre index z within one p.
"""
import sys, math, time, itertools
from math import comb
from collections import Counter, defaultdict
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from interior_band import subgroup, half_tables    # noqa: E402


def d0(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def fibre_keys_counts(n, p, m, w):
    """(unique fibre keys, fibre sizes) via numpy -- key = sum_j e_j p^{j-1}.  NB: only NONEMPTY
    fibres appear; the p^w - len(uk) remaining cells have size 0 and are accounted separately."""
    mu = subgroup(n, p); h = n//2
    H0, H1 = mu[:h], mu[h:]
    T0 = half_tables(H0, p, w); T1 = half_tables(H1, p, w)
    powp = np.array([p**j for j in range(w)], dtype=np.int64)
    parts = []
    for i in range(max(0, m-h), min(h, m)+1):
        U, _ = T0[i]; V, _ = T1[m-i]
        if len(U) == 0 or len(V) == 0:
            continue
        for s0 in range(0, len(U), 1024):
            Uc = U[s0:s0+1024]
            acc = np.zeros((len(Uc), len(V)), dtype=np.int64)
            for j in range(1, w+1):
                Ej = np.zeros((len(Uc), len(V)), dtype=np.int64)
                for a in range(j+1):
                    Ej += np.outer(Uc[:, a], V[:, j-a])
                acc += (Ej % p) * powp[j-1]
            parts.append(acc.ravel())
    keys = np.concatenate(parts); keys.sort()
    uk, cnt = np.unique(keys, return_counts=True)
    return uk, cnt, powp


def truncated_moments(sizes, p, w):
    """sizes: np.array of fibre sizes over ALL p^w cells (0 for empty). Return table over L."""
    total_cells = p**w
    occ = np.array(sizes, dtype=np.int64)
    R3 = int((occ.astype(np.int64)**2).sum())     # = sum_z G^2  (the FULL 2nd moment, ~R_3 scale)
    out = []
    mx = int(occ.max())
    A = occ.sum()/total_cells
    for L in range(1, mx+1):
        NL = int((occ >= L).sum())
        if NL == 0:
            break
        # E[N_L^2] over the SAME landscape's fibre-pairs is just NL^2 for one realisation; the
        # REM test is over the PRIME ensemble. For a single p we instead report the tail profile
        # and the size-reweighting: contribution of {G>=L} fibres to R_3.
        massL = int((occ[occ >= L]**2).sum())      # R_3-mass carried by fibres above L
        out.append((L, NL, massL, massL/R3 if R3 else 0.0))
    return dict(R3=R3, A=A, total_cells=total_cells, maxG=mx, table=out)


def ensemble_truncated(n, m, w, primes):
    """REM second-moment test ACROSS the prime ensemble: for each L, E_p[N_L] and E_p[N_L^2],
    ratio E[N_L^2]/E[N_L]^2 (->1 = independent extremes)."""
    per = []
    for p in primes:
        _, cnt, _ = fibre_keys_counts(n, p, m, w)
        per.append(cnt)
    mx = max(int(o.max()) for o in per)
    rows = []
    for L in range(1, mx+1):
        NL = np.array([int((o >= L).sum()) for o in per], float)
        if NL.mean() == 0:
            break
        rows.append((L, NL.mean(), (NL**2).mean(),
                     (NL**2).mean()/NL.mean()**2 if NL.mean() > 0 else float('nan'),
                     float((NL >= 1).mean())))
    return rows


def two_point(n, p, m, w, maxpairs=200000):
    """C(z,z') = correlation of G over fibre pairs vs distance. Distance: Hamming-in-(e_1..e_w),
    and |e-e'| in the last coord. We bin by #coords where e_j != e'_j."""
    keys, cntv, _ = fibre_keys_counts(n, p, m, w)
    vals = cntv.astype(float)
    # decode e-vectors
    E = np.zeros((len(keys), w), dtype=np.int64)
    kk = keys.copy()
    for j in range(w):
        E[:, j] = kk % p; kk //= p
    mean = vals.mean(); var = vals.var()
    # sample pairs, bin by hamming distance in e-space
    rng = np.random.default_rng(0)
    Nk = len(keys)
    hb = defaultdict(lambda: [0.0, 0])   # dist -> [sum (G-mean)(G'-mean), count]
    npairs = min(maxpairs, Nk*(Nk-1)//2)
    ii = rng.integers(0, Nk, npairs); jj = rng.integers(0, Nk, npairs)
    ok = ii != jj
    ii, jj = ii[ok], jj[ok]
    ham = (E[ii] != E[jj]).sum(axis=1)
    cc = (vals[ii]-mean)*(vals[jj]-mean)
    for d, c in zip(ham.tolist(), cc.tolist()):
        hb[d][0] += c; hb[d][1] += 1
    return mean, var, {d: (s/c if c else 0.0) for d, (s, c) in sorted(hb.items())}


def main():
    print("="*100)
    print("(2) TRUNCATED SECOND MOMENT vs R_3 -- does tail-truncation escape the size-reweighting?")
    print("="*100)
    # single-p tail profile: how much of R_3 mass sits above threshold L?
    for (n, p, k, m) in [(16, 17, 8, 10), (32, 97, 8, 11), (32, 97, 8, 12)]:
        w = m-k
        uk, cnt, _ = fibre_keys_counts(n, p, m, w)
        tm = truncated_moments(cnt, p, w)
        print(f"\n[n={n} p={p} m={m} w={w}] R_3=sum G^2={tm['R3']}  A={tm['A']:.3g}  maxG={tm['maxG']}")
        print(f"  {'L':>4} {'N_L=#{G>=L}':>12} {'R3-mass above L':>16} {'frac of R_3':>12}")
        for (L, NL, massL, frac) in tm['table']:
            if L in (1, 2, max(1, tm['maxG']//2), tm['maxG']) or L % max(1, tm['maxG']//6) == 0:
                print(f"  {L:>4} {NL:>12} {massL:>16} {frac:>12.4f}")

    print("\n" + "="*100)
    print("(2b) REM SECOND-MOMENT across the PRIME ensemble: E[N_L^2]/E[N_L]^2 -> 1 ?")
    print("="*100)
    for (n, k, m) in [(16, 8, 10), (16, 8, 11)]:
        w = m-k
        ps = [q for q in range(n*n, 6*n*n) if q % n == 1 and _isp(q)]
        rows = ensemble_truncated(n, m, w, ps)
        print(f"\n[n={n} m={m} w={w}]  {len(ps)} primes (full)")
        print(f"  {'L':>4} {'E[N_L]':>10} {'E[N_L^2]':>12} {'ratio':>8} {'P(max>=L)':>10}")
        for (L, e1, e2, ratio, pmax) in rows:
            print(f"  {L:>4} {e1:>10.2f} {e2:>12.1f} {ratio:>8.3f} {pmax:>10.3f}")

    print("\n" + "="*100)
    print("(1) TWO-POINT CORRELATION of the fibre landscape G(z) vs Hamming distance in e-space")
    print("="*100)
    for (n, p, k, m) in [(16, 17, 8, 10), (32, 97, 8, 11)]:
        w = m-k
        mean, var, corr = two_point(n, p, m, w)
        print(f"\n[n={n} p={p} m={m} w={w}] mean G={mean:.3f} var={var:.3f}")
        print("  hamming-dist : C(z,z')  (should ->0 fast if short-range / REM-universal)")
        for d, c in corr.items():
            print(f"    d={d}: {c:>10.4f}  (normalised {c/var if var else 0:>7.4f})")


def _isp(m):
    if m < 2: return False
    d = 2
    while d*d <= m:
        if m % d == 0: return False
        d += 1
    return True


if __name__ == "__main__":
    main()
