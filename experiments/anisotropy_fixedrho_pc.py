#!/usr/bin/env python3
r"""
anisotropy_fixedrho_pc.py  --  CORRECTED Target E.  Run on your own machine.
===========================================================================
The fixed-d version (anisotropy_largep_pc.py) is FLAWED: at fixed d, rho=s/sqrt(p)
runs away (to ~6.7 by p=26k), leaving the critical band. Off-band pQ_NP is NOT
sign-definite (sign flips observed) and its exponent mixes a rho-runaway. C1 is a
CRITICAL-BAND (rho~1) statement, so the asymptotic test must HOLD rho~1.

FIX: for each p choose d so that s=(p-1)/d gives s/sqrt(p) ~ RHO_TARGET, i.e.
d ~ (p-1)/(RHO_TARGET*sqrt(p)).  Then vary p and fit the on-band p-exponent of
|pQ_NP|.  On-band, d ~ sqrt(p), so the "p-exponent" b here is the COMBINED
critical-band growth; compare b to the in-range on-band value (the corpus d^4 p^3
=> on band |pQ|/d4p3 ~ const => |pQ| ~ (sqrt p)^4 p^3 = p^5, so b~5 is the
SELF-AVERAGING/thermal value; a DRIFT UP toward the aligned d^5 p^4 ~ p^6 would be
C1-danger).  Watch |pQ|/d4p3: if it stays O(1)-O(30) bounded (not growing), the
worst-case-on-band is controlled = Target A premise holds.

Self-contained (numpy only).  Cost ~O(p^2)/prime; tune P_LIST to your machine.
"""
import math, cmath, time
import numpy as np

TAU = 2j * math.pi
RHO_TARGET = 1.0
# spread of p; for each we pick d dividing p-1 with s/sqrt(p) closest to RHO_TARGET
P_LIST = [577, 1153, 2273, 4177, 8209, 12289, 16381, 20479, 24571, 30011, 36011, 40009]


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


def best_d(p, rho):
    """divisor d of p-1 with s=(p-1)/d giving s/sqrt(p) closest to rho, d>=3."""
    pm = p - 1; target_s = rho * math.sqrt(p)
    best, bd = None, None
    for d in range(3, pm + 1):
        if pm % d: continue
        s = pm // d
        err = abs(s - target_s)
        if best is None or err < best:
            best, bd = err, d
        if s < target_s / 2:   # s decreasing in d; stop once far past
            break
    return bd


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
    d = W.shape[0]; D = np.empty((d, d, d)); Wt = W.T.copy()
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
    nJ = perm_mult(d)
    PAIRED = float((nJ * d_cube(W)).sum())
    S_NP = AGG - PAIRED
    eta = periods_eta(p, d)
    disc_res = d ** 5 * float((np.abs(eta) ** 6).sum())
    c = np.full(d, float(p)); c[0] = 1.0
    cc = c[:, None, None] * c[None, :, None] * c[None, None, :]
    D_NP = disc_res - float((nJ * cc).sum())
    return S_NP + D_NP


def loglog(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    pred = [my + b * (x - mx) for x in xs]
    ss = sum((y - pp) ** 2 for y, pp in zip(ys, pred)); tot = sum((y - my) ** 2 for y in ys)
    return b, (1 - ss / tot if tot else 1.0)


def main():
    print("=" * 72)
    print(f"CORRECTED Target E: ON-BAND (rho~{RHO_TARGET}) asymptotics of pQ_NP")
    print("=" * 72)
    print("on band |pQ| ~ p^5 is the SELF-AVERAGING value (|pQ|/d4p3 ~ const);")
    print("drift toward p^6 (|pQ|/d4p3 growing) = ALIGNED = C1 danger.\n")
    rows = []
    for p in P_LIST:
        if not is_prime(p):
            # nudge to nearest prime
            q = p
            while not is_prime(q): q += 1
            p = q
        d = best_d(p, RHO_TARGET)
        if d is None or d < 3: continue
        s = (p - 1) // d; t = time.time()
        pQ = measure_pQ(p, d)
        n = d ** 4 * p ** 3
        rows.append((p, d, s, pQ))
        print(f"  p={p:6d} d={d:4d} s={s:5d} rho={s/math.sqrt(p):.2f}  "
              f"pQ={pQ:+.3e}  pQ/d4p3={pQ/n:+.3f}  {'NEG' if pQ<0 else 'POS'}  "
              f"[{time.time()-t:.1f}s]")
    xs = [math.log(p) for p, _, _, _ in rows]
    ys = [math.log(abs(q)) for _, _, _, q in rows]
    b, r2 = loglog(xs, ys)
    h = len(rows) // 2
    bl, _ = loglog(xs[:h], ys[:h]); bu, _ = loglog(xs[h:], ys[h:])
    negs = sum(1 for _, _, _, q in rows if q < 0)
    print(f"\non-band p-exponent b={b:.3f} (R2={r2:.3f}) | lower {bl:.3f} upper {bu:.3f} "
          f"drift={bu-bl:+.3f}")
    print(f"sign: negative in {negs}/{len(rows)} on-band")
    verdict = ("ALIGNED-DRIFT (b->6, C1 DANGER)" if bu > 5.5
               else "SELF-AVERAGING holds (b~5, Target A premise OK)" if bu < 5.3
               else "borderline")
    print(f"VERDICT: {verdict}")
    print("(watch |pQ|/d4p3: bounded & sign stable on-band => worst-case controlled)")


if __name__ == "__main__":
    main()
