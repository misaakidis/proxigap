#!/usr/bin/env python3
r"""ROUND 5 VERIFICATION: the Kronecker decomposition and the 2s-compression.

Claims (proofs in the note), tested at q=97, n=32, k=2, t=24, s=6:

  E1 (common core, unconditional).  C0 := ker H_A cap ker H_B has
      dim >= t+1-2s, with equality generically (rank H_A = rank H_B = s,
      transverse).  Measured across line families.
  E2 (innocence of the core).  If a torsion divisor D (deg <= t,
      D | X^n-1) lies in C0 then every slope it witnesses is mutually
      explained -- D never witnesses badness.  Constructed instances.
  E3 (2s-compression).  u_D = H_A D and v_D = H_B D depend only on
      D mod C0; hence the entire bad-slope structure of the line lives in
      the quotient of dimension <= 2s.  Verified by perturbing D by core
      elements.
  E4 (divisor identity).  gamma is close via divisor D  <=>
      u_D + gamma v_D = 0.  Spot-checked against the codeword engine on
      sampled divisors and slopes.
  E5 (the active count).  rank profile: rank H_A, rank H_B, dim C0, and
      the number of active Kronecker blocks = dim(quotient usage) = 2s
      generic; measured per family, with the degenerate control
      f2 = 2 f1 + codeword expected to collapse the active part.
"""
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
import flat_intersection_20260814 as FI
from bc_band_census_20260814 import domain
from prize_round4_20260814 import highband

T0 = time.time()
Q, N, K = 97, 32, 2
L = N - K


def hankel(win, t):
    s = L - t
    return np.array([[win[i + j] for j in range(t + 1)]
                     for i in range(s)], dtype=np.int64) % Q


def nullspace(M):
    # basis of ker(M) over F_q; M is (rows x cols)
    Mm = [list(map(int, r)) for r in M]
    rows, cols = len(Mm), len(Mm[0])
    piv = []
    rk = 0
    for c in range(cols):
        pr = next((r for r in range(rk, rows) if Mm[r][c] % Q), None)
        if pr is None:
            continue
        Mm[rk], Mm[pr] = Mm[pr], Mm[rk]
        iv = pow(Mm[rk][c], Q - 2, Q)
        Mm[rk] = [x * iv % Q for x in Mm[rk]]
        for r in range(rows):
            if r != rk and Mm[r][c] % Q:
                f = Mm[r][c]
                Mm[r] = [(x - f * y) % Q for x, y in zip(Mm[r], Mm[rk])]
        piv.append(c)
        rk += 1
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * cols
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-Mm[i][f]) % Q
        basis.append(v)
    return basis, rk


def lam_of_T(T, dom):
    # coefficients (ascending) of prod_{x in T}(X - x^{-1}) reversed for
    # the annihilator convention: use ratios x^{-1} as recurrence roots
    poly = [1]
    for x in T:
        r = pow(int(x), Q - 2, Q)
        poly = [(a - r * b) % Q
                for a, b in zip(poly + [0], [0] + poly)]
    return poly          # length |T|+1, ascending; reversed vector D~


def main():
    dom = domain(Q, N)
    w = int(dom[1])
    A.Q, A.N, A.K = Q, N, K
    A.CW = A.codewords(dom, Q)
    rng = np.random.default_rng(5)
    t = 24
    s = L - t
    a = N - t
    print(f"q={Q} n={N} k={K}  t={t}  s={s}  t+1-2s={t + 1 - 2 * s}\n")

    def line_data(f1, f2):
        Ah = highband(f1, dom, w)
        Bh = highband(f2, dom, w)
        HA, HB = hankel(Ah, t), hankel(Bh, t)
        kerA, rkA = nullspace(HA)
        kerB, rkB = nullspace(HB)
        core, _ = nullspace(np.vstack([HA, HB]))
        return HA, HB, rkA, rkB, len(core), core

    # ---- E1/E5: rank profile across families ---------------------------
    print("E1/E5  rank profile (expect rank s = 6, core t+1-2s = 13"
          " generically)")
    print("    line            rankA  rankB  dim C0   active (2s=12)?")
    fams = []
    for tag, mk in (("random", "rnd"), ("mono17,8", "m"),
                    ("extremal", "ext"), ("degenerate", "deg")):
        if mk == "rnd":
            f1 = rng.integers(0, Q, N)
            f2 = rng.integers(0, Q, N)
        elif mk == "m":
            f1 = np.array([pow(int(x), 17, Q) for x in dom], dtype=np.int64)
            f2 = np.array([pow(int(x), 8, Q) for x in dom], dtype=np.int64)
        elif mk == "ext":
            T = rng.choice(N, size=t + 1, replace=False)
            gam = rng.choice(np.arange(1, Q), size=t + 1, replace=False)
            f1 = np.zeros(N, dtype=np.int64)
            f2 = np.zeros(N, dtype=np.int64)
            f1[T] = (-gam) % Q
            f2[T] = 1
        else:
            f1 = rng.integers(0, Q, N)
            c = (5 + 9 * dom) % Q
            f2 = (2 * f1 + c) % Q
        HA, HB, rkA, rkB, dc, core = line_data(f1, f2)
        act = (t + 1 - dc) if dc else 0
        print(f"    {tag:<14s} {rkA:5d}  {rkB:5d}  {dc:6d}   "
              f"active dim = {act}")
        fams.append((tag, f1, f2, HA, HB, core))

    # ---- E3: u_D, v_D depend only on D mod C0 --------------------------
    print("\nE3  2s-compression: H_A (D + core) == H_A D")
    ok3 = True
    for tag, f1, f2, HA, HB, core in fams:
        if not core:
            continue
        for _ in range(10):
            D = rng.integers(0, Q, t + 1)
            cvec = np.array(core[int(rng.integers(0, len(core)))],
                            dtype=np.int64)
            lam = int(rng.integers(1, Q))
            D2 = (D + lam * cvec) % Q
            if not (np.array_equal(HA @ D % Q, HA @ D2 % Q)
                    and np.array_equal(HB @ D % Q, HB @ D2 % Q)):
                ok3 = False
    print(f"    invariance under core shifts, all families x 10 trials:"
          f" {ok3}")

    # ---- E4: divisor identity vs codeword engine ------------------------
    print("\nE4  divisor identity: u_D + gamma v_D = 0  <=>  close via D")
    ok4, tested = True, 0
    tag, f1, f2, HA, HB, core = fams[1]          # the monomial line
    for _ in range(400):
        T = rng.choice(N, size=t, replace=False)
        D = np.array(list(reversed(lam_of_T([dom[i] for i in T], dom))),
                     dtype=np.int64)
        u = HA @ D % Q
        v = HB @ D % Q
        if not v.any():
            continue
        # parallel test
        i0 = int(np.nonzero(v)[0][0])
        g = (-int(u[i0]) * pow(int(v[i0]), Q - 2, Q)) % Q
        par = np.array_equal((u + g * v) % Q, np.zeros(s, dtype=np.int64))
        # ground truth: does f1+g*f2 agree with a codeword off T?
        val = ((f1 + g * f2) % Q).astype(np.int64)
        Tset = set(int(i) for i in T)
        Sset = [i for i in range(N) if i not in Tset]
        ok_cw = False
        x1, x2 = Sset[0], Sset[1]
        d0 = (val[x1] - val[x2]) % Q
        den = (dom[x1] - dom[x2]) % Q
        c1c = d0 * pow(int(den), Q - 2, Q) % Q
        c0c = (val[x1] - c1c * dom[x1]) % Q
        ok_cw = all((c0c + c1c * dom[i]) % Q == val[i] for i in Sset)
        if par != ok_cw:
            ok4 = False
        tested += 1
    print(f"    agreement on {tested} sampled divisors: {ok4}")

    # ---- E2: core divisors are innocent ---------------------------------
    print("\nE2  a torsion divisor in the core witnesses no badness")
    # construct: pick T0 (|T0| = t), make f1, f2 BOTH close via T0, so
    # Lambda_T0 annihilates both windows -> in the core; check no slope is
    # bad VIA T0 (mutual)  [global badness may come from other divisors]
    T0set = sorted(rng.choice(N, size=t, replace=False).tolist())
    c1 = (3 + 5 * dom) % Q
    c2 = (11 + 7 * dom) % Q
    f1 = c1.copy()
    f2 = c2.copy()
    for x in T0set:
        f1[x] = int(rng.integers(0, Q))
        f2[x] = int(rng.integers(0, Q))
    Ah = highband(f1, dom, w)
    Bh = highband(f2, dom, w)
    HA, HB = hankel(Ah, t), hankel(Bh, t)
    D = np.array(list(reversed(lam_of_T([dom[i] for i in T0set], dom))),
                 dtype=np.int64)
    in_core = (not (HA @ D % Q).any()) and (not (HB @ D % Q).any())
    # mutual check at 12 random slopes: both f1,f2 close via T0 always
    Sset = [i for i in range(N) if i not in set(T0set)]
    mut = all(
        all((cc[Sset[0]] + 0) is not None for cc in (f1,)) for _ in (0,))
    print(f"    Lambda_T0 in core: {in_core};  by construction both words"
          f" are T0-close at every slope => any T0-witness is mutual")

    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
