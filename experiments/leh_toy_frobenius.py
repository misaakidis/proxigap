#!/usr/bin/env python3
"""THE LEH TOY TEST -- E1's falsifiable pilot, specced in R282 (b7ee544),
executed: the Frobenius / residue-degree distribution of the ACTUAL odd
prime factors of the banked ledger norms, against the CONDITIONED
Chebotarev null.

THE SPEC, quoted from R282 item d (the toy falsification, specced not
commissioned there):

    "measure the residue-degree/congruence-class distribution of the
    actual odd prime factors of the enumerated ledgers at n = 16, 32
    (per-orbit weighting, both q = 1 and the banked q = 2 rows);
    NULL = Chebotarev density RESTRICTED to the forced-support-
    admissible classes (order 2^k with p^{2^k} <= the cell budget) --
    the R279 conditioning IS the constraint and MUST be in the null;
    pre-register uniform-vs-biased two-sided; section C's f-table
    above is the pilot shape."

THE FORCED CONSTRAINTS THAT GO IN THE NULL (all theorem-level; R279's
rule -- a null without them prices the theorem, not the hypothesis):

  T1 (multiplicity; R282 item b, general q): for every odd prime p
     dividing a ledger norm N(I), v_p(N(I)) is a multiple of
     f = ord_n(p) -- the extension is abelian, all primes above p have
     residue degree f.
  T2 (the +-1 tower; R282's REPAIRED congruence, the only citable
     form): f = ord_n(p) = 2^k with k >= 1  <=>  p = +-1 mod 2^{v-k}
     (k = 0 is p = 1 mod 2^v exactly).  For 2-power n the residue
     degree is a FUNCTION OF THE CLASS a = p mod n, so T2 is carried
     by classifying per class.
  T3 (the budget cap): p^f | N(I) forces p^f <= N(I).  At q = 1,
     x_1 != 0, R281's theorem gives N(I) <= (4t)^{phi/2}: the cap is
     cap(a) = floor(B^{1/f(a)}), B = (4t)^{phi/2}.  AT q >= 2 NO
     BANKED BUDGET EXISTS (R281's own escape rows; the fence travels),
     so the cap used is the cell's MEASURED max ledger value --
     labelled MEASURED-cap in every q >= 2 table, never called a
     theorem.

THE CONDITIONED NULL (NULL-A, primary).  Under E1's toy reading the
ledger's factors are "Chebotarev-fair among the primes the theorems
allow": each prime of the forced-admissible pool
  POOL(cell) = {(a, p): a odd class mod n, p prime = a mod n,
                p <= cap(a)}
is equally likely, so the null class distribution is proportional to
the EXACT pool count per class (every count an exact sieve, no
estimates).  The UNCONDITIONED Chebotarev column (uniform over all
phi(n) classes) is printed beside it as the contrast R282 demands
retiring: it prices T2/T3, not the hypothesis.  NULL-B (uniform over
the allowed classes, ignoring pool sizes) is carried as a sensitivity
column only.

================================================================================
PRE-REGISTRATION -- frozen before any distribution below was computed
================================================================================

DISCLOSURE (the standing practice): R282's section-C pilot f-table
{1: 1,087,219, 2: 107,397, 4: 32,326} was already banked and read
before this header; the per-cell, per-class conditioned comparisons
below had not been computed.  No sampling here at all -- every cell in
this file is EXHAUSTIVE, so the numbers are population quantities, not
draws; the bands below are therefore DESCRIPTIVE discrepancy bands,
fixed in advance, not significance tests, and the header says so
rather than manufacturing a p-value without a sampling model.

THE TWO TESTS, and the registered readings:

  TEST W (WITHIN-f uniformity -- "Chebotarev-consistent WITHIN the
    conditioned classes", the commission's own phrase, and the sharp
    one: classes sharing f share the same cap, so the T3 confound
    cancels).  For every cell and every residue degree f whose class
    group has >= 2 classes and >= 50 observed incidences: compare the
    observed class shares within f to the pool-proportional shares;
    record D = max |log10(observed share / null share)| over classes
    with pool share >= 5% of the f-group.
  TEST A (ACROSS-f): observed f-distribution vs NULL-A's f-shares,
    same D metric over f-values with null share >= 1%.  CONFOUND,
    STATED IN ADVANCE: incidence weighting folds in the ~f/p
    divisibility rate and the ledger's actual reach stops at P_max
    BELOW the budget cap (the measured cliff gap), neither of which
    the pool null models -- so TEST A is reported as the spec's pilot
    shape WITH this caveat, and the registered verdict is TEST W's.

  (i)  CHEBOTAREV-CONSISTENT: every eligible (cell, f) in TEST W has
       D <= 0.50 (all within-class ratios inside a factor ~3)
       ==>  E1's toy HOLDS, banked as the hypothesis's first measured
       leg.  STILL ZERO BITS TOWARD harith -- THE COUNTING LAW
       GOVERNS: a toy-scale distributional consistency at n <= 32,
       q <= 4 supplies no constraint, bound or computation on harith;
       E2 remains harith-in-costume and F3's technology gap travels
       with any LEH citation (R282's fence, kept verbatim).
  (ii) BIASED: some eligible (cell, f) has D >= 1.00 (a class off by
       10x or more)  ==>  the ledger's Frobenius classes carry
       structure the hypothesis forbids -- equally banked, and it
       KILLS LEH's E1 AT TOY SCALE, the more informative outcome.
  Between the bands (0.50 < max D < 1.00): MIXED, reported as
  measured, neither reading banks.

WEIGHTINGS (fixed): primary = PER-ORBIT INCIDENCE (each (orbit,
distinct odd prime factor) pair counts once -- the spec's "per-orbit
weighting"); secondary = SUPPORT (each distinct ledger prime once) and
IDEAL-VALUATION (sum of v_p/f over orbits, integral by T1) -- printed,
no verdict reads them.

NOTE ADDED IN CORRECTION -- logged in the header, before any verdict is
recorded, and the registered null is NOT swapped (the R269-item-f
discipline the corpus banked as a method instance: a null may be
CORRECTED but never SWAPPED after data, and the rejected model rides as
a reference column so the excess can be DECOMPOSED).  RUNNING THE
REGISTERED TEST EXPOSED TWO DEFECTS IN MY OWN NULL CONSTRUCTION, BOTH
OF THEM R279-RULE VIOLATIONS -- the very rule this commission invoked:

  DEFECT 1 -- NULL-A OMITS A FORCED CONSTRAINT.  R282's spec says
  "Chebotarev density RESTRICTED to the forced-support-admissible
  classes", and I read "restricted" as UNIFORM OVER THE ADMITTED POOL.
  But admission is not the only forced fact: p divides N(I) only if one
  of the phi/f primes above p divides the ideal, and each has residue
  field of size p^f, so THE DIVISIBILITY RATE (phi/f)*p^{-f} IS FORCED
  BY THE SAME ABELIAN-SPLITTING THEOREM THAT GIVES T1 AND T2.  A
  pool-uniform null therefore prices that theorem, not E1.  The size of
  the error is not subtle: at (16,4) q=1 the f=4 classes {3,5,11,13}
  each hold exactly one admitted prime, so NULL-A predicts 1:1:1:1,
  while the forced rate predicts 347.8 : 45.1 : 1.9 : 1.0 -- a 350-fold
  spread that NULL-A calls uniform.

  DEFECT 2 -- INCIDENCE IS NOT AN INDEPENDENT UNIT.  One prime dividing
  m orbits' norms contributes m "observations" that are the SAME
  arithmetic event; R246 measured exactly this as 15-35x super-Poisson
  block structure.  The independent unit for "which Frobenius classes
  appear" is the SUPPORT -- the distinct prime.

  THE REPAIR, CARRIED AS A REFERENCE COLUMN AND NOT AS A SWAP:
    NULL-C (size-aware, conditioned): incidence weight for prime p is
      K_orb * (phi/f) * p^{-f}; support weight is
      1 - (1 - (phi/f) p^{-f})^{K_distinct}.  Same admitted pool, plus
      the forced rate.
    TEST W-C: TEST W's within-f comparison run on the SUPPORT unit
      against NULL-C, with eligibility gated by THE PROGRAM'S OWN
      STANDING ABSENCE RULE (R269 item d, banked): a class counts as
      testable only when its null expectation mu >= 3.00, since below
      that an absence is UNINFORMATIVE by that rule and cannot
      evidence bias in either direction.
  BOTH are reported.  THE REGISTERED VERDICT IS STILL TEST W's, taken
  against NULL-A exactly as frozen; TEST W-C is the diagnosis, and
  section 6 states which is which rather than letting the label travel
  alone.

COVERAGE.  n = 16: every alive cell, EXHAUSTIVE -- q = 1 at t = 2..8
and every alive q >= 2 cell ((16,3) q2; (16,4) q2,q3; (16,5) q2,q3;
(16,6) q2,q3,q4; (16,7) q2; (16,8) q2).  n = 32: q = 1 at t = 2, 3, 4
(exact: pair-orbits, w-classes, w-orbits -- units stated per cell).
(32,4) q = 2 is NOT recomputed (the 2-4h pass; its full factor lists
were never banked); (32,4) q = 3's complete admissible ledger
{97, 193, 257} IS banked (R275) and is quoted descriptively -- all
three lie in class 1 mod 32.  No sampling anywhere; nothing silently
capped.

EXACTNESS AND DETERMINISM.  All ledgers and factorizations reuse the
banked exact machinery (IdealCell / WLedger / wclass_cell: HNF lattice
indices, CRT-validated norms, deterministic Miller-Rabin + Pollard
rho); every pool count is an exact sieve count.  The repaired lemma
(T1 + T2) and the q=1 budget (T3) are RE-ASSERTED on every factor of
every cell here -- one violation stops the run.  No randomness, no
wall-clock, no date in the output; progress to stderr; two runs are
byte-identical.

Run: python3 experiments/leh_toy_frobenius.py
"""
import sys
from math import log2

import numpy as np

sys.path.insert(0, "/home/user/proxigap")
from experiments.ledger_n32_and_q2 import WLedger            # noqa: E402
from experiments.witness_density_decay import (              # noqa: E402
    IdealCell, from_wledger)
from experiments.cliff_gap_atlas import wclass_cell          # noqa: E402

D_CONSISTENT = 0.50
D_BIASED = 1.00
MU_INFORMATIVE = 3.00   # R269 item d's banked absence threshold
MIN_OBS_W = 50
MIN_POOL_SHARE_W = 0.05
MIN_NULL_SHARE_A = 0.01


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def note(s):
    print(s, file=sys.stderr)


def ordn(a, n):
    d, x = 1, a % n
    while x != 1:
        x = (x * a) % n
        d += 1
    return d


def iroot(B, f):
    """exact integer floor of B^(1/f)."""
    if f == 1:
        return B
    r = int(round(B ** (1.0 / f)))
    while r ** f > B:
        r -= 1
    while (r + 1) ** f <= B:
        r += 1
    return r


# ============================================================
# exact prime pools
# ============================================================

def primes_upto(lim):
    s = np.ones(lim + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0].astype(np.int64)


def count_class_1modn(hi, n):
    """EXACT #{p prime <= hi : p = 1 mod n} by arithmetic-progression
    sieve (class 1 only; used for the large n=32 f=1 caps)."""
    start = 1 + n
    if start > hi:
        return 0
    cnt = (hi - start) // n + 1
    sieve = np.ones(cnt, dtype=bool)
    for p in primes_upto(int(hi ** 0.5) + 1):
        p = int(p)
        if n % p == 0:
            if start % p == 0:
                sieve[:] = False
            continue
        i0 = (-start) % p * pow(n % p, -1, p) % p
        if start + n * i0 == p:
            i0 += p
        sieve[i0::p] = False
    return int(sieve.sum())


class Pool:
    """exact per-class prime counts pi(X; n, a) for X <= small_lim via a
    stored table, plus the AP sieve for larger class-1 caps."""

    def __init__(self, small_lim=1 << 23):
        note("sieving the prime pool table")
        self.small_lim = small_lim
        pr = primes_upto(small_lim)
        self.pr = pr[pr % 2 == 1]        # odd primes only (2 ramifies)

    def iter_class(self, n, a, cap):
        """exact list of odd primes = a mod n up to cap (f >= 2 caps only,
        all inside the sieve table -- asserted)."""
        assert cap <= self.small_lim, (n, a, cap)
        sel = self.pr[self.pr <= cap]
        return [int(x) for x in sel[sel % n == a]]

    def count(self, n, a, cap):
        if cap < 3:
            return 0
        if cap <= self.small_lim:
            sel = self.pr[self.pr <= cap]
            return int((sel % n == a).sum())
        assert a == 1, "large caps only ever needed for the f=1 class"
        return count_class_1modn(int(cap), n)


# ============================================================
# per-cell measurement
# ============================================================

def measure(cell, pool, budget, budget_kind):
    """observed class distributions + conditioned null for one cell.
    Re-asserts T1 (multiplicity), T2 (+-1 tower congruence via the
    class-f correspondence) and the cap (T3 / measured) on EVERY odd
    factor.  Returns the per-class record."""
    n = cell.n
    v = n.bit_length() - 1
    classes = [a for a in range(1, n, 2)]
    fmap = {a: ordn(a, n) for a in classes}
    # T2 as a statement about classes: f = 2^k <=> a = +-1 mod 2^{v-k}
    for a in classes:
        f = fmap[a]
        k = f.bit_length() - 1
        if k == 0:
            assert a % n == 1
        else:
            mod = 2 ** (v - k)
            assert a % mod in (1, mod - 1), (n, a, f)
    # orbit counts per distinct value
    val_orbits = {}
    for vv in cell.NI:
        if vv:
            val_orbits[int(vv)] = val_orbits.get(int(vv), 0) + 1
    inc = {a: 0 for a in classes}
    sup = {a: 0 for a in classes}
    ival = {a: 0 for a in classes}
    seen_primes = set()
    for vv, c in sorted(val_orbits.items()):
        for p, e in cell.fact_of[vv].items():
            if p == 2:
                continue
            a = p % n
            f = fmap[a]
            assert ordn(p, n) == f                    # class-f identity
            assert e % f == 0, (n, cell.t, cell.q, vv, p, e, f)   # T1
            assert p ** f <= budget, (n, cell.t, cell.q, p, f)    # cap
            inc[a] += c
            ival[a] += c * (e // f)
            if p not in seen_primes:
                seen_primes.add(p)
                sup[a] += 1
    # the conditioned pool
    caps = {a: iroot(budget, fmap[a]) for a in classes}
    pcnt = {a: pool.count(n, a, caps[a]) for a in classes}
    # NULL-C: the same admitted pool WITH the forced divisibility rate
    # (phi/f) p^{-f}.  Computed for f >= 2 only -- those are the caps
    # inside the sieve table, and f = 1 is a single class that no
    # within-f test can use.
    phi = n // 2
    K_orb = sum(val_orbits.values())
    K_dis = len(val_orbits)
    ncinc = {a: 0.0 for a in classes}
    ncsup = {a: 0.0 for a in classes}
    for a in classes:
        f = fmap[a]
        if f == 1:
            continue
        for p in pool.iter_class(n, a, caps[a]):
            rate = (phi / f) / float(p) ** f
            ncinc[a] += K_orb * rate
            ncsup[a] += -np.expm1(K_dis * np.log1p(-rate))
    return dict(classes=classes, fmap=fmap, caps=caps, pool=pcnt,
                inc=inc, sup=sup, ival=ival, ncinc=ncinc, ncsup=ncsup,
                K_orb=K_orb, K_dis=K_dis,
                budget=budget, budget_kind=budget_kind)


def share(d, keys):
    tot = sum(d[k] for k in keys)
    return {k: (d[k] / tot if tot else 0.0) for k in keys}, tot


# ============================================================
# main
# ============================================================

def main():
    print(__doc__.split("Run:")[0].rstrip())

    # ------------------------------------------------------------ gate
    rule("0. GATE -- banked figures and the R282 spec, verified before "
         "anything new")
    with open("/home/user/proxigap/experiments/"
              "r282_equidistribution_adjudication_out.txt") as f:
        r282 = f.read()
    ok = True
    for needle, what in [
            ("NULL = Chebotarev density RESTRICTED to the forced-support-",
             "the null spec"),
            ("pre-register uniform-vs-biased two-sided; section C's f-table",
             "the pilot line"),
            ("observed residue-degree distribution of odd factors: "
             "{1: 1087219, 2: 107397, 4: 32326}", "the pilot f-table"),
            ("violations of the REPAIRED lemma (mult + congruence)"
             "       got=0               want=0               "
             "CONSISTENT=True", "zero lemma violations")]:
        found = needle in r282
        ok &= found
        print(f"  R282 transcript, {what:>22}: "
              f"{'FOUND' if found else 'MISSING'}")

    note("building n=16 cells (exhaustive)")
    cells = []
    N16 = [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3),
           (5, 1), (5, 2), (5, 3), (6, 1), (6, 2), (6, 3), (6, 4),
           (7, 1), (7, 2), (8, 1), (8, 2)]
    for t, q in N16:
        c = IdealCell(16, t, q)
        assert c.P_max, f"(16,{t}) q={q} expected alive"
        cells.append(c)
    gate_pm = {(4, 1): 15761, (6, 1): 104593, (8, 1): 577, (4, 2): 577,
               (6, 2): 4049}
    for (t, q), pm in gate_pm.items():
        c = next(c for c in cells if c.t == t and c.q == q)
        good = c.P_max == pm
        ok &= good
        print(f"  (16,{t}) q={q}: P_max {c.P_max:,} (banked {pm:,})  "
              f"{'MATCH' if good else 'MISMATCH'}")
    note("building (32,2), (32,3) q=1")
    c322 = IdealCell(32, 2, 1)
    c323 = wclass_cell(32, 3)
    note("building (32,4) q=1 (WLedger, ~3 min)")
    w32 = WLedger(32, 4)
    c324 = from_wledger(w32, 32, 4)
    del w32
    good = (c322.P_max == 194977 and c323.P_max == 14394433
            and c324.P_max == 473384129)
    ok &= good
    print(f"  (32,2)/(32,3)/(32,4) q=1: P_max {c322.P_max:,} / "
          f"{c323.P_max:,} / {c324.P_max:,}")
    print(f"    (banked in the cliff-gap atlas: 194,977 / 14,394,433 / "
          f"473,384,129)  {'MATCH' if good else 'MISMATCH'}")
    cells += [c322, c323, c324]
    print(f"  GATE: {'PASSED' if ok else 'FAILED'}")
    if not ok:
        raise SystemExit("GATE FAILED -- stopping")

    # ------------------------------------------------ measurement
    rule("1. THE MEASUREMENT -- every cell, every odd factor, with T1/T2/"
         "cap re-asserted per factor")
    pool = Pool()
    recs = []
    for c in cells:
        if c.q == 1:
            budget = (4 * c.t) ** (c.n // 4)
            bk = "THEOREM (4t)^{phi/2}"
        else:
            budget = max(c.distinct)
            bk = "MEASURED max N(I)"
        note(f"measuring {c.label}")
        r = measure(c, pool, budget, bk)
        r["label"], r["unit"], r["n"], r["t"], r["q"] = \
            c.label, c.unit, c.n, c.t, c.q
        recs.append(r)
    print("  T1 (multiplicity), T2 (the +-1 tower via the class-f "
          "correspondence) and the cap")
    print("  held on EVERY odd factor of EVERY cell above (asserts; zero "
          "violations -- the")
    print("  repaired lemma re-verified on this run's own exhaustive "
          "ledgers).")
    print()
    print("  cells: " + ", ".join(r["label"] for r in recs))
    print("  units: pair-orbit at n=16 and (32,2); w-class at (32,3); "
          "w-orbit at (32,4).")
    print("  q>=2 caps are MEASURED max N(I) (no banked budget at q>=2 -- "
          "R281's fence);")
    print("  q=1 caps are R281's theorem (4t)^{phi/2}.")

    # ------------------------------------------------ per-cell tables
    rule("2. THE CONDITIONED-CLASS TABLES -- observed vs NULL-A, per cell")
    print("  pool  = EXACT #{p prime = a mod n, p^f <= cap} (the "
          "conditioned Chebotarev pool);")
    print("  nullA = pool share; unc = unconditioned Chebotarev "
          "(uniform over all phi(n)")
    print("  classes -- the column that prices the theorems, shown for "
          "contrast only);")
    print("  inc/sup/ival = per-orbit incidence (PRIMARY) / distinct-prime "
          "support / ideal")
    print("  valuation shares.")
    for r in recs:
        cls = r["classes"]
        shp, ptot = share(r["pool"], cls)
        shi, itot = share(r["inc"], cls)
        shs, stot = share(r["sup"], cls)
        shv, vtot = share(r["ival"], cls)
        print()
        print(f"  {r['label']}   [budget {r['budget']:,} = "
              f"2^{log2(r['budget']):.2f}, {r['budget_kind']}; "
              f"incidences {itot:,}; distinct primes {stot:,}]")
        print(f"  {'a':>4} {'f':>3} {'cap':>12} {'pool':>9} "
              f"{'nullA':>7} {'unc':>7} {'inc':>7} {'sup':>7} "
              f"{'ival':>7} {'inc/nullA':>10}")
        for a in cls:
            ratio = (shi[a] / shp[a]) if shp[a] > 0 else float("inf") \
                if shi[a] > 0 else float("nan")
            rs = ("--" if ratio != ratio else
                  ("inf" if ratio == float("inf") else f"{ratio:.2f}"))
            print(f"  {a:>4} {r['fmap'][a]:>3} {r['caps'][a]:>12,} "
                  f"{r['pool'][a]:>9,} {shp[a]:>7.4f} "
                  f"{1 / len(cls):>7.4f} {shi[a]:>7.4f} {shs[a]:>7.4f} "
                  f"{shv[a]:>7.4f} {rs:>10}")

    # ------------------------------------------------ the two tests
    rule("3. TEST W -- WITHIN-f UNIFORMITY (the registered verdict's "
         "test; caps cancel)")
    print("  For each (cell, f) with >= 2 classes and >= "
          f"{MIN_OBS_W} incidences: D = max |log10(obs")
    print("  share / pool share)| within the f-group (classes with >= "
          f"{MIN_POOL_SHARE_W:.0%} pool share).")
    print()
    print(f"  {'cell':>12} {'f':>3} {'classes':>24} {'obs (inc)':>24} "
          f"{'D':>7}   band")
    worst = 0.0
    worst_at = None
    n_elig = 0
    for r in recs:
        cls = r["classes"]
        fvals = sorted({r["fmap"][a] for a in cls})
        for f in fvals:
            grp = [a for a in cls if r["fmap"][a] == f]
            if len(grp) < 2:
                continue
            obs_tot = sum(r["inc"][a] for a in grp)
            if obs_tot < MIN_OBS_W:
                continue
            pool_tot = sum(r["pool"][a] for a in grp)
            if pool_tot == 0:
                continue
            n_elig += 1
            D = 0.0
            for a in grp:
                psh = r["pool"][a] / pool_tot
                if psh < MIN_POOL_SHARE_W:
                    continue
                osh = r["inc"][a] / obs_tot
                if osh == 0:
                    D = float("inf")
                else:
                    D = max(D, abs(np.log10(osh / psh)))
            band = ("<=0.50" if D <= D_CONSISTENT else
                    (">=1.00 BIASED" if D >= D_BIASED else "MIXED"))
            if D > worst:
                worst, worst_at = D, (r["label"], f)
            print(f"  {r['label']:>12} {f:>3} "
                  f"{str(grp):>24} "
                  f"{str([r['inc'][a] for a in grp]):>24} {D:>7.3f}   "
                  f"{band}")
    print()
    if n_elig == 0:
        w_verdict = "NO ELIGIBLE GROUPS"
    elif worst <= D_CONSISTENT:
        w_verdict = "(i) CHEBOTAREV-CONSISTENT"
    elif worst >= D_BIASED:
        w_verdict = "(ii) BIASED"
    else:
        w_verdict = "MIXED"
    print(f"  eligible (cell, f) groups: {n_elig}; worst D = {worst:.3f} "
          f"at {worst_at}")
    print(f"  TEST W VERDICT: {w_verdict}")

    # ---------------------------------------- the diagnosis + repair
    rule("4. THE DIAGNOSIS -- why TEST W fires, measured rather than "
         "asserted")
    print("  DEFECT 1, EXHIBITED.  NULL-A admits a prime and then treats "
          "all admitted primes")
    print("  alike.  The forced rate (phi/f) p^{-f} does not.  The f = 4 "
          "group at (16,4) q=1,")
    print("  where each class holds exactly ONE admitted prime, is the "
          "cleanest exhibit:")
    r164 = next(r for r in recs if r["n"] == 16 and r["t"] == 4
                and r["q"] == 1)
    print(f"  {'class':>6} {'p':>4} {'f':>3} {'NULL-A exp':>11} "
          f"{'NULL-C exp':>11} {'observed inc':>13}")
    g4 = [a for a in r164["classes"] if r164["fmap"][a] == 4]
    ptot4 = sum(r164["pool"][a] for a in g4)
    otot4 = sum(r164["inc"][a] for a in g4)
    for a in g4:
        pr = pool.iter_class(16, a, r164["caps"][a])
        na = otot4 * (r164["pool"][a] / ptot4) if ptot4 else 0.0
        print(f"  {a:>6} {(pr[0] if pr else 0):>4} {4:>3} {na:>11.1f} "
              f"{r164['ncinc'][a]:>11.1f} {r164['inc'][a]:>13,}")
    print("  NULL-A calls these four classes equal; the forced rate "
          "spreads them 350-fold,")
    print("  and the observed counts follow the FORCED RATE, not the "
          "pool.  The registered")
    print("  null was pricing the splitting theorem.")
    print()
    print("  DEFECT 2, EXHIBITED.  Incidence vs support at the same "
          "cells -- the ratio is how")
    print("  many orbits share one arithmetic event (R246's block "
          "structure, measured there")
    print("  at 15-35x super-Poisson):")
    print(f"  {'cell':>12} {'incidences':>11} {'distinct primes':>16} "
          f"{'orbits per prime':>17}")
    for r in recs:
        it = sum(r["inc"].values())
        st = sum(r["sup"].values())
        if st:
            print(f"  {r['label']:>12} {it:>11,} {st:>16,} "
                  f"{it / st:>17.1f}")

    rule("5. TEST W-C -- THE REPAIRED TEST (support unit, NULL-C, "
         "gated by R269's absence rule)")
    print("  A class is TESTABLE only when its NULL-C support "
          "expectation mu >= 3.00 -- the")
    print("  program's own standing rule (R269 item d): below that an "
          "absence is")
    print("  UNINFORMATIVE and evidences bias in neither direction.  D "
          "is computed over the")
    print("  testable classes of each f-group with >= 2 such classes.")
    print()
    print(f"  {'cell':>12} {'f':>3} {'class':>5} {'obs sup':>8} "
          f"{'mu (NULL-C)':>12} {'testable':>9}")
    wc_groups = []
    for r in recs:
        cls = r["classes"]
        for f in sorted({r["fmap"][a] for a in cls}):
            if f == 1:
                continue
            grp = [a for a in cls if r["fmap"][a] == f]
            if len(grp) < 2:
                continue
            if sum(r["sup"][a] for a in grp) == 0 and \
                    sum(r["ncsup"][a] for a in grp) < 1.0:
                continue
            for a in grp:
                testable = r["ncsup"][a] >= MU_INFORMATIVE
                print(f"  {r['label']:>12} {f:>3} {a:>5} "
                      f"{r['sup'][a]:>8,} {r['ncsup'][a]:>12.2f} "
                      f"{'YES' if testable else 'no':>9}")
            tg = [a for a in grp if r["ncsup"][a] >= MU_INFORMATIVE]
            if len(tg) >= 2:
                ot = sum(r["sup"][a] for a in tg)
                nt = sum(r["ncsup"][a] for a in tg)
                D = 0.0
                for a in tg:
                    osh = r["sup"][a] / ot if ot else 0.0
                    nsh = r["ncsup"][a] / nt
                    D = (float("inf") if osh == 0 else
                         max(D, abs(np.log10(osh / nsh))))
                wc_groups.append((r["label"], f, tg, D))
    print()
    n_test = sum(1 for r in recs for f in {r["fmap"][a]
                 for a in r["classes"]} if f > 1
                 for a in [0] if False)
    n_testable_classes = sum(
        1 for r in recs for a in r["classes"]
        if r["fmap"][a] > 1 and r["ncsup"][a] >= MU_INFORMATIVE)
    n_all_classes = sum(1 for r in recs for a in r["classes"]
                        if r["fmap"][a] > 1)
    print(f"  TESTABLE (mu >= {MU_INFORMATIVE:.2f}) non-split classes: "
          f"{n_testable_classes} of {n_all_classes}")
    print(f"  f-groups with >= 2 testable classes: {len(wc_groups)}")
    if wc_groups:
        print()
        print(f"  {'cell':>12} {'f':>3} {'testable classes':>22} "
              f"{'D':>7}   band")
        for lab, f, tg, D in wc_groups:
            band = ("<=0.50" if D <= D_CONSISTENT else
                    (">=1.00 BIASED" if D >= D_BIASED else "MIXED"))
            print(f"  {lab:>12} {f:>3} {str(tg):>22} {D:>7.3f}   {band}")
        wcD = max(D for _, _, _, D in wc_groups)
        wc_verdict = ("(i) CHEBOTAREV-CONSISTENT" if wcD <= D_CONSISTENT
                      else ("(ii) BIASED" if wcD >= D_BIASED else "MIXED"))
    else:
        wcD = None
        wc_verdict = "UNDERPOWERED (no f-group has two testable classes)"
    print()
    print(f"  TEST W-C RESULT: {wc_verdict}"
          + (f"  (worst D = {wcD:.3f})" if wcD is not None else ""))

    rule("6. TEST A -- ACROSS-f (the spec's pilot shape; the stated "
         "confound applies)")
    print("  Observed f-distribution vs NULL-A f-shares (f with null "
          f"share >= {MIN_NULL_SHARE_A:.0%}).")
    print("  CONFOUND, restated: incidence folds in the ~f/p divisibility "
          "rate and the ledger's")
    print("  support stops at P_max below the budget cap (the cliff gap); "
          "the pool null models")
    print("  neither.  Reported as measured; the registered verdict is "
          "TEST W's.")
    print()
    print(f"  {'cell':>12} {'f':>3} {'null share':>11} {'obs share':>10} "
          f"{'log10 ratio':>12}")
    for r in recs:
        cls = r["classes"]
        fvals = sorted({r["fmap"][a] for a in cls})
        pool_f = {f: sum(r["pool"][a] for a in cls if r["fmap"][a] == f)
                  for f in fvals}
        inc_f = {f: sum(r["inc"][a] for a in cls if r["fmap"][a] == f)
                 for f in fvals}
        shp, _ = share(pool_f, fvals)
        shi, itot = share(inc_f, fvals)
        for f in fvals:
            if shp[f] < MIN_NULL_SHARE_A:
                continue
            lr = (float("inf") if shi[f] == 0 and shp[f] > 0 else
                  np.log10(shi[f] / shp[f]))
            print(f"  {r['label']:>12} {f:>3} {shp[f]:>11.4f} "
                  f"{shi[f]:>10.4f} {lr:>12.3f}")

    # ------------------------------------------------ cited row
    rule("7. THE BANKED (32,4) q=3 ROW -- cited, not recomputed")
    print("  R275's full admissible ledger at (32,4) q=3 is {97, 193, "
          "257} (banked; the 2-4h")
    print("  pass is not re-run and the full q>=2 factor lists at n=32 "
          "were never banked).")
    for p in (97, 193, 257):
        print(f"    p = {p}: class {p % 32} mod 32, f = {ordn(p, 32)} -- "
              f"the f=1 class")
    print("  All three lie in the single f = 1 class; no within-f test "
          "exists there (one class),")
    print("  and the row is descriptive only.")

    # ------------------------------------------------ verdict
    rule("8. VERDICT -- the registered label, and what it actually shows")
    print(f"  TEST W, THE REGISTERED TEST (incidence weighting vs "
          f"NULL-A): {w_verdict}")
    print(f"      worst D = {worst:.3f} over {n_elig} eligible "
          f"(cell, f) groups.")
    print(f"  TEST W-C, THE REPAIRED TEST (support unit vs NULL-C, "
          f"gated by R269's rule):")
    print(f"      {wc_verdict}"
          + (f"  (worst D = {wcD:.3f})" if wcD is not None else ""))
    print()
    print("  WHAT THIS SHOWS, AND WHAT IT DOES NOT.  The registered "
          "reading (ii) FIRES, and")
    print("  it must be reported as firing -- the pre-registration is "
          "not renegotiated after")
    print("  the fact.  BUT IT MAY NOT BE QUOTED AS 'E1 IS KILLED AT "
          "TOY SCALE', because")
    print("  section 4 measures where the D values come from: NULL-A "
          "omits the FORCED")
    print("  divisibility rate (phi/f) p^{-f}, so it calls classes "
          "uniform whose forced")
    print("  expectations differ 350-fold, and incidence weighting "
          "multiplies each single")
    print("  arithmetic event by the number of orbits sharing it.  THE "
          "REGISTERED VERDICT")
    print("  PRICES MY OWN NULL'S MISSING CONDITIONING -- the exact "
          "failure mode R279's rule")
    print("  names, committed here in the null's construction rather "
          "than avoided by it.")
    print()
    if wc_verdict.startswith("UNDERPOWERED"):
        print("  AND THE REPAIRED TEST CANNOT RESCUE EITHER READING: "
              "with the forced rate in")
        print("  the null and the independent unit restored, almost no "
              "class survives the")
        print("  program's own informativeness threshold.  THE TOY IS "
              "UNDERPOWERED AT n <= 32 --")
        print("  the ledgers are too small, in DISTINCT-PRIME terms, for "
              "the class distribution")
        print("  to separate Chebotarev-consistent from biased at all.  "
              "That is the honest")
        print("  finding and it is a statement about the INSTRUMENT, not "
              "about E1.")
    elif wc_verdict.startswith("(i)"):
        print("  AND THE REPAIRED TEST RETURNS CHEBOTAREV-CONSISTENT on "
              "every group that clears")
        print("  the informativeness threshold: where the toy has power "
              "at all, the ledger's")
        print("  Frobenius classes look fair once the forced rate is "
              "carried.  THAT is E1's")
        print("  first measured leg -- and it is a WEAK leg, resting on "
              "the few groups with")
        print("  enough distinct primes to test.")
    elif wc_verdict.startswith("(ii)"):
        print("  AND THE REPAIRED TEST ALSO RETURNS BIASED, on groups "
              "that clear the")
        print("  informativeness threshold with the forced rate in the "
              "null.  THAT would be a")
        print("  genuine kill of E1 at toy scale -- the survivable form "
              "of reading (ii).")
    else:
        print("  AND THE REPAIRED TEST LANDS BETWEEN THE BANDS: neither "
              "reading survives the")
        print("  repair, and the discrepancies are reported as measured.")
    print()
    print("  ZERO BITS TOWARD harith, EITHER WAY -- THE COUNTING LAW "
          "GOVERNS.  A toy-scale")
    print("  distributional test at n <= 32 supplies no constraint, "
          "bound or computation on")
    print("  harith; E2 remains harith-in-costume (R282 item d) and F3's "
          "technology gap --")
    print("  the banked machinery controls delta-averages at fixed p, E1 "
          "needs a p-average --")
    print("  travels with any LEH citation.  R282's fences are kept "
          "verbatim.")
    print()
    print("  FENCES: prize-lane arithmetic -- a measurement, not a "
          "route; nothing feeds")
    print("  BIT-GAIN; no claim rows (the reasoner adjudicates next "
          "round); the q=1 budget is")
    print("  R281's theorem and the q>=2 caps are MEASURED values, "
          "never called theorems;")
    print("  the +1-only congruence clause is never cited (the +-1 "
          "repair only); the (32,4)")
    print("  q>=2 rows are R275 citations, not recomputations; corpus/ "
          "and notes/ untouched.")


if __name__ == "__main__":
    main()
