#!/usr/bin/env python3
r"""Extend criterion (A): dens floor validation + false-liquid character diagnosis.

Uses FFT of the syndrome histogram so all A(u,v) cost O(p² log p), not O(p² C).
"""
from __future__ import annotations

import itertools
import math
import time

import numpy as np


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primitive_root(p: int) -> int:
    fac, nn, q = [], p - 1, 2
    while q * q <= nn:
        if nn % q == 0:
            fac.append(q)
            while nn % q == 0:
                nn //= q
        q += 1
    if nn > 1:
        fac.append(nn)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def mu_n(p: int, n: int) -> np.ndarray:
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return np.array(out, dtype=np.int64)


def syndrome_hist(p, n, m):
    H = mu_n(p, n)
    H2 = (H * H) % p
    C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    hist = np.zeros((p, p), dtype=np.float64)
    s1 = H[C].sum(1) % p
    s2 = H2[C].sum(1) % p
    np.add.at(hist, (s1, s2), 1.0)
    return hist, math.comb(n, m)


def fibre_from_hist(hist, p):
    flat = hist.ravel().copy()
    g0 = flat[0]
    flat[0] = 0.0
    # mean/var over p²−1 nonzero syndrome slots (include empties)
    sites = np.delete(flat, 0)
    lam = float(sites.mean())
    var = float(sites.var())
    F = var / lam if lam else float("nan")
    dens = lam / (2 * math.log(p))
    return dict(lam=lam, F=F, dens=dens, Nbar=int(sites.max()), g0=g0)


def A_via_fft(hist):
    """A(u,v) = sum_{s1,s2} G(s1,s2) exp(2πi (u s1+v s2)/p) = FFT2(G)."""
    return np.fft.fft2(hist)


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 92)
    print("DENS-FLOOR VALIDATION + FALSE-LIQUID CHARACTER DIAGNOSIS (FFT)")
    print("=" * 92)

    print("\n(1) FANO vs DENS")
    designs = [(20, 10), (24, 12), (32, 8)]
    rows = []
    for n, m in designs:
        lim = 12_000_000 if n >= 32 else 4_000_000
        if math.comb(n, m) > lim:
            continue
        pmax = 500 if n < 32 else 420
        for p in range(n + 1, pmax):
            if is_prime(p) and (p - 1) % n == 0:
                hist, Cnm = syndrome_hist(p, n, m)
                st = fibre_from_hist(hist, p)
                st.update(p=p, n=n, m=m, Cnm=Cnm, hist=hist)
                rows.append(st)

    def band(d):
        if d >= 15:
            return "d≥15"
        if d >= 10:
            return "d10-15"
        if d >= 8:
            return "d8-10"
        if d >= 6:
            return "d6-8"
        if d >= 1.5:
            return "marg"
        return "sparse"

    print(f"{'band':7s} {'(n,m,p)':14s} {'dens':7s} {'F':6s} {'F<1':4s}")
    by_band = {k: [] for k in ["d≥15", "d10-15", "d8-10", "d6-8"]}
    for r in sorted(rows, key=lambda x: -x["dens"]):
        b = band(r["dens"])
        if b not in by_band:
            continue
        by_band[b].append(r)
        print(f"{b:7s} ({r['n']:2d},{r['m']:2d},{r['p']:4d}) {r['dens']:7.2f} "
              f"{r['F']:6.2f} {'YES' if r['F']<1 else 'NO'}")

    print("\nBAND SUMMARY")
    for b in ["d≥15", "d10-15", "d8-10", "d6-8"]:
        rs = by_band[b]
        if not rs:
            print(f"  {b}: empty")
            continue
        n_ok = sum(r["F"] < 1 for r in rs)
        Fs = [r["F"] for r in rs]
        print(f"  {b}: {n_ok}/{len(rs)} F<1  F∈[{min(Fs):.2f},{max(Fs):.2f}]")

    false = [r for r in rows if r["dens"] >= 6 and r["F"] >= 1]
    print(f"  false liquids dens≥10: {sum(1 for r in false if r['dens']>=10)}")
    print(f"  false liquids dens≥6:  {len(false)}")

    print("\n(2) TOP CHARACTERS VIA FFT (false liquids + liquid controls)")
    # pick targets
    targets = [("FALSE", r) for r in false]
    for r in rows:
        if r["F"] < 1 and r["dens"] >= 10 and r["n"] in (24, 32):
            targets.append(("LIQUID", r))
        if sum(1 for k, _ in targets if k == "LIQUID") >= 4:
            break

    for kind, r in targets:
        A = A_via_fft(r["hist"])
        mag2 = np.abs(A) ** 2
        mag2[0, 0] = 0.0  # drop trivial
        # identity check: Var formula
        var_from_A = mag2.sum() / (r["p"] ** 4)
        lam0 = r["Cnm"] / (r["p"] ** 2)
        F0 = var_from_A / lam0 if lam0 else float("nan")
        flat = mag2.ravel()
        idx = np.argpartition(flat, -6)[-6:]
        idx = idx[np.argsort(flat[idx])[::-1]]
        print(f"\n  [{kind}] n={r['n']} m={r['m']} p={r['p']} dens={r['dens']:.2f} "
              f"F_fibre={r['F']:.2f} F0_from_FFT={F0:.2f}")
        Cnm = r["Cnm"]
        total_nt = float(mag2.sum())
        for j, ix in enumerate(idx):
            u, v = divmod(int(ix), r["p"])  # wait ravel is C-order: index = u*p+v
            # numpy ravel C-order: index = u * p + v for shape (p,p) with axes (s1,s2)
            # FFT axes match: A[u,v]
            u = int(ix) // r["p"]
            v = int(ix) % r["p"]
            m2 = float(mag2[u, v])
            print(f"    #{j+1} (u,v)=({u},{v})  |A|²/C={m2/Cnm:10.2f}  "
                  f"frac_of_nt_mass={m2/total_nt:6.2%}  "
                  f"{'axis-u' if v==0 else 'axis-v' if u==0 else 'mixed'}")
        top1 = float(flat[idx[0]])
        print(f"    top1 share of nontrivial Σ|A|²: {top1/total_nt:.2%}")
        print(f"    coherent scale C={Cnm}; random scale |A|²/C~1")

    print(f"\nDone in {time.time()-t0:.1f}s")
