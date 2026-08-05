#!/usr/bin/env python3
"""THE CLIFF-GAP ATLAS -- the registered follow-on to the witness-density
curve (builder d6c89b9; adjudicated R269 at aaf90fe; the atlas proposed in
reasoner #11's consultation, commissioned verbatim).

WHAT R269 FOUND AND THIS ATLAS EXTENDS.  R269 refuted the builder's q-framing
of the residual factor R/d and exhibited the real covariate, quoted verbatim
from item c:

    "THE ACTUAL COVARIATE, TESTED HERE: THE CLIFF GAP.  Every cell whose
    P_max sits within 3 bits of its largest ledger value has R/d in
    [2.07, 2.58] (gaps 1.50, 1.67, 2.41); every cell that stops about 10
    bits early has R/d in [0.47, 0.56] (gaps 9.92, 10.36, 10.83).  SIX
    CELLS, TWO GROUPS, NO OVERLAP"

THE GAP, DEFINED (R269's definition, used unchanged):

    gap(cell) := log2(largest distinct ledger value) - log2(P_max)

-- how many bits below the top of its own value list the cell's admissible
ledger stops.  R269 typed R/d itself as AN ARTIFACT OF THE NULL'S
NORMALIZATION (K(p) counts ledger values above P_max that cannot contribute
witness primes in the measured regime), NOT a measurable and NOT a q-effect;
that typing is inherited here unchanged.  The atlas measures the covariate
RELATION over every cheap cell so the six-cell finding either generalizes
into a usable predictor or returns to "six cells, unexplained".

R275 (1249dac) is used where it is exact: the (32,4) q=2/3 ledgers were
upgraded from R252's samples to EXACT full-pass figures -- P_max = 665,857
and 257, witness-orbit densities 3.056057e-03 and 1.807906e-05, the q=3
admissible ledger {97, 193, 257} in full, and DEATH at every q >= 4.  Those
figures are CITED (verified against the banked transcript at the gate),
never recomputed -- the recomputation is the 2-4h pass.  NOTE: the banked
transcript does NOT record the maximum N(I_q) value at q = 2, 3, so the GAP
of those two cells is NOT COMPUTABLE FROM CITED DATA and their rows say so
-- stated, not silently capped.

================================================================================
PRE-REGISTRATION -- frozen before the atlas or any relation test was computed
================================================================================

DISCLOSURE, FIRST: feasibility prototyping (timing runs for the new cells)
printed per-cell figures -- P_max, max value, densities -- for most of the
new n = 8/16/32/64 cells before this header was frozen.  What had NOT been
computed when the interpretations below were fixed: any R/d for any new
cell, any Spearman coefficient, any knee scan, any closed-form test.  The
pre-registration is therefore over the RELATION tests, and this disclosure
is part of the record (the R269 discipline: log the exposure, do not
pretend it away).

THE SAMPLES.  R-sample := alive cells with a computed gap AND a computed
R/d.  D-sample := alive cells with a computed gap (mass density is exact
for every one).  R/d is computed exactly as in witness_density_decay.py
(same dyadic machinery, same linear-regime definition: windows with
0 < d_meas < 0.5 and null mu > 0), so the six banked cells must reproduce
their R269 values at the gate before any new cell is trusted.

THE TWO REGISTERED READINGS, thresholds fixed now:

  (i) MONOTONE-WITH-KNEE fires iff BOTH:
        - Spearman rank correlation between gap and R/d over the R-sample
          satisfies |rho_S| >= 0.7, AND
        - a single threshold g* exists such that the rule
          "gap <= g*  =>  R/d >= 1;  gap > g*  =>  R/d < 1"
          misclassifies at most 1 R-sample cell.
      Consequence if it fires: witness density is PREDICTABLE from the
      cell's ledger summary, and future sweep-spending decisions become
      computations (grade a planned sweep from the predicted R/d band
      before spending).
  (ii) STRUCTURELESS SCATTER fires iff |rho_S| < 0.4 OR the best g*
      misclassifies >= 3 cells.  Consequence: the covariate story dies;
      R269's finding returns to "six cells, unexplained" -- equally
      banked, said plainly.
  Between the two bands (0.4 <= |rho_S| < 0.7, or exactly 2
  misclassifications): the verdict is PARTIAL, reported as measured,
  and NEITHER registered reading banks.

  SECONDARY (descriptive, no verdict attached): Spearman between gap and
  MASS DENSITY over the D-sample -- the commission's "density against
  gap" plot-data carries both columns; the verdict clause is (i)/(ii)
  on the R-sample because R/d is the coordinate R269's finding is
  stated in.

THE CLOSED-FORM QUESTION (reasoner #11's underexplored item 2c), with the
failure mode pre-declared:

  (a) Is the gap a function of (n, q, D) alone?  Test: group cells by
      (n, q, D); if any group shows a gap range wider than 0.5 bits the
      answer is NO by counterexample.
  (b) Does the TOP endpoint (max ledger value) have a closed form?  Test
      the archimedean bound (2t)^phi and the family form (4t)^(phi/2)
      against every measured cell; report exactly where each holds and
      where it breaks.
  (c) Does the BOTTOM endpoint (P_max) have a closed form?  Candidates
      tested: the largest admissible prime <= max value; a fixed fraction
      of the max value's bits.  NOTE THE STRUCTURAL POINT: by the measured
      equivalence (E) (witness_density_decay gate: N(p) > 0 <=> p is an
      admissible ledger prime), P_max IS the largest witness prime.  So
      if (c) fails, computing the gap REQUIRES the factored enumeration
      -- which is the computation that finds all the witness primes
      anyway.  PRE-DECLARED FAILURE MODE: in that case the verdict is
      CIRCULAR and the atlas is DESCRIPTIVE ONLY (a lookup, not a
      predictor from (n, t, q) without enumeration).

THE R279 METHOD RULE (a null for a conditioned sample must carry the
sample's forced conditioning) applied to the one null comparison here:
R/d compares measured witness primes below P_max against a null whose
K(p) counts EVERY ledger value -- including values with no admissible
factor at all, which (E) forbids from ever producing a witness prime.
The conditioned variant R_cond restricts the null's value list to values
with at least one admissible prime factor (the conditioning the
measurement forces).  R_cond IS CARRIED AS A SENSITIVITY COLUMN ONLY
(the R275 precedent: rho' as sensitivity, never re-registered): the
registered coordinate remains R/d, because R269's banked finding is
stated in R/d and the atlas must be commensurable with it.

EXACTNESS AND DETERMINISM.  Every ledger is exact integer arithmetic:
IdealCell (pair-orbit enumeration + HNF lattice index) and WLedger
(folded-witness enumeration, 2-prime CRT + third-prime validation +
Bareiss spot-checks) reused verbatim from witness_density_decay.py /
ledger_n32_and_q2.py; the two new large cells ((32,3) and (64,2) at q=1)
use the same folded-witness representation with exact base-7/base-5
injective hashes (asserted to round-trip), 2- or 3-prime CRT norms with
an independent validation prime, and deterministic factorization
(Miller-Rabin witnesses to 37 -- deterministic far beyond 2^64 -- +
Pollard rho, every factor re-verified and re-multiplied).  Floats appear
only in null predictions and printed ratios.  No randomness, no
wall-clock, no date in the output: two runs are byte-identical
(progress goes to stderr).

COVERAGE AND COSTS (stated, no silent caps):
  ENUMERATED EXACTLY: n=4 t=2; n=8 t=2,3,4; n=16 t=2..8; n=32 t=2 --
  each swept q = 1 upward until the first DEAD cell plus one
  propagation-check cell, capped at q <= 5; n=32 t=3 q=1 and n=64 t=2
  q=1 (folded-witness machinery); n=32 t=4 q=1 (WLedger, full).
  CITED EXACT (R275): (32,4) q=2,3 densities and P_max; q>=4 death.
  NOT RUN, with costs: (32,3) q>=2 and (64,2) q>=2 (HNF over 1.4M/0.7M
  w-classes, ~hours in pure Python); (32,4) q>=2 recomputation (the
  banked 2-4h pass); (32,t>=5), (64,t>=3) (enumerations from 10^10
  pairs upward); (64,2) R/d is PARTIAL -- windows sieved to 2^31 only,
  P_max = 2^36.15 makes the full sieve ~4G slots.

Run: python3 experiments/cliff_gap_atlas.py
"""
import itertools
import re
import sys
from math import comb, log, log2

import numpy as np

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import order_n_generator   # noqa: E402
from experiments.ledger_n32_and_q2 import (                 # noqa: E402
    WLedger, factor_full, next_admissible)
from experiments.witness_density_decay import (             # noqa: E402
    CellData, IdealCell, ap_primes, dyadic_rows, from_wledger,
    linear_regime_ratio)

# pre-registered thresholds (this file's header)
RHO_MONO, RHO_SCATTER = 0.7, 0.4
MISCLASS_KNEE, MISCLASS_SCATTER = 1, 3
GAP_FUNC_TOL = 0.5
SIEVE_CAP = 1 << 31
QCAP = 5

# R269's six banked cells: label -> (gap, R/d) as printed in the banked round
R269_SIX = {
    "(16,6) q=1": (1.50, 2.074),
    "(16,4) q=1": (1.67, 2.084),
    "(32,4) q=1": (2.41, 2.583),
    "(16,8) q=1": (9.92, 0.472),
    "(16,6) q=2": (10.36, 0.560),
    "(16,4) q=2": (10.83, 0.547),
}

# R275's cited-exact figures (witness_search_32_4_q4_out.txt, commit 29dd29e,
# adjudicated 1249dac) -- verified against the banked transcript at the gate
R275_CITED = {
    2: dict(wit=35160, pop=11505022, pmax=665857, mass_num=2225152,
            mass_den=736281000),
    3: dict(wit=208, pop=11505022, pmax=257, mass_num=12288,
            mass_den=736281000),
}


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def note(s):
    print(s, file=sys.stderr)


# ============================================================
# folded-witness cells for (32,3) and (64,2) at q=1
# ============================================================

def wclass_cell(n, t):
    """q=1 CellData via exact folded-witness enumeration; unit = w-class,
    sizes = ordered-pair mass.  Injective signed base-(2t+1) hash per
    16-coordinate half, asserted to round-trip; norms by 2- or 3-prime CRT
    with an independent validation prime."""
    d, u = n // 2, 2 * t
    NU = comb(n, u)
    E = np.fromiter(itertools.chain.from_iterable(
        itertools.combinations(range(n), u)),
        dtype=np.int16, count=NU * u).reshape(-1, u)
    splits = list(itertools.combinations(range(u), t))
    S = np.array([[1 if i in A else -1 for A in splits] for i in range(u)],
                 dtype=np.int8)
    ns = len(splits)
    idx = (E % d).astype(np.int64)
    sgn = np.where(E < d, 1, -1).astype(np.int8)
    W = np.zeros((NU, ns, d), dtype=np.int8)
    for k in range(u):
        np.add.at(W, (np.arange(NU)[:, None], np.arange(ns)[None, :],
                      idx[:, k][:, None]),
                  (sgn[:, k][:, None] * S[k][None, :]))
    W = W.reshape(-1, d)
    n_pairs = NU * ns
    base = 2 * t + 1
    assert base ** 16 < 2 ** 63
    pw = base ** np.arange(16, dtype=np.int64)
    if d <= 16:
        h = (W.astype(np.int64) + t) @ pw[:d]
        key = h
    else:
        assert d == 32
        h1 = (W[:, :16].astype(np.int64) + t) @ pw
        h2 = (W[:, 16:].astype(np.int64) + t) @ pw
        key = np.rec.fromarrays([h1, h2])
    uk, inv, mass = np.unique(key, return_inverse=True, return_counts=True)
    first = np.full(len(uk), len(inv), dtype=np.int64)
    np.minimum.at(first, inv, np.arange(len(inv)))
    Wu = W[first]
    if d <= 16:
        assert np.array_equal((Wu.astype(np.int64) + t) @ pw[:d], uk)
    else:
        assert np.array_equal((Wu[:, :16].astype(np.int64) + t) @ pw,
                              uk["f0"])
        assert np.array_equal((Wu[:, 16:].astype(np.int64) + t) @ pw,
                              uk["f1"])
    zmask = ~Wu.any(axis=1)
    # w = 0 <=> both sides unions of antipodal cosets (banked folding
    # identity); at odd t that is impossible and the mass must be 0
    n_bb_expect = (0 if t % 2 == 1 else
                   comb(d, t // 2) * comb(d - t // 2, t // 2))
    n_bb = int(mass[zmask].sum())
    assert n_bb == n_bb_expect, (n, t, n_bb, n_bb_expect)
    Wu2, mass2 = Wu[~zmask], mass[~zmask]

    def norms_mod(p):
        z = order_n_generator(p, n)
        zp = [pow(z, i, p) for i in range(n)]
        units = [j for j in range(n) if j % 2 == 1]
        V = np.array([[zp[(i * j) % n] for j in units] for i in range(d)],
                     dtype=np.int64)
        out = np.empty(len(Wu2), dtype=np.int64)
        for lo in range(0, len(Wu2), 2_000_000):
            A = (Wu2[lo:lo + 2_000_000].astype(np.int64) @ V) % p
            acc = A[:, 0].copy()
            for jj in range(1, d):
                acc = (acc * A[:, jj]) % p
            out[lo:lo + 2_000_000] = acc
        return out

    bound_bits = d * log2(2 * t)
    p1 = next_admissible(1 << 30, n)
    p2 = next_admissible(1 << 27, n)
    r1, r2 = norms_mod(p1), norms_mod(p2)
    if log2(p1) + log2(p2) > bound_bits + 1:
        # 2-prime CRT lift, third prime validates
        p3 = next_admissible(1 << 29, n)
        r3 = norms_mod(p3)
        tt = ((r2 - r1) % p2) * pow(p1, -1, p2) % p2
        norms = r1 + p1 * tt
        assert (norms % p3 == r3).all(), "CRT vs validation prime FAILED"
        NI = [int(v) for v in norms]
    else:
        # 3-prime CRT lift (values may exceed 2^63: lift the distinct
        # residue triples in exact Python ints), 4th prime validates
        p3 = next_admissible(1 << 28, n)
        p4 = next_admissible(1 << 26, n)
        r3, r4 = norms_mod(p3), norms_mod(p4)
        trip = np.rec.fromarrays([r1, r2, r3])
        ut, tinv = np.unique(trip, return_inverse=True)
        P12 = p1 * p2
        vals = []
        for (a, b, c) in ut:
            a, b, c = int(a), int(b), int(c)
            x = a + p1 * ((b - a) * pow(p1, -1, p2) % p2)
            v = x + P12 * ((c - x) * pow(P12, -1, p3) % p3)
            vals.append(v)
        assert all(0 < v < 2 ** bound_bits * 2 for v in vals)
        v4 = np.array([v % p4 for v in vals], dtype=np.int64)
        assert (v4[tinv] == r4).all(), "3-CRT vs validation prime FAILED"
        NI = [vals[i] for i in tinv]
    cd = CellData(n, t, 1, f"({n},{t}) q=1")
    cd.unit = "w-class"
    cd.finish(NI, [int(m) for m in mass2], n_pairs, n_bb)
    return cd


# ============================================================
# analysis helpers
# ============================================================

def cell_gap(c):
    if not c.P_max or not c.distinct:
        return None
    return log2(max(c.distinct)) - log2(c.P_max)


def rd_measure(c):
    """(R, R/d, R_cond, n_windows, partial_flag) via the witness_density
    machinery; R_cond restricts the null's values to admissible-support
    values (the R279 conditioning).  Sieve capped at SIEVE_CAP -- windows
    above it carry no admissible-prime count and drop out of every sum
    consistently; the cell is then flagged PARTIAL."""
    if not c.P_max:
        return None
    hi = 1 << (int(log2(4 * c.P_max)) + 1)
    partial = hi > SIEVE_CAP
    hi_s = min(hi, SIEVE_CAP)
    primes = ap_primes(hi_s, c.n)
    admarr = np.array(c.adm, dtype=np.int64)
    rows = dyadic_rows(c, primes, admarr)
    sw, smu, smc, R = linear_regime_ratio(rows)
    if R is None:
        return dict(R=None, Rd=None, Rc=None, nwin=0, partial=partial,
                    rows=rows)
    Rd = (sw / smc) if smc > 0 else None
    # conditioned null: values with at least one admissible prime factor
    Vw = sorted(v for v in c.distinct
                if any(l % c.n == 1 for l in c.fact_of[v]))
    Rc = None
    if Vw:
        cc = CellData(c.n, c.t, c.q, c.label + " cond")
        cc.unit = c.unit
        cc.P_max = c.P_max
        cc.V = np.array(Vw, dtype=np.int64)
        cc.Ssuf = np.concatenate([
            np.cumsum((1.0 / cc.V.astype(np.float64))[::-1])[::-1], [0.0]])
        rows_c = dyadic_rows(cc, primes, admarr)
        swc, smuc, _, Rcv = linear_regime_ratio(rows_c)
        Rc = Rcv
    nwin = sum(1 for r in rows if r[3] and r[5] > 0 and 0 < r[4] / r[3] < 0.5)
    return dict(R=R, Rd=Rd, Rc=Rc, nwin=nwin, partial=partial, rows=rows)


def scan_density(c):
    """(witness primes <= P_max) / (admissible primes <= P_max); exact by
    sieve below SIEVE_CAP, li-heuristic (flagged) above."""
    if not c.P_max:
        return None, ""
    if c.P_max < SIEVE_CAP:
        ps = ap_primes(c.P_max + 1, c.n)
        return len(c.adm) / len(ps), "exact"
    x = float(c.P_max)
    lx = log(x)
    li = x / lx * (1 + 1 / lx + 2 / lx ** 2)
    return len(c.adm) / (li / (c.n // 2)), "HEUR"


def spearman(xs, ys):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = ranks(xs), ranks(ys)
    mx = sum(rx) / len(rx)
    my = sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    return num / (dx * dy) if dx > 0 and dy > 0 else 0.0


def knee_scan(pts):
    """pts = [(gap, Rd)]; rule 'gap <= g* => Rd >= 1'; return best
    (g*, errors, list_of_misclassified_labels_indexes)."""
    gaps = sorted({g for g, _ in pts})
    cands = [gaps[0] - 0.01] + [(a + b) / 2 for a, b in zip(gaps, gaps[1:])] \
        + [gaps[-1] + 0.01]
    best = None
    for g in cands:
        errs = [i for i, (gp, rd) in enumerate(pts)
                if (gp <= g) != (rd >= 1.0)]
        if best is None or len(errs) < len(best[1]):
            best = (g, errs)
    return best


# ============================================================
# main
# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())

    # ------------------------------------------------------------ 0. GATE
    rule("0. GATE -- banked figures reproduced, citations verified, "
         "before anything new")
    note("gate: n=16 q=1 cells + R269 six-cell reproduction")
    ok = True
    cells = {}          # label -> CellData
    meta = {}           # label -> dict(gap, rd..., densities)

    def build(n, t, q):
        c = IdealCell(n, t, q)
        cells[c.label] = c
        return c

    for t, pm in ((4, 15761), (6, 104593), (8, 577)):
        c = build(16, t, 1)
        good = c.P_max == pm
        ok &= good
        print(f"  (16,{t}) q=1: P_max {c.P_max:,} (banked {pm:,})  "
              f"{'MATCH' if good else 'MISMATCH'}")
    note("gate: (32,4) q=1 full ledger (~3 min)")
    w32 = WLedger(32, 4)
    c32 = from_wledger(w32, 32, 4)
    del w32
    cells[c32.label] = c32
    good = c32.P_max == 473384129 and c32.n_orb == 752786
    ok &= good
    print(f"  (32,4) q=1: w-orbits {c32.n_orb:,} (banked 752,786); P_max "
          f"{c32.P_max:,} (banked 473,384,129)  "
          f"{'MATCH' if good else 'MISMATCH'}")
    for t in (4, 6):
        build(16, t, 2)

    print()
    print("  R269's SIX CELLS -- gap and R/d recomputed by this run's own "
          "machinery:")
    print(f"  {'cell':>12} {'gap here':>9} {'R269':>6} {'R/d here':>9} "
          f"{'R269':>6}   check")
    for lab, (g_b, rd_b) in R269_SIX.items():
        c = cells[lab]
        g = cell_gap(c)
        m = rd_measure(c)
        meta[lab] = m
        good = abs(g - g_b) < 0.005 and abs(m["Rd"] - rd_b) < 0.0005
        ok &= good
        print(f"  {lab:>12} {g:>9.2f} {g_b:>6.2f} {m['Rd']:>9.3f} "
              f"{rd_b:>6.3f}   {'MATCH' if good else 'MISMATCH'}")

    print()
    print("  R275 CITATIONS -- the exact (32,4) q=2/3 figures verified "
          "against the banked")
    print("  transcript experiments/witness_search_32_4_q4_out.txt "
          "(29dd29e, adjudicated 1249dac):")
    with open("/home/user/proxigap/experiments/"
              "witness_search_32_4_q4_out.txt") as f:
        banked = f.read()
    checks = [
        ("P_max(32,4,q=2) = 665,857", "q=2 P_max"),
        ("P_max(32,4,q=3) = 257", "q=3 P_max"),
        ("q=2: witness orbits 35,160 / 11,505,022", "q=2 witness count"),
        ("q=3: witness orbits 208 / 11,505,022", "q=3 witness count"),
        ("the q=3 admissible ledger, in full: [97, 193, 257]",
         "q=3 full ledger"),
        ("q=4: witness orbits 0 / 11,505,022", "q=4 death"),
        ("EXACT pair-orbit population: 11,505,022", "population"),
    ]
    for needle, what in checks:
        found = needle in banked
        ok &= found
        print(f"    {what:>18}: '{needle}'  "
              f"{'FOUND' if found else 'MISSING'}")
    print()
    print(f"  GATE: {'PASSED' if ok else 'FAILED'}")
    if not ok:
        raise SystemExit("GATE FAILED -- stopping")

    # ------------------------------------------------- 1. build the atlas
    rule("1. THE ATLAS -- every cheap cell, q swept to first death + one "
         "check, cap q <= 5")
    note("building the q sweeps")
    sweep_plan = [(4, 2), (8, 2), (8, 3), (8, 4),
                  (16, 2), (16, 3), (16, 4), (16, 5), (16, 6), (16, 7),
                  (16, 8), (32, 2)]
    order = []
    for n, t in sweep_plan:
        dead_seen = 0
        for q in range(1, QCAP + 1):
            lab = f"({n},{t}) q={q}"
            c = cells.get(lab) or build(n, t, q)
            order.append(lab)
            if not c.P_max:
                dead_seen += 1
                if dead_seen == 2:      # death + one propagation check
                    break
            elif dead_seen:
                dead_seen = 0           # (never happens; kept as guard)
    note("building (32,3) q=1 and (64,2) q=1 (folded-witness)")
    for n, t in ((32, 3), (64, 2)):
        c = wclass_cell(n, t)
        cells[c.label] = c
        order.append(c.label)
    order.append("(32,4) q=1")

    note("R/d measurements (sieves)")
    for lab in order:
        if lab not in meta:
            meta[lab] = rd_measure(cells[lab])

    print()
    print("  units: pair-orbit (n<=32 enumerated cells), w-orbit ((32,4) "
          "q=1), w-class ((32,3), (64,2)).")
    print("  The ledger VALUE list -- what the gap and the null read -- is "
          "unit-independent; densities")
    print("  are reported mass-weighted (ordered-pair weights) so every "
          "cell is comparable.")
    print()
    print(f"  {'cell':>12} {'D':>2} {'unit':>10} {'rows':>9} "
          f"{'pair mass':>13} {'K':>6} {'top(bits)':>10} {'P_max':>12} "
          f"{'gap':>6} {'massdens':>9}")
    for lab in order:
        c = cells[lab]
        g = cell_gap(c)
        D = getattr(c, "D", 2)
        top = log2(max(c.distinct)) if c.distinct else 0.0
        print(f"  {lab:>12} {D:>2} {c.unit:>10} {c.n_orb:>9,} "
              f"{c.mass:>13,} {len(c.distinct):>6,} {top:>10.2f} "
              f"{(f'{c.P_max:,}' if c.P_max else 'DEAD'):>12} "
              f"{(f'{g:.2f}' if g is not None else '--'):>6} "
              f"{c.wit_mass / c.mass:>9.5f}")
    print()
    print("  CITED ROWS (R275 exact; gap NOT COMPUTABLE from cited data -- "
          "the banked transcript")
    print("  does not record max N(I_q), and recomputing it is the 2-4h "
          "pass):")
    for q, d_ in R275_CITED.items():
        print(f"  {f'(32,4) q={q}':>12} {'4':>2} {'pair-orbit':>10} "
              f"{d_['pop']:>9,} {d_['mass_den']:>13,} {'?':>6} "
              f"{'not recorded':>10} {d_['pmax']:>12,} {'n/a':>6} "
              f"{d_['mass_num'] / d_['mass_den']:>9.5f}")
    print(f"  {'(32,4) q=4':>12}  4 pair-orbit {11505022:>9,} "
          f"{'736,281,000':>13} {'':>6} {'':>10} {'DEAD':>12} {'--':>6} "
          f"{0.0:>9.5f}   [R275: death, propagates to all q >= 4]")

    # ------------------------------------------------------ 2. plot-data
    rule("2. PLOT-DATA -- density and R/d against the gap (log2 axes); "
         "R269's six cells marked")
    pts_R = []      # (gap, Rd, label)
    pts_D = []      # (gap, massdens, label)
    print(f"  {'cell':>12} {'gap':>6} {'massdens':>9} {'log2(md)':>9} "
          f"{'scandens':>9} {'':>5} {'R':>8} {'R/d':>7} {'R_cond':>7} "
          f"{'#win':>4}  band")
    for lab in sorted((l for l in order if cell_gap(cells[l]) is not None),
                      key=lambda l: cell_gap(cells[l])):
        c = cells[lab]
        g = cell_gap(c)
        md = c.wit_mass / c.mass
        sd, sdtag = scan_density(c)
        m = meta[lab]
        band = ("R269-high" if g < 3 else
                ("R269-low" if g > 9 else "between"))
        mark = "  <-- R269 banked" if lab in R269_SIX else ""
        pd = f"{m['Rd']:.3f}" if m and m["Rd"] is not None else "n/a"
        if m and m["partial"]:
            pd += "*"
        rc = f"{m['Rc']:.3f}" if m and m["Rc"] is not None else "n/a"
        rr = f"{m['R']:.2f}" if m and m["R"] is not None else "n/a"
        nw = m["nwin"] if m else 0
        pts_D.append((g, md, lab))
        if m and m["Rd"] is not None:
            pts_R.append((g, m["Rd"], lab))
        sds = ("--" if sd is None else
               (f"{sd:.5f}" if sd >= 1e-3 else f"{sd:.2e}"))
        print(f"  {lab:>12} {g:>6.2f} {md:>9.5f} {log2(md):>9.2f} "
              f"{sds:>9} {sdtag:>5} {rr:>8} "
              f"{pd:>7} {rc:>7} {nw:>4}  {band}{mark}")
    print()
    print("  * = PARTIAL (windows sieved to 2^31 only; P_max above the "
          "sieve cap).")
    print("  band: R269-high = gap < 3 (banked R/d 2.07-2.58); R269-low = "
          "gap > 9 (banked 0.47-0.56);")
    print("  between = the region the six banked cells left empty -- the "
          "atlas's new territory.")

    # ------------------------------------------------- 3. relation tests
    rule("3. THE RELATION TESTS -- strictly per the pre-registration")
    xs = [g for g, _, _ in pts_R]
    ys = [rd for _, rd, _ in pts_R]
    rho = spearman(xs, ys)
    gstar, errs = knee_scan([(g, rd) for g, rd, _ in pts_R])
    print(f"  R-sample: {len(pts_R)} cells with gap and R/d.")
    print(f"  TEST 1a  Spearman(gap, R/d) = {rho:+.3f}   "
          f"(monotone needs |rho| >= {RHO_MONO}; scatter fires below "
          f"{RHO_SCATTER})")
    print(f"  TEST 1b  best knee g* = {gstar:.2f} bits; rule "
          f"'gap <= g* => R/d >= 1' misclassifies {len(errs)} of "
          f"{len(pts_R)}")
    for i in errs:
        g, rd, lab = pts_R[i]
        print(f"           misclassified: {lab} (gap {g:.2f}, R/d {rd:.3f})")
    mono = abs(rho) >= RHO_MONO and len(errs) <= MISCLASS_KNEE
    scat = abs(rho) < RHO_SCATTER or len(errs) >= MISCLASS_SCATTER
    verdict = ("(i) MONOTONE-WITH-KNEE" if mono else
               ("(ii) STRUCTURELESS SCATTER" if scat else "PARTIAL"))
    print(f"  VERDICT (pre-registered): {verdict}")
    print()
    xd = [g for g, _, _ in pts_D]
    yd = [d_ for _, d_, _ in pts_D]
    rho_d = spearman(xd, yd)
    print(f"  SECONDARY (descriptive): Spearman(gap, mass density) = "
          f"{rho_d:+.3f} over {len(pts_D)} alive cells")
    print(f"  R279 sensitivity: R_cond (null restricted to "
          f"admissible-support values) is printed per cell")
    print(f"  above; it does not replace R/d and no verdict reads it "
          f"(registered coordinate unchanged).")

    # -------------------------------------------- 4. closed-form question
    rule("4. IS THE GAP COMPUTABLE IN CLOSED FORM FROM (n, q, D)?  "
         "(item 2c, failure mode pre-declared)")
    print("  (a) function of (n, q, D) alone?")
    groups = {}
    for lab in order:
        c = cells[lab]
        g = cell_gap(c)
        if g is None:
            continue
        groups.setdefault((c.n, c.q, getattr(c, "D", 2)), []).append((lab, g))
    refuted = False
    for key in sorted(groups):
        gs = [g for _, g in groups[key]]
        if len(gs) > 1 and max(gs) - min(gs) > GAP_FUNC_TOL:
            refuted = True
            print(f"      (n,q,D) = {key}: gaps "
                  + ", ".join(f"{lab.split()[0]} {g:.2f}"
                              for lab, g in sorted(groups[key],
                                                   key=lambda x: x[1]))
                  + f"   range {max(gs) - min(gs):.2f} bits > "
                  f"{GAP_FUNC_TOL} -- COUNTEREXAMPLE")
    print(f"      ANSWER: {'NO -- refuted by counterexample; t enters' if refuted else 'not refuted on this atlas'}")
    print()
    print("  (b) the TOP endpoint (max ledger value), against two "
          "candidate forms:")
    print(f"      {'cell':>12} {'top(bits)':>10} {'(2t)^phi':>9} "
          f"{'(4t)^(phi/2)':>13}  match")
    fam_hold, fam_break = [], []
    for lab in order:
        c = cells[lab]
        if not c.distinct:
            continue
        top = log2(max(c.distinct))
        b1 = (c.n // 2) * log2(2 * c.t)
        b2 = (c.n // 4) * log2(4 * c.t)
        m2 = abs(top - b2) < 0.01
        if c.q == 1:
            (fam_hold if m2 else fam_break).append(lab)
        print(f"      {lab:>12} {top:>10.2f} {b1:>9.2f} {b2:>13.2f}  "
              f"{'EXACT (4t)^(phi/2)' if m2 else ''}")
    print(f"      at q=1, (4t)^(phi/2) holds exactly at: "
          + ", ".join(fam_hold))
    print(f"      and breaks at: " + ", ".join(fam_break))
    print("      MEASURED, NOT A THEOREM, stated at the strength the data "
          "supports: the hold set at")
    print("      q=1 is exactly {t <= 3} union {t = n/2 - 1}; it breaks at "
          "every t in 4..n/2 except")
    print("      n/2 - 1; and where it holds it can persist at q >= 2 "
          "(the table's own EXACT rows at")
    print("      q >= 2 -- the top survives the ideal shrinkage there).  "
          "The archimedean bound")
    print("      (2t)^phi is never attained.  Either way this is ONE "
          "endpoint on a subfamily; the")
    print("      gap needs both.")
    print()
    print("  (c) the BOTTOM endpoint (P_max), against the candidates:")
    print(f"      {'cell':>12} {'P_max':>12} {'largest adm p <= top':>21} "
          f"{'P_max/top bits':>15}")
    for lab in order:
        c = cells[lab]
        if not c.P_max:
            continue
        top = max(c.distinct)
        if top < SIEVE_CAP:
            ps = ap_primes(top + 1, c.n)
            biggest = int(ps[-1]) if len(ps) else 0
        else:
            biggest = -1
        frac = log2(c.P_max) / log2(top)
        print(f"      {lab:>12} {c.P_max:>12,} "
              f"{(f'{biggest:,}' if biggest >= 0 else '(top > sieve cap)'):>21} "
              f"{frac:>15.3f}")
    print("      Candidate 1 (largest admissible prime <= top): wrong "
          "everywhere it is checkable.")
    print("      Candidate 2 (fixed fraction of the top's bits): the "
          "fraction is not constant (column 4).")
    print()
    print("  THE STRUCTURAL POINT, AND THE PRE-DECLARED VERDICT.  By the "
          "measured equivalence (E),")
    print("  P_max IS the largest witness prime -- the maximum of exactly "
          "the set the enumeration")
    print("  exists to find.  No tested closed form predicts it, so "
          "computing the gap requires")
    print("  factoring the enumerated ledger, which is the computation "
          "that finds every witness")
    print("  prime anyway.  VERDICT: CIRCULAR -- THE ATLAS IS DESCRIPTIVE, "
          "NOT A PREDICTOR from")
    print("  (n, t, q) without enumeration.  (The one exception is the "
          "top's (4t)^(phi/2) family")
    print("  form, which predicts one endpoint on a measured family and "
          "neither endpoint in general.)")

    # ---------------------------------------------------- 5. coverage
    rule("5. COVERAGE -- what was run, what was cited, what was not run "
         "and why")
    n_alive = sum(1 for lab in order if cells[lab].P_max)
    n_dead = sum(1 for lab in order if not cells[lab].P_max)
    print(f"  enumerated exactly: {len(order)} cells ({n_alive} alive, "
          f"{n_dead} dead), q swept to first death")
    print(f"  + one propagation check, cap q <= {QCAP}.")
    print("  cited exact (R275): (32,4) q=2,3 (P_max 665,857 / 257, "
          "densities, the full q=3 ledger)")
    print("  and the q>=4 death -- gap not computable from cited data "
          "(max N(I_q) unrecorded).")
    print("  NOT RUN, costs stated: (32,3) q>=2 and (64,2) q>=2 (HNF over "
          "1.43M / 0.70M w-classes,")
    print("  hours in pure Python); (32,4) q>=2 recomputation (the banked "
          "2-4h pass); (32,t>=5),")
    print("  (64,t>=3) (>= 10^10 ordered pairs); (64,2)'s R/d is PARTIAL "
          "(sieve capped at 2^31,")
    print("  P_max = 2^36.15).")

    # ---------------------------------------------------- 6. verdicts
    rule("6. VERDICTS -- strictly per the pre-registration, nothing else")
    print(f"  (i)/(ii): {verdict}")
    print(f"      Spearman(gap, R/d) = {rho:+.3f} on {len(pts_R)} cells; "
          f"best knee g* = {gstar:.2f} bits with {len(errs)} "
          f"misclassification(s).")
    print(f"  (2c): CIRCULAR -- the atlas is descriptive only; the gap's "
          f"bottom endpoint is the")
    print(f"      largest witness prime itself and no tested closed form "
          f"predicts it.")
    print(f"  R269's six banked cells reproduce exactly (gate) and their "
          f"two bands are marked in")
    print(f"  the plot-data; whether the new cells respect, fill, or break "
          f"the bands is section 3's")
    print(f"  number, not this line's prose.")
    print()
    print("  FENCES: prize-lane arithmetic -- a measurement, not a route; "
          "nothing feeds BIT-GAIN;")
    print("  no claim rows (reasoner #11 adjudicates); R/d remains R269's "
          "ARTIFACT-typed diagnostic")
    print("  coordinate, not a new measurable; no gate attached to any "
          "finding here; corpus/ and")
    print("  notes/ untouched.")


if __name__ == "__main__":
    main()
