#!/usr/bin/env python3
"""THE WITNESS-DENSITY DECAY CURVE -- the open register from the norm-ledger
arc (R246-R252), measured.

WHY THIS EXISTS.  R252 graded an absence.  At (32,4,q=4) a 610,000-orbit
sample found 0 witnesses, and the round refused to call that "plausibly dead
by density": the continued-decay estimate predicted 0.055 expected witnesses
in the sample actually drawn, so zero is the modal outcome under BOTH
hypotheses and the observation separates them not at all.  That grading was a
ONE-OFF expectation computed for one cell.  This script replaces it with a
MEASURED CURVE, so that a future empty window can be graded informative or
uninformative by lookup instead of by a bespoke calculation.

  PRIZE-LANE ARITHMETIC.  This is a MEASUREMENT, not a route.  Nothing here
  feeds BIT-GAIN; no claim row is asserted; the reasoner adjudicates.  The
  script writes no corpus and no notes.

================================================================================
PRE-REGISTRATION -- written before any number in this file was computed
================================================================================

--- 1. THE TWO DENSITIES, DEFINED --------------------------------------------

The ledger (R247): for a cell (n, t, q) the collision count N(p) is governed
by a FIXED, p-independent finite list of nonzero integers -- one per sporadic
orbit -- namely the absolute ideal norms N(I_q(delta)) = [Z[zeta_n] : I],
I = (s_1, ..., s_q) the syndrome ideal of the orbit's witness delta = A - B.
At q = 1 the ideal is principal and N(I) = |Norm(delta)|.  For admissible p
(p = 1 mod n, fully split),

      N(p) > 0   <=>   some prime above p kills some sporadic orbit
                 <=>   p divides N(I) for some sporadic orbit
                 <=>   p is an ADMISSIBLE LEDGER PRIME.                  (E)

(R247 (R1)-(R3) at q=1; R249 measured the q=2 support equivalence in both
directions.  (E) is re-measured at the gate below, prime by prime, against a
direct census -- it is used, not assumed.)

  D_prime(p ; cell) := 1 if the admissible prime p is a WITNESS PRIME, else 0.
    Binned into DYADIC WINDOWS [2^k, 2^{k+1}):
      d_k := (# witness primes in the window) / (# admissible primes in it),
    both counts EXACT (ledger factorization; arithmetic-progression sieve).
    This is the curve the register asks for: how witness density decays in p
    toward P_max.

  D_orbit(cell) := (# sporadic orbits whose N(I) has an admissible prime
    factor) / (# sporadic orbits).  This is R252's density -- the one whose
    per-row decay produced the 0.055 figure.  It is reproduced exactly at the
    gate and then extended across (n, t, q).

Both are needed: a future absence can be an empty PRIME SCAN (nothing found
while sweeping p) or an empty ORBIT DRAW (nothing found while sampling
witnesses).  The pre-registered grading rule below applies to both.

--- 2. THE NULL MODEL (a HEURISTIC, and labelled as one throughout) ----------

Let V = the set of DISTINCT values in the cell's ledger.  Repeated values are
EXACT EQUALITIES, not independent draws -- R247's "the collapse IS the
repetition" -- so the null's independent units are the DISTINCT values, not
the orbits.  Both counts are printed for every cell in section 1, so the
size of that choice is visible: at (16,4) it is 283 against 28,175.

  NULL (size-matched random integer + prime number theorem): each v in V
  behaves, for divisibility by an admissible prime p, like a uniformly random
  integer of the same size, independently across V:

        P(p | v)  =  floor(v/p)/v        in  [1/p - 1/v,  1/p]
        lambda(p) =  sum_{v in V} P(p|v) =  K(p)/p  -  eps(p),
                     K(p) := #{v in V : v >= p},
                     0 <= eps(p) <= S(p) := sum_{v in V, v >= p} 1/v
        P_null(p is a witness prime) = 1 - prod (1 - P(p|v))
                                     ~ 1 - exp(-lambda(p)).

  The tables use lambda(p) = K(p)/p and print the largest bracket width S(p)
  reached in each cell, so the truncation is visible rather than assumed away.

  A SECOND MODEL, carried as a REFERENCE COLUMN and not as the null: the
  SPLIT-PRIME CONJUGATE form.  For admissible p the d = phi(n) primes above p
  are modelled as independent, each dividing the witness with probability
  1/p, so P(p | N(I)) = 1 - (1-1/p)^d ~ d/p and lambda_C(p) = d * lambda_S(p)
  to leading order.  Written lambda_C throughout; it is d times the null.

  NOTE ADDED IN CORRECTION -- before any verdict in this file was recorded,
  and logged because the program's method says so.  This header's first draft
  REJECTED lambda_C outright, on a budget argument that was WRONG.  It read:
  sum_p v_p(N) log p = log N is an identity, while the conjugate model gives
  sum_{p <= M} (d/p) log p ~ d log M, an overshoot by d.  THE ERROR IS IN THE
  RANGE OF THE SUM.  The factor d/p applies only to the SPLIT class
  p = 1 mod n, which by Dirichlet is 1/phi(n) = 1/d of all primes, so the
  budget is sum_{p <= M, p = 1 mod n} (d/p) log p ~ d * (1/d) * log M =
  log M -- exactly consistent.  (A prime of residue degree f > 1 contributes
  p^f to the norm and is suppressed as (phi/f)/p^f, which is why the split
  class carries essentially the whole budget.)  BOTH MODELS ARE ADMISSIBLE
  AND THEY DIFFER BY THE FIELD DEGREE d.  THE REGISTERED NULL IS NOT CHANGED
  ON THAT ACCOUNT -- swapping a null after seeing data is the thing
  pre-registration exists to prevent -- so lambda_S remains THE NULL, every
  verdict below is taken against it, and lambda_C is printed beside it in
  every table so that the excess can be DECOMPOSED (is it the field degree?)
  rather than merely reported.  Section 3 measures exactly that.

  PNT / Dirichlet input, all labelled heuristic where used: #admissible
  primes <= x ~ li(x)/phi(n); Mertens in an arithmetic progression,
  sum_{p <= x, p = 1 mod n} 1/p ~ (1/phi(n)) log log x + C_n.  These are used
  ONLY where enumeration is impossible (the cliff integral at n=32).  EVERY
  prime count in every table is an exact sieve count, never an estimate, and
  the Mertens form is cross-validated against exact enumeration at n=16.

--- 3. THE PRE-REGISTERED READINGS ------------------------------------------

(i) CURVE SHAPE.  The null predicts d(p) = 1 - exp(-K(p)/p): saturated near 1
    while K(p) >> p; a LINEAR REGIME with log-log slope -1 (up to the slow
    drift of K(p)); and exactly 0 above max(V).  Judged over the linear
    regime = windows with measured d_k < 0.5 and null mu_k > 0, by the fitted
    log-log slope b of d_k against the window midpoint and by the global
    ratio R = sum_k (measured witnesses) / sum_k (null mu_k):

      S1  NULL CONFIRMED       b in [-1.25, -0.75] AND R in [0.5, 2.0]
          => the lookup tables below are valid AS PRINTED.
      S2  FASTER THAN NULL     b < -1.25  OR  R < 0.5
          => the null OVERSTATES witnesses; absence is LESS surprising than
             it says; every lookup grade must be moved ONE STEP toward
             UNINFORMATIVE and the tables are an UPPER bound on
             informativeness.
      S3  SLOWER THAN NULL     b > -0.75  OR  R > 2.0
          => the null UNDERSTATES witnesses; absence is MORE surprising; the
             tables are a LOWER bound on informativeness.

    (If both an S2 and an S3 trigger fire on the same cell -- slope one way,
    ratio the other -- the cell is reported SPLIT and graded by the RATIO,
    which is what the lookup tables are actually built from.  If the linear
    regime is too short for a slope fit (< 3 windows) the cell is graded by
    the RATIO ALONE and said to be so graded -- printed "ratio only".)

    R IS ALSO REPORTED DIVIDED BY d = phi(n).  That is the decomposition the
    correction note above sets up: if the whole excess over the null is the
    field degree, R/d lands at 1.

(i-b) HOW THE VERDICT FEEDS THE LOOKUP.  Registered here so it cannot be
    chosen later: the operative number for grading a future EMPTY PRIME SCAN
    is mu_cal := R_cell * mu_null, the null scaled by that cell's measured
    excess.  Under S1 R is ~1 and mu_cal ~ mu_null; under S2 or S3 mu_cal is
    the corrected figure and the raw mu_null column is the bound stated in
    (i).  Table A prints mu_null, mu_cal and the count actually found.

(ii) THE CLIFF.  P_max is a THEOREM (R247): above it the measured density is
    exactly 0, by proof, in every cell.  So the measurable question is not
    "is there a cliff" but HOW BIG it is against a ledger of the same SIZE:

      CLIFF EXCESS  X := sum_{p > P_max, p admissible} P_null(p)
                       =  the number of witness primes a size-matched random
                          ledger would still have produced above the true
                          cutoff.
      X < 1        the cutoff sits where size alone puts it (dies of size).
      1 <= X < 10  mild: the cutoff is slightly early.
      X >= 10      the cutoff is EARLIER THAN SIZE EXPLAINS -- arithmetic
                   beyond size.  Registered as an observation; NO gate is
                   attached to it by design (the register was opened with
                   that fence and it is kept).

    The same quantity is registered for a DEAD cell (no admissible ledger
    prime at all -- R251's third trichotomy case): there X runs over EVERY
    admissible prime, and it is exactly "how surprising is this death under
    the null", graded by the SAME thresholds as rule (iii) -- a death with
    X < 1 is a death the null would have produced by itself.

(iii) THE GRADING RULE -- the deliverable, thresholds fixed before data.
    An observed EMPTY window (no witness found), with mu = the null-expected
    witness count in that window UNDER THE ALIVE HYPOTHESIS, is graded:

      mu >= 3.00           INFORMATIVE    P(empty | alive) <= e^-3 = 0.0498
                                          -- absence is surprising at 0.05.
      1.00 <= mu < 3.00    WEAK           0.0498 < P(empty | alive) <= 0.3679
      mu <  1.00           UNINFORMATIVE  P(empty | alive) > 0.3679 -- zero
                                          is the modal outcome under BOTH
                                          hypotheses and the observation
                                          separates them not at all.

    These are the standard 0.05 line and the one-expected-event line, chosen
    for being standard and not for what they will say about any particular
    cell.  They apply IDENTICALLY to a window of primes SCANNED and to a
    window of orbits DRAWN.  Table A (prime scans) and Table B (orbit draws)
    below are the lookup.

(iv) CONSISTENCY COLUMN.  Per window the null is a Poisson-binomial over the
    window's admissible primes: mean mu = sum P_null, variance
    sigma^2 = sum P_null(1-P_null).  Tag OK if |z| = |w - mu|/sigma <= 2,
    else LOW (measured below null) or HIGH.  For mu < 5 the z is indicative
    only and the Poisson tail is quoted in the verdict section instead.

--- 4. EXACTNESS AND DETERMINISM --------------------------------------------

The ledger is exact integer arithmetic end to end and reuses the banked
machinery verbatim: WLedger (folded-witness enumeration, exact norms by
2-prime CRT validated against a third prime and against fraction-free Bareiss
negacyclic determinants) and lattice_index / shift_rows / factor_full
(unimodular integer row echelon; deterministic Miller-Rabin + Pollard rho,
every factor re-verified and re-multiplied) from
experiments/ledger_n32_and_q2.py; Cell from experiments/norm_repetition_16.py
as an independent q=1 cross-check.  Prime counts come from an exact
arithmetic-progression sieve.  FLOATS APPEAR ONLY IN THE NULL MODEL'S
PREDICTIONS AND IN PRINTED RATIOS -- never in the ledger.

No randomness, no wall-clock, no date, no environment dependence appears in
the output: two runs are byte-identical.  Progress goes to stderr only.

--- 5. COVERAGE, AND WHAT IS NOT RUN ----------------------------------------

FULL EXACT: (16,4), (16,6), (16,8) at q=1, plus (16,4) and (16,6) at
q = 2,3,4,5 and (16,8) at q = 2,3 -- and (32,4) at q=1 IN FULL (24,089,152
folded witnesses, 752,786 orbits, P_max = 473,384,129), which the register
only asked for as an affordable slice.

NOT RUN, with the cost stated rather than silently capped: (32,4) at q >= 2.
R252 measured its joint-syndrome unit as the PAIR-orbit, 11,504,391 of them
at ~0.6-1.3 ms each = 2-4 hours -- outside this run's ~10-minute budget.
Those rows enter the tables as CITED figures from R252 (marked [R252]), never
as recomputations.  (32,6) is not run either: 208,632,483,360 ordered pairs.

Run: python3 experiments/witness_density_decay.py
"""
import itertools
import sys
from math import log, log2, sqrt

import numpy as np

sys.path.insert(0, "/home/user/proxigap")
from experiments.ledger_n32_and_q2 import (                 # noqa: E402
    CensusQ1, WLedger, factor_full, lattice_index, shift_rows)
from experiments.norm_repetition_16 import Cell as NR16Cell  # noqa: E402

# pre-registered thresholds, in one place so they cannot drift
MU_INFORMATIVE = 3.00
MU_WEAK = 1.00
SLOPE_LO, SLOPE_HI = -1.25, -0.75
RATIO_LO, RATIO_HI = 0.5, 2.0
CLIFF_MILD, CLIFF_BIG = 1.0, 10.0


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def note(s):
    print(s, file=sys.stderr)


def grade(mu):
    if mu >= MU_INFORMATIVE:
        return "INFORMATIVE"
    if mu >= MU_WEAK:
        return "WEAK"
    return "UNINFORMATIVE"


# ============================================================
# exact prime machinery: arithmetic-progression sieve
# ============================================================

def base_primes(lim):
    s = np.ones(lim + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]


def ap_primes(hi, n):
    """EXACT: all primes p < hi with p = 1 mod n, ascending."""
    start = 1 + n
    if start >= hi:
        return np.empty(0, dtype=np.int64)
    cnt = (hi - 1 - start) // n + 1
    sieve = np.ones(cnt, dtype=bool)
    for p in base_primes(int(hi ** 0.5) + 1):
        if p * p >= hi:
            break
        if n % p == 0:
            if start % p == 0:
                sieve[:] = False
            continue
        i0 = (-start) % p * pow(n % p, -1, p) % p
        if start + n * i0 == p:
            i0 += p
        sieve[i0::p] = False
    return (start + n * np.nonzero(sieve)[0]).astype(np.int64)


# ============================================================
# the cell: a fixed finite list of nonzero integers
# ============================================================

def d0(q):
    """crystal/block window: the least power of 2 exceeding q."""
    d = 1
    while d <= q:
        d *= 2
    return d


def is_block(bm, D, n):
    step = n // D
    return all(all((bm >> ((x + j * step) % n)) & 1 for j in range(D))
               for x in range(n) if (bm >> x) & 1)


def s_row(A, B, r, n):
    """coordinates of s_r = sum_A zeta^(rx) - sum_B zeta^(rx) on
    1..zeta^(n/2-1), with zeta^(n/2) = -1 folded in."""
    phi = n // 2
    v = [0] * n
    for x in range(n):
        if (A >> x) & 1:
            v[(r * x) % n] += 1
        if (B >> x) & 1:
            v[(r * x) % n] -= 1
    out = [0] * phi
    for k, c in enumerate(v):
        if c:
            if k < phi:
                out[k] += c
            else:
                out[k - phi] -= c
    return out


def _rot(bm, a, n):
    return ((bm << a) | (bm >> (n - a))) & ((1 << n) - 1)


class CellData:
    """the analysable object: exact ledger + orbit bookkeeping.  Fields are
    filled by IdealCell (n=16, any q) or from_wledger (n=32, q=1)."""

    def __init__(self, n, t, q, label):
        self.n, self.t, self.q, self.label = n, t, q, label
        self.unit = "pair-orbit"

    def finish(self, NI, sizes, n_pairs, n_bb):
        """NI = one nonzero integer per orbit (0 = degenerate ideal),
        sizes = orbit masses in the unit named by self.unit."""
        self.NI, self.sizes = NI, sizes
        self.n_pairs, self.n_bb = n_pairs, n_bb
        self.n_orb = len(NI)
        self.mass = int(sum(sizes))
        self.distinct = sorted({int(v) for v in NI if v})
        self.fact_of = {v: factor_full(v) for v in self.distinct}
        led = {}
        for v, sz in zip(NI, sizes):
            if not v:
                continue
            for l, e in self.fact_of[int(v)].items():
                ent = led.setdefault(l, [0, 0, 0])
                ent[0] += 1
                ent[1] += int(sz)
                ent[2] += int(sz) * e
        self.ledger = led
        self.adm = sorted(l for l in led if l % self.n == 1)
        self.P_max = self.adm[-1] if self.adm else None
        self.n_deg = sum(1 for v in NI if not v)
        wo = wm = 0
        for v, sz in zip(NI, sizes):
            if v and any(l % self.n == 1 for l in self.fact_of[int(v)]):
                wo += 1
                wm += int(sz)
        self.wit_orb, self.wit_mass = wo, wm
        self.V = np.array(self.distinct, dtype=np.int64)
        # suffix sum of 1/v, for the bracket eps(p) <= S(p)
        self.Ssuf = np.concatenate([
            np.cumsum((1.0 / self.V.astype(np.float64))[::-1])[::-1], [0.0]])
        return self

    # ---- the null model, evaluated on an array of admissible primes ----
    def lam(self, ps):
        K = len(self.V) - np.searchsorted(self.V, ps, side="left")
        return K / ps.astype(np.float64)

    def lam_bracket(self, ps):
        return self.Ssuf[np.searchsorted(self.V, ps, side="left")]

    def p_null(self, ps):
        return 1.0 - np.exp(-self.lam(ps))

    def lam_conj(self, ps):
        """the SECONDARY reference model: d = phi(n) primes above p, each
        dividing with probability 1/p."""
        K = len(self.V) - np.searchsorted(self.V, ps, side="left")
        x = ps.astype(np.float64)
        return K * (-np.expm1((self.n // 2) * np.log1p(-1.0 / x)))

    def p_conj(self, ps):
        return 1.0 - np.exp(-self.lam_conj(ps))


class IdealCell(CellData):
    """(n, t, q) syndrome-ideal ledger by full enumeration; exact."""

    def __init__(self, n, t, q):
        CellData.__init__(self, n, t, q, f"({n},{t}) q={q}")
        phi, D = n // 2, d0(q)
        subs = [sum(1 << i for i in c)
                for c in itertools.combinations(range(n), t)]
        blk = {b: is_block(b, D, n) for b in subs}
        seen, reps, sizes = set(), [], []
        n_pairs = n_bb = 0
        for A in subs:
            compl = [i for i in range(n) if not (A >> i) & 1]
            for Bc in itertools.combinations(compl, t):
                B = sum(1 << i for i in Bc)
                n_pairs += 1
                if blk[A] and blk[B]:
                    n_bb += 1
                    continue
                if (A, B) in seen:
                    continue
                imgs = set()
                for a in range(n):
                    rA, rB = _rot(A, a, n), _rot(B, a, n)
                    imgs.add((rA, rB))
                    imgs.add((rB, rA))
                seen.update(imgs)
                reps.append(min(imgs))
                sizes.append(len(imgs))
        NI = []
        for (rA, rB) in reps:
            rows = []
            for r in range(1, q + 1):
                rows += shift_rows(s_row(rA, rB, r, n), phi)
            rk, det = lattice_index(rows, phi)
            NI.append(det if rk == phi else 0)
        self.D = D
        self.finish(NI, sizes, n_pairs, n_bb)


def from_wledger(w, n, t):
    """(32,4) q=1: the folded-witness ledger, unit = w-orbit, mass = pairs."""
    cd = CellData(n, t, 1, f"({n},{t}) q=1")
    cd.unit = "w-orbit"
    cd.NI = [int(v) for v in w.orb_norm]
    cd.sizes = [int(v) for v in w.orb_mass]
    cd.n_pairs, cd.n_bb = w.n_pairs, w.n_bb
    cd.n_orb = len(cd.NI)
    cd.mass = int(sum(cd.sizes))
    cd.distinct = [int(v) for v in w.distinct_norms]
    cd.fact_of = {int(k): v for k, v in w.fact_of.items()}
    cd.ledger = w.ledger
    cd.adm = list(w.adm)
    cd.P_max = w.P_max
    cd.n_deg = 0
    admset = {l for l in cd.ledger if l % n == 1}
    wo = wm = 0
    for v, sz in zip(cd.NI, cd.sizes):
        if any(l in admset for l in cd.fact_of[v]):
            wo += 1
            wm += sz
    cd.wit_orb, cd.wit_mass = wo, wm
    cd.V = np.array(cd.distinct, dtype=np.int64)
    cd.Ssuf = np.concatenate([
        np.cumsum((1.0 / cd.V.astype(np.float64))[::-1])[::-1], [0.0]])
    return cd


# ============================================================
# analysis
# ============================================================

def dyadic_rows(cd, primes, admset_arr):
    """exact per-window measurement + null prediction."""
    rows = []
    k = int(log2(cd.n)) if cd.n > 2 else 1
    while 2 ** k <= 4 * (cd.P_max or cd.n):
        lo, hi = 2 ** k, 2 ** (k + 1)
        i0 = int(np.searchsorted(primes, lo))
        i1 = int(np.searchsorted(primes, hi))
        sel = primes[i0:i1]
        A = len(sel)
        if A:
            j = np.searchsorted(admset_arr, sel)
            j = np.minimum(j, len(admset_arr) - 1) if len(admset_arr) else j
            w = (int((admset_arr[j] == sel).sum())
                 if len(admset_arr) else 0)
            pn = cd.p_null(sel)
            mu = float(pn.sum())
            var = float((pn * (1.0 - pn)).sum())
            br = float(cd.lam_bracket(sel).max())
            muc = float(cd.p_conj(sel).sum())
        else:
            w, mu, var, br, muc = 0, 0.0, 0.0, 0.0, 0.0
        rows.append((k, lo, hi, A, w, mu, var, br, muc))
        k += 1
    return rows


def ztag(w, mu, var):
    if var <= 0.0:
        if abs(w - mu) < 1e-9:
            return "  --  ", "OK"
        return "  --  ", ("HIGH" if w > mu else "LOW")
    z = (w - mu) / sqrt(var)
    return f"{z:+6.2f}", ("OK" if abs(z) <= 2.0
                          else ("HIGH" if z > 0 else "LOW"))


def _fit(pairs):
    if len(pairs) < 3:
        return None
    xs = [a for a, b in pairs]
    ys = [b for a, b in pairs]
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    den = sum((x - mx) ** 2 for x in xs)
    if den == 0:
        return None
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den


def fit_slope(rows):
    """least-squares log-log slope over the LINEAR REGIME, as pre-registered:
    windows with 0 < measured d < 0.5 and null mu > 0."""
    pr = [(log(1.5 * lo), log(w / A))
          for (k, lo, hi, A, w, mu, var, br, muc) in rows
          if A and mu > 0 and 0.0 < w / A < 0.5]
    return _fit(pr), len(pr)


def fit_slope_null(rows):
    pr = [(log(1.5 * lo), log(mu / A))
          for (k, lo, hi, A, w, mu, var, br, muc) in rows
          if A and mu > 0 and 0.0 < mu / A < 0.5]
    return _fit(pr)


def linear_regime_ratio(rows):
    sw = smu = smc = 0.0
    for (k, lo, hi, A, w, mu, var, br, muc) in rows:
        if A == 0 or mu <= 0:
            continue
        if 0.0 < w / A < 0.5:
            sw += w
            smu += mu
            smc += muc
    return (sw, smu, smc, (sw / smu) if smu > 0 else None)


def shape_verdict(b, R):
    if R is None:
        return "NO VERDICT (no linear regime)"
    if b is None:
        return (("S2 FASTER" if R < RATIO_LO else
                 ("S3 SLOWER" if R > RATIO_HI else "S1 CONFIRMED"))
                + " (ratio only; no slope fit)")
    s2 = (b < SLOPE_LO) or (R < RATIO_LO)
    s3 = (b > SLOPE_HI) or (R > RATIO_HI)
    if s2 and s3:
        return (("S2 FASTER" if R < RATIO_LO else
                 ("S3 SLOWER" if R > RATIO_HI else "S1 CONFIRMED"))
                + " (SPLIT; graded by ratio)")
    if s2:
        return "S2 FASTER THAN NULL"
    if s3:
        return "S3 SLOWER THAN NULL"
    return "S1 NULL CONFIRMED"


def mertens_cliff(cd, floor_p):
    """HEURISTIC: X = sum_{p > floor_p} lambda_S(p) = sum_v sum_{floor_p < p
    <= v, p = 1 mod n} 1/p, evaluated by Mertens in the progression (density
    1/phi(n)).  The conjugate reference is d times this, and d cancels the
    1/phi(n), giving sum_v log(log v / log floor_p)."""
    phi = cd.n // 2
    lp = log(floor_p)
    return sum(log(log(v) / lp) / phi
               for v in cd.distinct if v > floor_p)


def exact_cliff(cd, floor_p):
    """exact enumeration of sum_{floor_p < p <= max(V)} P_null(p) and of the
    conjugate reference; only used where max(V) is small enough to sieve."""
    vmax = int(cd.V[-1])
    ps = ap_primes(vmax + 1, cd.n)
    ps = ps[ps > floor_p]
    if not len(ps):
        return 0.0, 0.0, 0
    return float(cd.p_null(ps).sum()), float(cd.p_conj(ps).sum()), len(ps)


# ============================================================
# main
# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())

    # ---------------------------------------------------------------- GATE
    rule("0. GATE -- every banked number this register stands on, "
         "reproduced first")
    note("gate: n=16 cells")
    g16 = {t: IdealCell(16, t, 1) for t in (4, 6, 8)}
    ok = True
    for t, pm_exp, no_exp, dn_exp in ((4, 15761, 28175, 283),
                                      (6, 104593, 52591, 684),
                                      (8, 577, 408, 23)):
        c = g16[t]
        good = (c.P_max == pm_exp and c.n_orb == no_exp
                and len(c.distinct) == dn_exp)
        ok &= good
        print(f"  (16,{t}) q=1: orbits {c.n_orb:>6,} [{no_exp:,}]; "
              f"distinct values {len(c.distinct):>3} [{dn_exp}]; "
              f"P_max {c.P_max:>6,} [{pm_exp:,}]  "
              f"{'MATCH' if good else 'MISMATCH'}")
    print("  ([...] = banked in norm_repetition_16 / R247)")

    # independent q=1 cross-check against the other banked implementation
    for t in (4, 6, 8):
        c2 = NR16Cell(t)
        same = (sorted(c2.ledger) == sorted(g16[t].ledger)
                and all(c2.ledger[l][1] == g16[t].ledger[l][1]
                        for l in c2.ledger))
        ok &= same
        print(f"  (16,{t}) q=1 ledger vs norm_repetition_16.Cell "
              f"(Bareiss determinant vs lattice index): "
              f"{'IDENTICAL' if same else 'DIFFERS'}")

    # the equivalence (E) measured prime by prime against a direct census
    print()
    print("  THE EQUIVALENCE (E) -- N(p) > 0 <=> p is an admissible ledger "
          "prime -- MEASURED,")
    print("  not assumed, at every admissible p below 5,000 for (16,4) and "
          "(16,8):")
    for t in (4, 8):
        cen = CensusQ1(16, t)
        admset = set(g16[t].adm)
        ps = [int(p) for p in ap_primes(5000, 16)]
        bad = [p for p in ps if (cen.N(p) > 0) != (p in admset)]
        ok &= not bad
        print(f"    (16,{t}): {len(ps)} admissible primes tested, "
              f"disagreements {len(bad)}  "
              f"{'(E) HOLDS AT EVERY TESTED PRIME' if not bad else str(bad)}")
    cen4 = CensusQ1(16, 4)
    R246 = {17: 53040, 97: 8912, 449: 1472}
    for p, Nx in R246.items():
        Nc = cen4.N(p)
        ok &= Nc == Nx
        print(f"    R246 census cell (16,4) p={p:>4}: N={Nc:,} "
              f"(banked {Nx:,}) {'MATCH' if Nc == Nx else 'MISMATCH'}")

    # R252's witness-ORBIT densities, the figure the 0.055 was built from
    print()
    print("  R252's WITNESS-ORBIT DENSITIES AT (16,4), q = 1..4, reproduced "
          "exactly:")
    print(f"    {'q':>3} {'orbits':>8} {'witnesses':>10} {'density':>10} "
          f"{'banked (R252)':>15} {'':>7}")
    banked252 = {1: "0.83734", 2: "0.02893", 3: "0.00213", 4: "0.00000"}
    q16 = {}
    for q in (1, 2, 3, 4):
        c = g16[4] if q == 1 else IdealCell(16, 4, q)
        q16[q] = c
        d = c.wit_orb / c.n_orb
        good = f"{d:.5f}" == banked252[q]
        ok &= good
        print(f"    {q:>3} {c.n_orb:>8,} {c.wit_orb:>10,} {d:>10.5f} "
              f"{banked252[q]:>15} {'MATCH' if good else 'MISMATCH':>7}")
    print("  [R252 .1 item b2: 0.83734, 0.02893, 0.00213, 0.00000 -- decay "
          "/29 then /14, then a CLIFF]")

    note("gate: (32,4) full ledger (~3 min)")
    w32 = WLedger(32, 4)
    c32 = from_wledger(w32, 32, 4)
    good = (c32.P_max == 473384129 and w32.M == 24089152
            and c32.n_orb == 752786)
    ok &= good
    print()
    print(f"  (32,4) q=1 FULL: folded witnesses {w32.M:,} (banked "
          f"24,089,152); w-orbits {c32.n_orb:,}")
    print(f"    (banked 752,786); distinct ledger values "
          f"{len(c32.distinct):,}; P_max {c32.P_max:,}")
    print(f"    (banked 473,384,129)  {'MATCH' if good else 'MISMATCH'}   "
          f"[R249 mission 1]")
    cen32 = CensusQ1(32, 4)
    admset32 = set(c32.adm)
    probe = [c32.adm[0], c32.adm[len(c32.adm) // 2], c32.P_max]
    nl = next(int(p) for p in ap_primes(10 ** 7, 32) if int(p) not in admset32)
    beyond = int(ap_primes(c32.P_max + 100000, 32)[-1])
    while beyond <= c32.P_max:
        beyond += 32
    for p in sorted(set(probe + [nl, beyond])):
        Nc = cen32.N(p)
        inl = p in admset32
        agree = (Nc > 0) == inl
        ok &= agree
        print(f"    (E) at p={p:>12,}: census N={Nc:>10,}  "
              f"in admissible ledger: {str(inl):>5}  "
              f"{'AGREE' if agree else 'DISAGREE'}"
              f"{'   [> P_max: must be 0]' if p > c32.P_max else ''}")
    del w32
    print()
    print(f"  GATE: {'PASSED' if ok else 'FAILED'}")
    if not ok:
        raise SystemExit("GATE FAILED -- instrument not trusted, stopping")

    # ------------------------------------------------------------- 1. cells
    rule("1. THE CELLS -- what is measured, and in what unit")
    note("building the q-sweep cells")
    cells = []
    for t in (4, 6, 8):
        for q in (1, 2, 3, 4, 5):
            if t == 8 and q > 3:
                continue
            if t == 4 and q == 1:
                c = g16[4]
            elif t in (6, 8) and q == 1:
                c = g16[t]
            elif t == 4 and q in q16:
                c = q16[q]
            else:
                c = IdealCell(16, t, q)
            cells.append(c)
    cells.append(c32)
    print(f"  {'cell':>12} {'D':>3} {'unit':>10} {'orbits':>9} "
          f"{'pair mass':>12} {'distinct':>9} {'max value':>17} "
          f"{'ledger l':>9} {'adm':>6} {'P_max':>12}")
    for c in cells:
        D = getattr(c, "D", 2)
        print(f"  {c.label:>12} {D:>3} {c.unit:>10} {c.n_orb:>9,} "
              f"{c.mass:>12,} {len(c.distinct):>9,} "
              f"{(max(c.distinct) if c.distinct else 0):>17,} "
              f"{len(c.ledger):>9,} {len(c.adm):>6,} "
              f"{(f'{c.P_max:,}' if c.P_max else 'DEAD'):>12}")
    print()
    print("  'unit' names what one row of the ledger is.  At n=16 it is the")
    print("  PAIR-ORBIT under <translation> x <swap> (order 2n), exactly")
    print("  R252's unit -- which is why its densities reproduce to five")
    print("  decimals at the gate.  At n=32 the affordable unit is the")
    print("  FOLDED-WITNESS ORBIT (24,089,152 w-classes in 752,786 orbits,")
    print("  carrying 736,281,000 ordered pairs as mass): the ledger VALUE is")
    print("  identical, the row multiplicity is not, so n=32 orbit densities")
    print("  are reported BOTH unweighted and pair-mass-weighted below.")
    print("  DEAD = the ledger has no admissible prime at all (R251's third")
    print("  trichotomy case: support only at non-admissible primes).")

    # ------------------------------------- 2. the witness-prime decay curve
    rule("2. THE WITNESS-PRIME DECAY CURVE -- exact per dyadic window, "
         "against the null")
    print("  d_meas = (witness primes)/(admissible primes), both EXACT.")
    print("  mu     = null-expected witness primes in the window "
          "(size-matched random integer).")
    print("  muC    = the SECONDARY split-prime conjugate reference "
          "(~ d = phi(n) times mu).")
    print("  eps    = the null's own truncation bracket sum_{v>=p} 1/v: "
          "lambda(p) lies in")
    print("           [K(p)/p - eps, K(p)/p].  Its per-cell maximum is "
          "printed in each header.")
    print("  z      = (w - mu)/sigma, sigma^2 = sum P_null(1-P_null); "
          "CONSISTENCY tag |z| <= 2 -- measured")
    print("           against THE NULL, which is the registered one.")
    all_rows = {}
    for c in cells:
        if not c.P_max:
            continue
        n = c.n
        hi = 1 << (int(log2(4 * c.P_max)) + 1)
        primes = ap_primes(hi, n)
        admarr = np.array(c.adm, dtype=np.int64)
        rows = dyadic_rows(c, primes, admarr)
        all_rows[c.label] = (rows, primes, admarr)
        print()
        epsmax = max((r[7] for r in rows if r[3]), default=0.0)
        print(f"  {c.label}   [P_max = {c.P_max:,}; K = "
              f"{len(c.distinct):,} distinct ledger values, "
              f"max {max(c.distinct):,};")
        print(f"   the null's truncation bracket eps is at most "
              f"{epsmax:.2e} over every window of this cell]")
        print(f"  {'window':>16} {'adm p':>9} {'wit':>7} {'d_meas':>10} "
              f"{'d_null':>10} {'mu':>9} {'muC':>9} {'z':>7} "
              f"{'CONSIST':>8}")
        for (k, lo, hi2, A, w, mu, var, br, muc) in rows:
            if A == 0:
                continue
            zs, tag = ztag(w, mu, var)
            mark = ""
            if lo <= c.P_max < hi2:
                mark = "  <- P_max"
            elif lo > c.P_max:
                mark = "  (>P_max: 0 by thm)"
            print(f"  [2^{k:<2},2^{k + 1:<2})".rjust(16)
                  + f" {A:>9,} {w:>7,} {w / A:>10.6f} {mu / A:>10.6f} "
                  f"{mu:>9.3f} {muc:>9.3f} {zs:>7} "
                  f"{tag:>8}{mark}")

    # ------------------------------------------------- 3. shape verdicts
    rule("3. THE MEASURED SHAPE, GRADED BY THE PRE-REGISTERED RULE (i)")
    print(f"  linear regime = windows with 0 < d_meas < 0.5 and mu > 0;")
    print(f"  S1 if slope in [{SLOPE_LO}, {SLOPE_HI}] AND ratio in "
          f"[{RATIO_LO}, {RATIO_HI}]; else S2 (faster) / S3 (slower).")
    print()
    print(f"  {'cell':>12} {'#win':>5} {'slope b':>9} {'null b':>9} "
          f"{'sum w':>8} {'sum mu':>10} {'R=w/mu':>9} {'R/d':>7}   VERDICT")
    verdicts = {}
    pooled_w = pooled_mu = 0.0
    for c in cells:
        if c.label not in all_rows:
            continue
        rows = all_rows[c.label][0]
        b, nw = fit_slope(rows)
        bn = fit_slope_null(rows)
        sw, smu, smc, R = linear_regime_ratio(rows)
        pooled_w += sw
        pooled_mu += smu
        v = shape_verdict(b, R)
        Rd = (sw / smc) if smc > 0 else None
        verdicts[c.label] = (b, R, Rd, v)
        print(f"  {c.label:>12} {nw:>5} "
              f"{(f'{b:+.3f}' if b is not None else '   --   '):>9} "
              f"{(f'{bn:+.3f}' if bn is not None else '   --   '):>9} "
              f"{sw:>8.0f} {smu:>10.2f} "
              f"{(f'{R:.3f}' if R else '   --   '):>9} "
              f"{(f'{Rd:.3f}' if Rd else '  --  '):>7}   {v}")
    Rp = pooled_w / pooled_mu if pooled_mu else None
    print()
    print(f"  POOLED over all cells: sum w = {pooled_w:.0f}, sum mu = "
          f"{pooled_mu:.2f}, R = {Rp:.3f}"
          if Rp else "  POOLED: no linear regime")
    print(f"  POOLED VERDICT (ratio arm of the pre-registered rule): "
          + ("S1 NULL CONFIRMED" if Rp and RATIO_LO <= Rp <= RATIO_HI
             else ("S2 FASTER THAN NULL" if Rp and Rp < RATIO_LO
                   else "S3 SLOWER THAN NULL")))
    print()
    print("  READ THE DECOMPOSITION, NOT JUST THE VERDICT.  R is the excess")
    print("  over THE NULL; R/d divides out the field degree d = phi(n) --")
    print("  i.e. it is the excess over the SECONDARY conjugate reference.")
    print("  If R/d sits near 1 the whole excess IS the split degree and the")
    print("  null was low by exactly the number of primes above p; if R/d is")
    print("  itself far from 1 there is structure neither model contains.")
    print()
    byq = {}
    for c in cells:
        if c.label in verdicts and verdicts[c.label][2]:
            byq.setdefault(c.q, []).append((c.label, verdicts[c.label][2]))
    print("  R/d grouped by q (cells with a linear regime):")
    for q in sorted(byq):
        vals = [v for _, v in byq[q]]
        print(f"    q={q}: " + ", ".join(f"{l} {v:.3f}" for l, v in byq[q])
              + f"   [range {min(vals):.3f}-{max(vals):.3f}]")

    # ----------------------------------------------------------- 4. cliff
    rule("4. THE CLIFF -- how much earlier than SIZE does the ledger stop?")
    print("  X = sum over admissible p > P_max of P_null(p): the witness")
    print("  primes a size-matched random ledger of the same values would")
    print("  still have produced above the true cutoff.  Measured density")
    print("  there is 0 BY THEOREM (R247), so X is the whole story.")
    print(f"  Pre-registered: X < {CLIFF_MILD} dies of size; "
          f"{CLIFF_MILD} <= X < {CLIFF_BIG} mild; X >= {CLIFF_BIG} EARLIER "
          f"THAN SIZE EXPLAINS.")
    print()
    print(f"  {'cell':>12} {'P_max':>12} {'max value':>17} "
          f"{'gap(bits)':>10} {'X exact':>9} {'X Mert':>8} {'X_C exact':>10} "
          f"{'#p':>9}   VERDICT")
    for c in cells:
        if not c.P_max:
            continue
        vmax = max(c.distinct)
        Xm = mertens_cliff(c, c.P_max)
        if vmax < 2 ** 33:
            Xe, Xc, npr = exact_cliff(c, c.P_max)
            xes, xcs, nps = f"{Xe:9.3f}", f"{Xc:10.3f}", f"{npr:9,}"
        else:
            Xe, xes, xcs, nps = None, "  (n/a)  ", "   (n/a)  ", "     --  "
        X = Xe if Xe is not None else Xm
        vd = ("dies of size" if X < CLIFF_MILD else
              ("mild" if X < CLIFF_BIG else "EARLIER THAN SIZE EXPLAINS"))
        print(f"  {c.label:>12} {c.P_max:>12,} {vmax:>17,} "
              f"{log2(vmax) - log2(c.P_max):>10.2f} {xes:>9} "
              f"{Xm:>8.3f} {xcs:>10} {nps:>9}   {vd}")
    print()
    print("  'X exact' enumerates EVERY admissible prime in (P_max, max")
    print("  value] and sums P_null; 'X Mert' is the same sum evaluated by")
    print("  Mertens in the progression 1 mod n (HEURISTIC -- the only place")
    print("  a prime count is not enumerated, needed at n=32 where max value")
    print("  is ~2^31 here and the cliff runs far past it).  X_C is the")
    print("  conjugate reference.  Where exact and Mertens are both present")
    print("  they cross-validate the heuristic -- and the cross-validation")
    print("  FAILS, as it must, where P_max = 17: log log 17 is not in the")
    print("  asymptotic regime, so those Mertens entries are the wrong tool")
    print("  and the exact column is the one to read.")
    print()
    print("  DEAD CELLS -- the same X, run over EVERY admissible prime, is")
    print("  'how surprising is this death under the null', graded by the")
    print("  rule (iii) thresholds:")
    print(f"  {'cell':>12} {'orbits':>9} {'distinct':>9} {'max value':>17} "
          f"{'X exact':>9} {'X_C exact':>10} {'#p':>9}   GRADE null/conj")
    any_dead = False
    for c in cells:
        if c.P_max:
            continue
        any_dead = True
        vmax = max(c.distinct) if c.distinct else 0
        Xe, Xc, npr = exact_cliff(c, c.n)
        print(f"  {c.label:>12} {c.n_orb:>9,} {len(c.distinct):>9,} "
              f"{vmax:>17,} {Xe:>9.3f} {Xc:>10.3f} {npr:>9,}   "
              f"{grade(Xe)} / {grade(Xc)}(conj)")
    if not any_dead:
        print("    (none in this run)")
    print("  These are the cells where the ledger has NO admissible prime at")
    print("  all.  The zero is a PROOF (full pass), so X does not decide")
    print("  anything -- it prices how much the null had to be beaten.")

    # --------------------------------------- 5. witness-orbit density (q)
    rule("5. WITNESS-ORBIT DENSITY ACROSS (n, t, q) -- R252's density, "
         "extended")
    print(f"  {'cell':>12} {'orbits':>9} {'witnesses':>10} {'density':>11} "
          f"{'mass density':>13} {'/prev':>8} {'P_max':>12}")
    prev = {}
    for c in cells:
        d = c.wit_orb / c.n_orb
        dm = c.wit_mass / c.mass
        key = (c.n, c.t)
        r = ""
        if key in prev and d > 0 and prev[key] > 0:
            r = f"/{prev[key] / d:.0f}"
        elif key in prev and d == 0:
            r = "CLIFF"
        if d > 0:
            prev[key] = d
        print(f"  {c.label:>12} {c.n_orb:>9,} {c.wit_orb:>10,} {d:>11.5f} "
              f"{dm:>13.5f} {r:>8} "
              f"{(f'{c.P_max:,}' if c.P_max else 'DEAD'):>12}")
    print()
    print("  CITED, NOT RECOMPUTED -- the (32,4) q>=2 rows are R252's sampled")
    print("  figures (the full joint pass is 11,504,391 pair-orbits, 2-4h):")
    print(f"  {'cell':>12} {'witnesses':>10} {'of':>12} {'density':>11} "
          f"{'/prev':>8}   source")
    r32 = [(1, 9749, 9999), (2, 1818, 610000), (3, 10, 610000),
           (4, 0, 610000), (5, 0, 610000)]
    pv = None
    for q, h, tot in r32:
        d = h / tot
        rr = f"/{pv / d:.0f}" if (pv and d) else ("CLIFF?" if pv else "")
        print(f"  {f'(32,4) q={q}':>12} {h:>10,} {tot:>12,} {d:>11.3e} "
              f"{rr:>8}   [R252, sampled]")
        if d:
            pv = d
    print(f"  {'(32,4) q=1':>12} {c32.wit_orb:>10,} {c32.n_orb:>12,} "
          f"{c32.wit_orb / c32.n_orb:>11.3e} {'':>8}   THIS RUN, EXACT "
          f"(full pass)")
    print(f"  {'':>12} {c32.wit_mass:>10,} {c32.mass:>12,} "
          f"{c32.wit_mass / c32.mass:>11.3e} {'':>8}   "
          f"pair-mass weighted (R252's unit)")
    print()
    print("  READING: R252's n=32 q=1 row was 9749/9999 = 0.97500 from a")
    print("  9,999-orbit sample.  The full pass above replaces the sample")
    print("  with the exact number in the comparable (pair-mass) unit.  The")
    print("  q>=2 rows remain sampled and are NOT upgraded here.")

    # -------------------------------------------------- 6. LOOKUP TABLE A
    rule("6. LOOKUP TABLE A -- EMPTY PRIME SCANS.  mu = null-expected "
         "witness primes")
    print("  Read: 'I swept W admissible primes starting at p and found")
    print("  none -- does that mean the ledger is dead there?'  Look up mu,")
    print(f"  apply the pre-registered rule: mu >= {MU_INFORMATIVE:.2f} "
          f"INFORMATIVE, {MU_WEAK:.2f} <= mu < {MU_INFORMATIVE:.2f} WEAK, "
          f"mu < {MU_WEAK:.2f} UNINFORMATIVE.")
    print("  mu_cal = R_cell * mu (the pre-registered (i-b) correction); "
          "the")
    print("  GRADE column is taken on mu_cal, and the raw mu is the bound")
    print("  stated by (i).  'found' is how many witness primes are actually")
    print("  in that window (0 = the window really is empty).")
    for c in cells:
        if c.label not in all_rows:
            continue
        rows, primes, admarr = all_rows[c.label]
        Rc = verdicts[c.label][1] or 1.0
        ks = [k for (k, lo, hi2, A, w, mu, var, br, muc) in rows if A >= 10]
        if not ks:
            continue
        pick = sorted(set([ks[0], ks[len(ks) // 3], ks[2 * len(ks) // 3],
                           ks[-1]]))
        print()
        print(f"  {c.label}   [P_max = {c.P_max:,};  R_cell = {Rc:.3f}]")
        print(f"  {'anchor':<5}{'p':>13} {'W':>8} {'mu (null)':>11} "
              f"{'mu_cal':>11} {'found':>7}   GRADE (on mu_cal)")
        for k in pick:
            anchor = 2 ** k
            i0 = int(np.searchsorted(primes, anchor))
            for W in (10, 100, 1000, 10000):
                sel = primes[i0:i0 + W]
                if len(sel) < W:
                    continue
                mu = float(c.p_null(sel).sum())
                j = np.minimum(np.searchsorted(admarr, sel),
                               len(admarr) - 1)
                found = int((admarr[j] == sel).sum())
                print(f"  2^{k:<2} {anchor:>13,} {W:>8,} {mu:>11.4f} "
                      f"{mu * Rc:>11.4f} {found:>7,}   {grade(mu * Rc)}")

    # -------------------------------------------------- 7. LOOKUP TABLE B
    rule("7. LOOKUP TABLE B -- EMPTY ORBIT DRAWS.  This is the R252 "
         "grading rule, as a lookup")
    print("  Read: 'I drew W orbits from this cell and found no witness.'")
    print("  mu = W * density.  The density used is either MEASURED (a cell")
    print("  computed here) or the CONTINUED-DECAY estimate for a cell not")
    print("  computed -- which is exactly how R252 got its 0.055.")
    Ws = (10_000, 100_000, 610_000, 11_504_391)
    print()
    print(f"  {'cell':>12} {'density':>11} {'src':>5} "
          + "".join(f"{('W=' + f'{W:,}'):>18}" for W in Ws))

    def rowB(label, dens, src):
        s = f"  {label:>12} {dens:>11.3e} {src:>5}"
        for W in Ws:
            mu = dens * W
            s += f"{mu:>11.3e} {grade(mu)[:5]:>5}"
        print(s)
    for c in cells:
        if c.n == 16 and c.wit_orb:
            rowB(c.label, c.wit_orb / c.n_orb, "MEAS")
    rowB("(32,4) q=1", c32.wit_mass / c32.mass, "MEAS")
    for q, h, tot in r32[1:3]:
        rowB(f"(32,4) q={q}", h / tot, "R252")
    d2 = 1818 / 610000
    d3 = 10 / 610000
    d4 = d3 / (d2 / d3)
    d5 = d4 / (d2 / d3)
    rowB("(32,4) q=4", d4, "EST")
    rowB("(32,4) q=5", d5, "EST")
    print("  src: MEAS = measured here by full pass; R252 = R252's sampled")
    print("  figure, cited; EST = continued-decay estimate, not measured.")
    print("  grades: INFOR / WEAK / UNINF per rule (iii).")
    print()
    print(f"  R252's FIGURE RECOVERED: (32,4) q=4, W = 610,000 -> mu = "
          f"{d4 * 610000:.3f} (R252: 0.055)")
    print(f"    grade {grade(d4 * 610000)} -- and R252 called that same "
          f"observation UNINFORMATIVE.")
    print(f"  R252's FULL-PASS WARNING RECOVERED: W = 11,504,391 -> mu = "
          f"{d4 * 11504391:.3f} (R252: 'only 1.0')")
    print(f"    grade {grade(d4 * 11504391)} -- R252 said it 'would settle "
          f"the question ONLY JUST'.")
    print("  The pre-registered thresholds were fixed on the 0.05 line and")
    print("  the one-event line, and they reproduce both of R252's verdicts")
    print("  without having been tuned to them.  That is the calibration.")
    print()
    need3 = MU_INFORMATIVE / d4
    print(f"  WHAT WOULD BE INFORMATIVE at (32,4) q=4: mu >= "
          f"{MU_INFORMATIVE:.2f} needs {need3:,.0f} orbits --")
    print(f"  {need3 / 11504391:.1f}x the ENTIRE population of 11,504,391 "
          f"pair-orbits.  SO AN EMPTY DRAW AT")
    print("  (32,4) q=4 CANNOT REACH 'INFORMATIVE' AT ALL, at any sample")
    print("  size, under the continued-decay density -- the cell is not")
    print("  decidable by absence, only by a WITNESS (which is how q=2 and")
    print("  q=3 were in fact decided, R252 item a2).")

    # ---------------------------------------------- 8. cross-cell anchors
    rule("8. CROSS-CELL COMPARISON -- witness-prime density at fixed p")
    print("  Same p, different cell: the n- and q-dependence the register")
    print("  flagged.  '.' = p is above that cell's P_max (density 0 by")
    print("  theorem); '-' = no admissible prime of that modulus in range.")
    anchors = [(k, 2 ** k) for k in range(4, 30, 3)]
    labs = [c.label for c in cells if c.label in all_rows]
    print()
    short = {c.label: f"{c.n},{c.t}/q{c.q}" for c in cells}
    print(f"  {'window':>14}"
          + "".join(f"{short[l]:>9}" for l in labs))
    for k, a in anchors:
        line = f"  [2^{k},2^{k + 1})".rjust(14)
        for c in cells:
            if c.label not in all_rows:
                continue
            rows = all_rows[c.label][0]
            hit = [r for r in rows if r[0] == k]
            if not hit or hit[0][3] == 0:
                line += f"{'-':>9}"
            elif a > c.P_max:
                line += f"{'.':>9}"
            else:
                (kk, lo, hi2, A, w, mu, var, br, muc) = hit[0]
                line += f"{w / A:>9.5f}"
        print(line)
    print()
    print(f"  {'null d':>14}"
          + "".join(f"{short[l]:>9}" for l in labs))
    for k, a in anchors:
        line = f"  [2^{k},2^{k + 1})".rjust(14)
        for c in cells:
            if c.label not in all_rows:
                continue
            rows = all_rows[c.label][0]
            hit = [r for r in rows if r[0] == k]
            if not hit or hit[0][3] == 0:
                line += f"{'-':>9}"
            else:
                (kk, lo, hi2, A, w, mu, var, br, muc) = hit[0]
                line += f"{mu / A:>9.5f}"
        print(line)
    print()
    print("  READING.  (a) n-DEPENDENCE: at the same p the n=32 cell is far")
    print("  denser than n=16 -- and the null already contains the reason,")
    print("  K = 27,736 distinct ledger values against 283, so the curves")
    print("  are the SAME curve shifted by K, not different laws.  (b)")
    print("  q-DEPENDENCE: raising q collapses the ledger's value set and")
    print("  with it the whole curve; the cells at q >= 3 have no window")
    print("  above their P_max at all.  (c) t-DEPENDENCE at fixed n, q=1:")
    print("  t = 6 sits above t = 4 sits above t = 8 -- the ordering of K.")

    # -------------------------------------------------------- 9. verdicts
    rule("9. VERDICTS -- strictly per the pre-registration, nothing else")
    print("  (i) CURVE SHAPE, per cell (rule (i)):")
    for lab in labs:
        b, R, Rd, v = verdicts[lab]
        print(f"      {lab:>12}: slope "
              f"{(f'{b:+.3f}' if b is not None else '--'):>7}, R "
              f"{(f'{R:.3f}' if R else '--'):>7}, R/d "
              f"{(f'{Rd:.3f}' if Rd else '--'):>6}  ->  {v}")
    print(f"      POOLED: R = {Rp:.3f} -> "
          + ("S1 NULL CONFIRMED" if Rp and RATIO_LO <= Rp <= RATIO_HI
             else ("S2 FASTER THAN NULL" if Rp and Rp < RATIO_LO
                   else "S3 SLOWER THAN NULL")))
    print()
    print("  (ii) CLIFF, per cell: see section 4's VERDICT column.")
    print()
    print("  (iii) THE GRADING RULE IS NOW A LOOKUP.  Sections 6 and 7 are")
    print("  the tables.  A future empty window is graded by reading mu off")
    print("  the table for its cell and window size and applying:")
    print(f"        mu >= {MU_INFORMATIVE:.2f}  INFORMATIVE")
    print(f"        {MU_WEAK:.2f} <= mu < {MU_INFORMATIVE:.2f}  WEAK")
    print(f"        mu <  {MU_WEAK:.2f}  UNINFORMATIVE")
    print("  with the shape verdict of (i) applied as the pre-registered")
    print("  correction: under S2 every grade moves one step toward")
    print("  UNINFORMATIVE; under S3 the table is a lower bound; under S1")
    print("  the table stands as printed.  Table A already carries the")
    print("  quantitative form of that correction as the mu_cal column")
    print("  (rule (i-b)), and its GRADE column is taken on mu_cal.")
    print("  Table B needs no correction: its densities are MEASURED, not")
    print("  predicted -- the null enters only where a cell was not run.")
    print()
    print("  FENCES, restated at the end as at the start: this is a")
    print("  MEASUREMENT of the ledger's own arithmetic.  It is prize-lane")
    print("  and it moves nothing -- BIT-GAIN is untouched, no claim row is")
    print("  asserted, no gate is attached to the cliff finding, and the")
    print("  q>=2 rows at n=32 remain SAMPLED figures cited from R252 rather")
    print("  than results of this run.")


if __name__ == "__main__":
    main()
