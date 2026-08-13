#!/usr/bin/env python3
r"""FROM SCRATCH: the geometry that the prize DEFINITIONS force, with no reduction.

Everything below starts from LANDING.md's definitions (ABF26 Defs 2.3-2.8,
2.11-2.12, 4.1/4.3) and nothing else.  The derivation, then the test.

THE OBJECT THE DEFINITIONS FORCE.  Fix C = RS[F, L, k], delta, t := floor(delta n).
  "Delta(g, C) <= delta"  <=>  g agrees with a codeword outside some T, |T| <= t
                          <=>  g in V_T := C + Coord_T for some |T| = t.
  So the delta-neighbourhood of the code is the ARRANGEMENT
        A_delta = { V_T : |T| = t },   #members = C(n,t),  dim V_T = k + t
  (dim exact for t <= n-k, i.e. below capacity, because RS is MDS).
  Every member is a LINEAR subspace.  Hence for any line ell = {f1 + gamma f2}:
        ell lies inside V_T  <=>  f1, f2 in V_T  <=>  the PAIR (f1,f2) agrees
        with a codeword pair outside T   ( = correlated agreement on S = T-bar),
  and otherwise ell meets V_T in at most one point.  So, verbatim from the defs:
     * delta-close point   = point of the arrangement            (Def 2.3/2.8)
     * correlated agreement = the line lies inside a member       (Def 4.1)
     * CA-bad gamma        = transversal incidence on a line in no member
     * MCA-bad gamma       = the point's own agreement sets are not all
                             explained by members containing enough of the pair
  and the two grand challenges are the RICH-POINTS question (list decoding:
  how many codeword-cylinders through one point) and the RICH-LINES question
  (MCA: how many transversal incidences on one line) FOR ONE ARRANGEMENT.

SYNDROME FORM (the projective home).  Quotient by C: the parity map for RS on
mu_n is H[j][i] = x_i^{j+1} (j = 0..n-k-1) since sum_{x in mu_n} x^m = 0 for
n /| m.  The member V_T maps to the span of the columns {H_i : i in T}, and the
column H_i = x_i * (1, x_i, ..., x_i^{n-k-1}) is a point of the RATIONAL NORMAL
CURVE in P^{n-k-1}.  So, with zero reductions:
     the prize's geometry = the SECANT-FLAT ARRANGEMENT of n marked points on
     a rational normal curve, the marks being a 2-POWER TORSION PACKET of the
     curve's G_m (that is what "smooth domain" is, projectively);
     delta-close <=> the syndrome lies on a t-secant flat of the packet;
     list size   =  number of t-secant flats through the syndrome;
     MCA         =  transversal secant-incidences along a line.

PRE-REGISTERED (before running):
  P1 skeleton dominance: the torus-invariant lines (monomial pencils
     {x^a + gamma x^b} -- the toric 1-skeleton, where every published attack
     below the entropy radius lives) contain the richest line; the max over
     1500 random lines stays below the monomial max, and random means sit at
     the annealed value q * Vol_q(delta,n) / q^{n-k}.
  P2 exponent geometry: monomial richness is decided by the subgroup structure
     of the exponent 4-set {a, b, 1, 0}: (i) a - b = n/2 gives >= 2 rich gammas
     via the zero codeword; (ii) a = b = 1 mod 4 (n = 16) gives ~6 rich gammas
     via the c1*x codewords (quadratic y^2 - c1 y + gamma on mu_4).
  P3 direction alone buys nothing: dense f1 with monomial DIRECTION f2 = x^b
     behaves like a fully random line.
  P4 theorem check: every CA-bad gamma is MCA-bad (0 violations expected).
  P5 the annealed formula matches measured coverage and random-line means
     to within ~20% (first-order inclusion-exclusion).
"""
import math
import random
from math import comb, gcd

import numpy as np

Q = 97


# ------------------------------------------------------------- small helpers
def rank_mod(rows, p=Q):
    M = [list(r) for r in rows]
    if not M:
        return 0
    nr, nc = len(M), len(M[0])
    r = 0
    for c in range(nc):
        piv = None
        for i in range(r, nr):
            if M[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(v * inv) % p for v in M[r]]
        for i in range(nr):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(v - f * w) % p for v, w in zip(M[i], M[r])]
        r += 1
        if r == nr:
            break
    return r


def in_span(cols, vec, p=Q):
    # cols: list of column vectors; vec: column vector
    rows_a = [[c[j] for c in cols] for j in range(len(vec))]
    rows_b = [[c[j] for c in cols] + [vec[j]] for j in range(len(vec))]
    return rank_mod(rows_a, p) == rank_mod(rows_b, p)


def maximal(masks):
    ms = sorted((int(t) for t in masks), key=lambda z: -bin(z).count("1"))
    keep = []
    for t in ms:
        if not any((t & s) == t for s in keep):
            keep.append(t)
    return keep


class Cell:
    def __init__(self, n, k, t, w):
        self.n, self.k, self.t, self.L = n, k, t, n - t
        self.x = np.array([pow(w, i, Q) for i in range(n)], dtype=np.int64)
        assert len(set(self.x.tolist())) == n
        c0, c1 = np.meshgrid(np.arange(Q), np.arange(Q), indexing="ij")
        self.CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * self.x[None, :])
                   % Q).astype(np.uint8)                      # (Q^2, n)
        self.POW2 = (np.uint64(1) << np.arange(n, dtype=np.uint64))
        self.mono = {a: np.array([pow(int(xx), a, Q) for xx in self.x],
                                 dtype=np.uint8) for a in range(n)}
        vol = sum(comb(n, i) * (Q - 1) ** i for i in range(t + 1))
        self.coverage = vol / Q ** (n - k)
        self.annealed_line = Q * self.coverage

    def masks_of(self, f):
        return ((self.CW == f[None, :]) * self.POW2).sum(axis=1)

    def line_stats(self, f1, f2, do_mca=True):
        n, L = self.n, self.L
        gam = np.arange(Q, dtype=np.int64)
        P = ((f1.astype(np.int64)[None, :]
              + gam[:, None] * f2.astype(np.int64)[None, :]) % Q).astype(np.uint8)
        agree = (self.CW[:, None, :] == P[None, :, :]).sum(axis=2)   # (Q^2, Q)
        close = np.nonzero(agree.max(axis=0) >= L)[0]
        n_close = len(close)
        bits1, bits2 = self.masks_of(f1), self.masks_of(f2)
        # pair closeness (Def 4.1, zero loss): max common agreement >= L?
        l1 = np.nonzero((self.CW == f1[None, :]).sum(axis=1) >= L)[0]
        l2 = np.nonzero((self.CW == f2[None, :]).sum(axis=1) >= L)[0]
        pair_close = False
        for u in l1:
            bu = int(bits1[u])
            for v in l2:
                if bin(bu & int(bits2[v])).count("1") >= L:
                    pair_close = True
                    break
            if pair_close:
                break
        ca_bad = 0 if pair_close else n_close
        mca_bad = None
        if do_mca:
            mca_bad = 0
            for g in close:
                ws = np.nonzero(agree[:, g] >= L)[0]
                Am = ((self.CW[ws] == P[g][None, :]) * self.POW2).sum(axis=1)
                is_bad = False
                for A in Am:
                    A = int(A)
                    tr1 = maximal(np.unique(bits1 & np.uint64(A)))
                    tr2 = maximal(np.unique(bits2 & np.uint64(A)))
                    if tr1 and tr1[0] == A and tr2 and tr2[0] == A:
                        continue                     # A fully explained both
                    sub = A
                    while True:
                        if bin(sub).count("1") >= L:
                            ok1 = any((sub & tt) == sub for tt in tr1)
                            ok2 = any((sub & tt) == sub for tt in tr2)
                            if not (ok1 and ok2):
                                is_bad = True
                                break
                        if sub == 0:
                            break
                        sub = (sub - 1) & A
                    if is_bad:
                        break
                if is_bad:
                    mca_bad += 1
        return n_close, ca_bad, mca_bad, pair_close


# ---------------------------------------------------------------- panel A
def panel_A(cell):
    n, k, t = cell.n, cell.k, cell.t
    print("=" * 108)
    print("(A) THE DICTIONARY, VERIFIED AT (q=97, n=8, k=2, t=4): arrangement"
          " membership, secant flats, CA = line-in-member")
    print("=" * 108)
    H = [[pow(int(xx), j + 1, Q) for xx in cell.x] for j in range(n - k)]
    z = max(int((np.array(H) @ cell.CW.T.astype(np.int64) % Q).max(initial=0))
            for _ in [0])
    print(f"  parity map H[j][i] = x_i^(j+1):  max |H . codeword| mod q ="
          f" {z}   (0 = H annihilates the code; columns lie on the")
    print("  rational normal curve x_i * (1, x_i, ..., x_i^{n-k-1}) in"
          " P^{n-k-1} -- the SECANT picture is exact, not an analogy)")
    cols = [[H[j][i] for j in range(n - k)] for i in range(n)]
    from itertools import combinations
    Ts = list(combinations(range(n), t))
    rng = np.random.default_rng(0)
    mism = 0
    for _ in range(300):
        g = rng.integers(0, Q, n).astype(np.uint8)
        close = bool((cell.CW == g[None, :]).sum(axis=1).max() >= cell.L)
        s = [int(v) for v in (np.array(H) @ g.astype(np.int64) % Q)]
        on_secant = any(in_span([cols[i] for i in T], s) for T in Ts)
        mism += (close != on_secant)
    print(f"  300 random words:  [delta-close]  vs  [syndrome on a t-secant"
          f" flat of the marked points]:  {mism} mismatches")
    mism2 = 0
    rng2 = random.Random(1)
    for _ in range(25):
        f1 = rng.integers(0, Q, n).astype(np.uint8)
        f2 = rng.integers(0, Q, n).astype(np.uint8)
        if rng2.random() < 0.5:      # half the sample: force pair-closeness
            T = rng2.sample(range(n), t)
            u = cell.CW[rng2.randrange(Q * Q)].copy()
            v = cell.CW[rng2.randrange(Q * Q)].copy()
            f1, f2 = u, v
            for i in T:
                f1[i] = rng2.randrange(Q)
                f2[i] = rng2.randrange(Q)
        _, _, _, pair_close = cell.line_stats(f1, f2, do_mca=False)
        s1 = [int(v_) for v_ in (np.array(H) @ f1.astype(np.int64) % Q)]
        s2 = [int(v_) for v_ in (np.array(H) @ f2.astype(np.int64) % Q)]
        both = any(in_span([cols[i] for i in T], s1)
                   and in_span([cols[i] for i in T], s2) for T in Ts)
        mism2 += (pair_close != both)
    print(f"  25 lines (half engineered pair-close):  [pair delta-close, Def"
          f" 4.1]  vs  [both syndromes in ONE t-column span,")
    print(f"  i.e. the line lies inside a member]:  {mism2} mismatches")
    print("  => 'correlated agreement' IS 'the line lies inside a member of"
          " the arrangement'.  Every member is linear, so the")
    print("     line otherwise meets it in <= 1 point: CA-bad gammas are"
          " TRANSVERSAL INCIDENCES.  The definitions force this")
    print("     picture; nothing was chosen.")


# ---------------------------------------------------------------- census
def run_family(cell, fam, do_mca=True):
    out = []
    for f1, f2, tag in fam:
        nc, ca, mca, pc = cell.line_stats(f1, f2, do_mca=do_mca and True)
        out.append((nc, ca, mca, pc, tag))
    return out


def census(cell, n_random, label, mono_lo=2):
    n = cell.n
    rng = np.random.default_rng(7)
    fams = {}
    fams["F0 monomial pencils"] = [
        (cell.mono[a], cell.mono[b], (a, b))
        for a in range(mono_lo, n) for b in range(mono_lo, a)]
    rr = random.Random(11)
    f1s = []
    for _ in range(200):
        a, c, b = rr.sample(range(mono_lo, n), 3)
        al = rr.randrange(1, Q)
        f1 = (cell.mono[a].astype(np.int64)
              + al * cell.mono[c].astype(np.int64)) % Q
        f1s.append((f1.astype(np.uint8), cell.mono[b], (a, c, b)))
    fams["F1 binomial + monomial"] = f1s
    f2s = []
    for _ in range(200):
        a, c, b, d = rr.sample(range(mono_lo, n), 4)
        al, be = rr.randrange(1, Q), rr.randrange(1, Q)
        f1 = (cell.mono[a].astype(np.int64) + al * cell.mono[c].astype(np.int64)) % Q
        f2 = (cell.mono[b].astype(np.int64) + be * cell.mono[d].astype(np.int64)) % Q
        f2s.append((f1.astype(np.uint8), f2.astype(np.uint8), (a, c, b, d)))
    fams["F2 binomial pencils"] = f2s
    fams["F3 random dense lines"] = [
        (rng.integers(0, Q, n).astype(np.uint8),
         rng.integers(0, Q, n).astype(np.uint8), i) for i in range(n_random)]
    fams["F4 dense + monomial dir"] = [
        (rng.integers(0, Q, n).astype(np.uint8),
         cell.mono[rr.randrange(mono_lo, n)], i) for i in range(200)]

    print("\n" + "=" * 108)
    print(f"(B) THE CENSUS AT {label}:  close-gamma incidences, CA-bad,"
          f" MCA-bad, per family")
    print("=" * 108)
    print(f"  annealed per line = q * coverage = {cell.annealed_line:.3f}"
          f"   (coverage = Vol_q(delta,n)/q^(n-k) = {cell.coverage:.3e})")
    print(f"    {'family':>26} {'#lines':>7} {'mean close':>11}"
          f" {'max close':>10} {'mean CA':>8} {'mean MCA':>9} {'max MCA':>8}"
          f" {'CA>MCA?':>8}")
    results = {}
    for name, fam in fams.items():
        do_mca = not name.startswith("F3") or True
        res = run_family(cell, fam, do_mca=do_mca)
        results[name] = res
        ncs = np.array([r[0] for r in res], float)
        cas = np.array([r[1] for r in res], float)
        mcs = np.array([r[2] if r[2] is not None else 0 for r in res], float)
        viol = int(sum(1 for r in res if r[2] is not None and r[1] > r[2]))
        print(f"    {name:>26} {len(res):>7} {ncs.mean():>11.3f}"
              f" {int(ncs.max()):>10} {cas.mean():>8.3f} {mcs.mean():>9.3f}"
              f" {int(mcs.max()):>8} {viol:>8}")
    return results


def panel_C(cell, res_mono):
    n = cell.n
    print("\n" + "=" * 108)
    print("(C) MONOMIAL STRUCTURE: richness against the subgroup geometry of"
          " the exponent set {a, b, 1, 0}")
    print("=" * 108)
    by_g = {}
    rich = []
    for nc, ca, mca, pc, (a, b) in res_mono:
        g = gcd(a - b, n)
        by_g.setdefault(g, []).append(nc)
        rich.append((nc, ca, mca, a, b, g))
    print(f"    {'gcd(a-b, n)':>12} {'#pencils':>9} {'mean close':>11}"
          f" {'max close':>10}")
    for g in sorted(by_g):
        v = np.array(by_g[g], float)
        print(f"    {g:>12} {len(v):>9} {v.mean():>11.3f} {int(v.max()):>10}")
    rich.sort(reverse=True)
    print(f"\n    the champions ({'a':>2},{'b':>2}) with invariants:")
    print(f"    {'close':>6} {'CA-bad':>7} {'MCA-bad':>8} {'a':>4} {'b':>4}"
          f" {'gcd(a-b,n)':>11} {'gcd(a-1,n)':>11} {'gcd(b-1,n)':>11}")
    for nc, ca, mca, a, b, g in rich[:8]:
        print(f"    {nc:>6} {ca:>7} {mca:>8} {a:>4} {b:>4} {g:>11}"
              f" {gcd(a - 1, n):>11} {gcd(b - 1, n):>11}")


def main():
    random.seed(3)
    # cell J: q=97, n=8, mu_8 = <64>, k=2 (rho=1/4), t=4 = Johnson edge
    cellJ = Cell(8, 2, 4, 64)
    # cell W: q=97, n=16, mu_16 = <8>, k=2 (rho=1/8), t=11 (delta=11/16):
    #   beyond Johnson (0.6875 > 0.6464), coverage 4.3e-3 << 1: THE toy window
    cellW = Cell(16, 2, 11, 8)

    panel_A(cellJ)

    resW = census(cellW, 1500, "the WINDOW cell (q=97, n=16, k=2, delta=11/16"
                               " -- beyond Johnson, below entropy radius)")
    panel_C(cellW, resW["F0 monomial pencils"])

    resJ = census(cellJ, 500, "the JOHNSON cell (q=97, n=8, k=2, delta=1/2)")

    print("\n" + "=" * 108)
    print("(D) VERDICTS ON THE PRE-REGISTRATIONS")
    print("=" * 108)
    for label, res in (("window", resW), ("johnson", resJ)):
        mono_max = max(r[0] for r in res["F0 monomial pencils"])
        rand_max = max(r[0] for r in res["F3 random dense lines"])
        rand_mean = np.mean([r[0] for r in res["F3 random dense lines"]])
        f4_mean = np.mean([r[0] for r in res["F4 dense + monomial dir"]])
        print(f"  [{label:>7}] mono max {mono_max}  vs  random max {rand_max}"
              f" (mean {rand_mean:.3f}, annealed"
              f" {(cellW if label == 'window' else cellJ).annealed_line:.3f});"
              f"  F4 mean {f4_mean:.3f}")


if __name__ == "__main__":
    main()
