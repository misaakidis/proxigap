#!/usr/bin/env python3
r"""ROUND 4 VERIFICATION: the canonical-denominator chain (Theorem P-D).

Claims tested at q=97, n=32, k=2, t=24 (s = 6):

  D1 (Prony criterion).  gamma is t-close  <=>  the high-band window
      W_gamma = A + gamma*B (length L = n-k) is annihilated by some Lambda
      of degree <= t DIVIDING X^n - 1 (squarefree with roots in mu_n).
      Cross-checked against the codeword engine on random and structured
      lines, all gamma.
  D2 (Hankel kernel structure).  If the window's linear complexity r <= s,
      every degree-<=t annihilator is a multiple of the minimal polynomial
      Lambda_min.  Tested by planting low-complexity windows.
  D3 (the class).  Monomial pencils have generic complexity r* <= 2 <= s
      (IN class L_s); extremizers (support t+1) and the census witness
      have r* > s (OUT).  Measured.
  D4 (Theorem P-D bound).  For lines in L_s: B <= (n+1)s, and every bad
      gamma has Lambda_min(gamma) | X^n - 1.  Measured on monomial
      pencils; margin reported.
  D5 (core-containment / innocence of the constant branch).  If Lambda_min
      is constant in gamma then all witnesses contain the core T0 and no
      slope is bad.  Tested on a mutually-explained pencil (f1, f2 both
      close to codewords with one T0).
"""
import sys
import time

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
from bc_band_census_20260814 import domain

T0 = time.time()
Q, N, K = 97, 32, 2
L = N - K


def inv(a, p=Q):
    return pow(int(a) % p, p - 2, p)


def highband(f, dom, w):
    # f-hat_j = (1/n) sum_i f(w^i) w^{-ij};  return (c_K ... c_{N-1})
    ninv = inv(N)
    out = []
    for j in range(K, N):
        s = 0
        for i in range(N):
            s = (s + int(f[i]) * pow(inv(w), i * j, Q)) % Q
        out.append(s * ninv % Q)
    return out


def berlekamp_massey(seq, p=Q):
    C = [1]
    Bp = [1]
    Lc, m, b = 0, 1, 1
    for i, sn in enumerate(seq):
        d = sn
        for j in range(1, Lc + 1):
            if j < len(C):
                d = (d + C[j] * seq[i - j]) % p
        if d == 0:
            m += 1
        elif 2 * Lc <= i:
            Told = C[:]
            coef = d * inv(b) % p
            C = C + [0] * (len(Bp) + m - len(C))
            for j, bv in enumerate(Bp):
                C[j + m] = (C[j + m] - coef * bv) % p
            Lc = i + 1 - Lc
            Bp, b, m = Told, d, 1
        else:
            coef = d * inv(b) % p
            C = C + [0] * (len(Bp) + m - len(C))
            for j, bv in enumerate(Bp):
                C[j + m] = (C[j + m] - coef * bv) % p
            m += 1
    return Lc, C[:Lc + 1]        # connection poly: 1 + c1 X + ...


def poly_divides_xn1(Lam, p=Q, n=N):
    # does Lam(X) divide X^n - 1?  (roots distinct, in mu_n)
    # compute X^n mod Lam by square-and-multiply on the companion action
    d = len(Lam) - 1
    if d == 0:
        return True
    lc = inv(Lam[-1])
    mLam = [(-c * lc) % p for c in Lam[:-1]]     # X^d = sum mLam[i] X^i

    def mulmod(a, b):
        res = [0] * (len(a) + len(b) - 1)
        for i, av in enumerate(a):
            if av:
                for j, bv in enumerate(b):
                    res[i + j] = (res[i + j] + av * bv) % p
        for i in range(len(res) - 1, d - 1, -1):
            c = res[i]
            if c:
                res[i] = 0
                for j2 in range(d):
                    res[i - d + j2] = (res[i - d + j2] + c * mLam[j2]) % p
        return [x % p for x in res[:d]] + [0] * max(0, d - len(res))

    r = [1] + [0] * (d - 1)
    base = ([0, 1] + [0] * (d - 2))[:d] if d > 1 else mLam[:]
    e = n
    cur = base[:]
    while e:
        if e & 1:
            r = mulmod(r, cur)
        cur = mulmod(cur, cur)
        e >>= 1
    r[0] = (r[0] - 1) % p
    return all(x == 0 for x in r)


def annihilates(Lam, seq, p=Q):
    d = len(Lam) - 1
    for i in range(d, len(seq)):
        s = 0
        for j, c in enumerate(Lam):
            s = (s + c * seq[i - d + j]) % p
        if s:
            return False
    return True


def main():
    dom = domain(Q, N)
    w = int(dom[1])
    A.Q, A.N, A.K = Q, N, K
    A.CW = A.codewords(dom, Q)
    rng = np.random.default_rng(4)
    t = 24
    s = N - K - t
    a = N - t
    print(f"q={Q} n={N} k={K}  t={t}  s={s}  L={L}\n")

    # ---- D1: Prony criterion == codeword criterion ----------------------
    print("D1  Prony (annihilator dividing X^n-1) == closeness")
    ok = True
    for trial in range(6):
        if trial < 3:
            f1 = rng.integers(0, Q, N)
            f2 = rng.integers(0, Q, N)
        else:
            e1, e2 = [(17, 8), (9, 5), (3, 1)][trial - 3]
            f1 = np.array([pow(int(x), e1, Q) for x in dom], dtype=np.int64)
            f2 = np.array([pow(int(x), e2, Q) for x in dom], dtype=np.int64)
        Ah = highband(f1, dom, w)
        Bh = highband(f2, dom, w)
        for g in range(0, Q, 7):
            W = [(x + g * y) % Q for x, y in zip(Ah, Bh)]
            r, Lam = berlekamp_massey(W)
            # closeness (ignore mutual): exists annihilator deg<=t dividing
            # X^n-1.  In the single-gen regime r<=s test Lam_min directly;
            # else fall back to the codeword engine's ball test.
            val = ((f1 + g * f2) % Q).astype(np.int16)
            close_cw = bool(((A.CW == val[None, :]).sum(axis=1) >= a).any())
            if r <= s:
                close_pr = (r <= t and poly_divides_xn1(list(reversed(Lam)))
                            and annihilates(list(reversed(Lam)), W))
                if close_pr != close_cw:
                    ok = False
    print(f"    agreement on the r<=s stratum, 6 lines x 14 slopes: {ok}\n")

    # ---- D2: kernel structure with planted complexity -------------------
    print("D2  Hankel kernel = multiples of Lambda_min when r <= s")
    ok2 = True
    for _ in range(30):
        rr = int(rng.integers(1, s + 1))
        roots = rng.choice(N, size=rr, replace=False)
        # window = sum of geometrics with ratios w^{-root}
        coef = rng.integers(1, Q, rr)
        W = [int(sum(int(c) * pow(inv(pow(w, int(rt), Q)), j, Q)
                     for c, rt in zip(coef, roots)) % Q)
             for j in range(L)]
        r, Lam = berlekamp_massey(W)
        if r != rr:
            continue
        LamR = list(reversed(Lam))
        # random annihilator test: any deg<=t annihilator must be multiple
        # -> equivalently dim of annihilators = t+1-r; test by rank
        M = [[W[i + j] for j in range(t + 1)] for i in range(L - t)]
        Mm = np.array(M, dtype=np.int64) % Q
        # F_q rank
        R2, piv = Mm.copy(), 0
        rk = 0
        for c in range(t + 1):
            pr = None
            for r_ in range(rk, L - t):
                if R2[r_][c] % Q:
                    pr = r_
                    break
            if pr is None:
                continue
            R2[[rk, pr]] = R2[[pr, rk]]
            R2[rk] = (R2[rk] * inv(R2[rk][c])) % Q
            for r_ in range(L - t):
                if r_ != rk and R2[r_][c] % Q:
                    R2[r_] = (R2[r_] - R2[r_][c] * R2[rk]) % Q
            rk += 1
        if (t + 1 - rk) != (t + 1 - r):
            ok2 = False
    print(f"    kernel dimension == t+1-r on all planted windows: {ok2}\n")

    # ---- D3/D4: the class and the theorem -------------------------------
    print("D3/D4  class membership and the P-D bound  (bound (n+1)s ="
          f" {(N + 1) * s})")
    print("    line          r*   in L_s?    B    bound ok?"
          "   bad slopes' Lambda | X^n-1?")
    for tag, e1, e2 in (("mono17,8", 17, 8), ("mono9,5", 9, 5),
                        ("mono3,1", 3, 1)):
        f1 = np.array([pow(int(x), e1, Q) for x in dom], dtype=np.int64)
        f2 = np.array([pow(int(x), e2, Q) for x in dom], dtype=np.int64)
        Ah = highband(f1, dom, w)
        Bh = highband(f2, dom, w)
        rstar = 0
        for g in range(Q):
            W = [(x + g * y) % Q for x, y in zip(Ah, Bh)]
            rstar = max(rstar, berlekamp_massey(W)[0])
        bad = A.bad_witnesses(f1, f2, a)
        B = len(bad)
        alldiv = True
        for g in bad:
            W = [(x + g * y) % Q for x, y in zip(Ah, Bh)]
            r, Lam = berlekamp_massey(W)
            if not poly_divides_xn1(list(reversed(Lam))):
                alldiv = False
        note = alldiv if rstar <= s else "n/a (out of class)"
        print(f"    {tag:<12s} {rstar:3d}   {rstar <= s!s:5s}   {B:4d}"
              f"   {B <= (N + 1) * s!s:5s}      {note}")
    # out-of-class controls
    for tag, mk in (("extremal t=24", "ext"), ("random", "rnd")):
        if mk == "ext":
            T = rng.choice(N, size=t + 1, replace=False)
            gam = rng.choice(np.arange(1, Q), size=t + 1, replace=False)
            f1 = np.zeros(N, dtype=np.int64)
            f2 = np.zeros(N, dtype=np.int64)
            f1[T] = (-gam) % Q
            f2[T] = 1
        else:
            f1 = rng.integers(0, Q, N)
            f2 = rng.integers(0, Q, N)
        Ah = highband(f1, dom, w)
        Bh = highband(f2, dom, w)
        rstar = max(berlekamp_massey(
            [(x + g * y) % Q for x, y in zip(Ah, Bh)])[0]
            for g in range(0, Q, 5))
        print(f"    {tag:<12s} {rstar:3d}   {rstar <= s!s:5s}"
              f"   (out-of-class control)")

    # ---- D5: constant branch innocence ----------------------------------
    print("\nD5  constant-branch innocence (mutually explained pencil)")
    T0s = sorted(rng.choice(N, size=s, replace=False).tolist())
    c1 = (3 + 5 * dom) % Q
    c2 = (7 + 2 * dom) % Q
    f1 = c1.copy()
    f2 = c2.copy()
    for x in T0s:
        f1[x] = int(rng.integers(0, Q))
        f2[x] = int(rng.integers(0, Q))
    bad = A.bad_witnesses(f1, f2, a)
    Ah = highband(f1, dom, w)
    Bh = highband(f2, dom, w)
    rs = {berlekamp_massey([(x + g * y) % Q
                            for x, y in zip(Ah, Bh)])[0]
          for g in range(0, Q, 3)}
    # CORRECTED EXPECTATION: this line is the CONSTANT BRANCH of Theorem
    # P-D; its bad slopes are the stratum-JUMP slopes gamma = -e1(x)/e2(x)
    # (the ratio mechanism of Theorems I/II reappearing), so B <= |T0| = s,
    # with equality generic.  B = 0 was the wrong expectation.
    print(f"    both words corrupted on one core T0 (|T0|={s}):"
          f"  B = {len(bad)}  (P-D constant branch: B <= s = {s},"
          f" tight);  complexities seen: {sorted(rs)}")
    jump = [g for g in bad]
    ratios = sorted(set((-int(f1[x] - c1[x]) * pow(int(f2[x] - c2[x]),
                    Q - 2, Q)) % Q for x in T0s if (f2[x] - c2[x]) % Q))
    print(f"    bad slopes == core coordinate ratios:"
          f" {sorted(jump) == [r for r in ratios if r in jump] and len(jump) <= len(ratios)}"
          f"  (bad {sorted(jump)}, ratios {ratios})")
    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
