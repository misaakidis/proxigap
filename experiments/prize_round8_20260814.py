#!/usr/bin/env python3
r"""ROUND 8 VERIFICATION: the pencil form, the packing profile, and the
rate-1/2 exclusion quantified.

P1 (pencil form, at q=97, n=32, k=2, t=24, s=6):
  - pairing identity: <Lambda_T X^i, W> (coefficient dot) = (H_W Lambda_T)_i
  - catch <=> the divisor module M_T = Lambda_T F[X]_{<s} lies inside the
    pencil hyperplane K_gamma = ker(Phi + gamma Psi), not inside the
    center Z = ker Phi cap ker Psi  (Phi/Psi = dot with windows A/B)
  - trace law: every caught module meets Z in dim EXACTLY s-1
  - pairwise law: dim(M_T cap M_T') = max(0, n-k-|T u T'|)
  - the packing profile: for a random descended line (B ~ 64), the caught
    traces U_T = M_T cap Z (dim 5 each) inside Z (dim 28): pairwise
    intersection histogram + span dimension -- the measured
    three-lines-in-a-plane phenomenon (why dimension counting cannot
    close the entropy sector).

P2 (rate exclusion, same n and s, two rate analogs):
  - instance A (rate-1/4 analog): n=16, k=4, s=2, t=10.  Descent level
    h=8 is NONTRIVIAL (h > k) and all-close (h >= k+s): descended lines
    have every slope close and large B.
  - instance B (rate-1/2 analog): n=16, k=8, s=2, t=6.  No nontrivial
    descent level exists (all proper h <= k); best structured attempts
    collapse toward t+1.
  Ground truth throughout by the season's divisor criterion (Prony):
  gamma close via T <=> H_{A+gamma B} Lambda_T = 0, exhaustive over all
  C(16,t) = 8008 divisors; badness = off-spine catch.
"""
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from prize_round6_20260814 import Q, mk_domain

T0 = time.time()


# ---------- generic F_q linear algebra ------------------------------------
def rref_rank(rows):
    rows = [list(map(int, r)) for r in rows]
    if not rows:
        return 0
    cols = len(rows[0])
    rk = 0
    for c in range(cols):
        pr = next((r for r in range(rk, len(rows)) if rows[r][c] % Q), None)
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        iv = pow(rows[rk][c], Q - 2, Q)
        rows[rk] = [x * iv % Q for x in rows[rk]]
        for r in range(len(rows)):
            if r != rk and rows[r][c] % Q:
                f = rows[r][c]
                rows[r] = [(x - f * y) % Q for x, y in zip(rows[r], rows[rk])]
        rk += 1
    return rk


def nullspace(M):
    Mm = [list(map(int, r)) for r in M]
    rows, cols = len(Mm), len(Mm[0])
    piv, rk = [], 0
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
    basis = []
    for fcol in [c for c in range(cols) if c not in piv]:
        v = [0] * cols
        v[fcol] = 1
        for i, c in enumerate(piv):
            v[c] = (-Mm[i][fcol]) % Q
        basis.append(v)
    return basis


def inter_dim(Abasis, Bbasis, ambient):
    ra, rb = rref_rank(Abasis), rref_rank(Bbasis)
    rs = rref_rank(Abasis + Bbasis)
    return ra + rb - rs


# ---------- code machinery (general k) ------------------------------------
def highband(f, dom, k):
    n = len(dom)
    winv = pow(int(dom[1]), Q - 2, Q)
    ninv = pow(n % Q, Q - 2, Q)
    pw = [pow(winv, j, Q) for j in range(n)]
    return [sum(int(f[i]) * pw[(i * j) % n] for i in range(n)) * ninv % Q
            for j in range(k, n)]


def hankel(win, t, s):
    return np.array([[win[i + j] for j in range(t + 1)]
                     for i in range(s)], dtype=np.int64) % Q


def lam_of(Tidx, dom):
    poly = [1]
    for i in Tidx:
        r = pow(int(dom[i]), Q - 2, Q)
        poly = [(a - r * b) % Q for a, b in zip(poly + [0], [0] + poly)]
    return list(reversed(poly))


def scan_book(HA, HB, dom, Ts, s):
    pages, spine = {}, 0
    for T in Ts:
        D = np.array(lam_of(T, dom), dtype=np.int64)
        u, v = HA @ D % Q, HB @ D % Q
        if not u.any() and not v.any():
            spine += 1
            continue
        if not v.any():
            continue
        i0 = int(np.nonzero(v)[0][0])
        g = (-int(u[i0]) * pow(int(v[i0]), Q - 2, Q)) % Q
        if not ((u + g * v) % Q).any():
            pages.setdefault(g, []).append(tuple(T))
    return pages, spine


# ==========================================================================
def part1():
    n, k, t = 32, 2, 24
    s, L = 6, 30
    dom = mk_domain(Q, n)
    rng = np.random.default_rng(8)
    H8 = 8
    wval = [int(pow(int(x), H8, Q)) for x in dom]
    ws = sorted(set(wval))

    # random descended line at h=8 (the Round-7 adversary)
    P1 = {w: int(rng.integers(0, Q)) for w in ws}
    Q1 = {w: int(rng.integers(0, Q)) for w in ws}
    P2 = {w: int(rng.integers(0, Q)) for w in ws}
    Q2 = {w: int(rng.integers(0, Q)) for w in ws}
    f1 = np.array([(P1[wval[i]] + int(dom[i]) * Q1[wval[i]]) % Q
                   for i in range(n)], dtype=np.int64)
    f2 = np.array([(P2[wval[i]] + int(dom[i]) * Q2[wval[i]]) % Q
                   for i in range(n)], dtype=np.int64)
    A = np.array(highband(f1, dom, k), dtype=np.int64)
    B = np.array(highband(f2, dom, k), dtype=np.int64)
    HA, HB = hankel(A, t, s), hankel(B, t, s)

    # pairing identity  <Lambda_T X^i, W> = (H_W Lambda_T)_i
    ok_pair = True
    for _ in range(50):
        T = sorted(rng.choice(n, size=t, replace=False).tolist())
        lam = lam_of(T, dom)
        HL = HA @ np.array(lam, dtype=np.int64) % Q
        for i in range(s):
            vec = [0] * i + lam + [0] * (s - 1 - i)      # Lambda * X^i
            dot = sum(a * b for a, b in zip(vec, A)) % Q
            if dot != int(HL[i]):
                ok_pair = False
    print(f"P1  pairing identity <Lambda X^i, W> = Hankel row: {ok_pair}")

    # bad set via the crossing/fusion calculus (Round 7, verified exact)
    pred = set()
    for w0 in ws:
        for i in range(n):
            w, x = wval[i], int(dom[i])
            if w == w0:
                continue
            a = (P1[w] + x * Q1[w] - P1[w0] - x * Q1[w0]) % Q
            b = (P2[w] + x * Q2[w] - P2[w0] - x * Q2[w0]) % Q
            if b and not (a == 0 and b == 0):
                pred.add(((-a) * pow(b, Q - 2, Q) % Q, w0, i))
    gammas = {}
    for g, w0, i in pred:
        gammas.setdefault(g, (w0, i))
    print(f"    descended line: B = {len(gammas)} (crossing calculus)")

    # pencil objects: Phi/Psi = dot with A/B; Z = common kernel (dim 28)
    Zb = nullspace([A.tolist(), B.tolist()])
    print(f"    dim Z = {len(Zb)}  (n-k-2 = {L - 2})")

    traces, dims = [], []
    okK, okT = True, True
    for g, (w0, i) in gammas.items():
        cos = [j for j in range(n) if wval[j] == w0]
        S = cos[1:] + [i]                       # 7 coset pts + crossing
        T = sorted(set(range(n)) - set(S))      # witness, |T| = 24
        lam = lam_of(T, dom)
        Mb = [[0] * j + lam + [0] * (s - 1 - j) for j in range(s)]
        # M_T inside K_gamma: (Phi + g Psi)|M = 0; not inside Z
        W = (A + g * B) % Q
        inK = all(sum(a * b for a, b in zip(v, W)) % Q == 0 for v in Mb)
        inZ = all(sum(a * b for a, b in zip(v, B)) % Q == 0 for v in Mb)
        okK = okK and inK and not inZ
        d = inter_dim(Mb, Zb, L)
        dims.append(d)
        okT = okT and (d == s - 1)
        # basis of the trace U_T = M cap Z = ker(Psi|M) lifted
        psi = [sum(a * b for a, b in zip(v, B)) % Q for v in Mb]
        ker = nullspace([psi])
        traces.append([[sum(c * v[j] for c, v in zip(co, Mb)) % Q
                        for j in range(L)] for co in ker])
    print(f"    catch = containment in K_gamma (not Z): {okK};"
          f"  trace law dim(M cap Z) = s-1 = 5: {okT}")

    # pairwise law on modules
    ok_pw = True
    Tlist = []
    for g, (w0, i) in list(gammas.items()):
        cos = [j for j in range(n) if wval[j] == w0]
        Tlist.append(sorted(set(range(n)) - set(cos[1:] + [i])))
    for _ in range(60):
        i1, i2 = rng.integers(0, len(Tlist), 2)
        T1, T2 = Tlist[int(i1)], Tlist[int(i2)]
        if T1 == T2:
            continue
        l1, l2 = lam_of(T1, dom), lam_of(T2, dom)
        M1 = [[0] * j + l1 + [0] * (s - 1 - j) for j in range(s)]
        M2 = [[0] * j + l2 + [0] * (s - 1 - j) for j in range(s)]
        d = inter_dim(M1, M2, L)
        expect = max(0, L - len(set(T1) | set(T2)))
        ok_pw = ok_pw and (d == expect)
    print(f"    pairwise law dim(M cap M') = max(0, n-k-|TuT'|): {ok_pw}")

    # the packing profile of the caught traces inside Z
    allv = [v for tr in traces for v in tr]
    span = rref_rank(allv)
    hist = {}
    idx = rng.integers(0, len(traces), (80, 2))
    for i1, i2 in idx:
        if i1 == i2:
            continue
        d = inter_dim(traces[int(i1)], traces[int(i2)], L)
        hist[d] = hist.get(d, 0) + 1
    tot = len(traces) * (s - 1)
    print(f"    PACKING PROFILE: {len(traces)} traces of dim {s - 1}"
          f" inside Z (dim {len(Zb)}):")
    print(f"      total dim mass {tot}, span = {span}"
          f" -> overfill x{tot / span:.1f}")
    print(f"      pairwise-intersection histogram (80 samples): {hist}")


# ==========================================================================
def part2():
    n = 16
    dom = mk_domain(Q, n)
    rng = np.random.default_rng(88)

    def bad_pages(f1, f2, k, t, s):
        A = np.array(highband(f1, dom, k), dtype=np.int64)
        B = np.array(highband(f2, dom, k), dtype=np.int64)
        HA, HB = hankel(A, t, s), hankel(B, t, s)
        Ts = combinations(range(n), t)
        pages, spine = scan_book(HA, HB, dom, Ts, s)
        return pages, spine

    # sanity of the divisor criterion at k=8: planted error, known witness
    k, t, s = 8, 6, 2
    cw = np.array([sum(3 * (j + 1) * pow(int(x), j, Q)
                       for j in range(k)) % Q for x in dom], dtype=np.int64)
    E = sorted(rng.choice(n, size=t, replace=False).tolist())
    g = cw.copy()
    for i in E:
        g[i] = (g[i] + 1 + int(rng.integers(0, Q - 1))) % Q
    W = np.array(highband(g, dom, k), dtype=np.int64)
    Hg = hankel(W, t, s)
    wit = [T for T in combinations(range(n), t)
           if not (Hg @ np.array(lam_of(T, dom), dtype=np.int64) % Q).any()]
    print(f"\nP2  divisor-criterion sanity at k=8: planted witness"
          f" recovered: {tuple(E) in [tuple(w) for w in wit]}"
          f" (#witnesses = {len(wit)})")

    # ---- instance A: rate-1/4 analog, descent available ----------------
    k, t, s = 4, 10, 2
    print(f"\n    instance A (n=16, k=4, s=2, t=10; h=8 nontrivial,"
          f" all-close since 8 >= k+s = 6):  t+1 = {t + 1}")
    wval = [int(pow(int(x), 8, Q)) for x in dom]
    ws = sorted(set(wval))
    for trial in range(3):
        Pr = {(r, w): int(rng.integers(0, Q)) for r in range(k) for w in ws}
        Pr2 = {(r, w): int(rng.integers(0, Q)) for r in range(k) for w in ws}
        f1 = np.array([sum(Pr[(r, wval[i])] * pow(int(dom[i]), r, Q)
                           for r in range(k)) % Q for i in range(n)],
                      dtype=np.int64)
        f2 = np.array([sum(Pr2[(r, wval[i])] * pow(int(dom[i]), r, Q)
                           for r in range(k)) % Q for i in range(n)],
                      dtype=np.int64)
        pages, spine = bad_pages(f1, f2, k, t, s)
        print(f"      descended trial {trial}: B = {len(pages)}"
              f"  spine divisors = {spine} (all-close)")

    # ---- instance B: rate-1/2 analog, no nontrivial descent ------------
    k, t, s = 8, 6, 2
    print(f"\n    instance B (n=16, k=8, s=2, t=6; NO nontrivial descent"
          f" level -- all proper h <= k):  t+1 = {t + 1}")
    f1 = rng.integers(0, Q, n)
    f2 = rng.integers(0, Q, n)
    pages, spine = bad_pages(f1, f2, k, t, s)
    print(f"      random line:          B = {len(pages)}  spine = {spine}")
    T0set = sorted(rng.choice(n, size=t + 1, replace=False).tolist())
    gams = rng.choice(np.arange(1, Q), size=t + 1, replace=False)
    f1 = np.zeros(n, dtype=np.int64)
    f2 = np.zeros(n, dtype=np.int64)
    f2[T0set] = 1
    f1[T0set] = (-gams) % Q
    pages, spine = bad_pages(f1, f2, k, t, s)
    print(f"      planted t+1:          B = {len(pages)}  spine = {spine}")
    best = 0
    for trial in range(3):
        c1 = np.array([sum(int(rng.integers(0, Q)) * pow(int(x), j, Q)
                           for j in range(k)) % Q for x in dom],
                      dtype=np.int64)
        c2 = np.array([sum(int(rng.integers(0, Q)) * pow(int(x), j, Q)
                           for j in range(k)) % Q for x in dom],
                      dtype=np.int64)
        f1 = c1.copy()
        f2 = c2.copy()
        off = [i for i in range(n) if i % 2 == 1]      # off the half-circle
        for i in off:
            f1[i] = int(rng.integers(0, Q))
            f2[i] = int(rng.integers(0, Q))
        pages, spine = bad_pages(f1, f2, k, t, s)
        best = max(best, len(pages))
        print(f"      half-circle trial {trial}: B = {len(pages)}"
              f"  spine = {spine}")
    print(f"      -> rate-1/2 analog best structured B = {best};"
          f" rate-1/4 analog descended B above")


if __name__ == "__main__":
    part1()
    part2()
    print(f"\n  runtime {time.time() - T0:.0f}s")
