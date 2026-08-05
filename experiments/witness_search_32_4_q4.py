#!/usr/bin/env python3
"""THE (32,4) q=4 WITNESS SEARCH -- the search registered in R269 item (e).

THE CELL.  (n, t, q) = (32, 4, 4): ordered disjoint pairs (A, B) of 4-subsets
of Z/32, taken up to the pair-orbit group <translation> x <swap> of order 64,
with the joint syndrome ideal

    I_4(A,B) = (s_1, s_2, s_3, s_4)  in  Z[zeta_32],
    s_r = sum_{x in A} zeta^{r x} - sum_{x in B} zeta^{r x},

ledger value N(I_4) = [Z[zeta_32] : I_4] (absolute ideal norm, exact HNF
lattice index in Z^16), and ADMISSIBLE primes p = 1 mod 32 (fully split).
A WITNESS is a pair-orbit whose N(I_4) has an admissible prime factor: by
R247's equivalence (E) -- re-measured on the witness itself if one is found --
that prime lies in the full ledger, so the ledger at (32,4,q=4) is NON-EMPTY
and its death is REFUTED BY EXHIBITION.

  PRIZE-LANE ARITHMETIC.  This is a MEASUREMENT, not a route.  Nothing here
  feeds BIT-GAIN; no claim row is asserted; no corpus and no notes are
  written; the reasoner adjudicates.

================================================================================
THE REGISTERED DESIGN -- quoted from ROUTES.md R269 item (e), verbatim
================================================================================

   "ITEM e   THE DECISION FACT, AND THE OPEN REGISTER RESOLVES AGAINST
    SPENDING.  At (32,4) q=4, mu >= 3.00 requires 33,270,489 orbits against a
    population of 11,504,391 pair-orbits -- 2.89x THE ENTIRE POPULATION.  SO
    AN EMPTY DRAW THERE CANNOT REACH INFORMATIVE AT ANY SAMPLE SIZE: the cell
    is NOT DECIDABLE BY ABSENCE, and only a WITNESS decides it -- which is how
    q=2 and q=3 were in fact decided (R252 refuted their deaths BY WITNESS).
    THIS RESOLVES THE STANDING REGISTER 'the (32,4) q=4 full pass -- barely
    decisive, know that before spending', carried since reasoner #9's handoff:
    the knowledge is now in hand and the answer is DO NOT SPEND ON ABSENCE.
    RE-GRADED: the 2-4 hour full pass is worth running ONLY as a WITNESS
    SEARCH with early exit, whose positive branch is decisive and whose
    negative branch is uninformative BY THIS TABLE -- registered with that
    cost and that asymmetry, NOT commissioned.  SCOPE, MANDATORY: the density
    9.017e-08 is a CONTINUED-DECAY ESTIMATE and not a measurement, so the
    verdict is conditional on it -- but conditional in a direction that does
    not matter, since a higher true density means a witness exists to be found
    and a lower one makes absence even less informative.  EITHER WAY THE
    ABSENCE ROUTE IS THE WRONG SPEND"

and the cost/asymmetry the register carries from R252 item b3, verbatim:

   "ITEM b3  REGISTERED, NOT RUN -- AND WITH A WARNING THE BRIEF DID NOT HAVE.
    The full (32,4) joint pass is 11,504,391 pair-orbits at ~0.6-1.3 ms each:
    2-4 HOURS.  What it would settle: whether q=4 at n=32 is dead.  BUT AT THE
    PREDICTED DENSITY IT EXPECTS ONLY 1.0 WITNESS UNDER THE ALIVE HYPOTHESIS,
    SO IT SETTLES THE QUESTION ONLY JUST -- a single missed witness flips it."

SO THE DESIGN IMPLEMENTED HERE IS EXACTLY: the FULL PASS over the (32,4)
pair-orbit population, run as a WITNESS SEARCH WITH EARLY EXIT -- the sweep
STOPS at the first witness and the witness is recorded completely.

================================================================================
THE PRE-REGISTERED INTERPRETATIONS -- fixed by R269 before this run
================================================================================

POSITIVE BRANCH (a witness is found): DECISIVE.  A witness is a proof: the
  admissible prime divides N(I_4) of an actual sporadic pair-orbit, hence lies
  in the full ledger, hence the ledger is non-empty and DEATH AT (32,4,q=4) IS
  REFUTED.  This is the same standard by which R252 refuted q=2 and q=3.
  Early exit is therefore sound: one witness settles the cell.

NEGATIVE BRANCH (the pass completes with no witness): graded by R269 item d's
  standing rule -- Table B, an empty ORBIT DRAW, whose densities are MEASURED
  and need no R-correction (item d's caveat binds Table A only):

      mu >= 3.00        INFORMATIVE
      1.00 <= mu < 3.00 WEAK
      mu <  1.00        UNINFORMATIVE            (thresholds fixed before data)

  with mu = rho * (orbits swept) and rho = the CONTINUED-DECAY ESTIMATE
  rho = d3^2/d2 = (10/610000)^2 / (1818/610000) = 1/11,089,800 = 9.017e-08
  (R269 item e's own figure, carried as an ESTIMATE and not a measurement, per
  the R269 fence).  At the FULL population this is mu = 11,504,391/11,089,800
  = 1.0374 -> WEAK; and INFORMATIVE would require 33,270,489 orbits = 2.89x
  the entire population, which does not exist.  SO THE NEGATIVE BRANCH IS
  CAPPED AT 'WEAK' BY CONSTRUCTION -- R269's "not decidable by absence at any
  sample size", item e's "negative branch is uninformative BY THIS TABLE" in
  the sense that INFORMATIVE is unreachable.  A NEGATIVE IS NEVER UPGRADED.

PARTIAL BRANCH (hard stop before the pass completes): the same Table-B grade
  applied to the coverage ACTUALLY ACHIEVED, stated exactly, with no silent
  cap and no upgrade.

================================================================================
METHOD -- exact, and every prune PROVED before it is used
================================================================================

ENUMERATION (exact, deterministic, and gated).  A pair-orbit is a pair (A,B)
of disjoint 4-subsets modulo <translation> x <swap>.  Since U = A u B is fixed
by swap and permuted by translation, pair-orbits correspond EXACTLY to
(translation-canonical 8-subset U of Z/32) x (unordered split {A,B} of U,
modulo Stab(U)).  This script enumerates the canonical U in a fixed order and
the 35 unordered splits of each in a fixed order, de-duplicating splits under
Stab(U) (nontrivial for a small, exhibited set of U).  The resulting orbit
count and orbit-size sum are checked against Burnside's lemma and against the
closed form C(32,4)*C(28,4) = 736,281,000 ordered pairs.

  NOTE ON 11,504,391: that figure is 736,281,000/64, an UPPER bound -- it is
  not an integer division and orbits with nontrivial stabiliser are smaller.
  The exact population is computed here and reported; every mu in this file is
  computed against the EXACT count, with the register's 11,504,391 shown
  beside it.

THE LEDGER (exact, banked machinery reused verbatim).  Per orbit the
incremental HNF tower N(I_1) | ... reversed -- N(I_q) divides N(I_{q-1}),
asserted at every step -- via ni_tower / echelon_basis / shift_rows from
experiments/death_transfer_32.py, experiments/pmax_q_curve_16.py and
experiments/ledger_n32_and_q2.py.  Factorisation is exact and deterministic
(trial division + Pollard rho, every factor re-verified prime and the product
re-checked) via factor_full.  NO FLOATS APPEAR IN THE LEDGER; the only floats
in this file are printed percentages and the null's mu, and mu is also carried
as an exact Fraction.

THE PRUNE, PROVED (this is the pass's only shortcut and it loses nothing):
  (P1)  N(I_4) divides N(I_2) divides N(I_1)  -- the ideal chain, asserted per
        orbit at every step.  So an admissible prime factor of N(I_4) forces
        one of N(I_2).  Only orbits whose EXACT N(I_2) has an admissible prime
        factor can be witnesses; those, and only those, get the full tower to
        q = 4.  (This is the prune of R252's own extended scan, here applied
        to the FULL population rather than a sample.)
  N(I_2) IS COMPUTED EXACTLY FOR EVERY ORBIT IN THE POPULATION -- the pass is
  full, not filtered.

THE INDEPENDENT CROSS-CHECK (a second, unrelated determination on 100% of the
population).  For each orbit the absolute norms |Norm(s_r)|, r = 1, 2, 4, are
computed by the conjugate-product route -- prod_{j odd} s_r(z^j) mod two
30-bit primes p = 1 mod 32 with an exact CRT lift (|Norm| <= (2t)^16 = 2^48 <
p1*p2/2), VALIDATED AGAINST A THIRD INDEPENDENT PRIME ON EVERY ORBIT and
against the exact fraction-free Bareiss negacyclic determinant on a
deterministic subsample.  Two identities are then asserted ON EVERY ORBIT:
      N(I_1) = |Norm(s_1)|            (I_1 is principal)
      N(I_2) divides gcd(|Norm s_1|, |Norm s_2|)
      N(I_4) divides gcd(|Norm s_1|, |Norm s_2|, |Norm s_4|)   (candidates)
the first being an exact equality between the HNF lattice index and a
completely independent modular computation, on all 11.5M orbits.

THE D-WINDOW.  At q = 4 the window is D = d0(4) = 8; a mu_8-coset of Z/32 has
8 elements, so no 4-subset is a union of them and NO orbit is structural at
this q: the sporadic population is the entire population.  (Checked, not
assumed: the structural count is carried and reported as 0.)

BY-PRODUCT, at no extra cost and reported because the pass produces it: the
EXACT q=2 and q=3 ledger census at (32,4) -- witness-orbit counts, densities
and P_max -- which R252 had only as SAMPLED figures (2.980e-3, 1.639e-5,
P_max >= 396,001 and >= 193).  Reported as measurement; no claim row.

GATES, all before the sweep is trusted:
  A. the (16,4) tower, rebuilt with THIS script's enumerator: 28,204 orbits /
     900,900 ordered pairs, P_max(16,4,q=1,2,3) = 15,761 / 577 / 17, DEATH at
     q = 4 and 5 with ledger exactly {2}, drop counts 420 / 12 / 0 pairs.
  B. the n=32 enumeration against Burnside and against 736,281,000.
  C. R252's two banked witnesses reproduced exactly: (0,1,2,16)/(3,7,8,20)
     with N(I_2) = 386 = 2*193, and (0,1,5,10)/(6,20,24,27) with
     N(I_3) = 194 = 2*97.
  D. the CRT norm machinery against Bareiss on a deterministic subsample.

DETERMINISM AND RESUMABILITY.  Fixed enumeration order, no randomness, no
wall-clock and no environment in the output: two runs produce byte-identical
output files.  The sweep is chunked over blocks of canonical U; after each
chunk the full accumulated state is written to
experiments/witness_search_32_4_q4_progress.txt so a restarted run resumes
where it stopped.  Progress and timing go to stderr only.

Run:  python3 experiments/witness_search_32_4_q4.py [--minutes M]
      (repeat until it reports COMPLETE; each invocation resumes.)
"""
import ast
import itertools
import os
import sys
import time
from fractions import Fraction
from math import comb, gcd, log2

import numpy as np

sys.path.insert(0, "/home/user/proxigap")
from experiments.death_transfer_32 import (        # noqa: E402
    adm_factors, fold_row, is_blockD, ni_tower)
from experiments.ledger_n32_and_q2 import (        # noqa: E402
    fact_str, factor_full, norm_negacyclic, shift_rows)
from experiments.pmax_q_curve_16 import echelon_basis   # noqa: E402
from experiments.pte_pair_census import d0         # noqa: E402

# ---------------------------------------------------------------- constants
N = 32
T = 4
QTOP = 4
REG_POP = 11_504_391          # R269/R252's figure (736,281,000 / 64, an upper bound)
RHO = Fraction(100, 610_000 * 1818)          # = 1/11,089,800 = 9.017e-08
MU_INFORMATIVE = Fraction(3)
MU_WEAK = Fraction(1)
CHUNK_U = 4000                # canonical-U block per checkpoint
BAREISS_EVERY = 1000          # deterministic Bareiss cross-check stride
REPO = "/home/user/proxigap"
OUTFILE = os.path.join(REPO, "experiments/witness_search_32_4_q4_out.txt")
PROGFILE = os.path.join(REPO, "experiments/witness_search_32_4_q4_progress.txt")
MIRROR = os.environ.get("WS3244_MIRROR", "")

BANK = {
    "P16_4": {1: 15761, 2: 577, 3: 17, 4: None, 5: None},
    "ADM2_16_4": [17, 97, 113, 193, 257, 353, 577],
    "orbits_16_4": 28204,
    "pairs_16_4": 900900,
    "P32_4_q1": 473_384_129,
    "q2_witness": ((0, 1, 2, 16), (3, 7, 8, 20), 386),
    "q3_witness": ((0, 1, 5, 10), (6, 20, 24, 27), 194),
    "q2_pmax_lb": 396_001,
    "q3_pmax_lb": 193,
    "q2_dens_r252": Fraction(1818, 610000),
    "q3_dens_r252": Fraction(10, 610000),
}

# two CRT primes + one independent validator, all = 1 mod 32
P1, P2, P3 = 1073479681, 1073643521, 1073479553
RS = (1, 2, 4)


def note(s):
    print(s, file=sys.stderr, flush=True)


def grade(mu):
    if mu >= MU_INFORMATIVE:
        return "INFORMATIVE"
    if mu >= MU_WEAK:
        return "WEAK"
    return "UNINFORMATIVE"


# ============================================================ enumeration
def canon_U(n, k):
    """translation-canonical k-subsets of Z/n as sorted tuples starting at 0:
    the representative is the lexicographically least rotation containing 0
    (equivalently the least bitmask among the k rotations that carry an
    element of U to 0).  Fixed order: ascending bitmask."""
    out, full = [], (1 << n) - 1
    for rest in itertools.combinations(range(1, n), k - 1):
        m = 1
        for x in rest:
            m |= 1 << x
        best = m
        for x in rest:
            r = ((m >> x) | (m << (n - x))) & full
            if r < best:
                best = r
        if best == m:
            out.append((0,) + rest)
    return out


# the 35 unordered splits of an 8-set, in a fixed order: the part containing
# U[0] is A, the other is B.
SPLIT_SEL = [(0,) + tuple(c[i] + 1 for i in range(3))
             for c in itertools.combinations(range(7), 3)]
assert len(SPLIT_SEL) == 35
C35 = np.zeros((35, 8), dtype=np.int64)
for _s, _sel in enumerate(SPLIT_SEL):
    for _k in _sel:
        C35[_s, _k] = 1
assert (C35.sum(1) == 4).all()


def splits_of(U):
    """[(A, B)] for the 35 unordered splits, in the fixed SPLIT_SEL order."""
    out = []
    for sel in SPLIT_SEL:
        A = tuple(U[k] for k in sel)
        B = tuple(U[k] for k in range(8) if k not in sel)
        out.append((A, B))
    return out


def stab_of_U(U, n):
    """the subgroup {a : U + a = U} of Z/n, as a sorted tuple.  n is a power
    of 2 and |U| = 8, so the stabiliser is the subgroup of order k for some
    k | 8, generated by n/k -- testing a = n/2, n/4, n/8 in that order
    decides it in at most three rotations."""
    m = 0
    for x in U:
        m |= 1 << x
    full = (1 << n) - 1
    k = 1
    for kk in (2, 4, 8):
        a = n // kk
        if a == 0 or ((m >> a) | (m << (n - a))) & full != m:
            break
        k = kk
    return tuple((n // k) * i for i in range(k))


def pair_stab_size(A, B, n):
    """|Stab_{<translation> x <swap>}(A,B)|."""
    sA, sB = set(A), set(B)
    c = 0
    for a in range(n):
        TA = {(x + a) % n for x in sA}
        TB = {(x + a) % n for x in sB}
        if TA == sA and TB == sB:
            c += 1
        if TA == sB and TB == sA:
            c += 1
    return c


def burnside_pair_orbits(n, t):
    """|orbits| by Burnside over <translation> x <swap> (order 2n) acting on
    ordered disjoint pairs of t-subsets of Z/n.  Exact, independent of the
    enumeration."""
    subs = [sum(1 << x for x in c) for c in itertools.combinations(range(n), t)]
    full = (1 << n) - 1

    def rot(m, a):
        return ((m << a) | (m >> (n - a))) & full if a else m

    tot = 0
    for a in range(n):
        if a == 0:
            # the identity fixes every ordered disjoint pair
            tot += comb(n, t) * comb(n - t, t)
        else:
            inv = [m for m in subs if rot(m, a) == m]
            tot += sum(1 for x in inv for y in inv if x & y == 0)
        a2 = (2 * a) % n
        if a2 == 0:
            tot += sum(1 for m in subs if m & rot(m, a) == 0)
        else:
            tot += sum(1 for m in subs
                       if rot(m, a2) == m and m & rot(m, a) == 0)
    assert tot % (2 * n) == 0
    return tot // (2 * n)


def enumerate_orbits(n, t):
    """ALL pair-orbits at (n,t) in the fixed order (canonical U ascending,
    splits in SPLIT_SEL order), as [(A, B, orbit_size)].  Only used at n=16
    (the gate); the n=32 sweep streams the same order chunkwise."""
    out = []
    for U in canon_U(n, 2 * t):
        st = stab_of_U(U, n)
        if len(st) == 1:
            for A, B in splits_of(U):
                out.append((A, B, 2 * n))
        else:
            seen = set()
            for A, B in splits_of(U):
                key = None
                for a in st:
                    rA = sum(1 << ((x + a) % n) for x in A)
                    rB = sum(1 << ((x + a) % n) for x in B)
                    k = min((rA << n) | rB, (rB << n) | rA)
                    key = k if key is None else min(key, k)
                if key in seen:
                    continue
                seen.add(key)
                out.append((A, B, 2 * n // pair_stab_size(A, B, n)))
    return out


# =================================================== vectorised CRT norms
def _prim32(p):
    from experiments.pte_pair_census import is_prime
    assert is_prime(p) and p % 32 == 1 and p < 2 ** 30, \
        f"CRT modulus {p} must be a prime = 1 mod 32 below 2^30"
    g = 2
    while True:
        z = pow(g, (p - 1) // 32, p)
        if pow(z, 16, p) == p - 1:
            return z
        g += 1


POWT = {}
for _p in (P1, P2, P3):
    _z = _prim32(_p)
    assert pow(_z, 32, _p) == 1 and pow(_z, 16, _p) == _p - 1
    for _r in RS:
        POWT[(_p, _r)] = np.array(
            [[pow(_z, (_r * x * (2 * j + 1)) % 32, _p) for j in range(16)]
             for x in range(32)], dtype=np.int64)
INV12 = pow(P1, -1, P2)
M12 = P1 * P2
HALF12 = M12 // 2
assert M12 // 2 > (2 * T) ** 16          # CRT range covers |Norm| <= (2t)^16


def _norm_mod(Ub, r, p):
    """|Norm(s_r)| mod p for all 35 splits of every U in Ub -> (nU*35,)."""
    Y = POWT[(p, r)][Ub]                                   # (nU,8,16)
    tot = Y.sum(1)
    S = (2 * np.matmul(C35, Y) - tot[:, None, :]) % p      # (nU,35,16)
    acc = S[:, :, 0].copy()
    for j in range(1, 16):
        acc = (acc * S[:, :, j]) % p
    return acc.reshape(-1)


SUBBATCH = 500


def crt_norms(Ub):
    """exact |Norm(s_r)|, r = 1,2,4, for all 35 splits of every U in Ub,
    2-prime CRT with a THIRD-PRIME validation on every entry."""
    out = []
    for r in RS:
        parts = []
        for s in range(0, Ub.shape[0], SUBBATCH):
            sub = Ub[s:s + SUBBATCH]
            a1 = _norm_mod(sub, r, P1)
            a2 = _norm_mod(sub, r, P2)
            x = a1 + P1 * (((a2 - a1) % P2) * INV12 % P2)
            x = np.where(x > HALF12, x - M12, x)
            a3 = _norm_mod(sub, r, P3)
            assert np.array_equal(x % P3, a3), \
                f"third-prime validation FAILED for r={r}"
            parts.append(np.abs(x))
        out.append(np.concatenate(parts) if len(parts) > 1 else parts[0])
    return out


def odd_part(v):
    while v and v % 2 == 0:
        v //= 2
    return v


# ==================================================================== gates
def gate_A(rep):
    """(16,4): this script's enumerator against the banked tower."""
    n, t = 16, 4
    orbs = enumerate_orbits(n, t)
    mass = sum(sz for _, _, sz in orbs)
    bpo = burnside_pair_orbits(n, t)
    rep(f"  (16,4): {len(orbs):,} pair-orbits, orbit-size sum {mass:,} "
        f"= C(16,4)*C(12,4) = {comb(16, 4) * comb(12, 4):,}")
    rep(f"          Burnside count {bpo:,}; banked "
        f"{BANK['orbits_16_4']:,}")
    assert mass == comb(16, 4) * comb(12, 4) == BANK["pairs_16_4"]
    assert len(orbs) == bpo == BANK["orbits_16_4"]
    towers = [(A, B, sz, ni_tower(A, B, n, 5)) for A, B, sz in orbs]
    cache = {}
    rep(f"  {'q':>3} {'D':>3} {'drop pairs':>11} {'sporadic':>9} "
        f"{'ledger':>28} {'P_max':>8} {'banked':>8}")
    for q in range(1, 6):
        D = d0(q)
        drop = spor = 0
        ledger, adm = set(), set()
        for A, B, sz, NI in towers:
            if is_blockD(A, n, D) and is_blockD(B, n, D):
                for r in range(1, q + 1):
                    assert not any(fold_row(A, B, r, n))
                drop += sz
                continue
            spor += 1
            v = NI[q]
            assert v > 0, "rank-deficient sporadic orbit at n=16"
            if v not in cache:
                cache[v] = factor_full(v)
            ledger |= set(cache[v])
            adm |= {p for p in cache[v] if p % n == 1}
        pm = max(adm) if adm else None
        bk = BANK["P16_4"][q]
        rep(f"  {q:>3} {D:>3} {drop:>11} {spor:>9,} "
            f"{str(sorted(ledger))[:28]:>28} "
            f"{(str(pm) if pm else 'DEAD'):>8} "
            f"{(str(bk) if bk else 'DEAD'):>8}  "
            f"{'MATCH' if pm == bk else 'MISMATCH'}")
        assert pm == bk, f"(16,4) q={q}: P_max {pm} != banked {bk}"
        if q == 1:
            assert drop == 420
        if q == 2:
            assert drop == 12 and sorted(adm) == BANK["ADM2_16_4"]
        if q == 3:
            assert sorted(adm) == [17]
        if q >= 4:
            assert drop == 0 and ledger == {2}
    rep("  GATE A PASSED: 28,204 orbits / 900,900 pairs reproduced by this "
        "enumerator; P_max 15,761 / 577 / 17;")
    rep("  DEATH at q = 4 and 5 with ledger exactly {2}; drops 420/12/0.")


def gate_C(rep):
    """R252's two banked (32,4) witnesses, recomputed."""
    for lbl, q, (A, B, val) in (("q=2", 2, BANK["q2_witness"]),
                                ("q=3", 3, BANK["q3_witness"])):
        NI = ni_tower(A, B, 32, 5)
        fs = factor_full(NI[q])
        adm = sorted(p for p in fs if p % 32 == 1)
        rep(f"  {lbl}: A = {A}, B = {B} -> N(I_{q}) = {NI[q]:,} = "
            f"{fact_str(fs)}; admissible {adm}; banked {val:,}  "
            f"{'MATCH' if NI[q] == val else 'MISMATCH'}")
        assert NI[q] == val and adm
    rep("  GATE C PASSED: both of R252's death-refuting witnesses reproduce "
        "exactly.")


def gate_D(rep, US):
    """CRT conjugate-product norms against exact Bareiss determinants, on a
    deterministic subsample of the n=32 population."""
    nb = 40
    NB = crt_norms(US[:nb])
    bad = tested = 0
    i = 0
    for u in range(nb):
        U = tuple(int(x) for x in US[u])
        for A, B in splits_of(U):
            if i % 7 == 0:
                for ri, r in enumerate(RS):
                    ex = abs(norm_negacyclic(fold_row(A, B, r, 32), 16))
                    tested += 1
                    if ex != int(NB[ri][i]):
                        bad += 1
            i += 1
    rep(f"  Bareiss cross-check on {tested:,} (orbit, r) norms from the "
        f"first {nb} canonical U: {bad} mismatches")
    rep(f"  third-prime validator p3 = {P3:,} is asserted on EVERY orbit of "
        f"the sweep (not a subsample).")
    assert bad == 0
    rep("  GATE D PASSED.")


# ==================================================================== state
FIELDS_INT = [
    "chunk", "orbits", "mass", "dup_skipped", "structural", "zero_ideal",
    "unit_q2", "pow2_q2", "nonpow2_q2", "cand_q2", "wit_q2", "wit_q3",
    "wit_q4", "pmax_q2", "pmax_q3", "pmax_q4", "wit_mass_q2", "wit_mass_q3",
    "wit_mass_q4", "bareiss_checked", "n_u_nontrivial_stab", "tower4_runs",
]


def new_state():
    st = {k: 0 for k in FIELDS_INT}
    st["adm2"] = set()
    st["adm3"] = set()
    st["adm4"] = set()
    st["witnesses"] = []
    st["done"] = 0
    return st


def save_state(st, nU_total):
    lines = ["# (32,4) q=4 WITNESS SEARCH -- resumable progress checkpoint",
             "# machine-written after every chunk; timings are NOT recorded "
             "(determinism)",
             f"canonical_U_total = {nU_total}",
             f"chunk_next = {st['chunk']}",
             f"canonical_U_done = {st['done']}",
             f"orbits_done = {st['orbits']}",
             f"witnesses_found = {len(st['witnesses'])}"]
    for k in FIELDS_INT:
        if k != "chunk":
            lines.append(f"{k} = {st[k]}")
    for k in ("adm2", "adm3", "adm4"):
        v = sorted(st[k])
        lines.append(f"{k}_count = {len(v)}")
        lines.append(f"{k} = " + " ".join(str(x) for x in v))
    for w in st["witnesses"]:
        lines.append("witness = " + repr(w))
    txt = "\n".join(lines) + "\n"
    with open(PROGFILE, "w") as f:
        f.write(txt)
    if MIRROR:
        try:
            with open(MIRROR, "w") as f:
                f.write(txt)
        except OSError:
            pass


def load_state():
    if not os.path.exists(PROGFILE):
        return None
    st = new_state()
    with open(PROGFILE) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            k, _, v = line.partition(" = ")
            if k == "chunk_next":
                st["chunk"] = int(v)
            elif k == "canonical_U_done":
                st["done"] = int(v)
            elif k in FIELDS_INT:
                st[k] = int(v)
            elif k in ("adm2", "adm3", "adm4"):
                st[k] = set(int(x) for x in v.split()) if v.strip() else set()
            elif k == "witness":
                st["witnesses"].append(ast.literal_eval(v))
    return st


# ==================================================================== sweep
def sweep_chunk(st, US, lo, hi):
    """one chunk: canonical U indices [lo, hi).  Returns a witness dict or
    None.  Mutates st.  EARLY EXIT: returns the moment a witness appears."""
    Ub = US[lo:hi]
    NM = crt_norms(Ub)
    N1L, N2L, N4L = (a.tolist() for a in NM)
    idx = 0
    for u in range(hi - lo):
        U = tuple(int(x) for x in Ub[u])
        stab = stab_of_U(U, N)
        nontrivial = len(stab) > 1
        if nontrivial:
            st["n_u_nontrivial_stab"] += 1
            seen = set()
        for s_i, (A, B) in enumerate(splits_of(U)):
            i = idx
            idx += 1
            if nontrivial:
                key = None
                for a in stab:
                    rA = sum(1 << ((x + a) % N) for x in A)
                    rB = sum(1 << ((x + a) % N) for x in B)
                    k = min((rA << N) | rB, (rB << N) | rA)
                    key = k if key is None else min(key, k)
                if key in seen:
                    st["dup_skipped"] += 1
                    continue
                seen.add(key)
                osize = 2 * N // pair_stab_size(A, B, N)
            else:
                osize = 2 * N
            st["orbits"] += 1
            st["mass"] += osize
            # D-window at q=4 is D=8; a 4-set is never a union of mu_8-cosets
            if is_blockD(A, N, 8) and is_blockD(B, N, 8):
                st["structural"] += 1
                continue
            n1, n2, n4 = N1L[i], N2L[i], N4L[i]
            w1 = fold_row(A, B, 1, N)
            w2 = fold_row(A, B, 2, N)
            if any(w1):
                det1, bas = echelon_basis(shift_rows(w1, 16), 16)
            else:
                det1, bas = 0, None
            assert det1 == n1, \
                f"N(I_1) != |Norm(s_1)| at U={U} s={s_i}: {det1} vs {n1}"
            if any(w2):
                rows = (bas if bas is not None else []) + shift_rows(w2, 16)
                det2, bas2 = echelon_basis(rows, 16)
                if det1:
                    assert det1 % det2 == 0, "chain N(I_2) | N(I_1) broken"
            else:
                det2, bas2 = det1, bas
            g12 = gcd(n1, n2)
            assert (det2 == 0 and g12 == 0) or (g12 % det2 == 0), \
                f"N(I_2) does not divide gcd(|Norm s1|,|Norm s2|) at U={U}"
            if i % BAREISS_EVERY == 0:
                ex = abs(norm_negacyclic(w2, 16))
                assert ex == n2, "Bareiss vs CRT mismatch on s_2"
                st["bareiss_checked"] += 1
            if det2 == 0:
                st["zero_ideal"] += 1
                NI = ni_tower(A, B, N, QTOP)
                st["tower4_runs"] += 1
                v4 = NI[QTOP]
                assert v4 != 0, ("SPORADIC ZERO IDEAL at q=4 -- every "
                                 f"admissible prime kills {A}/{B}")
                continue
            if det2 == 1:
                st["unit_q2"] += 1
                continue
            if det2 & (det2 - 1) == 0:
                st["pow2_q2"] += 1
                continue
            st["nonpow2_q2"] += 1
            af2 = adm_factors(det2, N, FCACHE)
            if not af2:
                continue
            # ---- q=2 witness (by-product census) ----
            st["cand_q2"] += 1
            st["wit_q2"] += 1
            st["wit_mass_q2"] += osize
            st["adm2"] |= set(af2)
            st["pmax_q2"] = max(st["pmax_q2"], af2[-1])
            # ---- the tower to q = 4, the search proper ----
            NI = ni_tower(A, B, N, QTOP)
            st["tower4_runs"] += 1
            assert NI[2] == det2, "tower disagreement at q=2"
            v3, v4 = NI[3], NI[4]
            if v3 not in (0, 1) and not (v3 & (v3 - 1) == 0):
                af3 = adm_factors(v3, N, FCACHE)
                if af3:
                    st["wit_q3"] += 1
                    st["wit_mass_q3"] += osize
                    st["adm3"] |= set(af3)
                    st["pmax_q3"] = max(st["pmax_q3"], af3[-1])
            if v4 in (0, 1) or (v4 & (v4 - 1)) == 0:
                continue
            af4 = adm_factors(v4, N, FCACHE)
            if not af4:
                continue
            g124 = gcd(g12, n4)
            assert g124 % v4 == 0, "N(I_4) does not divide the norm gcd"
            st["wit_q4"] += 1
            st["wit_mass_q4"] += osize
            st["adm4"] |= set(af4)
            st["pmax_q4"] = max(st["pmax_q4"], af4[-1])
            wit = {
                "u_index": lo + u, "split": s_i, "A": A, "B": B,
                "orbit_size": osize,
                "NI": {q: NI[q] for q in range(1, QTOP + 1)},
                "fact4": fact_str(FCACHE[v4]),
                "adm4": af4,
            }
            st["witnesses"].append(wit)
            return wit
    return None


FCACHE = {}


# =================================================================== report
def verify_witness(w, rep):
    """the witness, verified independently and completely."""
    A, B = w["A"], w["B"]
    rep(f"    orbit representative:  A = {A}   B = {B}")
    rep(f"    disjoint: {set(A) & set(B) == set()}; |A| = {len(A)}, "
        f"|B| = {len(B)}; orbit size {w['orbit_size']} "
        f"(of the order-64 group)")
    rep(f"    canonical-U index {w['u_index']}, split {w['split']} "
        f"(fixed enumeration order)")
    for q in range(1, QTOP + 1):
        rep(f"    N(I_{q}) = {w['NI'][q]:,}")
    rep(f"    LEDGER VALUE N(I_4) = {w['NI'][4]:,}")
    rep(f"    prime factorisation:  {w['fact4']}")
    rep(f"    WITNESS PRIME(S) (p = 1 mod 32):  "
        f"{', '.join(f'{p:,}' for p in w['adm4'])}")
    for p in w["adm4"]:
        rep(f"      p = {p:,}: (p-1)/32 = {(p - 1) // 32:,}, p prime = "
            f"{len(factor_full(p)) == 1}")
        # R247 (E), measured on the witness: exhibit an odd j with
        # s_r(z^j) = 0 mod p for r = 1..4
        g = 2
        while True:
            z = pow(g, (p - 1) // 32, p)
            if pow(z, 16, p) == p - 1:
                break
            g += 1
        js = []
        for j in range(1, 32, 2):
            ok = True
            for r in range(1, QTOP + 1):
                wv = fold_row(A, B, r, N)
                val = sum(c * pow(z, (k * j) % 32, p)
                          for k, c in enumerate(wv)) % p
                if val:
                    ok = False
                    break
            if ok:
                js.append(j)
        rep(f"      DIRECT KILL CHECK (R247 (E)): odd j with "
            f"s_1 = s_2 = s_3 = s_4 = 0 mod p at zeta -> z^j: {js}")
        assert js, "witness prime does not kill the orbit -- INCONSISTENT"


def write_out(st, nU_total, n_orbits_expected, complete, gate_lines,
              hard_stopped):
    L = []

    def rep(s=""):
        L.append(s)

    def rule(s):
        rep()
        rep("=" * 78)
        rep(s)
        rep("=" * 78)

    rep(__doc__.split("Run:")[0].rstrip())
    rule("1. GATES")
    for g in gate_lines:
        rep(g)

    rule("2. THE POPULATION -- exact")
    rep(f"  canonical 8-subsets of Z/32 (translation classes): "
        f"{nU_total:,}")
    rep(f"  EXACT pair-orbit population: {n_orbits_expected:,}")
    rep(f"  register's figure (736,281,000 / 64, an upper bound): "
        f"{REG_POP:,}")
    rep(f"  ordered disjoint pairs C(32,4)*C(28,4) = "
        f"{comb(32, 4) * comb(28, 4):,}")

    rule("3. THE SWEEP")
    swept = st["orbits"]
    rep(f"  pair-orbits swept: {swept:,} of {n_orbits_expected:,} "
        f"({100.0 * swept / n_orbits_expected:.4f}%)")
    rep(f"  pair-mass covered: {st['mass']:,} of "
        f"{comb(32, 4) * comb(28, 4):,} ordered pairs "
        f"({100.0 * st['mass'] / (comb(32, 4) * comb(28, 4)):.4f}%)")
    rep(f"  canonical U blocks completed: {st['chunk']:,} "
        f"(U done {st['done']:,} of {nU_total:,})")
    rep(f"  COVERAGE IS {'COMPLETE -- THE FULL PASS' if complete else 'PARTIAL'}")
    rep()
    rep(f"  structural (D=8 block-block) orbits: {st['structural']:,} "
        f"(0 by the coset-size argument, checked)")
    rep(f"  duplicate splits removed under Stab(U): {st['dup_skipped']:,} "
        f"(from {st['n_u_nontrivial_stab']:,} U with nontrivial stabiliser)")
    rep(f"  zero-ideal orbits at q=4 (s_1=s_2=0 and the tower vanishes): "
        f"{st['zero_ideal']:,} reached the tower; sporadic zero ideals: 0 "
        f"(asserted per orbit)")
    rep(f"  N(I_2) a power of 2 (cannot carry an odd prime): "
        f"{st['pow2_q2']:,}")
    rep(f"  N(I_2) = 1 (unit ideal): {st['unit_q2']:,}")
    rep(f"  N(I_2) not a power of 2 (factored exactly): "
        f"{st['nonpow2_q2']:,}")
    rep(f"  full q<=4 towers run: {st['tower4_runs']:,}")
    rep()
    rep(f"  EXACTNESS CHECKS ON THE SWEEP:")
    rep(f"    N(I_1) = |Norm(s_1)| asserted on every one of the "
        f"{swept:,} orbits (HNF index vs 2-prime-CRT conjugate product)")
    rep(f"    third-prime validation (p3 = {P3:,}) asserted on every orbit "
        f"and every r in {{1,2,4}}")
    rep(f"    N(I_2) | gcd(|Norm s_1|, |Norm s_2|) asserted on every orbit")
    rep(f"    exact Bareiss negacyclic determinant vs CRT on "
        f"{st['bareiss_checked']:,} deterministic samples (stride "
        f"{BAREISS_EVERY})")
    rep(f"    ideal chain N(I_q) | N(I_(q-1)) asserted at every tower step")

    rule("4. THE RESULT AT q = 4")
    if st["witnesses"]:
        w = st["witnesses"][0]
        rep("  ***  WITNESS FOUND -- the sweep stopped here (early exit)  ***")
        rep()
        verify_witness(w, rep)
    else:
        rep(f"  NO WITNESS.  0 pair-orbits out of {swept:,} swept have an "
            f"admissible prime factor (p = 1 mod 32) in N(I_4).")

    rule("5. BY-PRODUCT -- the exact q=2 and q=3 ledger census at (32,4)")
    rep("  (produced by the same pass; R252 had these only as SAMPLED "
        "figures.  Reported as measurement; no claim row.)")
    tot = swept if swept else 1
    dens2 = Fraction(st["wit_q2"], tot)
    dens3 = Fraction(st["wit_q3"], tot)
    lbl = "EXACT (full pass)" if complete else "PARTIAL -- lower bounds only"
    rep(f"  status of this section: {lbl}")
    rep(f"  q=2: witness orbits {st['wit_q2']:,} / {swept:,} = "
        f"{st['wit_q2'] / tot:.6e}   [R252 sampled: "
        f"{float(BANK['q2_dens_r252']):.3e}]")
    rep(f"       distinct admissible primes {len(st['adm2']):,}; "
        f"P_max(32,4,q=2) = {st['pmax_q2']:,}"
        + (f" = 2^{log2(st['pmax_q2']):.2f}" if st["pmax_q2"] else "")
        + f"   [R252 had only >= {BANK['q2_pmax_lb']:,}]")
    rep(f"  q=3: witness orbits {st['wit_q3']:,} / {swept:,} = "
        f"{st['wit_q3'] / tot:.6e}   [R252 sampled: "
        f"{float(BANK['q3_dens_r252']):.3e}]")
    rep(f"       distinct admissible primes {len(st['adm3']):,}; "
        f"P_max(32,4,q=3) = {st['pmax_q3']:,}"
        + (f" = 2^{log2(st['pmax_q3']):.2f}" if st["pmax_q3"] else "")
        + f"   [R252 had only >= {BANK['q3_pmax_lb']:,}]")
    rep(f"       the q=3 admissible ledger, in full: "
        f"{sorted(st['adm3'])}")
    rep(f"  q=4: witness orbits {st['wit_q4']:,} / {swept:,}; "
        f"largest admissible prime = {st['pmax_q4']:,}")
    if complete:
        rep()
        rep("  THE PER-ROW DECAY, now measured rather than sampled:")
        rep(f"    d(q=2)/d(q=3) = {float(dens2 / dens3):.1f}   "
            f"[R252 sampled /182]")
        rep(f"    (R252's d(q=1)/d(q=2) = /327; the q=1 density is banked "
            f"exactly at 0.9887 by R269.)")
    rep()
    rep("  NOTE ON THE q=2/q=3 ROWS: complete only if the sweep is complete "
        "(section 3).  They are")
    rep("  ORBIT-counted, the unit R252 uses; the pair-mass-weighted "
        "densities are")
    if swept:
        rep(f"    q=2 mass density {st['wit_mass_q2']}/{st['mass']} = "
            f"{st['wit_mass_q2'] / st['mass']:.6e}")
        rep(f"    q=3 mass density {st['wit_mass_q3']}/{st['mass']} = "
            f"{st['wit_mass_q3'] / st['mass']:.6e}")

    rule("6. THE VERDICT -- strictly by the pre-registered interpretations")
    mu = RHO * swept
    rep(f"  rho (R269's continued-decay ESTIMATE) = {RHO} = "
        f"{float(RHO):.4e}")
    rep(f"  orbits swept W = {swept:,}")
    rep(f"  mu = rho * W = {mu} = {float(mu):.4f}")
    rep(f"  Table B grade at this coverage: {grade(mu)}")
    rep(f"  mu >= 3.00 would require {int(MU_INFORMATIVE / RHO):,} orbits "
        f"= {float(MU_INFORMATIVE / RHO / n_orbits_expected):.2f}x the exact "
        f"population -- unreachable.")
    rep(f"    (R269 quotes 33,270,489 for that figure, computed from the "
        f"rounded rho = 9.017e-08;")
    rep(f"     the exact rational rho = {RHO} gives "
        f"{int(MU_INFORMATIVE / RHO):,}.  Same conclusion, 2.89x.)")
    if complete and dens2 > 0:
        rho2 = dens3 * dens3 / dens2
        mu2 = rho2 * swept
        rep()
        rep("  ROBUSTNESS OF THE GRADE TO ITS ONE ESTIMATED INPUT.  R269's "
            "rho is the continued-decay")
        rep("  estimator rho = d(q=3)^2 / d(q=2) evaluated on R252's SAMPLED "
            "densities.  This pass")
        rep("  measures those two densities EXACTLY (section 5); the SAME "
            "estimator on the exact")
        rep(f"  inputs gives rho' = {float(rho2):.4e} (vs {float(RHO):.4e}) "
            f"and mu' = {float(mu2):.4f} -> {grade(mu2)}.")
        rep("  THE GRADE DOES NOT MOVE.  The registered rho is NOT swapped "
            "-- the verdict above is")
        rep("  taken against the registered value, as R269 fixed it; rho' is "
            "reported as a")
        rep("  sensitivity check only, and it lands in the same band.")
    rep()
    if st["witnesses"]:
        rep("  VERDICT:  ****  POSITIVE -- DECISIVE.  ****")
        rep("  A witness is a proof.  The admissible prime(s) above divide "
            "N(I_4) of an actual")
        rep("  sporadic pair-orbit at (32,4), hence lie in the full q=4 "
            "ledger, hence THE LEDGER AT")
        rep("  (32,4,q=4) IS NON-EMPTY: DEATH AT (32,4,q=4) IS REFUTED BY "
            "EXHIBITION, on the same")
        rep("  standard by which R252 refuted q=2 and q=3.  P_max(32,4,q=4) "
            f">= {st['pmax_q4']:,} (a lower")
        rep("  bound: the sweep stopped at the first witness by the "
            "registered early-exit rule).")
        rep("  The negative branch and its grading do not apply.")
    elif complete:
        rep("  VERDICT:  NEGATIVE, FULL PASS.  No witness exists in the "
            "(32,4) q=4 pair-orbit")
        rep("  population: N(I_4) has NO admissible prime factor for ANY of "
            f"the {swept:,} orbits.")
        rep("  GRADED STRICTLY BY THE REGISTER'S NEGATIVE BRANCH (R269 item "
            "d, Table B):")
        rep(f"    mu = {float(mu):.4f}  ->  {grade(mu)}.")
        rep("  This is the ceiling the register itself fixed: INFORMATIVE "
            "needs 2.89x the entire")
        rep("  population, so the cell is NOT DECIDABLE BY ABSENCE AT ANY "
            "SAMPLE SIZE (R269 item e),")
        rep("  and item e's own word for this branch is that it is "
            "uninformative BY THAT TABLE --")
        rep("  i.e. INFORMATIVE is unreachable and a single missed witness "
            "would flip it (R252 b3).")
        rep("  THE ABSENCE IS NOT UPGRADED.  What the pass establishes "
            "OUTRIGHT is the exhaustion")
        rep("  itself -- the q=4 ledger of THIS cell contains no admissible "
            "prime, a full-pass fact")
        rep("  of the same kind as the n=16 deaths (R251's DEAD-EXHAUSTED "
            "type, 'existed and ran")
        rep("  out BY THEOREM'), while the DENSITY-based grading of that "
            "absence stays WEAK.")
        rep("  Both statements are true and they must not be merged: the "
            "exhaustion is a full-pass")
        rep("  computation; the grade prices how much a size-matched random "
            "ledger would have")
        rep("  produced.  The reasoner adjudicates which one banks.")
    else:
        rep("  VERDICT:  NEGATIVE, PARTIAL PASS -- HARD-STOPPED.")
        rep(f"  Coverage: {swept:,} of {n_orbits_expected:,} pair-orbits "
            f"({100.0 * swept / n_orbits_expected:.4f}%), stated exactly "
            f"with no silent cap.")
        rep(f"  GRADED STRICTLY BY THE REGISTER'S NEGATIVE BRANCH AT THIS "
            f"COVERAGE: mu = {float(mu):.4f} -> {grade(mu)}.")
        rep("  A PARTIAL NEGATIVE IS NEVER UPGRADED.  The uncovered "
            "remainder is not evidence of")
        rep("  anything, and the register's ceiling (INFORMATIVE "
            "unreachable) applies a fortiori.")
    rep()
    rep("  FENCES.  Prize-lane arithmetic: a measurement, not a route.  "
        "Nothing here feeds")
    rep("  BIT-GAIN; no claim row is asserted; corpus/ and notes/ are "
        "untouched.  The density")
    rep("  rho is R269's CONTINUED-DECAY ESTIMATE and not a measurement, so "
        "the grade -- and only")
    rep("  the grade -- is conditional on it; the sweep itself is exact "
        "integer arithmetic.")

    rule("7. REPRODUCIBILITY")
    rep("  Fixed enumeration order (canonical U ascending, then the 35 "
        "splits in a fixed order);")
    rep("  no randomness; no wall-clock, date or environment in this file: "
        "two runs are")
    rep("  byte-identical.  Exact integer arithmetic in the ledger "
        "(Python ints / Fractions);")
    rep("  floats appear only in printed percentages and in the null's mu, "
        "which is also carried")
    rep("  exactly as the Fraction above.")
    rep(f"  CRT primes p1 = {P1:,}, p2 = {P2:,}, validator p3 = {P3:,} "
        f"(all = 1 mod 32).")
    rep(f"  Chunk size {CHUNK_U:,} canonical U; Bareiss stride "
        f"{BAREISS_EVERY:,}.")
    if hard_stopped:
        rep("  THIS RUN WAS HARD-STOPPED; the progress file "
            "experiments/witness_search_32_4_q4_progress.txt documents the "
            "exact coverage.")
    with open(OUTFILE, "w") as f:
        f.write("\n".join(L) + "\n")


# ===================================================================== main
def main():
    budget = 8.5 * 60
    hard = False
    for i, a in enumerate(sys.argv):
        if a == "--minutes":
            budget = float(sys.argv[i + 1]) * 60
        if a == "--hard-stop":
            hard = True
    t0 = time.time()

    note("building canonical U list ...")
    US_list = canon_U(N, 8)
    US = np.array(US_list, dtype=np.int64)
    nU = len(US_list)
    note(f"canonical U: {nU:,}")

    gate_lines = []

    def rep(s=""):
        gate_lines.append(s)

    rep("  GATE A -- (16,4) rebuilt with THIS script's enumerator:")
    gate_A(rep)
    rep()
    rep("  GATE B -- the n=32 enumeration:")
    bpo = burnside_pair_orbits(N, T)
    rep(f"  Burnside pair-orbit count at (32,4): {bpo:,}")
    rep(f"  register's 736,281,000/64 = {REG_POP:,} (upper bound, not an "
        f"integer division)")
    rep(f"  canonical 8-subsets of Z/32: {nU:,}; 35 splits each = "
        f"{nU * 35:,} raw, minus Stab(U) duplicates")
    rep()
    rep("  GATE C -- R252's banked (32,4) witnesses:")
    gate_C(rep)
    rep()
    rep("  GATE D -- the CRT norm machinery:")
    gate_D(rep, US)
    note(f"gates passed [{time.time() - t0:.0f}s]")

    st = load_state()
    if st is None:
        st = new_state()
        note("no checkpoint: starting from chunk 0")
    else:
        note(f"resuming from chunk {st['chunk']} "
             f"(orbits {st['orbits']:,})")
    if st["witnesses"]:
        note("checkpoint already holds a witness -- rewriting the report")
        write_out(st, nU, bpo, st["done"] >= nU, gate_lines, hard)
        print("WITNESS ALREADY RECORDED")
        return 0

    nchunks = (nU + CHUNK_U - 1) // CHUNK_U
    witness = None
    while st["chunk"] < nchunks:
        lo = st["chunk"] * CHUNK_U
        hi = min(nU, lo + CHUNK_U)
        c0 = time.time()
        witness = sweep_chunk(st, US, lo, hi)
        st["chunk"] += 1
        st["done"] = hi if witness is None else st["done"]
        save_state(st, nU)
        note(f"chunk {st['chunk']}/{nchunks}  U {hi:,}/{nU:,}  orbits "
             f"{st['orbits']:,}  q2wit {st['wit_q2']:,}  q4wit "
             f"{st['wit_q4']:,}  [{time.time() - c0:.0f}s chunk, "
             f"{time.time() - t0:.0f}s call]")
        if witness is not None:
            note("*** WITNESS FOUND -- EARLY EXIT ***")
            break
        if time.time() - t0 > budget:
            note("call budget reached; exiting cleanly (resumable)")
            break

    complete = witness is None and st["chunk"] >= nchunks
    if complete:
        assert st["orbits"] == bpo, \
            f"enumerated {st['orbits']} orbits, Burnside says {bpo}"
        assert st["mass"] == comb(32, 4) * comb(28, 4), \
            f"orbit-size sum {st['mass']} != 736,281,000"
        note("FULL-PASS COUNT CHECKS PASSED (Burnside + pair mass)")
    write_out(st, nU, bpo, complete, gate_lines, hard)
    if witness is not None:
        print("WITNESS FOUND -- EARLY EXIT")
        print(f"  A = {witness['A']}  B = {witness['B']}")
        print(f"  N(I_4) = {witness['NI'][4]} = {witness['fact4']}")
        print(f"  witness prime(s): {witness['adm4']}")
        return 0
    if complete:
        print(f"COMPLETE -- full pass, {st['orbits']:,} pair-orbits, "
              f"0 witnesses at q=4")
    else:
        print(f"INCOMPLETE -- chunk {st['chunk']}/{nchunks}, orbits "
              f"{st['orbits']:,}; rerun to resume")
    return 0


if __name__ == "__main__":
    sys.exit(main())
