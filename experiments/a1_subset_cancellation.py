#!/usr/bin/env python3
r"""(♠) census: K(j)=max_v|B(v,j)|/√c_j for j-subset sums on μ_N.

Also measures clumpiness of r_j:
  max_r, F_r=Var(r_j)/(c_j/p), collision fraction
and the recurrence residual vs trivial triangle
  B_N(j) = B_{N-1}(j) + ψ(v g) B_{N-1}(j-1).

Goal: see whether (♠) with K≤3 holds off FALSE/⋆, how K grows in j,
and whether failures track max r_j (additive clumping of μ_N subset sums).
"""
from __future__ import annotations

import itertools
import math
import sys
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


def subset_sum_hist(Gamma: np.ndarray, k: int, p: int) -> np.ndarray:
    r = np.zeros(p, dtype=np.float64)
    if k < 0 or k > len(Gamma):
        return r
    if k == 0:
        r[0] = 1.0
        return r
    for S in itertools.combinations(range(len(Gamma)), k):
        r[int(Gamma[list(S)].sum() % p)] += 1.0
    return r


def analyze_cell(p: int, n: int, m: int | None = None):
    N = n // 2
    Gamma = mu_n(p, N)
    rows = []
    for j in range(1, N // 2 + 1):
        c = math.comb(N, j)
        r = subset_sum_hist(Gamma, j, p)
        B = np.fft.fft(r)
        mag = np.abs(B[1:])
        maxB = float(mag.max())
        K = maxB / math.sqrt(c)
        L = maxB / math.sqrt(c * p)
        lam = c / p
        F_r = float(r.var()) / lam if lam else float("nan")
        max_r = int(r.max())
        # collisions: mass on bins with r≥2
        coll_mass = float(r[r >= 2].sum())
        coll_frac = coll_mass / c if c else 0.0
        rows.append(dict(
            j=j, c=c, K=K, L=L, F_r=F_r, max_r=max_r, coll_frac=coll_frac,
            rmsK=float(np.sqrt(np.mean(mag ** 2) / c)),
        ))
    # mid j for m if given
    mid = None
    if m is not None:
        mid = rows[m // 2 - 1] if m // 2 >= 1 else rows[0]
    return dict(p=p, n=n, N=N, rows=rows, mid=mid,
                Kmax=max(r["K"] for r in rows),
                K1=rows[0]["K"])


def check_recurrence(p: int, N: int, j: int, n_checks: int = 20):
    """Verify B_Γ(j)=B_{Γ\\g}(j)+ψ(vg)B_{Γ\\g}(j-1) and measure |sum| vs |a|+|b|."""
    Gamma = mu_n(p, N)
    g = int(Gamma[-1])
    G0 = Gamma[:-1]
    rN = subset_sum_hist(Gamma, j, p)
    rA = subset_sum_hist(G0, j, p)
    rB = subset_sum_hist(G0, j - 1, p)
    BN = np.fft.fft(rN)
    BA = np.fft.fft(rA)
    BB = np.fft.fft(rB)
    twopi = 2 * math.pi / p
    # ψ(v g) * BB[v]
    phase = np.exp(1j * twopi * ((np.arange(p) * g) % p))
    pred = BA + phase * BB
    err = float(np.max(np.abs(BN - pred)))
    # cancellation ratio at nontrivial v: |BN| / (|BA|+|BB|)
    ratios = []
    rng = np.random.default_rng(p + N + j)
    vs = rng.choice(np.arange(1, p), size=min(n_checks, p - 1), replace=False)
    for v in vs:
        denom = abs(BA[v]) + abs(BB[v])
        if denom > 1e-12:
            ratios.append(abs(BN[v]) / denom)
    return err, float(np.mean(ratios)) if ratios else float("nan"), float(np.min(ratios)) if ratios else float("nan")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 96)
    print("(♠) K(j)=max|B(v,j)|/√C(N,j) on μ_N")
    print("=" * 96)

    CELLS = [
        ("EDGE", 16, 8, 17),
        ("LIQUID", 20, 10, 41),
        ("EDGE", 20, 10, 61),
        ("LIQUID", 24, 12, 73),
        ("FALSE", 24, 12, 193),
        ("LIQUID", 32, 8, 193),
        ("LIQ⋆", 32, 8, 97),
        ("FALSE", 32, 8, 353),
        ("LIQUID", 32, 8, 257),
    ]

    print(f"{'tag':7s} {'cell':14s} {'K1':5s} {'Kmid':5s} {'Kmax':5s} "
          f"{'Fmid':5s} {'maxr':4s} {'coll%':5s} {'rec cancel':9s}")

    rows_out = []
    for tag, n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        print(f"# {tag} ({n},{m},{p})...", flush=True)
        t1 = time.time()
        a = analyze_cell(p, n, m)
        jmid = m // 2
        mid = next(r for r in a["rows"] if r["j"] == jmid)
        err, mean_c, min_c = check_recurrence(p, a["N"], jmid)
        a.update(tag=tag, m=m, rec_err=err, rec_mean=mean_c, rec_min=min_c, midrow=mid)
        rows_out.append(a)
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {a['K1']:5.2f} {mid['K']:5.2f} "
              f"{a['Kmax']:5.2f} {mid['F_r']:5.1f} {mid['max_r']:4d} "
              f"{100*mid['coll_frac']:5.1f} {mean_c:5.2f}/{min_c:4.2f}  "
              f"[{time.time()-t1:.1f}s err={err:.0e}]")

    # K(j) profile for one liquid vs false at n=24
    print("\n--- K(j) profile n=24: LIQUID p=73 vs FALSE p=193 ---")
    for a in rows_out:
        if a["n"] == 24:
            prof = " ".join(f"{r['j']}:{r['K']:.2f}" for r in a["rows"])
            print(f"  p={a['p']}: {prof}")

    print("\n--- K(j) profile n=32 ---")
    for a in rows_out:
        if a["n"] == 32:
            prof = " ".join(f"{r['j']}:{r['K']:.2f}" for r in a["rows"])
            print(f"  {a['tag']:7s} p={a['p']}: {prof}")

    print("\nVERDICT")
    print("  (♠) candidate: K(j)≤3 for all j≤N/2 off exceptional primes.")
    for a in rows_out:
        mid = a["midrow"]
        ok3 = a["Kmax"] <= 3.0 + 1e-9
        ok35 = a["Kmax"] <= 3.5
        print(f"  {a['tag']:7s} ({a['n']},{a['m']},{a['p']}): Kmax={a['Kmax']:.2f} "
              f"Kmid={mid['K']:.2f} F={mid['F_r']:.1f} "
              f"{'K≤3' if ok3 else ('K≤3.5' if ok35 else 'K>3.5')}")

    print(f"\nDone in {time.time()-t0:.1f}s")
