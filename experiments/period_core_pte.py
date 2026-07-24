#!/usr/bin/env python3
"""The k=3 fluctuation seed: the Prouhet-Tarry-Escott (PTE) defect of mu_s.

  N_eq = #{ r1,r2,r3,q1,q2 in mu_s :  r1+r2+r3 = q1+q2+1  AND  r1^2+r2^2+r3^2 = q1^2+q2^2+1 }
       = pairs of 3-multisets {r1,r2,r3},{q1,q2,1} in mu_s sharing power sums p1 AND p2.

  DIAGONAL (multisets EQUAL): N_eq^diag = 6 s^2 - 9 s + 4   (derived, exact).
  OFF-DIAGONAL (PTE defect): N_eq^off = N_eq - (6 s^2 - 9 s + 4)
     = # pairs sharing p1,p2 but NOT p3 = the genuine k=3 cohomological seed.

  k=2 analog: N_eq2 = #{r1,r2,q1: r1+r2=q1+1, r1^2+r2^2=q1^2+1} = 2s-1 EXACTLY (no defect):
     2 power sums DETERMINE a 2-multiset  ->  k=2 exact (corpus R_2 = 2s^2 - s).
  k=3: 2 power sums do NOT determine a 3-multiset -> genuine defect.
"""
import math
import numpy as np


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def mu_s(p, d):
    g = primitive_root(p)
    s = (p - 1) // d
    h = pow(g, d, p)
    out, x = [], 1
    for _ in range(s):
        out.append(x)
        x = x * h % p
    return np.array(out, dtype=np.int64)


def counts(p, d):
    """Return N_eq (matching p1&p2) and N_eq2 (k=2 analog) exactly."""
    H = mu_s(p, d)
    s = len(H)
    H2 = (H * H) % p
    # q-side (k=3): q1,q2 in H, third element = 1.  keys (p1,p2)=(q1+q2+1, q1^2+q2^2+1)
    Q1 = (H[:, None] + H[None, :] + 1) % p
    Q2 = (H2[:, None] + H2[None, :] + 1) % p
    qkey = (Q1.astype(np.int64) * p + Q2).ravel()
    # r-side (k=3): r1,r2,r3 in H
    # build via two steps to save memory: pair sums then add third
    P1 = (H[:, None] + H[None, :]) % p            # s x s
    P2 = (H2[:, None] + H2[None, :]) % p
    # r-key counts via dict
    from collections import Counter
    rcnt = Counter()
    for k in range(s):
        r1 = (P1 + H[k]) % p
        r2 = (P2 + H2[k]) % p
        keys = (r1.astype(np.int64) * p + r2).ravel()
        rcnt.update(keys.tolist())
    N_eq = int(sum(rcnt.get(int(qk), 0) for qk in qkey.tolist()))
    # k=2 analog: r1,r2 in H matching (q1+1, q1^2+1)
    from collections import Counter as C2
    r2cnt = C2()
    keys2 = (P1.astype(np.int64) * p + P2).ravel()
    r2cnt.update(keys2.tolist())
    qk2 = ((H + 1) % p).astype(np.int64) * p + ((H2 + 1) % p)
    N_eq2 = int(sum(r2cnt.get(int(k), 0) for k in qk2.tolist()))
    diag = 6 * s * s - 9 * s + 4
    return dict(p=p, d=d, s=s, N_eq=N_eq, diag=diag, off=N_eq - diag,
                N_eq2=N_eq2, off2=N_eq2 - (2 * s - 1))


if __name__ == "__main__":
    DOMS = [(13, 3), (13, 2), (31, 3), (31, 5), (41, 5), (37, 3), (43, 3), (61, 3),
            (61, 5), (73, 9), (97, 8), (97, 12), (101, 5), (109, 3), (113, 8),
            (127, 3), (157, 13), (181, 5), (193, 12), (211, 3), (241, 10), (257, 16),
            (271, 3), (331, 3), (337, 14), (433, 18), (421, 5), (577, 24), (601, 5),
            (577, 16), (577, 12)]
    rows = []
    print(f"{'p':>5}{'d':>4}{'s':>5} {'N_eq':>9} {'6s2-9s+4':>10} {'off(PTE)':>9} "
          f"{'off/s':>7} {'k2off':>6}")
    for (p, d) in DOMS:
        if (p - 1) % d:
            continue
        r = counts(p, d)
        rows.append(r)
        print(f"{r['p']:>5}{r['d']:>4}{r['s']:>5} {r['N_eq']:>9} {r['diag']:>10} "
              f"{r['off']:>9} {r['off']/r['s']:>7.2f} {r['off2']:>6}")
    # scaling of the PTE defect vs s and p
    print("\n--- fits ---")
    pts = [(math.log(r["s"]), math.log(abs(r["off"]))) for r in rows if r["off"] > 0]
    if len(pts) >= 3:
        xs, ys = zip(*pts)
        n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
        b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
        print(f"  PTE off ~ s^{b:.3f}  (n={len(pts)} nonzero of {len(rows)})")
    # 2-var d,p fit
    pts = [(math.log(r["d"]), math.log(r["p"]), math.log(abs(r["off"]))) for r in rows if r["off"] > 0]
    X = np.array([[x, y, 1.0] for x, y, _ in pts]); Y = np.array([z for *_, z in pts])
    coef, *_ = np.linalg.lstsq(X, Y, rcond=None)
    print(f"  PTE off ~ d^{coef[0]:.3f} p^{coef[1]:.3f}")
    print(f"  k=2 defect off2 max abs = {max(abs(r['off2']) for r in rows)}  (should be 0)")
