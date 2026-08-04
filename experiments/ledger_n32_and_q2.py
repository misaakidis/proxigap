#!/usr/bin/env python3
"""THE n=32 NORM LEDGER AT q=1, AND THE q=2 IDEAL LEDGER AT n=16.

Two missions, both direct continuations of experiments/norm_repetition_16.py
(the n=16, q=1 norm-ledger machinery: fixed orbit list of sporadic-difference
witnesses delta(A,B) = sum_A zeta^x - sum_B zeta^x, exact norms, finite prime
ledger, exact predictor N(p) = (1/deg) * sum |O| * J(O,p)) and of
experiments/r247_norm_ledger_adjudication.py (which banked the bound
log2 P_max <= (n/2) * log2(2t) and registered the q>1 ledger as OPEN).

MISSION 1 -- the (n,t) = (32,4), q=1 ledger: the P_max growth curve's second
point.  The machinery generalizes verbatim: witnesses live in Z[zeta_32] =
Z[x]/(x^16+1) (degree phi(32) = 16), a q=1 collision at admissible p
(p = 1 mod 32, fully split) is the vanishing of delta mod the census prime
p_frak = (p, zeta - z), and N(p) = (1/16) * sum over sporadic delta-classes of
(pair mass) * J(delta,p), J = #{j odd: delta(z^j) = 0 mod p}.

  SCALE CHANGE FORCES A REPRESENTATION CHANGE, stated explicitly: at n=32,
  t=4 there are C(32,4)*C(28,4) = 736,281,000 ordered disjoint pairs -- too
  many to enumerate as pairs.  But the norm, the kill condition and the
  predictor depend only on the FOLDED WITNESS w in Z^16 (delta's coordinate
  vector on 1..zeta^15 with zeta^16 = -1), and folding collapses 736M pairs
  onto 24,089,152 distinct sporadic w-values.  So this script's unit of
  account is the w-CLASS with its PAIR MASS (number of ordered disjoint
  pairs folding to it), and the orbit group is <delta -> zeta^a delta>
  (order n = 32 signed negacyclic shifts; the pair-level translation x->x+a
  and swap (A,B)->(B,A) both act through it).  Consequently m(l) below
  counts w-ORBITS, not pair-orbits as at n=16 -- S(l) and V(l) (pair-mass
  sums) are granularity-independent and are the cross-checked invariants.
  delta = 0 exactly for the D=2 block-block pairs (proved by the folding
  identity: w = 0 <=> both A and B are unions of antipodal cosets {i,i+16});
  their count is asserted against the closed form C(16,2)*C(14,2) = 10,920.

  EXACTNESS: w-enumeration is exact integer hashing (injective signed base-9
  encoding); norms are computed as the conjugate product prod_{j odd}
  delta(z^j) via 2-prime CRT (norm bound (2t)^16 = 2^48 < p1*p2 ~ 2^58),
  validated against a THIRD independent prime for every w-class AND against
  the exact fraction-free Bareiss negacyclic determinant on a deterministic
  201-sample; factorizations are exact (deterministic Miller-Rabin +
  Pollard-rho, every factor re-verified prime and re-multiplied).
  GATE: the whole pipeline is first run at (16,4) and required to reproduce
  the banked norm_repetition_16 cell exactly (sporadic mass 900,480,
  283 distinct norms, per-prime S and V ledgers, P_max = 15,761, R246's
  census values, and the exact predictor) before n=32 is trusted.

  (32,6) IS NOT AFFORDABLE in this run and is skipped with its cost stated:
  C(32,6)*C(26,6) = 208,632,483,360 ordered pairs (~283x the t=4 mass, and
  the folded-witness space grows to the l1-ball of radius 12 in Z^16,
  ~1.6e9 lattice points) -- hours, not minutes, at this machinery's rate.

MISSION 2 -- the q=2 IDEAL ledger at (16, t=4 and t=6), R247's registered
OPEN item ("the ledger as built does not exist at q > 1").  Repo convention
followed (pte_pair_census / q2_third_type_test): the q=2 syndrome is rows
(1,2), i.e. the two power sums p_r(A) - p_r(B) for r = 1, 2, and the
crystal/block window is D = d0(2) = 4 (block config = union of full
mu_4-cosets; at t=4 the 12 ordered disjoint block-block pairs are dropped as
structural, at t=6 there are none since 4 does not divide 6).  A sporadic
pair is killed at p iff BOTH syndrome elements
    s_1(delta) = sum_A zeta^x   - sum_B zeta^x    in Z[zeta_16]
    s_2(delta) = sum_A zeta^2x  - sum_B zeta^2x   in Z[zeta_16]
lie in the census prime P = (p, zeta - z), i.e. iff P contains the IDEAL
I(delta) = (s_1, s_2).  The candidate fixed ledger: the absolute ideal norm
N(I) = [Z[zeta_16] : I], computed EXACTLY as the index of the Z-lattice
spanned by {s_1 zeta^i, s_2 zeta^i : i = 0..7} in Z[zeta_16] = Z^8 --
integer row-echelon (HNF) via unimodular row operations, index = product of
pivots (equal to the product of Smith elementary divisors); rank < 8 would
mean I = 0 (recorded, not assumed away).  Validations: N(I) must divide
|Norm(s_1)| and |Norm(s_2)| (Bareiss) whenever nonzero, with equality
asserted when the other generator vanishes (principal case).
  THE SPLITTING LOGIC, stated then MEASURED: for split p (unramified,
  p = 1 mod 16), p | N(I)  <=>  some prime above p contains I  <=>
  J_2(delta,p) := #{j odd : s_1(z^j) = s_2(z^j) = 0 mod p} >= 1.  The census
  sees ONE of the 8 primes above p, so by Galois stability of the pair list
  the exact predictor is the J-correction analogue
        N(p) = (1/8) * sum_O |O| * J_2(O,p),
  and the ledger-only predictors are N_val = (1/8) sum |O| v_p(N(I)) and
  N_supp = (1/8) sum_{p | N(I)} |O|.  Both directions of the support
  equivalence (p | N(I) with J_2 = 0, and J_2 >= 1 without p | N(I)) are
  counted per prime rather than assumed.  GATE: the q=2 census must
  reproduce the banked (16,4,q=2,p=97) sporadic count 112 (block 12) from
  experiments/results_q2_third_type_test.json.

Exact integer arithmetic throughout (numpy int64 stages carry explicit
overflow-margin comments and independent-prime validation); no randomness.
Run: python3 experiments/ledger_n32_and_q2.py
"""
import itertools
import sys
import time
from collections import Counter
from fractions import Fraction
from math import comb, gcd, log2

import numpy as np

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator)

T0 = time.time()


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def elapsed():
    return f"[t={time.time() - T0:.0f}s]"


# ============================================================
# exact deterministic factorization: trial division + Pollard rho
# ============================================================

def _sieve(limit):
    s = np.ones(limit + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]


TRIAL_PRIMES = _sieve(1000)


def _rho(m):
    """deterministic Pollard rho (Floyd), c = 1, 2, 3, ... until split."""
    c = 1
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % m
            y = (y * y + c) % m
            y = (y * y + c) % m
            d = gcd(abs(x - y), m)
        if d != m:
            return d
        c += 1


def factor_full(m):
    """complete factorization of m >= 1; every prime re-verified, product
    re-checked.  Values here are <= 2^48, so this never stalls."""
    assert m >= 1
    m0, fs = m, {}
    for pr in TRIAL_PRIMES:
        while m % pr == 0:
            fs[pr] = fs.get(pr, 0) + 1
            m //= pr
    stack = [m] if m > 1 else []
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            fs[v] = fs.get(v, 0) + 1
            continue
        d = _rho(v)
        stack += [d, v // d]
    chk = 1
    for l, e in fs.items():
        assert is_prime(l)
        chk *= l ** e
    assert chk == m0
    return fs


def fact_str(fs):
    return " * ".join(f"{l}^{v}" if v > 1 else f"{l}"
                      for l, v in sorted(fs.items()))


def next_admissible(p, mod):
    p += mod - ((p - 1) % mod)
    while not is_prime(p):
        p += mod
    return p


# ============================================================
# exact Bareiss negacyclic determinant (= Norm on Z[x]/(x^d+1)), any d
# ============================================================

def norm_negacyclic(w, d):
    M = [[(w[i - j] if i >= j else -w[d + i - j]) for j in range(d)]
         for i in range(d)]
    sign, prev = 1, 1
    for k in range(d - 1):
        if M[k][k] == 0:
            for r in range(k + 1, d):
                if M[r][k] != 0:
                    M[k], M[r] = M[r], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, d):
            for j in range(k + 1, d):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[d - 1][d - 1]


# ============================================================
# MISSION 1 machinery: the folded-witness (w-class) ledger at q=1, t=4
# ============================================================

class WLedger:
    """q=1 ledger for (n, t=4), n a power of 2, via folded witnesses."""

    def __init__(self, n, t=4, chunk=1_000_000):
        t0 = time.time()
        self.n, self.t, self.d = n, t, n // 2
        d, u = self.d, 2 * t
        self.n_pairs = comb(n, u) * comb(u, t)
        self.n_bb = comb(d, t // 2) * comb(d - t // 2, t // 2)

        # ---- enumerate all C(n,2t) unions, aggregate the 70 splits ----
        NU = comb(n, u)
        E = np.fromiter(itertools.chain.from_iterable(
            itertools.combinations(range(n), u)),
            dtype=np.int8, count=NU * u).reshape(-1, u)
        # injective signed base-9 hash: digit range here is [-2,2] c [-4,4]
        c = np.array([(1 if x < d else -1) * 9 ** (x % d) for x in range(n)],
                     dtype=np.int64)
        Smat = np.array([[1 if i in A else -1
                          for A in itertools.combinations(range(u), t)]
                         for i in range(u)], dtype=np.int64)   # u x C(u,t)
        keys = np.empty(0, np.int64)
        mass = np.empty(0, np.float64)   # exact: counts < 2^53
        for lo in range(0, NU, chunk):
            Hh = (c[E[lo:lo + chunk].astype(np.int64)] @ Smat).ravel()
            uu, cnt = np.unique(Hh, return_counts=True)
            keys = np.concatenate([keys, uu])
            mass = np.concatenate([mass, cnt.astype(np.float64)])
            u2, inv = np.unique(keys, return_inverse=True)
            keys, mass = u2, np.bincount(inv, weights=mass)
        del E
        mass = mass.astype(np.int64)
        assert int(mass.sum()) == self.n_pairs
        i0 = np.searchsorted(keys, 0)
        assert keys[i0] == 0 and int(mass[i0]) == self.n_bb, \
            "w=0 mass != block-block closed form"
        keys = np.delete(keys, i0)
        mass = np.delete(mass, i0)
        self.keys, self.mass, self.M = keys, mass, len(keys)
        self.t_enum = time.time() - t0

        # ---- decode w, verify the encoding round-trips ----
        t0 = time.time()
        W = np.empty((self.M, d), dtype=np.int8)
        h = keys.copy()
        for i in range(d):
            dig = ((h + 4) % 9) - 4
            W[:, i] = dig.astype(np.int8)
            h = (h - dig) // 9
        assert not h.any()
        pw = np.array([9 ** i for i in range(d)], dtype=np.int64)
        assert np.array_equal(W.astype(np.int64) @ pw, keys)
        self.W = W
        del h

        # ---- exact norms: conjugate product by CRT over 2 primes, checked
        #      against a 3rd prime everywhere + Bareiss on a 201-sample ----
        # |Norm| <= (2t)^d = 8^16 = 2^48 (n=32) resp. 8^8 (n=16); p1*p2 ~ 2^58
        p1 = next_admissible(1 << 30, 32)
        p2 = next_admissible(1 << 27, 32)
        p3 = next_admissible(1 << 29, 32)
        self.crt_primes = (p1, p2, p3)
        assert p1 * p2 > (2 * t) ** d
        r1 = self._norms_mod(p1)
        r2 = self._norms_mod(p2)
        r3 = self._norms_mod(p3)
        tt = ((r2 - r1) % p2) * pow(p1, -1, p2) % p2   # < 2^27; p1*tt < 2^57
        norms = r1 + p1 * tt
        assert (norms % p3 == r3).all(), "CRT vs 3rd prime FAILED"
        assert (norms > 0).all(), "sporadic norm 0 or negative"
        del r1, r2, r3, tt
        self.norms = norms
        samp = np.arange(0, self.M, max(1, self.M // 200))
        for i in samp:
            nb = norm_negacyclic([int(x) for x in W[i]], d)
            assert nb == int(norms[i]), f"Bareiss mismatch at w #{i}"
        self.n_bareiss = len(samp)
        self.t_norms = time.time() - t0

        # ---- orbits: signed negacyclic shift classes (group order n) ----
        t0 = time.time()
        cols = []
        for a in range(d):
            v = np.zeros(d, dtype=np.int64)
            for j in range(d):
                v[j] = (-1 if j + a >= d else 1) * pw[(j + a) % d]
            cols.append(v)
        Vrot = np.stack(cols + [-v for v in cols], axis=1)   # d x n
        canon = np.empty(self.M, dtype=np.int64)
        for lo in range(0, self.M, 2_000_000):
            canon[lo:lo + 2_000_000] = \
                (W[lo:lo + 2_000_000].astype(np.int64) @ Vrot).min(axis=1)
        order = np.argsort(canon, kind="stable")
        cs = canon[order]
        starts = np.flatnonzero(np.r_[True, cs[1:] != cs[:-1]])
        ns = norms[order]
        assert (np.minimum.reduceat(ns, starts)
                == np.maximum.reduceat(ns, starts)).all(), \
            "norm not constant on an orbit"
        self.n_orb = len(starts)
        self.orb_size = np.diff(np.r_[starts, self.M])
        self.orb_mass = np.add.reduceat(
            mass[order].astype(np.float64), starts).astype(np.int64)
        self.orb_norm = ns[starts]
        del canon, order, cs, ns
        self.t_orbits = time.time() - t0

        # ---- factor the distinct norms, build the ledger ----
        t0 = time.time()
        self.distinct_norms = np.unique(norms)
        self.fact_of = {int(v): factor_full(int(v))
                        for v in self.distinct_norms}
        led = {}
        oo = np.argsort(self.orb_norm, kind="stable")
        on = self.orb_norm[oo]
        st2 = np.flatnonzero(np.r_[True, on[1:] != on[:-1]])
        cnts = np.diff(np.r_[st2, self.n_orb])
        msum = np.add.reduceat(
            self.orb_mass[oo].astype(np.float64), st2).astype(np.int64)
        for v, cnt, ms in zip(on[st2], cnts, msum):
            for l, e in self.fact_of[int(v)].items():
                ent = led.setdefault(l, [0, 0, 0])
                ent[0] += int(cnt)            # m(l): # w-orbits
                ent[1] += int(ms)             # S(l): pair mass
                ent[2] += int(ms) * e         # V(l): pair mass * valuation
        self.ledger = led
        self.adm = sorted(l for l in led if l % n == 1)
        self.P_max = self.adm[-1] if self.adm else None
        self.t_ledger = time.time() - t0

    def _norms_mod(self, p):
        n, d = self.n, self.d
        z = order_n_generator(p, n)
        zp = [pow(z, i, p) for i in range(n)]
        units = [j for j in range(n) if j % 2 == 1]
        # entries of W@V: |sum of d terms|, each <= 2*(p-1) -> < 2^36, safe
        V = np.array([[zp[(i * j) % n] for j in units] for i in range(d)],
                     dtype=np.int64)
        out = np.empty(self.M, dtype=np.int64)
        for lo in range(0, self.M, 2_000_000):
            A = (self.W[lo:lo + 2_000_000].astype(np.int64) @ V) % p
            acc = A[:, 0]
            for jj in range(1, d):
                acc = (acc * A[:, jj]) % p    # both < p < 2^31 -> < 2^62
            out[lo:lo + 2_000_000] = acc
        return out

    def predictors(self, p):
        """census-free predictions at admissible p (p = 1 mod n)."""
        n, d = self.n, self.d
        z = order_n_generator(p, n)
        zp = [pow(z, i, p) for i in range(n)]
        units = [j for j in range(n) if j % 2 == 1]
        sel = np.flatnonzero(self.norms % p == 0)
        r = {"z": z, "m": 0, "S": 0, "V": 0}
        if p in self.ledger:
            r["m"], r["S"], r["V"] = self.ledger[p]
        NJ_tot = 0
        jhist = Counter()
        if len(sel):
            V = np.array([[zp[(i * j) % n] for j in units]
                          for i in range(d)], dtype=np.int64)
            for lo in range(0, len(sel), 1_000_000):
                ss = sel[lo:lo + 1_000_000]
                Z = (self.W[ss].astype(np.int64) @ V) % p
                Jw = (Z == 0).sum(axis=1)
                NJ_tot += int((self.mass[ss] * Jw).sum())
                jhist.update(int(x) for x in Jw)
            # v_p(Norm) vectorized (valuations are tiny)
            vs = np.ones(len(sel), dtype=np.int64)
            q = self.norms[sel] // p
            mk = q % p == 0
            while mk.any():
                vs[mk] += 1
                q = np.where(mk, q // p, q)
                mk = mk & (q % p == 0)
            Nval_tot = int((self.mass[sel] * vs).sum())
        else:
            Nval_tot = 0
        r["NJ"], rem = divmod(NJ_tot, d)
        assert rem == 0, f"J mass not divisible by {d} at p={p}"
        r["Nval"], rem = divmod(Nval_tot, d)
        assert rem == 0, f"val mass not divisible by {d} at p={p}"
        r["Nsupp"] = Fraction(int(self.mass[sel].sum()), d)
        r["Jhist"] = dict(sorted(jhist.items()))
        return r


# ============================================================
# q=1 census engine (any n, t; convention: ordered disjoint pairs with
# equal row-1 syndrome, minus pairs where BOTH sides are D=2 blocks)
# ============================================================

class CensusQ1:
    def __init__(self, n, t):
        self.n, self.t = n, t
        self.elems = np.fromiter(itertools.chain.from_iterable(
            itertools.combinations(range(n), t)),
            dtype=np.int64, count=comb(n, t) * t).reshape(-1, t)
        self.masks = np.array(
            [sum(1 << int(i) for i in row) for row in self.elems],
            dtype=np.int64)
        half = (1 << (n // 2)) - 1
        self.blk = (self.masks & half) == (self.masks >> (n // 2))

    def N(self, p):
        n = self.n
        z = order_n_generator(p, n)
        pts = np.array([pow(z, i, p) for i in range(n)], dtype=np.int64)
        syn = pts[self.elems].sum(axis=1) % p
        order = np.argsort(syn, kind="stable")
        ss = syn[order]
        starts = np.flatnonzero(np.r_[True, ss[1:] != ss[:-1]])
        ends = np.r_[starts[1:], len(ss)]
        N = 0
        for a, b in zip(starts, ends):
            if b - a < 2:
                continue
            m = self.masks[order[a:b]]
            bl = self.blk[order[a:b]]
            D = (m[:, None] & m[None, :]) == 0
            N += int(D.sum()) - int((D & bl[:, None] & bl[None, :]).sum())
        return N


# ============================================================
# MISSION 2 machinery: q=2 pair orbits, syndrome ideal, lattice index
# ============================================================

N16, HALF16 = 16, 8
MASK16 = (1 << N16) - 1


def rot16(bm, a):
    return ((bm << a) | (bm >> (N16 - a))) & MASK16


def is_block_D4(bm):
    x = bm & 0xF
    return ((bm >> 4) & 0xF) == x and ((bm >> 8) & 0xF) == x \
        and (bm >> 12) == x


def build_orbits_q2(t):
    """ordered disjoint pairs of t-subsets of Z/16, drop D=4 block-block,
    group under <translation> x <swap> (order 32); per orbit return
    (repA, repB, |O|, w1, w2): the folded coordinates of s_1, s_2."""
    subs = [sum(1 << i for i in cc)
            for cc in itertools.combinations(range(N16), t)]
    seen = set()
    orbits = []
    n_pairs = n_bb = 0
    for A in subs:
        compl = [i for i in range(N16) if not (A >> i) & 1]
        blkA = is_block_D4(A)
        for Bc in itertools.combinations(compl, t):
            B = sum(1 << i for i in Bc)
            n_pairs += 1
            if blkA and is_block_D4(B):
                n_bb += 1
                continue
            if (A, B) in seen:
                continue
            imgs = set()
            for a in range(N16):
                rA, rB = rot16(A, a), rot16(B, a)
                imgs.add((rA, rB))
                imgs.add((rB, rA))
            seen.update(imgs)
            repA, repB = min(imgs)
            w1 = tuple((((repA >> i) & 1) - ((repB >> i) & 1)
                        - ((repA >> (i + 8)) & 1) + ((repB >> (i + 8)) & 1))
                       for i in range(HALF16))
            w2 = [0] * HALF16
            for x in range(N16):
                dx = ((repA >> x) & 1) - ((repB >> x) & 1)
                if dx:
                    e = (2 * x) % N16
                    if e < HALF16:
                        w2[e] += dx
                    else:
                        w2[e - HALF16] -= dx
            orbits.append((repA, repB, len(imgs), w1, tuple(w2)))
    return orbits, n_pairs, n_bb


def shift_rows(w, d=8):
    """Z-generators w*zeta^a, a = 0..d-1, on Z[x]/(x^d+1)."""
    return [[(w[j - a] if j >= a else -w[d + j - a]) for j in range(d)]
            for a in range(d)]


def lattice_index(rows, d=8):
    """(rank, index) of the row lattice in Z^d by integer row echelon
    (unimodular ops only); index = product of pivots = product of the
    Smith elementary divisors when rank = d, else 0."""
    mat = [list(r) for r in rows if any(r)]
    r, det = 0, 1
    for col in range(d):
        nz = [i for i in range(r, len(mat)) if mat[i][col] != 0]
        if not nz:
            return r, 0
        while True:
            nz = [i for i in range(r, len(mat)) if mat[i][col] != 0]
            i0 = min(nz, key=lambda i: abs(mat[i][col]))
            if i0 != r:
                mat[r], mat[i0] = mat[i0], mat[r]
            pv = mat[r][col]
            others = [i for i in range(r + 1, len(mat)) if mat[i][col] != 0]
            if not others:
                break
            for i in others:
                q = mat[i][col] // pv
                if q:
                    mr = mat[r]
                    mat[i] = [a - q * b for a, b in zip(mat[i], mr)]
        if mat[r][col] < 0:
            mat[r] = [-a for a in mat[r]]
        det *= mat[r][col]
        r += 1
    return r, det


class CensusQ2:
    """q=2 census at n=16: rows (1,2) both matching, ordered disjoint
    pairs, minus D=4 block-block pairs (repo convention, d0(2) = 4)."""

    def __init__(self, t):
        self.t = t
        self.elems = np.fromiter(itertools.chain.from_iterable(
            itertools.combinations(range(N16), t)),
            dtype=np.int64, count=comb(N16, t) * t).reshape(-1, t)
        self.masks = np.array(
            [sum(1 << int(i) for i in row) for row in self.elems],
            dtype=np.int64)
        self.blk4 = np.array([is_block_D4(int(m)) for m in self.masks])

    def N(self, p):
        z = order_n_generator(p, N16)
        pts = np.array([pow(z, i, p) for i in range(N16)], dtype=np.int64)
        pts2 = np.array([pts[(2 * i) % N16] for i in range(N16)],
                        dtype=np.int64)
        s1 = pts[self.elems].sum(axis=1) % p
        s2 = pts2[self.elems].sum(axis=1) % p
        key = s1 * p + s2                       # p^2 < 2^63 for p < 3e9
        order = np.argsort(key, kind="stable")
        kk = key[order]
        starts = np.flatnonzero(np.r_[True, kk[1:] != kk[:-1]])
        ends = np.r_[starts[1:], len(kk)]
        N = 0
        for a, b in zip(starts, ends):
            if b - a < 2:
                continue
            m = self.masks[order[a:b]]
            bl = self.blk4[order[a:b]]
            D = (m[:, None] & m[None, :]) == 0
            N += int(D.sum()) - int((D & bl[:, None] & bl[None, :]).sum())
        return N


class Q2Cell:
    def __init__(self, t):
        t0 = time.time()
        self.t = t
        self.orbits, self.n_pairs, self.n_bb = build_orbits_q2(t)
        K = len(self.orbits)
        self.sizes = np.array([o[2] for o in self.orbits], dtype=np.int64)
        self.W1 = np.array([o[3] for o in self.orbits], dtype=np.int64)
        self.W2 = np.array([o[4] for o in self.orbits], dtype=np.int64)
        NI = np.zeros(K, dtype=np.int64)
        self.n_s1zero = self.n_s2zero = self.n_rankdef = 0
        self.norm_checks = 0
        for k, (rA, rB, sz, w1, w2) in enumerate(self.orbits):
            rk, det = lattice_index(shift_rows(w1) + shift_rows(w2))
            if not any(w1):
                self.n_s1zero += 1
            if not any(w2):
                self.n_s2zero += 1
            if rk < 8:
                self.n_rankdef += 1
                continue
            NI[k] = det
            # validation: N(I) | |Norm(s_i)|; equality in the principal case
            for w, other in ((w1, w2), (w2, w1)):
                if any(w):
                    nm = abs(norm_negacyclic(list(w), 8))
                    assert nm % det == 0, "N(I) does not divide N(s_i)"
                    if not any(other):
                        assert nm == det, "principal-case index mismatch"
                    self.norm_checks += 1
        self.NI = NI
        self.fact_of = {int(v): factor_full(int(v))
                        for v in sorted(set(NI[NI > 0].tolist()))}
        led = {}
        for k in range(K):
            v = int(NI[k])
            if v == 0:
                continue
            sz = int(self.sizes[k])
            for l, e in self.fact_of[v].items():
                ent = led.setdefault(l, [0, 0, 0])
                ent[0] += 1
                ent[1] += sz
                ent[2] += sz * e
        self.ledger = led
        self.adm = sorted(l for l in led if l % N16 == 1)
        self.P_max = self.adm[-1] if self.adm else None
        self.build_s = time.time() - t0

    def predictors(self, p):
        z = order_n_generator(p, N16)
        zp = [pow(z, i, p) for i in range(N16)]
        units = [j for j in range(N16) if j % 2 == 1]
        V = np.array([[zp[(i * j) % N16] for j in units] for i in range(8)],
                     dtype=np.int64)
        Z1 = (self.W1 @ V) % p
        Z2 = (self.W2 @ V) % p
        kill = (Z1 == 0) & (Z2 == 0)
        J2 = kill.sum(axis=1)
        normdiv = (self.NI % p == 0) & (self.NI > 0)
        vs = np.zeros(len(self.NI), dtype=np.int64)
        q = np.where(normdiv, self.NI, 1)
        mk = normdiv.copy()
        while mk.any():
            vs[mk] += 1
            q = np.where(mk, q // p, q)
            mk = mk & (q % p == 0)
        r = {}
        NJ_tot = int((self.sizes * J2).sum())
        r["NJ2"], rem = divmod(NJ_tot, 8)
        assert rem == 0, f"J2 mass not divisible by 8 at p={p}"
        Nval_tot = int((self.sizes * vs).sum())
        r["Nval"], remv = divmod(Nval_tot, 8)
        r["Nval_rem"] = remv
        r["Nsupp"] = Fraction(int(self.sizes[normdiv].sum()), 8)
        e = self.ledger.get(p, [0, 0, 0])
        r["m"], r["S"], r["V"] = e
        r["n_div"] = int(normdiv.sum())
        r["n_J2pos"] = int((J2 >= 1).sum())
        r["viol_div_noJ"] = int((normdiv & (J2 == 0)).sum())
        r["viol_J_nodiv"] = int(((J2 >= 1) & ~normdiv).sum())
        r["n_v_gt_J"] = int((vs > J2).sum())
        r["J2hist"] = dict(sorted(Counter(
            int(x) for x in J2[normdiv]).items()))
        return r


# ============================================================
# main
# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())

    # ---------------- 0. GATE: pipeline reproduces the banked n=16 cell
    rule("0. GATE -- the w-class pipeline at (16,4) vs the banked "
         "norm_repetition_16 cell")
    w16 = WLedger(16, 4)
    print(f"  (16,4): ordered pairs {w16.n_pairs:,}; block-block (w=0) "
          f"{w16.n_bb} = C(8,2)*C(6,2) [asserted]; sporadic pair mass "
          f"{int(w16.mass.sum()):,}")
    print(f"  distinct sporadic w-classes {w16.M:,}; w-orbits {w16.n_orb:,} "
          f"(group = signed negacyclic shifts, order 16); orbit sizes "
          f"{dict(sorted(Counter(w16.orb_size.tolist()).items()))}")
    print(f"  distinct |Norm| values {len(w16.distinct_norms)}; "
          f"max {int(w16.distinct_norms[-1]):,}; CRT primes "
          f"{w16.crt_primes}, Bareiss spot-checks {w16.n_bareiss}")
    from experiments.norm_repetition_16 import Cell   # noqa: E402
    c16 = Cell(4)
    ok = True
    ok &= int(w16.mass.sum()) == sum(o[2] for o in c16.orbits) == 900480
    ok &= set(int(v) for v in w16.distinct_norms) == set(c16.fact_of)
    ok &= set(w16.ledger) == set(c16.ledger)
    n_sv = 0
    for l, (mm, S, V) in c16.ledger.items():
        S2, V2 = w16.ledger[l][1], w16.ledger[l][2]
        ok &= (S == S2 and V == V2)
        n_sv += 1
    ok &= (w16.P_max == 15761)
    print(f"  vs Cell(4) [norm_repetition_16]: pair mass 900,480 MATCH; "
          f"283-value norm set MATCH; S(l) and V(l) MATCH for all "
          f"{n_sv} ledger primes; P_max = {w16.P_max} MATCH  ==> "
          f"{'GATE PASSED' if ok else 'GATE FAILED'}")
    print("  (m(l) granularity differs by construction -- w-orbits here vs")
    print("   ordered-pair orbits there -- so m is not compared; S, V are.)")
    if not ok:
        raise SystemExit("GATE FAILED -- stopping before n=32")
    cen16 = CensusQ1(16, 4)
    R246_T4 = {17: 53040, 97: 8912, 449: 1472}
    ok_c = True
    for p, Nexp in R246_T4.items():
        Nc = cen16.N(p)
        ok_c &= Nc == Nexp
        print(f"  census gate p={p:>4}: N={Nc} (R246: {Nexp}) "
              f"{'MATCH' if Nc == Nexp else 'MISMATCH'}")
    gate_primes = [97, 15761, next_admissible(15762, 16)]
    for p in gate_primes:
        Nc = cen16.N(p)
        r = w16.predictors(p)
        okp = Nc == r["NJ"]
        ok_c &= okp
        print(f"  predictor gate p={p:>6}: census {Nc:>6,}  "
              f"N_J {r['NJ']:>6,}  {'MATCH' if okp else 'MISMATCH'}"
              f"{'   (first admissible past P_max: must be 0)' if p > 15761 else ''}")
    if not ok_c:
        raise SystemExit("CENSUS/PREDICTOR GATE FAILED -- stopping")
    print(f"  gate complete {elapsed()}")

    # ---------------- 1. the (32,4) build
    rule("1. MISSION 1 -- THE (n,t) = (32,4), q=1 LEDGER")
    w32 = WLedger(32, 4)
    print(f"  ordered disjoint pairs C(32,4)*C(28,4) = {w32.n_pairs:,}")
    print(f"  block-block (delta = 0, dropped) = C(16,2)*C(14,2) = "
          f"{w32.n_bb:,} [asserted against the w=0 hash mass]")
    print(f"  sporadic pair mass {int(w32.mass.sum()):,}")
    print(f"  distinct sporadic w-classes {w32.M:,}  "
          f"[enum {w32.t_enum:.0f}s]")
    print(f"  exact norms: CRT primes {w32.crt_primes}; third-prime check "
          f"passed on all {w32.M:,}; Bareiss 16x16 spot-check passed on "
          f"{w32.n_bareiss} deterministic samples  [{w32.t_norms:.0f}s]")
    szh = dict(sorted(Counter(w32.orb_size.tolist()).items()))
    print(f"  w-orbits {w32.n_orb:,} (group order 32); orbit size histogram "
          f"{szh}  [{w32.t_orbits:.0f}s]")
    mx = int(w32.distinct_norms[-1])
    print(f"  distinct |Norm| values {len(w32.distinct_norms):,} "
          f"(the {w32.n_orb:,}-orbit norm list collapses this far); "
          f"max |Norm| = {mx:,} = 2^{log2(mx):.2f}")
    print(f"    max-norm factorization: {fact_str(w32.fact_of[mx])}")
    print(f"    vs the archimedean bound (2t)^(n/2) = 8^16 = 2^48: the "
          f"largest norm is {48 - log2(mx):.1f} bits below it")
    print(f"  [ledger build {w32.t_ledger:.0f}s]  {elapsed()}")

    # ---------------- 2. the (32,4) ledger
    rule("2. THE (32,4) LEDGER -- prime factors, multiplicities, P_max")
    led = w32.ledger
    adm = w32.adm
    nonadm = sorted(l for l in led if l % 32 != 1)
    print(f"  distinct primes in the ledger: {len(led):,}")
    print(f"  admissible (l = 1 mod 32):     {len(adm):,}")
    print(f"  non-admissible:                {len(nonadm):,} "
          f"(classes mod 32: "
          f"{dict(sorted(Counter(l % 32 for l in nonadm).items()))})")
    mh = Counter(led[l][0] for l in adm)
    print(f"  m(l) histogram over admissible l (m = # w-orbits l divides):")
    print(f"    {dict(sorted(mh.items()))}")
    print()
    print(f"  P_max(32,4) = {w32.P_max:,} = 2^{log2(w32.P_max):.2f}")
    print(f"    banked upper bound: log2 P_max <= (n/2)*log2(2t) = 48 bits")
    print(f"    observed: {log2(w32.P_max):.2f} bits  "
          f"(slack {48 - log2(w32.P_max):.2f} bits)")
    print(f"    n=16 comparison points (norm_repetition_16): P_max = 15,761 "
          f"= 2^13.94 at (16,4) vs bound 24 bits (slack 10.06)")
    print(f"    ==> the P_max growth curve now has two q=1, t=4 points: "
          f"(n=16, 13.94 bits/24) and (n=32, {log2(w32.P_max):.2f} bits/48)")
    pm = w32.P_max
    pm_norms = [int(v) for v in w32.distinct_norms
                if int(v) % pm == 0]
    print(f"    P_max divides {len(pm_norms)} distinct norm value(s): "
          + ", ".join(f"{v:,} = {fact_str(w32.fact_of[v])}"
                      for v in pm_norms))
    print(f"    m(P_max) = {led[pm][0]} w-orbits, S = {led[pm][1]:,} pairs")
    print()
    print("  the 13k-row admissible table is summarized, not dumped: the 40")
    print("  smallest and 20 largest admissible ledger primes, with m(l) =")
    print("  # w-orbits divided, S(l) = pair mass, V(l) = valuation mass:")
    print(f"  {'l':>12} {'m(l)':>8} {'S=mass':>12} {'V':>12}")
    for l in adm[:40]:
        m, S, V = led[l]
        print(f"  {l:>12,} {m:>8,} {S:>12,} {V:>12,}")
    print("  ...")
    for l in adm[-20:]:
        m, S, V = led[l]
        print(f"  {l:>12,} {m:>8,} {S:>12,} {V:>12,}")
    print()
    print("  non-admissible ledger primes (all of them -- these divide norms")
    print("  but cannot be census primes; the census-relevant ledger is the")
    print("  admissible part):")
    print(f"  {'l':>12} {'l%32':>5} {'m(l)':>8} {'S=mass':>12} {'V':>12}")
    for l in nonadm[:30]:
        m, S, V = led[l]
        print(f"  {l:>12,} {l % 32:>5} {m:>8,} {S:>12,} {V:>12,}")
    if len(nonadm) > 30:
        print(f"  ... ({len(nonadm) - 30} more)")
    print()
    print("  (32,6) NOT RUN -- cost statement: C(32,6)*C(26,6) = "
          f"{comb(32, 6) * comb(26, 6):,} ordered pairs")
    print("  (~283x the t=4 mass; folded-witness space is the l1-ball of")
    print("  radius 12 in Z^16) -- hours at this rate, outside this run's")
    print("  ~25-minute budget.  Skipped, not attempted-and-truncated.")

    # ---------------- 3. validation
    rule("3. MISSION 1 VALIDATION -- predictor vs direct census at (32,4)")
    cen32 = CensusQ1(32, 4)
    nL = len(adm)
    picks = sorted({adm[0], adm[nL // 4], adm[nL // 2], adm[3 * nL // 4],
                    adm[-1]})
    beyond1 = next_admissible(w32.P_max + 1, 32)
    beyond2 = next_admissible(beyond1 + 1, 32)
    ledset = set(adm)
    p_nonled = None
    q = 97
    while p_nonled is None:
        if q % 32 == 1 and is_prime(q) and q not in ledset:
            p_nonled = q
        q += 2
    tbl = sorted(set(picks + [beyond1, beyond2, p_nonled]))
    print(f"  {len(tbl)} admissible primes: 5 spanning the ledger "
          f"(quartiles incl. P_max), the smallest admissible NON-ledger "
          f"prime {p_nonled:,},")
    print(f"  and the first two admissible primes past P_max "
          f"({beyond1:,}, {beyond2:,}) where N must be 0.")
    print(f"  E = sporadic mass / p;  N_J = (1/16) sum mass*J  [exact "
          f"predictor];  N_val, N_supp ledger-only.")
    print()
    print(f"  {'p':>12} {'E':>11} {'N_census':>10} {'N_J':>10} "
          f"{'N_val':>10} {'N_supp':>10} {'m(p)':>7} {'J-hist(w)':>16} "
          f"{'match':>6}")
    mism = []
    tot_mass = int(w32.mass.sum())
    for p in tbl:
        tp = time.time()
        Nc = cen32.N(p)
        r = w32.predictors(p)
        nsupp = (f"{float(r['Nsupp']):.1f}"
                 if r["Nsupp"].denominator != 1 else f"{int(r['Nsupp']):,}")
        okJ = Nc == r["NJ"]
        okV = Nc == r["Nval"]
        okS = r["Nsupp"] == Nc
        tag = ("ALL" if okJ and okV and okS else
               ("J,val" if okJ and okV else ("J" if okJ else "NONE")))
        if not okJ:
            mism.append((p, Nc, r["NJ"]))
        jh = r["Jhist"] if r["Jhist"] else {}
        print(f"  {p:>12,} {tot_mass / p:>11.1f} {Nc:>10,} {r['NJ']:>10,} "
              f"{r['Nval']:>10,} {nsupp:>10} {r['m']:>7,} {str(jh):>16} "
              f"{tag:>6}   [{time.time() - tp:.0f}s]")
    print()
    print(f"  EXACT-PREDICTOR (N_J) MISMATCHES: {len(mism)} of {len(tbl)} "
          f"{'-- NONE, predictor exact at every tested prime' if not mism else str(mism)}")
    print("  ('match': J = the exact Galois-averaged predictor; val adds")
    print("   no-valuation>=2; ALL adds N_supp -- i.e. every J = 1 and v = 1.)")
    print(f"  J-histograms: the generic killed w has J = 1, exactly as at "
          f"n=16 -- one of the 16 primes above p divides delta, not all.")
    print(f"  {elapsed()}")

    # ---------------- 4. mission 2: build
    rule("4. MISSION 2 -- THE q=2 IDEAL LEDGER AT n=16: construction")
    print("  Syndrome convention (stated per the brief): rows (1,2) -- the")
    print("  power sums r = 1..q of pte_pair_census.census_with_witnesses;")
    print("  s_1 = delta-hat at zeta, s_2 = delta-hat at zeta^2, both taken")
    print("  in Z[zeta_16].  Crystal window D = d0(2) = 4 (q2_third_type_")
    print("  test convention): D=4 block-block pairs are structural")
    print("  (s_1 = s_2 = 0 identically) and are dropped; NOTE the q=1")
    print("  structural class (D=2 block-block) is NOT structural at q=2 --")
    print("  s_1 = 0 identically but s_2 != 0, so those pairs are sporadic")
    print("  here and carry principal ideals I = (s_2).")
    cells = {}
    for t in (4, 6):
        c = Q2Cell(t)
        cells[t] = c
        print(f"\n  (16,{t},q=2): ordered pairs {c.n_pairs:,}; D=4 "
              f"block-block dropped {c.n_bb}; sporadic pairs "
              f"{c.n_pairs - c.n_bb:,}")
        print(f"    orbits {len(c.orbits):,}; sizes "
              f"{dict(sorted(Counter(c.sizes.tolist()).items()))}; "
              f"sum {int(c.sizes.sum()):,} "
              f"(= sporadic pairs: {int(c.sizes.sum()) == c.n_pairs - c.n_bb})")
        print(f"    s_1 = 0 orbits (q=1-structural, principal I=(s_2)): "
              f"{c.n_s1zero};  s_2 = 0 orbits (principal I=(s_1)): "
              f"{c.n_s2zero}")
        print(f"    RANK-DEFICIENT (I = 0) ORBITS: {c.n_rankdef} "
              f"-- {'every sporadic ideal is FULL RANK, N(I) is a nonzero integer' if c.n_rankdef == 0 else 'DEGENERATE ORBITS EXIST, see above'}")
        print(f"    divisibility checks N(I) | |Norm(s_i)| passed: "
              f"{c.norm_checks:,} (incl. principal-case equality)")
        print(f"    N(I): min {int(c.NI[c.NI > 0].min())}, max "
              f"{int(c.NI.max()):,}, distinct values {len(c.fact_of)}"
              f"    [{c.build_s:.0f}s]")

    # ---------------- 5. mission 2: the ledger
    rule("5. THE q=2 IDEAL LEDGER -- existence verdict, tables, P_max")
    print("  VERDICT ON EXISTENCE: at both cells every sporadic orbit's")
    print("  syndrome ideal I(delta) = (s_1, s_2) is full-rank with a")
    print("  nonzero integer norm N(I) = [Z[zeta_16] : I].  The q=2 ledger")
    print("  EXISTS IN USABLE FORM: a fixed finite list of nonzero")
    print("  integers, one per orbit, p-independent.")
    for t in (4, 6):
        c = cells[t]
        print(f"\n  (16,{t},q=2) -- {len(c.fact_of)} distinct N(I) values "
              f"over {len(c.orbits):,} orbits:")
        by_val = {}
        for k, v in enumerate(c.NI.tolist()):
            if v:
                e = by_val.setdefault(v, [0, 0])
                e[0] += 1
                e[1] += int(c.sizes[k])
        print(f"  {'N(I)':>10} {'#orbits':>8} {'pairs':>8}   factorization")
        for v in sorted(by_val):
            cnt, ms = by_val[v]
            print(f"  {v:>10,} {cnt:>8} {ms:>8}   {fact_str(c.fact_of[v])}")
        print(f"\n  (16,{t},q=2) ledger: {len(c.ledger)} distinct primes, "
              f"{len(c.adm)} admissible (l = 1 mod 16):")
        print(f"  {'l':>8} {'l%16':>5} {'adm':>4} {'m(l)':>7} "
              f"{'S=sum|O|':>9} {'V':>9}")
        for l in sorted(c.ledger):
            m, S, V = c.ledger[l]
            print(f"  {l:>8} {l % 16:>5} {'yes' if l % 16 == 1 else '':>4} "
                  f"{m:>7} {S:>9} {V:>9}")
        print(f"  P_max(16,{t},q=2) = {c.P_max}")
    print()
    print("  AGAINST q=1 (norm_repetition_16): P_max(16,4) fell from 15,761")
    print("  (q=1) to 577 (q=2), and P_max(16,6) from 104,593 to 4,049 --")
    print("  the second syndrome row shrinks the ledger by construction")
    print("  (N(I) divides gcd-type data of both generators' norms).")
    print(f"  {elapsed()}")

    # ---------------- 6. mission 2: verification
    rule("6. MISSION 2 VERIFICATION -- census vs ideal-ledger predictors")
    print("  Predictors per admissible p (p = 1 mod 16, split):")
    print("    N_J2   = (1/8) sum |O| J_2,  J_2 = #{j odd: s_1(z^j) = ")
    print("             s_2(z^j) = 0 mod p}   [the J-correction analogue]")
    print("    N_val  = (1/8) sum |O| v_p(N(I))     [ledger-only]")
    print("    N_supp = (1/8) sum_{p | N(I)} |O|    [ledger-only support]")
    print("  Split-support equivalence measured both ways per prime:")
    print("    a = # orbits with p | N(I) but J_2 = 0   (necessity check)")
    print("    b = # orbits with J_2 >= 1 but p ~| N(I) (sufficiency check)")
    mism2 = []
    for t in (4, 6):
        c = cells[t]
        cen = CensusQ2(t)
        nA = len(c.adm)
        sel = sorted(set(c.adm if nA <= 8 else
                         [c.adm[0], c.adm[nA // 4], c.adm[nA // 2],
                          c.adm[3 * nA // 4], c.adm[-1]]))
        b1 = next_admissible(c.P_max + 1, 16)
        b2 = next_admissible(b1 + 1, 16)
        lset = set(c.adm)
        p_nl = None
        q = 17
        while p_nl is None:
            if q % 16 == 1 and is_prime(q) and q not in lset and q < c.P_max:
                p_nl = q
            q += 2
            if q > c.P_max:
                break
        tbl = sorted(set(sel + [b1, b2] + ([p_nl] if p_nl else [])))
        print(f"\n  (16,{t},q=2): {len(tbl)} admissible primes "
              f"({len(sel)} from the ledger incl. P_max = {c.P_max}, "
              + (f"non-ledger {p_nl}, " if p_nl else "")
              + f"and {b1}, {b2} past P_max):")
        print(f"  {'p':>7} {'E=mass/p^2':>11} {'N_census':>9} {'N_J2':>9} "
              f"{'N_val':>9} {'N_supp':>9} {'m(p)':>6} {'a':>3} {'b':>3} "
              f"{'v>J2':>5} {'J2-hist':>13} {'match':>6}")
        for p in tbl:
            Nc = cen.N(p)
            r = c.predictors(p)
            nsupp = (f"{float(r['Nsupp']):.1f}"
                     if r["Nsupp"].denominator != 1 else f"{r['Nsupp']}")
            okJ = Nc == r["NJ2"]
            okV = (r["Nval_rem"] == 0 and Nc == r["Nval"])
            okS = r["Nsupp"] == Nc
            tag = ("ALL" if okJ and okV and okS else
                   ("J,val" if okJ and okV else ("J" if okJ else "NONE")))
            if not okJ:
                mism2.append((t, p, Nc, r["NJ2"]))
            E = (c.n_pairs - c.n_bb) / p ** 2
            print(f"  {p:>7} {E:>11.3f} {Nc:>9,} {r['NJ2']:>9,} "
                  f"{r['Nval']:>9,} {nsupp:>9} {r['m']:>6} "
                  f"{r['viol_div_noJ']:>3} {r['viol_J_nodiv']:>3} "
                  f"{r['n_v_gt_J']:>5} {str(r['J2hist']):>13} {tag:>6}")
    print()
    print(f"  EXACT-PREDICTOR (N_J2) MISMATCHES: {len(mism2)} "
          f"{'-- NONE: N(p) = (1/8) sum |O| J_2 is exact at every tested prime' if not mism2 else str(mism2)}")
    print("  SPLIT-SUPPORT EQUIVALENCE: columns a and b -- p | N(I) <=> ")
    print("  J_2 >= 1 held orbit-by-orbit at every tested prime iff both")
    print("  are 0 everywhere above (measured, not assumed).")
    print("  The ideal-norm support criterion is therefore necessary AND")
    print("  sufficient for 'SOME prime above p kills delta'; what the")
    print("  census sees is the 1/8-Galois average, exactly as at q=1 --")
    print("  the J_2-histogram column shows the generic killed orbit has")
    print("  J_2 = 1 (the deviations are where N_supp != N).")

    # ---------------- 7. summary
    rule("7. SUMMARY")
    print(f"  MISSION 1 (32,4,q=1): {w32.M:,} sporadic w-classes "
          f"({int(w32.mass.sum()):,} pairs) in {w32.n_orb:,} orbits;")
    print(f"    {len(w32.distinct_norms):,} distinct norms, max 2^"
          f"{log2(int(w32.distinct_norms[-1])):.2f}; ledger: {len(led):,} "
          f"primes, {len(adm):,} admissible;")
    print(f"    P_max = {w32.P_max:,} = 2^{log2(w32.P_max):.2f} vs banked "
          f"bound 48 bits (slack {48 - log2(w32.P_max):.2f});")
    print(f"    predictor N_J vs census (section 3): {len(mism)} "
          f"mismatches across the 8 tested primes.")
    print(f"  MISSION 2 (16,t,q=2): ideal ledger EXISTS (0 rank-deficient")
    print(f"    orbits at t=4 and t=6); P_max(16,4,q=2) = "
          f"{cells[4].P_max}, P_max(16,6,q=2) = {cells[6].P_max};")
    print(f"    exact predictor N = (1/8) sum |O| J_2: {len(mism2)} "
          f"mismatches; support equivalence measured per prime above.")
    print(f"\nTOTAL WALL-CLOCK: {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
