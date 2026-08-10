#!/usr/bin/env python3
"""
Shared machinery for the SYMMETRY TEST (ORCH_the_square_root_point.md sec 4) and the
WINDOW IDENTITY test (sec 1).

Reuses experiments/brute_lambda.py for the field tables, mu_n, Lagrange interpolation and
the exact coset weight distribution (identity B_e = H[e]/C(n-e,k), valid for e <= n-k).

Adds:
  * canonical coset representative (first k coordinates zeroed)  -> coset equality test
  * the torus action:  pts[i] = h^i,  so x -> zeta*x is the cyclic shift  f -> roll(f, m)
  * stabiliser order of a coset in mu_n
  * exact enumeration of C^perp shell by shell (via shortened MDS codes)
  * exact additive-character sums as integer vectors over Z[zeta_p]

All arithmetic exact (int64 / python int).  Agent's work.  NOT vouched by the orchestrator.
"""
import sys, itertools
from math import comb
import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from brute_lambda import gf_tables, mu_n, interp_matrices, coset_wd_batch, staircase_count


# ----------------------------------------------------------------- field context
class Ctx:
    def __init__(self, n, k, q, build_subsets=True):
        self.n, self.k, self.q = n, k, q
        self.ADD, self.MUL, self.NEG, self.INV, self.prim = gf_tables(q)
        self.pts = mu_n(q, n, self.MUL, self.prim)      # pts[i] = h^i, h of order n
        self.P = np.array(self.pts, dtype=np.int64)
        if build_subsets:
            self.SUBS, self.L = interp_matrices(self.pts, k, self.ADD, self.MUL,
                                                self.NEG, self.INV)
        # Lagrange matrix for the information set {0..k-1}
        self.Lk = self._lagrange(list(range(k)))
        # field characteristic / trace to prime field
        self.p, self.m = _pm(q)
        self.tr = self._trace_table()

    def _lagrange(self, S):
        """(k,n) matrix Lk with interp_S(f) = sum_j f[S[j]] * Lk[j,:] (as field indices)."""
        ADD, MUL, NEG, INV = self.ADD, self.MUL, self.NEG, self.INV
        n, k = self.n, self.k
        P = self.P
        D = ADD[P[:, None], NEG[P][None, :]]
        Lk = np.zeros((k, n), dtype=np.int64)
        for j in range(k):
            num = np.ones(n, dtype=np.int64)
            den = 1
            for t in range(k):
                if t == j:
                    continue
                num = MUL[num, D[:, S[t]]]
                den = MUL[den, D[S[j], S[t]]]
            Lk[j, :] = MUL[num, INV[den]]
        return Lk

    def canon(self, F):
        """F: (b,n) or (n,).  Canonical coset rep: F - interp_{0..k-1}(F).  First k coords 0."""
        one = (F.ndim == 1)
        Fb = F[None, :] if one else F
        acc = np.zeros_like(Fb)
        for j in range(self.k):
            acc = self.ADD[acc, self.MUL[Fb[:, j][:, None], self.Lk[None, j, :]]]
        out = self.ADD[Fb, self.NEG[acc]]
        return out[0] if one else out

    def in_code(self, v):
        return bool(np.all(self.canon(v) == 0))

    def stab_order(self, f):
        """Largest h | n such that the coset f+C is fixed by the subgroup of order h of mu_n.
        Shifts m with roll(f,m) = f mod C form <m_min>; stabiliser order = n/m_min."""
        n = self.n
        cf = self.canon(np.asarray(f, dtype=np.int64))
        for m in range(1, n):
            if n % m:
                continue
            if np.array_equal(self.canon(np.roll(cf, m)), cf):
                return n // m
        return 1

    def stab_order_batch(self, Fb):
        """Fb: (b,n) CANONICAL reps.  Returns (b,) LINEAR stabiliser orders
        (largest h | n with roll(f, n/h) == f mod C)."""
        n = self.n
        divs = [m for m in range(1, n) if n % m == 0]
        out = np.ones(len(Fb), dtype=np.int64)
        done = np.zeros(len(Fb), dtype=bool)
        for m in divs:                      # ascending m -> descending stabiliser order
            R = self.canon(np.roll(Fb, m, axis=1))
            hit = np.all(R == Fb, axis=1) & (~done)
            out[hit] = n // m
            done |= hit
            if done.all():
                break
        return out

    def pstab_order_batch(self, Fb):
        """PROJECTIVE stabiliser order: largest h | n with roll(f, n/h) == c*f mod C for
        some c in F_q^*.  This is the stabiliser of the syndrome POINT in P(F_q^{n-k}),
        which is the object the geometric form (sec 2) acts on -- N_d(s) = N_d(c*s)."""
        n, q = self.n, self.q
        divs = [m for m in range(1, n) if n % m == 0]
        out = np.ones(len(Fb), dtype=np.int64)
        done = np.zeros(len(Fb), dtype=bool)
        nz = Fb != 0
        anynz = nz.any(axis=1)
        lead = np.argmax(nz, axis=1)                       # first nonzero coord (0 if all zero)
        lv = Fb[np.arange(len(Fb)), lead]
        out[~anynz] = n                                    # zero syndrome: full stabiliser
        done |= ~anynz
        for m in divs:
            R = self.canon(np.roll(Fb, m, axis=1))
            rv = R[np.arange(len(Fb)), lead]
            c = np.where(lv != 0, self.MUL[rv, self.INV[np.maximum(lv, 1)]], 0)
            hit = np.all(R == self.MUL[c[:, None], Fb], axis=1) & (~done)
            out[hit] = n // m
            done |= hit
            if done.all():
                break
        return out

    def lam(self, Fb, chunk=400):
        """Fb: (b,n).  Returns cumulative Lambda_d for d = 0..n-k, exact."""
        outs = []
        for i in range(0, len(Fb), chunk):
            B = coset_wd_batch(Fb[i:i + chunk], self.SUBS, self.L,
                               self.ADD, self.MUL, self.n, self.k)
            outs.append(np.cumsum(B, axis=1))
        return np.concatenate(outs, axis=0)

    # ------------- trace / additive characters
    def _trace_table(self):
        p, m, q = self.p, self.m, self.q
        if m == 1:
            return np.arange(q) % p
        # Tr(a) = a + a^p + ... + a^{p^{m-1}}; compute via MUL table powering
        tr = np.zeros(q, dtype=np.int64)
        for a in range(q):
            s = 0
            x = a
            for _ in range(m):
                s = self.ADD[s, x]
                # x -> x^p
                y = 1
                for _ in range(p):
                    y = self.MUL[y, x]
                x = y
            # s must lie in prime subfield; map to integer 0..p-1
            tr[a] = _prime_subfield_index(self, s)
        return tr


def _prime_subfield_index(ctx, s):
    """s is a field index lying in the prime subfield; return its value in 0..p-1."""
    acc, one = 0, 1
    for v in range(ctx.p):
        if acc == s:
            return v
        acc = ctx.ADD[acc, one]
    raise ValueError("not in prime subfield")


def _pm(q):
    for pp in range(2, q + 1):
        if q % pp == 0:
            e, t = 0, q
            while t % pp == 0:
                t //= pp
                e += 1
            assert t == 1
            return pp, e
    raise ValueError


# ----------------------------------------------------------------- benchmarks
def annealed_ball(n, k, q, d):
    """|C| * Vol(d) / q^n  =  Vol(d) / q^{n-k}  (Fraction-free: return (num, den))."""
    vol = sum(comb(n, i) * (q - 1) ** i for i in range(d + 1))
    return vol, q ** (n - k)


def annealed_subset(n, k, q, d):
    """C(n,d) q^{-(n-k-d)} -- the 'j=0 term' of the window identity."""
    g = n - k - d
    if g >= 0:
        return comb(n, d), q ** g
    return comb(n, d) * q ** (-g), 1


def mds_dual_A(n, k, q, j):
    """A_j^perp for C^perp = [n, n-k, k+1] MDS."""
    if j == 0:
        return 1
    if j < k + 1:
        return 0
    return comb(n, j) * sum((-1) ** i * comb(j, i) * (q ** (j - k - i) - 1)
                            for i in range(j - k))
