#!/usr/bin/env python3
"""The Fourier-frame measurement batch (ORCH_the_fibre_structure.md,
ORCH_the_mean_not_the_max.md, ORCH_the_quantifier_barrier.md).

  --maxp     ITEM 1: three-hypothesis adjudication of B = max_{t!=0} |P(t)|,
             P(t) = prod_i (1 + 2 cos(2 pi t x^i / p)), at m = 8, 12, 16, 20,
             ~20 primes per m across sizes.  Hypotheses: (a) B polynomial in m,
             (b) large-deviation  log B ~ m s*, I(s*) = log((p-1)/2m)/m,
             (c) trivial cap  m log 3.  Plus argmax-orbit anatomy.
  --fibre    ITEM 2: the fibre profile v -> p(v): histogram of X_p across the
             family at m = 16, 24 (m = 32 read from the census state file).
  --quinary  ITEM 3: Q_p / 3^m directly (weighted quinary relations,
             r(0)=3, r(+-1)=2, r(+-2)=1) at m = 16, 20, 24, both lambda
             regimes where affordable.
  --hverify  ITEM 4: five hand-arithmetic verifications: (a) Var(lambda) =
             pi^2/9, (b) Fourier coefficients b_k, (c) prod_{t!=0} P(t) = 1
             exactly at small primes, (d) the coboundary 2log|P| = l(3C)-l(C)
             and per-<3>-orbit conservation, (e) the Hankel gate at m = 8.

Exact integer arithmetic wherever the claim is exact; floats only where the
object itself is archimedean (P, lambda, logs).
"""
import argparse
import os
import sys
import time
from collections import Counter
from math import comb, cos, log, log2, pi, sin

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exceptional_primes_batch import (  # noqa: E402
    is_prime, order_elem, primes_1_mod,
)

SCRATCH = os.environ.get("T5_SCRATCH", "/tmp")


# ----------------------------------------------------------------- shared bits


def log_abs_P(m, p, x):
    """log|P(t)| for all t in 1..p-1, as a float64 array (index t-1).
    Cost m*p transcendental ops, memory ~2 arrays of length p-1."""
    t = np.arange(1, p, dtype=np.int64)
    acc = np.zeros(p - 1)
    xi = 1
    with np.errstate(divide="ignore"):
        for _ in range(m):
            a = (t * xi) % p
            acc += np.log(np.abs(1.0 + 2.0 * np.cos((2.0 * np.pi / p) * a)))
            xi = (xi * x) % p
    return acc


def ld_model(m, ncosets, ngrid=1 << 20):
    """Large-deviation prediction for log B (in nats): m * s*, where
    I(s*) = log(ncosets)/m, I = Legendre transform of log T(beta),
    T(beta) = (1/2pi) int |1+2cos theta|^beta dtheta.  Computed by midpoint
    quadrature in log-space and bisection in beta."""
    th = (np.arange(ngrid) + 0.5) * (2 * np.pi / ngrid)
    lam = np.log(np.abs(1.0 + 2.0 * np.cos(th)))
    R = log(ncosets) / m

    def sI(beta):
        w = beta * lam
        mx = w.max()
        e = np.exp(w - mx)
        Z = e.mean()
        s = float((lam * e).mean() / Z)          # K'(beta) = E_beta[lambda]
        K = mx + log(Z)                          # log T(beta)
        return s, beta * s - K                   # (s, I(s))

    lo, hi = 1e-6, 4.0
    while sI(hi)[1] < R:
        hi *= 2
        if hi > 1e7:
            return m * log(3)                    # saturated at the cap
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if sI(mid)[1] < R:
            lo = mid
        else:
            hi = mid
    return m * sI(0.5 * (lo + hi))[0]


# ------------------------------------------------------------- ITEM 1: max |P|


def maxp():
    print("=" * 96)
    print("ITEM 1: B = max_{t!=0} |P(t)| — three-hypothesis adjudication")
    print("=" * 96)
    print("  hypotheses for log2 B:  (a) poly in m [O(log m) bits]   "
          "(b) LD model m*s*/ln2   (c) cap m*log2(3)")
    print()
    print(f"  {'m':>3} {'p':>10} {'log2 p':>7} {'log2 B':>8} {'LD pred':>8} "
          f"{'cap':>7} {'B/LD':>6} {'near0':>6} {'min|a|/p':>9} "
          f"{'d(1/3)':>7} {'profile of argmax orbit |a_i|/p (sorted, first 6)'}")
    rows = []
    for m in (8, 12, 16, 20):
        for size in (30_000, 100_000, 300_000, 1_000_000, 3_000_000):
            plist = primes_1_mod(2 * m, size, size * 3, 4)
            for p in plist[:4]:
                x = order_elem(p, 2 * m)
                t0 = time.time()
                la = log_abs_P(m, p, x)
                i = int(np.argmax(la))
                B = float(la[i])
                tstar = i + 1
                pred = ld_model(m, (p - 1) // (2 * m))
                cap = m * log(3)
                # anatomy of the argmax orbit
                a = [(tstar * pow(x, k, p)) % p for k in range(m)]
                fr = sorted(min(v, p - v) / p for v in a)
                near0 = sum(1 for f in fr if f < 0.125)
                d3 = min(abs(f - 1 / 3) for f in fr)
                rows.append((m, p, B, pred, cap))
                print(f"  {m:>3} {p:>10} {log2(p):>7.2f} {B/log(2):>8.3f} "
                      f"{pred/log(2):>8.3f} {cap/log(2):>7.2f} "
                      f"{B/pred if pred else 0:>6.3f} {near0:>4}/{m:<2} "
                      f"{fr[0]:>9.5f} {d3:>7.4f} "
                      f"{' '.join(f'{f:.4f}' for f in fr[:6])}"
                      f"   [{time.time()-t0:.0f}s]", flush=True)
    print()
    print("  residual summary (log2 B - prediction, in bits):")
    for m in (8, 12, 16, 20):
        rs = [(r[2] - r[3]) / log(2) for r in rows if r[0] == m]
        rc = [(r[2] - r[4]) / log(2) for r in rows if r[0] == m]
        rb = [r[2] / log(2) for r in rows if r[0] == m]
        if rs:
            print(f"    m={m:>2}: log2 B in [{min(rb):.2f}, {max(rb):.2f}]  "
                  f"vs LD: mean {np.mean(rs):+.2f} sd {np.std(rs):.2f}  "
                  f"vs cap: mean {np.mean(rc):+.2f}")
    return rows


# --------------------------------------------------------- ITEM 2: fibre profile


def half_sums_mult(mult, p):
    """All sums sum_i v_i * mult[i] mod p over ternary v, as int64 array."""
    vals = np.zeros(1, dtype=np.int64)
    for c in mult:
        c = int(c % p)
        step = np.array([p - c, 0, c], dtype=np.int64) % p
        vals = (vals[:, None] + step[None, :]).ravel() % p
    return vals


def count_ternary_m(m, mult, p):
    """X_p + 1 by meet-in-the-middle, exact."""
    h = m // 2
    A = np.sort(half_sums_mult(mult[:h], p))
    Bv = (-half_sums_mult(mult[h:], p)) % p
    lo = np.searchsorted(A, Bv, side="left")
    hi = np.searchsorted(A, Bv, side="right")
    return int((hi - lo).sum())


def fibre():
    print("=" * 96)
    print("ITEM 2: the fibre profile — histogram of X_p across the family")
    print("=" * 96)
    print("  TORSION CAVEAT, hit head-on by the first run: 2m = 48 is not a 2-power,")
    print("  phi(48) = 16 < 24, so 1 - x^8 + x^16 = 0 IDENTICALLY and its 8 disjoint")
    print("  shifts force X_p >= 3^8 - 1 = 6560 at EVERY prime (measured: exactly")
    print("  6560 at 260/260 primes near 1.5e10, excess 0).  The m = 24 fibre is only")
    print("  meaningful as floor + excess; the excess's effective lambda is set by the")
    print("  rank-16 image lattice, not by 3^24/p.  Clean (2-power) cells: m = 8, 16, 32.")
    print()
    results = {}
    # (m, lo, hi, want, forced_floor)  -- nu = lambda/2m matched to ~1 vs census
    cells = ((8, 260, 590, 99, 0),
             (16, 1_300_000, 1_400_000, 250, 0),
             (16, 2_000_000, 2_600_000, 800, 0),
             (24, 2_260_000, 2_900_000, 250, 3 ** 8 - 1))
    for m, lo, hi, want, floor in cells:
        t0 = time.time()
        lam0 = (3 ** m - 1) / ((lo + hi) / 2)
        plist = primes_1_mod(2 * m, lo, hi, want)
        Xs = []
        for p in plist:
            x = order_elem(p, 2 * m)
            mult = [pow(x, i, p) for i in range(m)]
            Xs.append(count_ternary_m(m, mult, p) - 1)
        if floor:
            below = sum(1 for X in Xs if X < floor)
            print(f"  m={m}: forced floor {floor}: X_p >= floor at "
                  f"{len(Xs)-below}/{len(Xs)} primes"
                  + (f"  ({below} BELOW — impossible)" if below else "")
                  + "; reporting the EXCESS X_p - floor, orbit size 48")
            Xs = [X - floor for X in Xs]
        results[(m, lo)] = (plist, Xs, floor)
        print(f"  m={m}: {len(Xs)} primes in [{lo:.3g},{hi:.3g}], "
              f"naive lambda ~ {lam0:.1f}  [{time.time()-t0:.0f}s]", flush=True)
    # m = 32 from the census state
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from m32_census import load_merged
        st = load_merged()
        if st["X"]:
            results[(32, 0)] = (st["primes"], st["X"], 0)
            print(f"  m=32: {len(st['X'])} primes from the census state file")
    except Exception as e:  # noqa: BLE001
        print(f"  m=32 census state unavailable: {e}")
    print()
    print(f"  {'m':>3} {'N':>5} {'lambda':>8} {'nu':>6} {'mean X':>9} {'max X':>7} "
          f"{'max/mean':>8} {'max Z':>6} {'P[X=f]':>7} "
          f"{'Poisson':>8}  Z-histogram (Z: count | Poisson expectation)")
    from exceptional_primes_batch import pois_pmf
    for key in sorted(results):
        m, _ = key
        ps, Xs, floor = results[key]
        N = len(Xs)
        b = 2 * m
        lam = np.mean([(3 ** m - 1) / p for p in ps])
        if floor:
            lam = np.mean([3.0 ** 16 / p for p in ps])   # image-lattice mass
        Zs = [X // b for X in Xs]
        bad = sum(1 for X in Xs if X % b)
        nu = lam / b
        pz = pois_pmf(nu, max(max(Zs) + 1, 2))
        hist = Counter(Zs)
        htxt = "  ".join(f"{z}:{hist[z]}|{N*pz[z]:.1f}"
                         for z in sorted(hist)[:9])
        print(f"  {m:>3} {N:>5} {lam:>8.1f} {nu:>6.2f} {np.mean(Xs):>9.1f} "
              f"{max(Xs):>7} "
              f"{max(Xs)/np.mean(Xs) if np.mean(Xs) else 0:>8.2f} "
              f"{max(Zs):>6} {sum(1 for X in Xs if X==0)/N:>7.3f} "
              f"{pz[0]:>8.3f}  {htxt}")
        if bad:
            print(f"      WARNING: {bad} records violate 2m | X"
                  + (" (X here = excess over the forced floor)" if floor else ""))
        surv = [(z, sum(1 for Z in Zs if Z >= z)) for z in range(1, max(Zs) + 1)]
        stx = "  ".join(f"P[Z>={z}]={c/N:.4f}" for z, c in surv[:6])
        if stx:
            print(f"      tail: {stx}")
    return results


# --------------------------------------------------------- ITEM 3: quinary Q_p


RVAL = {0: 3, 1: 2, -1: 2, 2: 1, -2: 1}


def quin_half(mult, p):
    """(values, weights) of all quinary half-sums with weight prod r(u_i)."""
    vals = np.zeros(1, dtype=np.int64)
    wts = np.ones(1, dtype=np.int64)
    for c in mult:
        c = int(c % p)
        step = np.array([(-2 * c) % p, (-c) % p, 0, c % p, (2 * c) % p],
                        dtype=np.int64)
        wstep = np.array([1, 2, 3, 2, 1], dtype=np.int64)
        vals = (vals[:, None] + step[None, :]).ravel() % p
        wts = (wts[:, None] * wstep[None, :]).ravel()
    return vals, wts


def collapse(vals, wts):
    """Sorted unique values with summed weights."""
    idx = np.argsort(vals, kind="stable")
    v = vals[idx]
    w = wts[idx]
    del idx
    edge = np.empty(v.size, dtype=bool)
    edge[0] = True
    np.not_equal(v[1:], v[:-1], out=edge[1:])
    starts = np.flatnonzero(edge)
    uv = v[starts]
    uw = np.add.reduceat(w, starts)
    return uv, uw


def quin_half_packed(mult, p):
    """All quinary half-sums, PACKED as (value << 20) | weight, weight =
    prod r(u_i) <= 3^12 < 2^20.  Needs p < 2^43.  Memory-lean: one array."""
    assert p < (1 << 43) and 3 ** len(mult) < (1 << 20)
    packed = np.array([0 << 20 | 1], dtype=np.int64)   # value 0, weight 1
    for c in mult:
        c = int(c % p)
        step = np.array([(-2 * c) % p, (-c) % p, 0, c % p, (2 * c) % p],
                        dtype=np.int64)
        wstep = np.array([1, 2, 3, 2, 1], dtype=np.int64)
        v = packed >> 20
        w = packed & ((1 << 20) - 1)
        packed = ((((v[:, None] + step[None, :]) % p) << 20)
                  | (w[:, None] * wstep[None, :])).ravel()
        del v, w
    return packed


def quinary_Q(m, p, x):
    """Q_p = (weighted # nonzero quinary relations), exact.  Memory-lean:
    packed sort of half A, cumsum of weights, chunked searchsorted of half B."""
    mult = [pow(x, i, p) for i in range(m)]
    h = m // 2
    A = quin_half_packed(mult[:h], p)
    A.sort()
    wA = A & ((1 << 20) - 1)
    cw = np.zeros(A.size + 1, dtype=np.int64)
    np.cumsum(wA, out=cw[1:])
    del wA
    # half B = 2 leading coords (25 combos) x suffix array
    suf = quin_half_packed(mult[h + 2:], p) if m - h - 2 > 0 else \
        np.array([0 << 20 | 1], dtype=np.int64)
    c0, c1 = int(mult[h] % p), int(mult[h + 1] % p)
    N2 = 0
    vs = suf >> 20
    ws = suf & ((1 << 20) - 1)
    for u0 in (-2, -1, 0, 1, 2):
        for u1 in (-2, -1, 0, 1, 2):
            off = (u0 * c0 + u1 * c1) % p
            wf = RVAL[u0] * RVAL[u1]
            tgt = (p - (vs + off) % p) % p          # need A-value == tgt
            lo = np.searchsorted(A, tgt << 20)
            hi = np.searchsorted(A, (tgt << 20) | ((1 << 20) - 1), side="right")
            wsum = cw[hi] - cw[lo]                  # summed A-weights per target
            # wsum*ws <= 9^12 * 3^10 ~ 1.7e16 and the true total is <= N_2
            # (~1e14 at worst here), so int64 is exact throughout.
            N2 += wf * int((wsum * ws).sum())
    return N2 - 3 ** m          # subtract u = 0 (weight 3^m)


def quinary():
    print("=" * 96)
    print("ITEM 3: the quinary energy Q_p / 3^m — the entire conditionality of "
          "X_p <= 3^(m/2) sqrt(1 + Q_p/3^m)")
    print("=" * 96)
    print("  E[Q_p] ~ 9^m/p for the generic part (per-coordinate weight mass "
          "3+2+2+1+1 = 9), i.e. E[Q_p]/3^m ~ 3^m/p = lambda.")
    print("  TORSION FLOORS at non-2-power 2m (kernel of the Q-linear dependence")
    print("  among x^0..x^(m-1), forced at EVERY prime):")
    f20 = 309 ** 4 - 243 ** 4
    f24 = 45 ** 8 - 27 ** 8
    print(f"    m=20: Q >= 309^4 - 243^4 = {f20}  -> Q/3^20 >= {f20/3**20:.4f}")
    print(f"    m=24: Q >= 45^8 - 27^8 = {f24}  -> Q/3^24 >= {f24/3**24:.4f}")
    print("  so at non-2-power m the quinary energy does NOT vanish as lambda -> 0;")
    print("  the prize-relevant clean statement lives at 2-power m (here m = 16).")
    print()
    print(f"  {'m':>3} {'p':>13} {'lambda':>9} {'Q_p':>14} {'Q_p/3^m':>10} "
          f"{'X_p':>6} {'X^2-X':>8} {'X^2-X<=Q':>9}")
    cells = ((16, 2_000_000, 2_600_000, 30),        # lambda ~ 19
             (16, 4_200_000_000, 4_230_000_000, 30),  # lambda ~ 0.01
             (20, 60_000_000, 70_000_000, 25),        # lambda ~ 54
             (20, 350_000_000_000, 350_600_000_000, 15),  # lambda ~ 0.01
             (24, 14_900_000_000, 15_400_000_000, 5))     # lambda ~ 19
    stats = {}
    for m, lo, hi, want in cells:
        plist = primes_1_mod(2 * m, lo, hi, want)
        qs = []
        for p in plist:
            t0 = time.time()
            x = order_elem(p, 2 * m)
            Q = quinary_Q(m, p, x)
            mult = [pow(x, i, p) for i in range(m)]
            X = count_ternary_m(m, mult, p) - 1
            lam = (3 ** m - 1) / p
            qs.append(Q / 3 ** m)
            print(f"  {m:>3} {p:>13} {lam:>9.4f} {Q:>14} {Q/3**m:>10.4f} "
                  f"{X:>6} {X*X-X:>8} {'OK' if X*X - X <= Q else 'VIOLATED'}"
                  f"   [{time.time()-t0:.0f}s]", flush=True)
        if qs:
            stats[(m, lo)] = (np.mean(qs), max(qs),
                              np.mean([(3 ** m - 1) / p for p in plist]))
    print()
    print("  summary: mean and max of Q_p/3^m vs lambda")
    for (m, lo), (mn, mx, lam) in stats.items():
        print(f"    m={m:>2} lambda~{lam:>8.4f}: mean Q/3^m = {mn:>9.4f} "
              f"(ratio to lambda {mn/lam:>6.3f}),  max = {mx:>9.4f}")
    # cross-check the counter against Parseval at one small prime
    print()
    print("  cross-check: N_2 = (1/p) sum_t P(t)^2 (float) vs exact, m=8")
    for p in primes_1_mod(16, 5_000, 40_000, 2):
        x = order_elem(p, 16)
        Q = quinary_Q(8, p, x)
        la = log_abs_P(8, p, x)
        s = float(np.exp(2 * la).sum()) + 9.0 ** 8   # add t = 0 term
        n2f = s / p
        print(f"    p={p}: exact N_2 = {Q + 3**8}, Parseval float = {n2f:.2f} "
              f"-> {'AGREE' if abs(n2f - (Q + 3**8)) < 0.5 else 'DISAGREE'}")


# ------------------------------------------------- ITEM 4: hand-arithmetic checks


def hverify():
    print("=" * 96)
    print("ITEM 4: verification of the notes' hand arithmetic")
    print("=" * 96)

    # (a) Var(lambda) = pi^2/9
    N = 1 << 24
    th = (np.arange(N) + 0.5) * (2 * np.pi / N)
    lam = np.log(np.abs(1.0 + 2.0 * np.cos(th)))
    mean = float(lam.mean())
    var = float((lam * lam).mean())
    tgt = pi * pi / 9
    print(f"  (a) E[lambda] = {mean:+.2e} (Mahler: 0);  Var = {var:.10f} vs "
          f"pi^2/9 = {tgt:.10f}  diff {var-tgt:+.2e}  -> "
          f"{'CONFIRMED' if abs(var - tgt) < 1e-5 else 'MISMATCH'}")
    print(f"      SD(lambda) = {var**0.5:.6f} vs pi/3 = {pi/3:.6f}; "
          f"cap log 3 = {log(3):.6f}")

    # (b) Fourier coefficients by FFT
    c = np.fft.rfft(lam) / N
    print("  (b) b_k = 2*Re(c_k) vs claimed 1/k (3 nmid k), -2/k (3 | k):")
    ok = True
    for k in list(range(1, 13)) + [24, 27]:
        got = 2 * float(c[k].real)
        want = (-2 / k) if k % 3 == 0 else (1 / k)
        ok &= abs(got - want) < 1e-4
        if k <= 9 or not abs(got - want) < 1e-4:
            print(f"      k={k:>2}: FFT {got:+.6f}  claimed {want:+.6f}  "
                  f"diff {got-want:+.1e}")
    print(f"      k up to 27: {'CONFIRMED' if ok else 'MISMATCH'}")

    # (c) prod_{t!=0} P(t) = 1 exactly
    print("  (c) prod_(t!=0) P(t) = N(1+zeta_p+zeta_p^2)^m = 1:")
    print("      exact: N(u) = Res(Phi_p, z^2+z+1) = Phi_p(w)Phi_p(w^2), "
          "w = zeta_3.")
    print("      In Z[w]/(w^2+w+1): Phi_p(w) = (w^p-1)/(w-1) = 1 if p=1 mod 3, "
          "-w^2 if p=2 mod 3;")
    print("      either way the product of the conjugate pair is 1.  EXACT, "
          "for every p != 3.")
    for m, p in ((8, 97), (8, 113), (16, 449)):
        x = order_elem(p, 2 * m)
        la = log_abs_P(m, p, x)
        s = float(la.sum())
        print(f"      numeric m={m}, p={p}: sum_t log|P(t)| = {s:+.3e} "
              f"(float64 roundoff scale ~1e-10) -> "
              f"{'CONFIRMED' if abs(s) < 1e-6 * p else 'MISMATCH'}")

    # (d) the coboundary and per-<3>-orbit conservation
    print("  (d) 2 log|P(t)| = l(3C) - l(C), l(C) = sum_(a in C) log(2 sin pi a/p):")
    for m, p in ((8, 97), (16, 449)):
        x = order_elem(p, 2 * m)
        H = set()
        h = 1
        for _ in range(2 * m):
            H.add(h)
            h = (h * x) % p
        # coset reps and l-values
        reps = []
        seen = set()
        for t in range(1, p):
            if t not in seen:
                C = {(t * hh) % p for hh in H}
                seen |= C
                reps.append((t, C))
        ell = {t: sum(log(2 * sin(pi * a / p)) for a in C) for t, C in reps}
        rep_of = {}
        for t, C in reps:
            for a in C:
                rep_of[a] = t
        worst = 0.0
        for t, C in reps:
            lp = sum(log(abs(1 + 2 * cos(2 * pi * a / p))) for a in
                     [(t * pow(x, i, p)) % p for i in range(m)])
            t3 = rep_of[(3 * t) % p]
            worst = max(worst, abs(2 * lp - (ell[t3] - ell[t])))
        # per-<3>-orbit conservation
        unvisited = {t for t, _ in reps}
        orb_worst, orb_lens = 0.0, []
        while unvisited:
            t0 = next(iter(unvisited))
            s, t = 0.0, t0
            L = 0
            while True:
                unvisited.discard(t)
                lp = sum(log(abs(1 + 2 * cos(2 * pi * a / p))) for a in
                         [(t * pow(x, i, p)) % p for i in range(m)])
                s += 2 * lp
                L += 1
                t = rep_of[(3 * t) % p]
                if t == t0:
                    break
            orb_worst = max(orb_worst, abs(s))
            orb_lens.append(L)
        print(f"      m={m}, p={p}: coboundary max |error| = {worst:.2e} over "
              f"{len(reps)} cosets; per-orbit sum(2log|P|) max = {orb_worst:.2e} "
              f"(orbit lengths {sorted(set(orb_lens))}) -> "
              f"{'CONFIRMED' if worst < 1e-8 and orb_worst < 1e-8 else 'MISMATCH'}")

    # (e) the Hankel gate at m = 8
    print("  (e) Hankel gate, m = 8: min_t max_i |t x^i mod+- p| >= "
          "min(sqrt(p/2), 2^7 = 128)")
    print(f"      {'p':>8} {'sqrt(p/2)':>9} {'bound':>6} {'observed':>9} "
          f"{'binding':>9} {'>= bound':>8}")
    for size in (2_000, 8_000, 33_000, 130_000, 520_000, 1_000_000):
        for p in primes_1_mod(16, size, size * 4, 2):
            x = order_elem(p, 16)
            t = np.arange(1, p, dtype=np.int64)
            M = np.zeros(p - 1, dtype=np.int64)
            xi = 1
            for _ in range(8):
                a = (t * xi) % p
                np.maximum(M, np.minimum(a, p - a), out=M)
                xi = (xi * x) % p
            obs = int(M.min())
            bnd = min((p / 2) ** 0.5, 128.0)
            which = "sqrt" if (p / 2) ** 0.5 < 128 else "2^7"
            print(f"      {p:>8} {(p/2)**0.5:>9.1f} {bnd:>6.1f} {obs:>9} "
                  f"{which:>9} {'OK' if obs >= bnd else 'VIOLATED'}")


def main():
    ap = argparse.ArgumentParser()
    for f in ("maxp", "fibre", "quinary", "hverify", "all"):
        ap.add_argument(f"--{f}", action="store_true")
    a = ap.parse_args()
    if a.hverify or a.all:
        hverify()
        print()
    if a.maxp or a.all:
        maxp()
        print()
    if a.fibre or a.all:
        fibre()
        print()
    if a.quinary or a.all:
        quinary()
        print()


if __name__ == "__main__":
    main()
