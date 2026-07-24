#!/usr/bin/env python3
r"""
anisotropy_largep_pc.py  --  HEAVY, self-contained.  Run on your own machine.
============================================================================
TARGET E (COMPLETION_PLAN_C1.md): is the sub-thermal p-growth of the connected
period pQ_NP (measured p^2.7 in-range) ASYMPTOTIC, or a small-p artifact?

This is the CHEAP FALSIFICATION that guards the whole period line (Target A). If
the p-exponent drifts toward the ALIGNED value ~4 at large p, the premise "the
p-direction cancels" is FALSE and C1 is in danger. If it holds near/below the
thermal ~3.5 (measured 2.7), Target A's target inequality is well-founded.

METHOD: FIX d, vary p over a wide range (fixed-d isolates the pure p-exponent).
Fit log|pQ_NP| = b*log p + c on successive windows; watch whether b drifts up
toward 4 (aligned) or stays <=3.5 (thermal/cancelling). Repeat at two d values.

Self-contained port of period_core_split.py::measure (numpy only, no repo deps).
COST: build_line_kernel is ~O(p^2) per prime (the outer(t, a^2) phase matrix);
at p~30k this is a few seconds; at p~100k, ~a minute. Tune P_MAX / the prime
lists to your machine.  Pick primes with (p-1) % d == 0.
"""
import math, cmath, time
import numpy as np

TAU = 2j * math.pi

# ---- knobs ----
D_LIST = [24, 48]        # fix d; must divide p-1 for each p used
P_MAX = 40000            # raise as your machine allows (cost ~ p^2/prime)


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0: return False
        i += 2
    return True


def build_line_kernel(p, d, chunk=1024):
    g = primitive_root(p)
    a = np.empty(p - 1, dtype=np.int64); x = 1
    for i in range(p - 1):
        a[i] = x; x = x * g % p
    a2 = (a * a) % p
    base = np.exp(TAU * a / p)
    rho = np.exp(TAU * np.outer(np.arange(d), np.arange(p - 1)) / d)
    weighted = rho * base[None, :]
    tj = np.empty((d, p - 1), dtype=np.complex128)
    tline = np.arange(1, p)
    for lo in range(0, p - 1, chunk):
        tc = tline[lo:lo + chunk]
        quad = np.exp(TAU * np.outer(tc, a2) / p)
        tj[:, lo:lo + chunk] = weighted @ quad.T
    return tj


def perm_mult(d):
    j = np.arange(d)
    e12 = (j[:, None, None] == j[None, :, None])
    e13 = (j[:, None, None] == j[None, None, :])
    e23 = (j[None, :, None] == j[None, None, :])
    n = np.full((d, d, d), 6, dtype=np.int64)
    n[(e12 | e13 | e23)] = 3
    n[e12 & e13] = 1
    return n


def d_cube(W):
    d = W.shape[0]; D = np.empty((d, d, d), dtype=np.float64); Wt = W.T.copy()
    for j in range(d):
        D[j] = (W * W[j][None, :]) @ Wt
    return D


def periods_eta(p, d):
    g = primitive_root(p); eta = np.zeros(d, dtype=np.complex128); x = 1
    for i in range(p - 1):
        eta[i % d] += cmath.exp(TAU * x / p); x = x * g % p
    return eta


def measure_pQ(p, d):
    tj = build_line_kernel(p, d)
    Vm = np.fft.fft(tj, axis=0)
    AGG = float((np.abs(Vm) ** 6).sum() / d)
    W = np.abs(tj) ** 2
    D = d_cube(W)
    nJ = perm_mult(d)
    PAIRED = float((nJ * D).sum())
    S_NP = AGG - PAIRED
    eta = periods_eta(p, d)
    disc_res = d ** 5 * float((np.abs(eta) ** 6).sum())
    c = np.full(d, float(p)); c[0] = 1.0
    cc = c[:, None, None] * c[None, :, None] * c[None, None, :]
    disc_paired = float((nJ * cc).sum())
    D_NP = disc_res - disc_paired
    pQ = S_NP + D_NP
    return S_NP, D_NP, pQ


def loglog(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    pred = [my + b * (x - mx) for x in xs]
    ss = sum((y - pp) ** 2 for y, pp in zip(ys, pred)); tot = sum((y - my) ** 2 for y in ys)
    return b, (1 - ss / tot if tot else 1.0)


def main():
    print("=" * 72)
    print("TARGET E: asymptotic p-exponent of the connected period pQ_NP")
    print("=" * 72)
    print("thermal p-exp ~3.5, ALIGNED (bad, C1 in danger) ~4.0; in-range fit was 2.7\n")
    for d in D_LIST:
        primes = [p for p in range(d + 1, P_MAX) if (p - 1) % d == 0 and is_prime(p)]
        # thin to ~24 spread points to bound cost
        if len(primes) > 24:
            primes = primes[:: len(primes) // 24]
        rows = []
        print(f"--- fixed d={d}  ({len(primes)} primes up to {P_MAX}) ---")
        for p in primes:
            t = time.time(); S, Dn, pQ = measure_pQ(p, d)
            rows.append((p, pQ)); s = (p - 1) // d
            print(f"  p={p:6d} s={s:5d} rho={s/math.sqrt(p):.2f}  "
                  f"pQ/d4p3={pQ/(d**4*p**3):+.3f}  [{time.time()-t:.1f}s]")
        # global p-exponent + drift: fit lower half vs upper half
        xs = [math.log(p) for p, _ in rows]; ys = [math.log(abs(q)) for _, q in rows]
        b, r2 = loglog(xs, ys)
        h = len(rows) // 2
        bl, _ = loglog(xs[:h], ys[:h]); bu, _ = loglog(xs[h:], ys[h:])
        print(f"  => p-exponent GLOBAL b={b:.3f} (R2={r2:.3f}) | lower-half {bl:.3f} "
              f"upper-half {bu:.3f}  drift={bu-bl:+.3f}")
        verdict = ("ALIGNED-DRIFT (C1 in danger)" if bu > 3.6
                   else "HOLDS sub-thermal (Target A well-founded)" if bu < 3.4
                   else "borderline")
        print(f"     VERDICT d={d}: {verdict}\n")
    print("If upper-half b stays <=3.5 across both d and P_MAX, the p-direction")
    print("cancellation is asymptotic => the period-bound premise (Target A) holds.")


if __name__ == "__main__":
    main()
