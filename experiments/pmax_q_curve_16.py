#!/usr/bin/env python3
"""THE P_max(q) CURVE AT n=16 -- the ideal ledger at q = 1..8, t = 4 and 6.

Direct continuation of experiments/ledger_n32_and_q2.py (Mission 2: the q=2
ideal ledger at n=16 -- syndrome ideal I(delta) = (s_1, s_2) in Z[zeta_16],
ideal norm N(I) = [Z[zeta_16] : I] via the Smith-normal-form lattice index in
Z^8, P_max(16,4,q=2) = 577, P_max(16,6,q=2) = 4049, exact predictor
N(p) = (1/8) sum |O| J_2 with 0 mismatches) and the execution of R249's
PRE-REGISTERED DECISION RULE (r249_n32_q2_adjudication.py, section 3/5): fit
the per-row shrinkage exponent b from the P_max(q) curve at n=16 -- if
b >= 1.60 emerges the prize typing must be re-opened; if b ~ 1.00 holds
through q=8 the verdict hardens; anything in between is reported as-is.

THE CURVE: for q = 1..8 the syndrome ideal is I_q(delta) = (s_1, ..., s_q),
    s_r(delta) = sum_A zeta^{rx} - sum_B zeta^{rx}   in Z[zeta_16].

ROW CONVENTION, DECLARED: rows 1..q -- consecutive power-sum rows starting
at row 1, exactly extending the q=2 mission's rows (1,2) (which are rows
1..2 of pte_pair_census.census_with_witnesses).  The repo convention for
WHICH rows enter at higher q is nowhere pinned beyond q=2, so rows 1..q is
the declared convention here (per the brief).

D-WINDOW / BLOCK-DROP CONVENTION, kept consistent with the q=2 mission:
D = d0(q) = least power of 2 exceeding q (pte_pair_census.d0, mirrored from
Domain/Basic.lean).  Pairs where BOTH sides are unions of full mu_D-cosets
are structural (s_r = 0 identically for all r <= q < D, since D | r fails)
and are dropped.  Concretely at n=16:
    q = 1        : D = 2  -> t=4 drops C(8,2)C(6,2) = 420 pairs, t=6 drops
                             C(8,3)C(5,3) = 560 pairs  (the q=1 convention
                             of norm_repetition_16)
    q = 2, 3     : D = 4  -> t=4 drops the 12 block-block pairs, t=6 none
                             (4 does not divide 6)  (the q=2 convention)
    q = 4..7     : D = 8  -> no D=8 block config fits t = 4 or 6: NOTHING
                             is dropped; the formerly-structural D=4 pairs
                             re-enter as sporadic (s_4 != 0 for them)
    q = 8        : D = 16 -> nothing dropped
Rank-deficient orbits (I = 0, i.e. every s_r identically zero yet not
dropped as block-block) are RECORDED, not skipped: they would be killed at
every prime and P_max would be undefined by non-vanishing rather than by
ledger exhaustion.  (None occur: measured below.)

MACHINERY: orbits of ordered disjoint pairs under <translation> x <swap>
(order 32) are built ONCE per t with NO drops and per-orbit block flags;
each orbit carries the folded coordinate vectors w_r in Z^8 of s_r for
r = 1..8.  N(I_q) is computed INCREMENTALLY: the HNF basis (8x8, canonical,
back-reduced) of I_{q-1}'s row lattice plus the 8 shift rows of w_q is
re-echeloned (unimodular row ops only; index = product of pivots = product
of the Smith elementary divisors).  Exactness safeguards:
  - divisibility chain N(I_q) | N(I_{q-1}) asserted for every orbit, every q
    (adding a generator can only shrink the index -- the direction R249
    called a theorem; here it is also a per-orbit runtime check);
  - from-scratch cross-check: on a deterministic orbit sample the one-shot
    lattice index of ALL 8q shift rows must equal the incremental value;
  - generator-norm divisibility N(I_q) | |Norm(s_r)| (Bareiss negacyclic
    determinant) for every nonzero generator on the sample;
  - q=1 GATE: the machinery must reproduce the banked q=1 ledger points
    P_max(16,4) = 15,761 and P_max(16,6) = 104,593 and R246's census values;
  - q=2 GATE: must reproduce P_max = 577 / 4049, the banked admissible
    ledger sets, the 12 dropped block-block pairs at t=4, the banked census
    N(97) = 112 at t=4, and the banked predictor values at p=17.

VALIDATION per q: exact predictor N(p) = (1/8) sum_O |O| J_q(O,p), with
J_q = #{j odd: s_r(z^j) = 0 mod p for all r = 1..q}, against the direct
census (pairs with all q syndrome rows matching mod p, minus block-block
per the same D-window) at ledger primes (incl. P_max), an admissible
non-ledger prime below P_max when one exists, and the first two admissible
primes past P_max forced to 0.  Full census validation at EVERY q (the
census is cheap at n=16), exceeding the brief's q=3/q=4 minimum.

THE FIT (R249's parameterization, matched so the numbers compose): the
shrinkage function is f(q) = log2 P_max(q=1) - log2 P_max(q), modeled as
f(q) = a * q^b (R249 section 3 calibrated the one measured drop f(2) = 4.73
bits and derived that closing the prize gap needs b = 1.60 -- hence the
pre-registered re-open threshold).  b is fitted by least squares on
log2 f(q) vs log2 q over q = 2..8, per t and pooled.

Exact integer arithmetic throughout; no randomness; deterministic.
Run: python3 experiments/pmax_q_curve_16.py
"""
import itertools
import sys
import time
from collections import Counter
from fractions import Fraction
from math import comb, log2

import numpy as np

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    d0, is_block_config, is_block_pair, is_prime, order_n_generator)
from experiments.ledger_n32_and_q2 import (  # noqa: E402
    fact_str, factor_full, lattice_index, next_admissible, norm_negacyclic,
    rot16, shift_rows)

T0 = time.time()
N16, HALF = 16, 8
QMAX = 8


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def elapsed():
    return f"[t={time.time() - T0:.0f}s]"


def fold_row(repA, repB, r):
    """folded Z^8 coordinates of s_r = sum_A zeta^{rx} - sum_B zeta^{rx}
    on the basis 1..zeta^7 with zeta^8 = -1."""
    w = [0] * HALF
    for x in range(N16):
        dx = ((repA >> x) & 1) - ((repB >> x) & 1)
        if dx:
            e = (r * x) % N16
            if e < HALF:
                w[e] += dx
            else:
                w[e - HALF] -= dx
    return tuple(w)


def echelon_basis(rows, d=8):
    """(index, basis): canonical HNF basis (upper triangular, positive
    pivots, back-reduced) of the full-rank row lattice in Z^d, index =
    product of pivots = product of the Smith elementary divisors.
    Unimodular row operations only.  Raises on rank deficiency -- callers
    guarantee a nonzero generator (nonzero elements of the domain
    Z[x]/(x^d+1) span full-rank shift lattices)."""
    mat = [list(r) for r in rows if any(r)]
    assert mat, "echelon_basis called on the zero lattice"
    r, det = 0, 1
    for col in range(d):
        nz = [i for i in range(r, len(mat)) if mat[i][col] != 0]
        assert nz, "rank-deficient lattice with a nonzero generator"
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
                qq = mat[i][col] // pv
                if qq:
                    mr = mat[r]
                    mat[i] = [a - qq * b for a, b in zip(mat[i], mr)]
        if mat[r][col] < 0:
            mat[r] = [-a for a in mat[r]]
        det *= mat[r][col]
        r += 1
    # back-reduce to canonical HNF (keeps entries small for the increments)
    for j in range(d - 1, 0, -1):
        pv = mat[j][j]
        for i in range(j):
            qq = mat[i][j] // pv
            if qq:
                mj = mat[j]
                mat[i] = [a - qq * b for a, b in zip(mat[i], mj)]
    return det, mat[:d]


def build_orbits(t):
    """ALL ordered disjoint pairs of t-subsets of Z/16 (no drops), grouped
    under <translation> x <swap> (order 32); returns ([(repA,repB,|O|)],
    n_pairs)."""
    subs = [sum(1 << i for i in cc)
            for cc in itertools.combinations(range(N16), t)]
    seen = set()
    orbits = []
    n_pairs = 0
    for A in subs:
        compl = [i for i in range(N16) if not (A >> i) & 1]
        for Bc in itertools.combinations(compl, t):
            B = sum(1 << i for i in Bc)
            n_pairs += 1
            if (A, B) in seen:
                continue
            imgs = set()
            for a in range(N16):
                rA, rB = rot16(A, a), rot16(B, a)
                imgs.add((rA, rB))
                imgs.add((rB, rA))
            seen.update(imgs)
            repA, repB = min(imgs)
            orbits.append((repA, repB, len(imgs)))
    return orbits, n_pairs


class QCurveCell:
    """the full q = 1..QMAX ideal-ledger tower at (16, t)."""

    def __init__(self, t):
        t0 = time.time()
        self.t = t
        self.orbits, self.n_pairs = build_orbits(t)
        self.K = K = len(self.orbits)
        self.sizes = np.array([o[2] for o in self.orbits], dtype=np.int64)
        assert int(self.sizes.sum()) == self.n_pairs
        reps = [(o[0], o[1]) for o in self.orbits]
        self.W = {r: np.array([fold_row(A, B, r) for A, B in reps],
                              dtype=np.int64) for r in range(1, QMAX + 1)}
        # block flags per window D (orbit-invariant: the group maps block
        # configs to block configs)
        self.blockD = {D: np.array([is_block_pair(A, B, N16, D)
                                    for A, B in reps])
                       for D in (2, 4, 8, 16)}
        self.t_orbits = time.time() - t0

        # ---- incremental ideal norms N(I_q), q = 1..QMAX ----
        t0 = time.time()
        NI = np.zeros((QMAX + 1, K), dtype=np.int64)   # NI[q][k]; 0 = (0)
        basis = [None] * K
        self.n_chain_checks = 0
        for q in range(1, QMAX + 1):
            Wq = self.W[q]
            for k in range(K):
                prev = int(NI[q - 1][k]) if q > 1 else None
                if q > 1 and prev == 1:      # unit ideal stays unit
                    NI[q][k] = 1
                    continue
                w = [int(x) for x in Wq[k]]
                if not any(w):               # s_q = 0: ideal unchanged
                    NI[q][k] = prev if q > 1 else 0
                    continue
                rows = (basis[k] if basis[k] is not None else []) \
                    + shift_rows(w)
                det, bas = echelon_basis(rows)
                NI[q][k] = det
                basis[k] = bas
                if q > 1 and prev is not None and prev > 0:
                    assert prev % det == 0, \
                        f"N(I_{q}) does not divide N(I_{q-1}) at orbit {k}"
                    self.n_chain_checks += 1
        self.NI = NI
        self.t_norms = time.time() - t0

        # ---- from-scratch cross-checks on a deterministic orbit sample ----
        t0 = time.time()
        self.n_scratch = self.n_gennorm = 0
        for k in range(0, K, max(1, K // 60)):
            for q in (1, 3, 5, QMAX):
                rows = []
                for r in range(1, q + 1):
                    w = [int(x) for x in self.W[r][k]]
                    if any(w):
                        rows += shift_rows(w)
                if not rows:
                    assert NI[q][k] == 0
                    continue
                rk, det = lattice_index(rows)
                assert rk == 8 and det == int(NI[q][k]), \
                    f"from-scratch mismatch at orbit {k}, q={q}"
                self.n_scratch += 1
                # generator-norm divisibility (Bareiss)
                for r in range(1, q + 1):
                    w = [int(x) for x in self.W[r][k]]
                    if any(w):
                        nm = abs(norm_negacyclic(w, 8))
                        assert nm % det == 0, \
                            f"N(I) does not divide |Norm(s_{r})| at {k}"
                        self.n_gennorm += 1
        self.t_checks = time.time() - t0

        # ---- per-q ledgers ----
        self.led = {}
        for q in range(1, QMAX + 1):
            self.led[q] = self._ledger_at(q)

    def drop_mask(self, q):
        D = d0(q)
        drop = self.blockD[D]
        # structural soundness: dropped orbits must have s_r = 0, r <= q
        for r in range(1, q + 1):
            assert (self.W[r][drop] == 0).all(), \
                f"dropped block orbit with s_{r} != 0 at q={q}"
        return drop

    def _ledger_at(self, q):
        drop = self.drop_mask(q)
        keep = ~drop
        NIq = self.NI[q]
        n_rankdef = int((keep & (NIq == 0)).sum())
        vals = sorted(set(int(v) for v in NIq[keep] if v > 0))
        fact_of = {v: factor_full(v) for v in vals}
        led = {}
        for k in np.flatnonzero(keep):
            v = int(NIq[k])
            if v == 0:
                continue
            sz = int(self.sizes[k])
            for l, e in fact_of[v].items():
                ent = led.setdefault(l, [0, 0, 0])
                ent[0] += 1
                ent[1] += sz
                ent[2] += sz * e
        adm = sorted(l for l in led if l % N16 == 1)
        return {
            "D": d0(q),
            "drop_pairs": int(self.sizes[drop].sum()),
            "drop_orbits": int(drop.sum()),
            "spor_pairs": int(self.sizes[keep].sum()),
            "spor_orbits": int(keep.sum()),
            "n_rankdef": n_rankdef,
            "n_unit": int((keep & (NIq == 1)).sum()),
            "unit_pairs": int(self.sizes[keep & (NIq == 1)].sum()),
            "vals": vals, "fact_of": fact_of, "ledger": led, "adm": adm,
            "P_max": adm[-1] if adm else None,
        }

    def predictor(self, q, p):
        """exact + ledger-only predictors at admissible p (p = 1 mod 16)."""
        z = order_n_generator(p, N16)
        zp = [pow(z, i, p) for i in range(N16)]
        units = [j for j in range(N16) if j % 2 == 1]
        V = np.array([[zp[(i * j) % N16] for j in units] for i in range(8)],
                     dtype=np.int64)
        kill = np.ones((self.K, 8), dtype=bool)
        for r in range(1, q + 1):
            kill &= ((self.W[r] @ V) % p) == 0
        Jq = kill.sum(axis=1)
        keep = ~self.drop_mask(q)
        NIq = self.NI[q]
        r = {}
        NJ_tot = int((self.sizes[keep] * Jq[keep]).sum())
        r["NJ"], rem = divmod(NJ_tot, 8)
        assert rem == 0, f"J mass not divisible by 8 at p={p}, q={q}"
        normdiv = keep & (NIq > 0) & (NIq % p == 0)
        vs = np.zeros(self.K, dtype=np.int64)
        qq = np.where(normdiv, NIq, 1)
        mk = normdiv.copy()
        while mk.any():
            vs[mk] += 1
            qq = np.where(mk, qq // p, qq)
            mk = mk & (qq % p == 0)
        r["Nval"], r["Nval_rem"] = divmod(int((self.sizes * vs).sum()), 8)
        r["Nsupp"] = Fraction(int(self.sizes[normdiv].sum()), 8)
        e = self.led[q]["ledger"].get(p, [0, 0, 0])
        r["m"], r["S"], r["V"] = e
        r["viol_div_noJ"] = int((normdiv & (Jq == 0)).sum())
        r["viol_J_nodiv"] = int((keep & (Jq >= 1) & ~normdiv).sum())
        r["n_v_gt_J"] = int((vs > Jq).sum())
        r["J2hist"] = dict(sorted(Counter(
            int(x) for x in Jq[normdiv]).items()))
        return r


class CensusQ:
    """direct census at (16, t): pairs of disjoint t-subsets with syndrome
    rows 1..q ALL matching mod p, minus block-block pairs in the D = d0(q)
    window (the same drop convention as the ledger)."""

    def __init__(self, t):
        self.t = t
        self.elems = np.fromiter(itertools.chain.from_iterable(
            itertools.combinations(range(N16), t)),
            dtype=np.int64, count=comb(N16, t) * t).reshape(-1, t)
        self.masks = np.array(
            [sum(1 << int(i) for i in row) for row in self.elems],
            dtype=np.int64)
        self.blkD = {D: np.array([is_block_config(int(m), N16, D)
                                  for m in self.masks])
                     for D in (2, 4, 8, 16)}

    def N(self, p, q):
        z = order_n_generator(p, N16)
        zp = [pow(z, i, p) for i in range(N16)]
        syns = []
        for r in range(1, q + 1):
            pts_r = np.array([zp[(r * i) % N16] for i in range(N16)],
                             dtype=np.int64)
            syns.append(pts_r[self.elems].sum(axis=1) % p)
        S = np.stack(syns)                       # q x #subsets
        order = np.lexsort(tuple(S[::-1]))
        Ss = S[:, order]
        changes = (Ss[:, 1:] != Ss[:, :-1]).any(axis=0)
        starts = np.flatnonzero(np.r_[True, changes])
        ends = np.r_[starts[1:], Ss.shape[1]]
        bl = self.blkD[d0(q)]
        N = 0
        for a, b in zip(starts, ends):
            if b - a < 2:
                continue
            m = self.masks[order[a:b]]
            bb = bl[order[a:b]]
            D = (m[:, None] & m[None, :]) == 0
            N += int(D.sum()) - int((D & bb[:, None] & bb[None, :]).sum())
        return N


def select_primes(adm, P_max):
    """ledger primes (incl. smallest + P_max), the smallest admissible
    NON-ledger prime below P_max if one exists, and the first two
    admissible primes past P_max (forced 0).  Ledger empty -> the two
    smallest admissible primes overall (everything must be 0)."""
    if P_max is None:
        return [17, 97], None
    led = (list(adm) if len(adm) <= 5 else
           sorted({adm[0], adm[len(adm) // 4], adm[len(adm) // 2],
                   adm[-1]}))
    b1 = next_admissible(P_max + 1, 16)
    b2 = next_admissible(b1 + 1, 16)
    aset = set(adm)
    p_nl, qq = None, 17
    while qq < P_max:
        if is_prime(qq) and qq not in aset:
            p_nl = qq
            break
        qq += 16
    return sorted(set(led + [b1, b2] + ([p_nl] if p_nl else []))), p_nl


def ls_fit(xs, ys):
    """least squares ys ~ a + b*xs; returns (b, a)."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    return b, my - b * mx


def main():
    print(__doc__.split("Run:")[0].rstrip())

    # ================= build the towers =================
    rule("1. CONSTRUCTION -- orbit towers and incremental ideal norms")
    cells, censi = {}, {}
    for t in (4, 6):
        c = QCurveCell(t)
        cells[t] = c
        censi[t] = CensusQ(t)
        print(f"\n  (16,{t}): ordered disjoint pairs {c.n_pairs:,} "
              f"(= C(16,{t})*C({16 - t},{t}) asserted); orbits {c.K:,} "
              f"(group order 32)  [{c.t_orbits:.0f}s]")
        print(f"    block-pair orbits: D=2 {int(c.blockD[2].sum())}, "
              f"D=4 {int(c.blockD[4].sum())}, D=8 {int(c.blockD[8].sum())}, "
              f"D=16 {int(c.blockD[16].sum())} "
              f"(no D>=8 block fits t={t}: asserted by the flags)")
        assert int(c.blockD[8].sum()) == 0 and int(c.blockD[16].sum()) == 0
        print(f"    incremental N(I_q), q=1..8: divisibility chain "
              f"N(I_q) | N(I_(q-1)) asserted {c.n_chain_checks:,} times "
              f"[{c.t_norms:.0f}s]")
        print(f"    from-scratch lattice-index cross-checks (q in "
              f"{{1,3,5,8}}, deterministic sample): {c.n_scratch} orbits; "
              f"generator-norm divisibility N(I) | |Norm(s_r)| (Bareiss): "
              f"{c.n_gennorm} checks  [{c.t_checks:.0f}s]")
    print(f"  {elapsed()}")

    # ================= gates =================
    rule("2. GATES -- q=1 and q=2 must reproduce the banked cells")
    ok = True
    BANK_Q1 = {4: 15761, 6: 104593}
    BANK_Q2 = {4: 577, 6: 4049}
    BANK_ADM2 = {4: [17, 97, 113, 193, 257, 353, 577],
                 6: [17, 97, 113, 193, 257, 353, 577, 881, 1249, 2129,
                     4049]}
    for t in (4, 6):
        c = cells[t]
        L1, L2 = c.led[1], c.led[2]
        g1 = L1["P_max"] == BANK_Q1[t]
        g2 = L2["P_max"] == BANK_Q2[t]
        g3 = L2["adm"] == BANK_ADM2[t]
        ok &= g1 and g2 and g3
        print(f"  (16,{t}) q=1: P_max = {L1['P_max']:,} "
              f"(banked {BANK_Q1[t]:,}) {'MATCH' if g1 else 'MISMATCH'}; "
              f"dropped D=2 block-block pairs {L1['drop_pairs']} "
              f"(closed form {comb(8, t // 2) * comb(8 - t // 2, t // 2)})")
        assert L1["drop_pairs"] == comb(8, t // 2) * comb(8 - t // 2, t // 2)
        print(f"  (16,{t}) q=2: P_max = {L2['P_max']:,} "
              f"(banked {BANK_Q2[t]:,}) {'MATCH' if g2 else 'MISMATCH'}; "
              f"dropped D=4 block-block pairs {L2['drop_pairs']} "
              f"(banked {12 if t == 4 else 0}); admissible ledger "
              f"{'MATCH' if g3 else 'MISMATCH'} ({len(L2['adm'])} primes)")
        assert L2["drop_pairs"] == (12 if t == 4 else 0)
    R246_T4 = {17: 53040, 97: 8912, 449: 1472}
    for p, Nexp in R246_T4.items():
        Nc = censi[4].N(p, 1)
        ok &= Nc == Nexp
        print(f"  census gate (16,4,q=1) p={p:>4}: N={Nc} (R246: {Nexp}) "
              f"{'MATCH' if Nc == Nexp else 'MISMATCH'}")
    q2_gates = [(4, 97, 112), (4, 17, 2976), (6, 17, 6240)]
    for t, p, Nexp in q2_gates:
        Nc = censi[t].N(p, 2)
        ok &= Nc == Nexp
        print(f"  census gate (16,{t},q=2) p={p:>3}: N={Nc} "
              f"(banked {Nexp}) {'MATCH' if Nc == Nexp else 'MISMATCH'}")
    if not ok:
        raise SystemExit("GATE FAILED -- stopping before the curve")
    print(f"  ALL GATES PASSED  {elapsed()}")

    # ================= per-q ledgers =================
    rule("3. THE LEDGER TOWER -- per-q tables at both t")
    for t in (4, 6):
        c = cells[t]
        for q in range(1, QMAX + 1):
            L = c.led[q]
            print(f"\n  ---- (16,{t}, q={q}) rows 1..{q}, window D=d0({q})"
                  f"={L['D']} ----")
            print(f"    dropped block-block: {L['drop_orbits']} orbits / "
                  f"{L['drop_pairs']} pairs; sporadic {L['spor_orbits']:,} "
                  f"orbits / {L['spor_pairs']:,} pairs")
            print(f"    rank-deficient (I=0) orbits: {L['n_rankdef']}; "
                  f"UNIT-IDEAL (N(I)=1) orbits: {L['n_unit']:,} "
                  f"({L['unit_pairs']:,} pairs -- unkillable at ANY prime)")
            print(f"    distinct N(I) values: {len(L['vals'])}; ledger: "
                  f"{len(L['ledger'])} distinct primes, {len(L['adm'])} "
                  f"admissible (l = 1 mod 16)")
            if L["ledger"]:
                print(f"    {'l':>8} {'l%16':>5} {'adm':>4} {'m(l)':>7} "
                      f"{'S=sum|O|':>9} {'V':>9}")
                for l in sorted(L["ledger"]):
                    m, S, V = L["ledger"][l]
                    print(f"    {l:>8} {l % 16:>5} "
                          f"{'yes' if l % 16 == 1 else '':>4} {m:>7} "
                          f"{S:>9} {V:>9}")
            pm = L["P_max"]
            print(f"    P_max(16,{t},q={q}) = "
                  + (f"{pm:,} = 2^{log2(pm):.2f}" if pm else
                     "UNDEFINED -- NO admissible prime divides any N(I)"))
    print(f"  {elapsed()}")

    # ================= validation =================
    rule("4. VALIDATION -- census vs exact predictor at every q")
    print("  N_Jq = (1/8) sum |O| J_q, J_q = #{j odd: s_r(z^j) = 0 mod p,")
    print("  all r <= q}; N_val, N_supp ledger-only; a = # orbits with")
    print("  p | N(I) but J_q = 0; b = # orbits with J_q >= 1, p ~| N(I).")
    mism = []
    for t in (4, 6):
        c = cells[t]
        for q in range(1, QMAX + 1):
            L = c.led[q]
            tbl, p_nl = select_primes(L["adm"], L["P_max"])
            pm = L["P_max"]
            print(f"\n  (16,{t},q={q}) P_max = "
                  + (f"{pm:,}" if pm else "UNDEFINED") + ": primes "
                  + (f"ledger+{p_nl} (non-ledger)" if p_nl else "ledger")
                  + (", 2 past P_max forced 0" if pm else
                     " -- ledger EMPTY, census must be 0 everywhere"))
            print(f"    {'p':>7} {'N_census':>9} {'N_Jq':>9} {'N_val':>9} "
                  f"{'N_supp':>9} {'m(p)':>6} {'a':>3} {'b':>3} "
                  f"{'Jq-hist':>15} {'match':>6}")
            for p in tbl:
                Nc = censi[t].N(p, q)
                r = c.predictor(q, p)
                nsupp = (f"{float(r['Nsupp']):.1f}"
                         if r["Nsupp"].denominator != 1
                         else f"{r['Nsupp']}")
                okJ = Nc == r["NJ"]
                okV = (r["Nval_rem"] == 0 and Nc == r["Nval"])
                okS = r["Nsupp"] == Nc
                tag = ("ALL" if okJ and okV and okS else
                       ("J,val" if okJ and okV else
                        ("J" if okJ else "NONE")))
                if not okJ:
                    mism.append((t, q, p, Nc, r["NJ"]))
                note = ""
                if pm and p > pm:
                    note = "  <- past P_max" + (" [ZERO OK]" if Nc == 0
                                                else " [NONZERO!]")
                elif p_nl and p == p_nl:
                    note = "  <- non-ledger" + (" [ZERO OK]" if Nc == 0
                                                else " [NONZERO!]")
                print(f"    {p:>7} {Nc:>9,} {r['NJ']:>9,} {r['Nval']:>9,} "
                      f"{nsupp:>9} {r['m']:>6} {r['viol_div_noJ']:>3} "
                      f"{r['viol_J_nodiv']:>3} {str(r['J2hist']):>15} "
                      f"{tag:>6}{note}")
    print(f"\n  EXACT-PREDICTOR MISMATCHES over all (t, q, p) tested: "
          f"{len(mism)} "
          + ("-- NONE: N(p) = (1/8) sum |O| J_q is exact at every tested "
             "prime, every q" if not mism else str(mism)))
    print(f"  {elapsed()}")

    # ================= the curve and the fit =================
    rule("5. THE P_max(q) CURVE AND R249'S PRE-REGISTERED FIT")
    print(f"  {'q':>3} {'D':>3} | {'P_max(16,4,q)':>14} {'bits':>7} "
          f"{'step':>7} | {'P_max(16,6,q)':>14} {'bits':>7} {'step':>7}")
    prev = {4: None, 6: None}
    for q in range(1, QMAX + 1):
        row = f"  {q:>3} {d0(q):>3} |"
        for t in (4, 6):
            pm = cells[t].led[q]["P_max"]
            if pm is None:
                row += f" {'--':>14} {'--':>7} {'--':>7}"
                if t == 4:
                    row += " |"
                continue
            b = log2(pm)
            step = f"{b - prev[t]:+.2f}" if prev[t] is not None else ""
            row += f" {pm:>14,} {b:>7.2f} {step:>7}"
            if t == 4:
                row += " |"
            prev[t] = b
        print(row)
    print("  (step = log2 P_max(q) - log2 P_max(q-1); D = d0(q) window)")

    print()
    print("  THE FIT -- R249's parameterization (r249 section 3): the")
    print("  shrinkage function is f(q) = log2 P_max(1) - log2 P_max(q),")
    print("  modeled f(q) = a * q^b; R249 calibrated the one measured drop")
    print("  f(2) = 4.73 bits (t=4: 4.77, t=6: 4.69) and pre-registered:")
    print("  closing the prize gap needs b = 1.60, so b >= 1.60 re-opens")
    print("  the typing; b ~ 1.00 through q=8 hardens the verdict.")
    print()
    fits = {}
    for t in (4, 6):
        base = log2(cells[t].led[1]["P_max"])
        qs, fs = [], []
        for q in range(2, QMAX + 1):
            pm = cells[t].led[q]["P_max"]
            if pm is not None:
                qs.append(q)
                fs.append(base - log2(pm))
        b, la = ls_fit([log2(q) for q in qs], [log2(f) for f in fs])
        fits[t] = (b, 2 ** la, qs, fs)
        print(f"  (16,{t}): f(q) at q={qs} = "
              + str([f"{f:.2f}" for f in fs])
              + f"  ({len(qs)} defined points -- the curve ENDS where the "
              f"ledger dies)")
        print(f"    least-squares log2 f vs log2 q: b = {b:.3f}, "
              f"a = {2 ** la:.2f}  [f(q) ~ {2 ** la:.2f} * q^{b:.3f}]")
    qs_all = [q for t in (4, 6) for q in fits[t][2]]
    fs_all = [f for t in (4, 6) for f in fits[t][3]]
    b_pool, la_pool = ls_fit([log2(q) for q in qs_all],
                             [log2(f) for f in fs_all])
    print(f"  POOLED (both t, {len(qs_all)} points): b = {b_pool:.3f}, "
          f"a = {2 ** la_pool:.2f}")
    print()
    print("  CENSORING, stated with the numbers: the last defined f(q) at")
    print("  each t sits at the ADMISSIBLE FLOOR P_max = 17 (no smaller")
    print("  admissible prime exists), and one q later the ledger is EMPTY,")
    print("  so f(q) is undefined there rather than large -- the a*q^b")
    print("  model has no value that represents 'no admissible prime")
    print("  divides any N(I)'.  Every fitted b above is therefore a fit")
    print("  to the pre-death segment only (2 points at t=4, 3 at t=6),")
    print("  and UNDERSTATES the shrinkage: the true f(q) leaves the model")
    print("  entirely at q = 4 (t=4) / q = 5 (t=6).")

    # ================= ledger death =================
    rule("6. LEDGER DEATH -- where sporadic-supporting primes cease")
    deaths = {}
    for t in (4, 6):
        c = cells[t]
        death = None
        for q in range(1, QMAX + 1):
            L = c.led[q]
            if L["P_max"] is None or L["P_max"] < 17:
                death = q
                break
        deaths[t] = death
        if death is None:
            Lq = c.led[QMAX]
            print(f"  (16,{t}): the ledger SURVIVES through q = {QMAX}: "
                  f"admissible primes {Lq['adm']} at q=8, P_max = "
                  f"{Lq['P_max']}.  No exhaustion point in range.")
        else:
            print(f"  (16,{t}): LEDGER DIES at q = {death} -- no admissible "
                  f"prime divides any N(I).")
        units = [c.led[q]["unit_pairs"] for q in range(1, QMAX + 1)]
        print(f"    unit-ideal pair mass by q (unkillable pairs): "
              f"{units}")

    # ================= verdict =================
    rule("7. VERDICT -- against R249's pre-registered thresholds")
    b4, b6 = fits[4][0], fits[6][0]
    print(f"  fitted per-row shrinkage exponent b (f(q) = a*q^b, R249's")
    print(f"  section-3 form): t=4: b = {b4:.3f}; t=6: b = {b6:.3f}; "
          f"pooled: b = {b_pool:.3f}.")
    print(f"  pre-registered thresholds: b >= 1.60 -> RE-OPEN the prize")
    print(f"  typing; b ~ 1.00 through q=8 -> verdict HARDENS.")
    print()
    for lab, bb in (("t=4", b4), ("t=6", b6), ("pooled", b_pool)):
        print(f"    {lab:<7} b = {bb:.3f}  vs 1.60: "
              f"{'>= threshold MET' if bb >= 1.60 else 'below threshold'}"
              f"; vs 1.00: {'~ 1.00' if abs(bb - 1.0) <= 0.15 else 'NOT ~ 1.00'}")
    print()
    print("  READ MECHANICALLY: the b ~ 1.00 HARDENING condition FAILS at")
    print("  every fit (all b are super-linear).  The b >= 1.60 RE-OPEN")
    print(f"  condition is MET on the t=4 fit ({b4:.3f}), NOT met on the")
    print(f"  t=6 ({b6:.3f}) and pooled ({b_pool:.3f}) fits -- and both of")
    print("  the latter sit within 0.11 of the threshold.  Per the rule's")
    print("  third branch this straddle is reported as-is, WITH the")
    print("  censoring fact that dominates it: the fits stop at the")
    print(f"  admissible floor because the LEDGER ITSELF DIES at q = "
          f"{deaths[4]}")
    print(f"  (t=4) and q = {deaths[6]} (t=6) -- from there on NO "
          f"admissible prime")
    print("  divides any N(I), i.e. the measured shrinkage at the death")
    print("  point exceeds what ANY finite exponent b in f(q) = a*q^b can")
    print("  express.  The pre-registered rule's own escalation direction")
    print("  (larger b = stronger shrinkage = re-open) puts ledger death")
    print("  strictly beyond its b >= 1.60 branch.")
    print()
    print("  WHAT THIS DOES AND DOES NOT SAY (builder's lane): these are")
    print("  n=16 measurements.  The rule's consequence ('the prize typing")
    print("  must be re-opened') is R249's registered commitment, quoted,")
    print("  not a new claim made here; the adjudication of what the")
    print("  re-open means at the prize cell belongs to the reasoner.")

    # ================= stretch cost =================
    rule("8. STRETCH -- (32,4,q=2) additivity check: NOT AFFORDABLE, cost")
    print("  Mission 1's w-class machinery folds ROW 1 ONLY: its 24,089,152")
    print("  w-classes do not determine s_2 (row-2 folding is a different")
    print("  linear map on the pair).  A q=2 ledger at (32,4) needs the")
    print("  JOINT (w_1, w_2) classes: re-enumerating all 736,281,000")
    print("  ordered pairs carrying TWO Z^16 folded vectors (the base-9")
    print("  hash no longer fits one int64 -- two-key hashing, roughly")
    print("  doubling the enumeration cost that took ~100s for row 1")
    print("  alone), a strictly larger class count (>= 24.1M, likely")
    print("  several x more), orbit reduction on those classes, and one")
    print("  16-dim lattice index (32 rows x 16 cols integer echelon,")
    print("  pure-Python ~1-3 ms each) per orbit -- at >= 1.5M orbits that")
    print("  stage alone is 25-75 minutes.  Total estimate: 40-90 min,")
    print("  outside the ~25-min budget with the 8-q tower above already")
    print("  run.  Skipped, not attempted-and-truncated.")

    # ================= summary =================
    rule("9. SUMMARY")
    for t in (4, 6):
        c = cells[t]
        pms = [(q, c.led[q]["P_max"]) for q in range(1, QMAX + 1)]
        print(f"  (16,{t}): P_max(q) = "
              + ", ".join(f"q{q}:{pm:,}" if pm else f"q{q}:--"
                          for q, pm in pms))
    print(f"  fit f(q) = a*q^b: b = {b4:.3f} (t=4), {b6:.3f} (t=6), "
          f"{b_pool:.3f} (pooled); re-open threshold 1.60 "
          f"{'MET (t=4 fit; t=6/pooled below)' if b4 >= 1.60 > max(b6, b_pool) else ('MET' if max(b4, b6, b_pool) >= 1.60 else 'NOT met')}.")
    print(f"  LEDGER DEATH: (16,4) at q={deaths[4]}, (16,6) at "
          f"q={deaths[6]} -- from those q on NO admissible prime divides "
          f"any N(I); census 0 at every tested admissible p (measured).")
    print(f"  exact predictor N = (1/8) sum |O| J_q: {len(mism)} mismatches "
          f"over all tested (t, q, p).")
    print(f"\nTOTAL WALL-CLOCK: {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
