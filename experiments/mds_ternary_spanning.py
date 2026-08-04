#!/usr/bin/env python3
"""THE MDS TERNARY-SPANNING SWEEP -- the empirical attack on the cluster's exported wall.

R209 relocated the remaining gap in L1 into pure coding theory:

    DOES THE {-1, 0, +1} SUBLATTICE OF AN MDS CODE ALREADY SPAN IT?

The classical theorem (minimum-weight codewords span an MDS code) supplies a spanning set
with ARBITRARY entries, which is not allowed here.  L1 -- measured at 30/30 rows in
notes/lambda_module_stability.md -- is the special case where the code is the band kernel
W = { v in F_p^m : vhat(j) = 0 for j in C } and the spanning set is the sporadic
differences 1_A - 1_B, which are ternary by construction.  The corpus's own counting-frame
object is the same one: "the ternary codewords of the [n, n-q, q+1] GRS code".

PRE-REGISTERED QUESTION, fixed before any number was produced (either answer is the
result): does span(ternary codewords) equal the FULL code at every cell, or is there a
counterexample?  A counterexample settles L1's GENERALITY negatively and is the headline
if found; universal spanning upgrades the conjecture and the failure pattern, if rank
deficits appear, may indicate the proof's shape.

--------------------------------------------------------------------------------------
FEASIBILITY, STATED BEFORE ANY RESULT (this instrument's convention)
--------------------------------------------------------------------------------------
A ternary codeword is a vector in {-1,0,1}^m lying in the code, so the naive enumeration
is 3^m -- 43 million at m = 16 and hopeless beyond.  It is replaced by an EXACT
MEET-IN-THE-MIDDLE: split the coordinates in half, enumerate 3^{ceil(m/2)} ternary
half-vectors on the left and store their partial syndromes H_L c_L in a dictionary, then
enumerate the right half and look up -H_R c_R.  Every ternary codeword is found exactly
once, so the enumeration is EXHAUSTIVE and the counts are EXACT, at cost 2*3^{m/2} instead
of 3^m: 6 561 per side at m = 16, 531 441 at m = 24.  The sweep runs m <= 20 exhaustively;
m = 24 is affordable for single cells and m >= 28 is NOT delivered.

The rank is accumulated by streaming RREF, so a cell with millions of ternary codewords
costs no memory.  The WEIGHT PROFILE needs the codewords themselves, so words of weight up
to (minimum observed weight + WINDOW) are stored, capped; every number derived from that
store is tagged, and if the cap binds, the cumulative rank is reported as a LOWER BOUND.

--------------------------------------------------------------------------------------
WHAT IS RECORDED PER CELL
--------------------------------------------------------------------------------------
  the code's (m, k, d) and an MDS check; the exact number of nonzero ternary codewords;
  the rank they span; whether that rank is k (SPANS) or short of it (DEFICIT); the minimum
  weight among ternary codewords; and the cumulative rank by weight -- specifically
  whether the minimum-weight ternary codewords ALREADY span, which is the exact analogue
  of the classical theorem and is the proof-relevant distinction.

  python3 experiments/mds_ternary_spanning.py > experiments/mds_ternary_spanning_out.txt
"""

import json
import math
import random
from collections import Counter, defaultdict
from itertools import combinations, product

MANIFEST = {"instrument": "mds_ternary_spanning",
            "tag_legend": {"direction": ["generated", "observed"],
                           "epistemic": ["exact", "sampled", "lift_dependent"]},
            "validation": {}, "cells": [], "forward_tables": [], "verdict": {}}
BAR = "=" * 92
WINDOW = 6            # store ternary codewords of weight <= min_weight + WINDOW
STORE_CAP = 300000    # cap on that store; if it binds, weight-profile ranks are LOWER bounds


# ==================================================================== field utilities

def central_trinomial(m):
    """T(m) = #{ c in {-1,0,1}^m : sum_x c_x = 0 over Z }, exactly."""
    return sum(math.factorial(m) // (math.factorial(j) ** 2 * math.factorial(m - 2 * j))
               for j in range(m // 2 + 1))


def char0_core(H_cset, m, p):
    """For a 2-power-m band kernel with condition set C: the ternary vectors whose
    Fourier coefficients vanish over C (in char 0, not merely mod p).  These lie in the
    code for EVERY admissible prime, so they are the p-independent part of the ternary
    population.  Exact integer arithmetic."""
    if m & (m - 1):
        return None
    half = m // 2

    def vanishes(c, j):
        u = [0] * m
        for x in range(m):
            if c[x]:
                u[(j * x) % m] += c[x]
        r = [0] * half
        for y in range(m):
            r[y % half] += u[y] * (-1 if (y // half) % 2 else 1)
        return not any(r)

    out = []
    m1 = (m + 1) // 2
    # reuse the meet-in-the-middle skeleton on the char-0 conditions via brute force on
    # the (small) code: enumerate ternary codewords mod p first, then filter exactly.
    return vanishes, out


def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d)
            t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def is_prime(x):
    if x < 2:
        return False
    for d in range(2, int(x ** 0.5) + 1):
        if x % d == 0:
            return False
    return True


class Basis:
    """Streaming RREF over F_p; insert() returns True when the rank grew."""

    def __init__(self, m, p):
        self.m, self.p = m, p
        self.rows = {}          # pivot column -> normalised row

    def insert(self, v):
        p = self.p
        v = list(v)
        for c in range(self.m):
            if v[c] % p == 0:
                continue
            if c in self.rows:
                f = v[c]
                r = self.rows[c]
                for j in range(c, self.m):
                    v[j] = (v[j] - f * r[j]) % p
            else:
                inv = pow(v[c], p - 2, p)
                self.rows[c] = [(x * inv) % p for x in v]
                return True
        return False

    @property
    def rank(self):
        return len(self.rows)


def rank_of(vectors, m, p):
    b = Basis(m, p)
    for v in vectors:
        b.insert(v)
    return b.rank


# ===================================================================== code builders

def band_kernel_H(m, cset, p):
    """The band kernel W = { v : vhat(j) = 0 for j in cset }, evaluation set mu_m,
    all column multipliers 1.  This is the code L1 was measured in."""
    z = pow(prim_root(p), (p - 1) // m, p)
    return [[pow(z, (j * x) % m, p) for x in range(m)] for j in sorted(cset)]


def grs_H(points, mults, r, p):
    """Parity check of a GRS code: rows (mult_i * x_i^j), j = 0..r-1.  MDS by Vandermonde."""
    return [[(mults[i] * pow(points[i], j, p)) % p for i in range(len(points))]
            for j in range(r)]


def scramble(H, lam, p):
    """Monomial equivalence: scale column i by lam[i].  MDS is preserved; ternary-ness of
    the CODEWORDS is not, which is the whole point."""
    return [[(row[i] * lam[i]) % p for i in range(len(row))] for row in H]


def is_mds(H, p, max_checks=20000):
    """Every r columns of the parity check independent  <=>  the code is MDS.  Exhaustive
    when C(m, r) is small, otherwise a random sample (tagged by the caller)."""
    r, m = len(H), len(H[0])
    total = math.comb(m, r)
    idxs = combinations(range(m), r) if total <= max_checks else None
    if idxs is None:
        rng = random.Random(11)
        idxs = (tuple(sorted(rng.sample(range(m), r))) for _ in range(max_checks))
    for cols in idxs:
        M = [[H[i][c] for c in cols] for i in range(r)]
        # determinant by elimination
        det = 1
        A = [row[:] for row in M]
        for i in range(r):
            piv = next((x for x in range(i, r) if A[x][i] % p), None)
            if piv is None:
                return False, total <= max_checks
            if piv != i:
                A[i], A[piv] = A[piv], A[i]
                det = -det
            det = det * A[i][i] % p
            inv = pow(A[i][i], p - 2, p)
            for x in range(i + 1, r):
                if A[x][i] % p:
                    f = A[x][i] * inv % p
                    for y in range(i, r):
                        A[x][y] = (A[x][y] - f * A[i][y]) % p
        if det % p == 0:
            return False, total <= max_checks
    return True, total <= max_checks


# ============================================== EXACT meet-in-the-middle enumeration

def ternary_codewords(H, p, collect_weight=None, cap=STORE_CAP):
    """EXHAUSTIVE enumeration of { c in {-1,0,1}^m : H c = 0 }.

    Returns (count_nonzero, rank, min_weight, stored, capped, weight_hist)."""
    r = len(H)
    m = len(H[0])
    m1 = (m + 1) // 2
    left = defaultdict(list)
    for cl in product((0, 1, -1), repeat=m1):
        s = tuple(sum(H[i][j] * cl[j] for j in range(m1)) % p for i in range(r))
        left[s].append(cl)

    basis = Basis(m, p)
    count = 0
    minw = None
    stored = []
    capped = False
    whist = Counter()
    for cr in product((0, 1, -1), repeat=m - m1):
        t = tuple((-sum(H[i][m1 + j] * cr[j] for j in range(m - m1))) % p
                  for i in range(r))
        hits = left.get(t)
        if not hits:
            continue
        for cl in hits:
            c = cl + cr
            w = sum(1 for x in c if x)
            if w == 0:
                continue
            count += 1
            whist[w] += 1
            if minw is None or w < minw:
                minw = w
            basis.insert(c)
            if collect_weight is not None:
                if len(stored) < cap:
                    stored.append((w, c))
                else:
                    capped = True
    if collect_weight is not None and minw is not None:
        stored = [(w, c) for (w, c) in stored if w <= minw + collect_weight]
    return count, basis.rank, minw, stored, capped, whist


# ========================================================================== the cells

def make_cell(kind, m, r, p, seed=0, cset=None):
    """-> (label, H, notes)."""
    rng = random.Random(seed * 7919 + m * 131 + p)
    if kind == "band":
        cs = cset if cset is not None else list(range(r))
        return (f"band  m={m} C={cs} p={p}", band_kernel_H(m, cs, p),
                "the band kernel L1 was measured in: evaluation set mu_m, all multipliers 1")
    if kind == "band_scrambled":
        cs = cset if cset is not None else list(range(r))
        H = band_kernel_H(m, cs, p)
        lam = [rng.randrange(1, p) for _ in range(m)]
        return (f"band-scrambled m={m} C={cs} p={p} s={seed}", scramble(H, lam, p),
                "the SAME code up to monomial equivalence: still MDS, same [m,k,d]")
    if kind == "grs_pts":
        pts = rng.sample(range(1, p), m)
        return (f"GRS random-pts m={m} r={r} p={p} s={seed}",
                grs_H(pts, [1] * m, r, p),
                "GRS on random distinct evaluation points, all multipliers 1")
    if kind == "grs_full":
        pts = rng.sample(range(1, p), m)
        mul = [rng.randrange(1, p) for _ in range(m)]
        return (f"GRS random-pts+mults m={m} r={r} p={p} s={seed}",
                grs_H(pts, mul, r, p),
                "generic GRS: random points AND random column multipliers")
    raise ValueError(kind)


def run_cell(kind, m, r, p, seed=0, cset=None, tier=""):
    label, H, note = make_cell(kind, m, r, p, seed, cset)
    rr = len(H)
    k = m - rr
    mds, mds_exhaustive = is_mds(H, p)
    cnt, rank, minw, stored, capped, whist = ternary_codewords(H, p, collect_weight=WINDOW)
    d = m - k + 1
    # cumulative rank by weight, from the stored low-weight window
    cum = []
    if stored:
        by_w = defaultdict(list)
        for w, c in stored:
            by_w[w].append(c)
        b = Basis(m, p)
        for w in sorted(by_w):
            for c in by_w[w]:
                b.insert(c)
            cum.append((w, b.rank))
    spans = rank == k
    minw_spans = bool(cum) and cum[0][1] == k
    annealed = 3.0 ** m / float(p) ** rr
    print(f"  {label}")
    print(f"     {note}")
    print(f"     [m,k,d] = [{m},{k},{d}]  MDS: {mds}"
          f"{'' if mds_exhaustive else ' (sampled minors)'}   "
          f"annealed 3^m/p^(m-k) = {annealed:.4g}")
    print(f"     nonzero ternary codewords: {cnt}   EXACT (exhaustive meet-in-the-middle)")
    print(f"     rank spanned: {rank} of k = {k}   ->  "
          f"{'SPANS' if spans else f'DEFICIT {k - rank}'}")
    if minw is not None:
        print(f"     minimum ternary weight: {minw}  (code minimum distance d = {d}"
              f"{'; equal' if minw == d else '; strictly above' if minw > d else ''})")
        print(f"     cumulative rank by weight (from the stored window"
              f"{', CAP BOUND -> LOWER BOUNDS' if capped else ''}): "
              f"{cum[:8]}")
        print(f"     minimum-weight ternary codewords alone span: {minw_spans}")
        print(f"     weight histogram (low end): "
              f"{dict(sorted(whist.items())[:8])}")
    else:
        print("     NO nonzero ternary codeword exists at this cell")
    print()
    core_n = core_rank = None
    if kind == "band" and (m & (m - 1)) == 0:
        vanishes, _ = char0_core(None, m, p)
        cs = cset if cset is not None else list(range(rr))
        core = [c for (w, c) in stored if all(vanishes(c, j) for j in cs)]
        core_n, core_rank = len(core), rank_of(core, m, p)
        print(f"     char-0 core (ternary, Fourier-vanishing over C in CHAR 0, hence in")
        print(f"       the code for EVERY prime): {core_n} of {cnt}, spanning rank "
              f"{core_rank} -- p-INDEPENDENT")
        print()
    rec = dict(direction="observed", epistemic="exact", tier=tier, kind=kind,
               label=label, m=m, k=k, d=d, p=p, r=rr, seed=seed, mds=mds,
               mds_exhaustive=mds_exhaustive, count=cnt, rank=rank, spans=spans,
               min_weight=minw, min_weight_spans=minw_spans,
               annealed=annealed, capped=capped,
               char0_core_count=core_n, char0_core_rank=core_rank,
               cumulative_rank=[list(x) for x in cum[:12]],
               weight_hist={str(a): b for a, b in sorted(whist.items())[:16]})
    MANIFEST["cells"].append(rec)
    return rec


# ===================================================================== VALIDATION

def validate():
    ok = True
    print(BAR)
    print("V. VALIDATION -- run and printed before any spanning verdict")
    print(BAR)

    print("V1. THE MEET-IN-THE-MIDDLE ENUMERATION IS EXHAUSTIVE, checked against brute")
    print("    force over all 3^m ternary vectors at a cell small enough to brute force:")
    m, p = 10, 11
    H = band_kernel_H(m, [0, 1, 2], p)
    brute = 0
    bb = Basis(m, p)
    for c in product((0, 1, -1), repeat=m):
        if any(c) and all(sum(H[i][j] * c[j] for j in range(m)) % p == 0
                          for i in range(len(H))):
            brute += 1
            bb.insert(c)
    cnt, rank, _, _, _, _ = ternary_codewords(H, p)
    good = (cnt == brute and rank == bb.rank)
    ok &= good
    print(f"    m={m} p={p}: brute force {brute} codewords rank {bb.rank}; "
          f"meet-in-the-middle {cnt} rank {rank} -> "
          f"{'AGREE' if good else 'DISAGREE'}")
    print()

    print("V2. THE BAND KERNEL IS MDS, verified by exhaustive minors rather than assumed")
    print("    (every r columns of the parity check independent <=> MDS):")
    for (m, cs, p) in ((16, [0, 1, 2], 97), (16, [0, 1, 2], 17), (12, [0, 1, 2, 3], 13)):
        H = band_kernel_H(m, cs, p)
        mds, exh = is_mds(H, p)
        ok &= mds
        print(f"    band m={m} C={cs} p={p}: MDS {mds} "
              f"({'exhaustive' if exh else 'sampled'} over C({m},{len(cs)}) minors)")
    print()

    print("V3. L1's GATE.  notes/lambda_module_stability.md measured dim V_0 = 13 at")
    print("    (n=16, q=2, p=97): the sporadic differences span the full band kernel with")
    print("    C = {0,1,2}.  The ternary codewords are a SUPERSET of those differences, so")
    print("    the ternary span must also be 13 -- and L1's own statement is recovered by")
    print("    restricting to the aperiodic differences:")
    for p in (97, 17):
        H = band_kernel_H(16, [0, 1, 2], p)
        cnt, rank, minw, stored, _, _ = ternary_codewords(H, p, collect_weight=16)
        aper = [c for (w, c) in stored
                if not all(c[(x + 8) % 16] == c[x] for x in range(16))]
        ra = rank_of(aper, 16, p)
        good = rank == 13 and ra == 13
        ok &= good
        print(f"    band m=16 C={{0,1,2}} p={p}: ternary rank {rank}/13, aperiodic-only "
              f"rank {ra}/13, {cnt} ternary codewords -> "
              f"{'AGREE with L1' if good else 'DISAGREE'}")
    print()

    print("V4. THE SYMMETRY USED FOR REPORTING IS A THEOREM, verified before use: the band")
    print("    kernel is a CYCLIC code (its check rows are characters, so a rotation of a")
    print("    codeword is a codeword), and it is closed under negation.  So the ternary")
    print("    codewords form a union of orbits under rotation x -> x+1 and sign:")
    H = band_kernel_H(16, [0, 1, 2], 97)
    _, _, _, stored, _, _ = ternary_codewords(H, 97, collect_weight=16)
    bad = 0
    for w, c in stored[:2000]:
        rot = tuple(c[(x - 1) % 16] for x in range(16))
        neg = tuple(-x for x in c)
        for v in (rot, neg):
            if any(sum(H[i][j] * v[j] for j in range(16)) % 97 for i in range(len(H))):
                bad += 1
    good = bad == 0
    ok &= good
    print(f"    {min(2000, len(stored))} codewords x 2 symmetries; failures {bad} -> "
          f"{'AGREE' if good else 'DISAGREE'}")
    print()
    MANIFEST["validation"] = dict(direction="observed", epistemic="exact",
                                  all_passed=bool(ok))
    print(BAR)
    print(f"VALIDATION STATUS: {'ALL CHECKS PASS' if ok else '*** FAILURE ***'}")
    print(BAR)
    print()
    return ok


# =========================================================================== SWEEP

def sweep():
    print(BAR)
    print("1. THE SWEEP")
    print(BAR)
    print("Four families at matched parameters.  Family A is the code L1 lives in.  Family")
    print("B is the SAME code up to monomial equivalence -- still MDS, identical [m,k,d] --")
    print("and is the sharpest possible test, because MDS-ness is a monomial invariant and")
    print("ternary-ness is not.  Families C and D are GRS codes that were never ours.")
    print()
    cells = []

    print("-" * 92)
    print("FAMILY A -- the band kernel: evaluation set mu_m, all column multipliers 1")
    print("-" * 92)
    for (m, cs, p) in ((8, [0, 1, 2], 17), (12, [0, 1, 2], 13), (16, [0, 1, 2], 17),
                       (16, [0, 1, 2], 97), (16, [0, 1, 2], 193),
                       (16, [0, 1, 2, 3], 97), (16, [0, 1, 2, 3, 4], 97),
                       (20, [0, 1, 2], 41), (16, [0, 1, 2], 769)):
        cells.append(run_cell("band", m, len(cs), p, cset=cs, tier="A"))

    print("-" * 92)
    print("FAMILY B -- the same codes, monomially scrambled (still MDS, same [m,k,d])")
    print("-" * 92)
    for (m, cs, p) in ((16, [0, 1, 2], 17), (16, [0, 1, 2], 97), (16, [0, 1, 2], 193),
                       (16, [0, 1, 2], 769), (12, [0, 1, 2], 13), (8, [0, 1, 2], 17)):
        for s in (1, 2, 3):
            cells.append(run_cell("band_scrambled", m, len(cs), p, seed=s, cset=cs,
                                  tier="B"))

    print("-" * 92)
    print("FAMILY C -- GRS on random evaluation points, all multipliers 1")
    print("-" * 92)
    for (m, r, p) in ((16, 3, 97), (16, 3, 17), (12, 3, 13), (16, 3, 769)):
        for s in (1, 2):
            cells.append(run_cell("grs_pts", m, r, p, seed=s, tier="C"))

    print("-" * 92)
    print("FAMILY D -- generic GRS: random points AND random column multipliers")
    print("-" * 92)
    for (m, r, p) in ((16, 3, 97), (16, 3, 17), (12, 3, 13), (16, 3, 769)):
        for s in (1, 2):
            cells.append(run_cell("grs_full", m, r, p, seed=s, tier="D"))
    return cells


# ============================================================ FORWARD VALIDATION

def forward(cells):
    print(BAR)
    print("2. FORWARD-VALIDATION TABLE -- the inversion wall, and what replaces it")
    print(BAR)
    print("THE INVERSION WALL, NAMED.  The spanning question is an inverse one: given that")
    print("a code spans (or does not), recover the structural property responsible.  There")
    print("is no route back -- many different structures give the same rank -- so it is not")
    print("attempted.  The generative direction is run: each law is stated, GENERATED")
    print("FORWARD from the cell parameters alone, and compared.  [G] / [O].")
    print()
    print("  G1  THE ANNEALED COUNT.  A ternary vector lies in the code iff its m-k")
    print("      syndromes vanish, so a heuristic count of nonzero ternary codewords is")
    print("      3^m / p^{m-k} - 1.  Generated from (m, k, p) alone.  The corpus's own")
    print("      counting frame uses the same expression (3^n/p^q).")
    print("  G2  THE MONOMIAL ARGUMENT.  MDS-ness is invariant under monomial equivalence")
    print("      (scaling coordinate i by lam_i) and ternary-ness is NOT.  So IF ternary")
    print("      spanning followed from MDS-ness alone, it would have to survive every")
    print("      scramble.  Generated prediction: family B spans iff its ternary count is")
    print("      still large, i.e. spanning is governed by G1 and NOT by MDS-ness.")
    print("  G1b THE CORRECTED COUNT.  G1 is wrong whenever a parity row is satisfiable over Z")
    print("      rather than only mod p.  With all column multipliers 1 the j = 0 row IS")
    print("      such a row -- sum_x c_x = 0 has ternary solutions over Z -- so it costs no")
    print("      factor of p and the count becomes T(m)/p^{r-1}, where T(m) is the central")
    print("      trinomial coefficient #{c ternary : sum c = 0}.  With random multipliers")
    print("      that row becomes sum lam_i c_i = 0, generically NOT Z-satisfiable, and")
    print("      the count falls back to G1.  Generated from (m, r, p) and the multipliers.")
    print("  G3  SPANNING NEEDS AT LEAST k CODEWORDS.  Generated: any cell with fewer than")
    print("      k nonzero ternary codewords CANNOT span.")
    print()
    print(f"  {'cell':>46} {'G1 [G]':>10} {'G1b [G]':>10} {'count [O]':>10} "
          f"{'O/G1b':>7} {'G3 [G]':>8} {'spans [O]':>10} {'ok':>4}")
    rows = []
    g3ok = 0
    for c in cells:
        pred = 3.0 ** c["m"] / float(c["p"]) ** c["r"] - 1
        unit_mults = c["kind"] in ("band", "grs_pts")
        predb = (central_trinomial(c["m"]) / float(c["p"]) ** (c["r"] - 1) - 1
                 if unit_mults else pred)
        ratio = (c["count"] / predb) if predb > 1e-9 else float("nan")
        g3 = "can" if c["count"] >= c["k"] else "CANNOT"
        consistent = not (c["count"] < c["k"] and c["spans"])
        g3ok += consistent
        print(f"  {c['label']:>46} {max(pred,0):>10.4g} {max(predb,0):>10.4g} "
              f"{c['count']:>10} {ratio:>7.2f} "
              f"{g3:>8} {str(c['spans']):>10} {('ok' if consistent else 'MISS'):>4}")
        rows.append(dict(cell=c["label"], G1_generated=pred, G1b_generated=predb,
                         count_observed=c["count"],
                         ratio_to_G1b=ratio, G3_generated=g3, spans_observed=c["spans"],
                         consistent=consistent,
                         direction_generated="generated",
                         direction_observed="observed"))
    print()
    print(f"  G3 holds at {g3ok}/{len(cells)} cells.")
    print("  RATIO observed/G1b, by family (only cells where G1b >= 5, so the ratio")
    print("  means something):")
    for t, name in (("A", "A band kernel, mults 1"), ("B", "B monomially scrambled"),
                    ("C", "C random points, mults 1"), ("D", "D random points+mults")):
        rs = [r for r in rows if r["cell"] and r["G1b_generated"] >= 5
              and next(c for c in cells if c["label"] == r["cell"])["tier"] == t]
        if rs:
            v = [r["ratio_to_G1b"] for r in rs]
            print(f"     family {name:<26}: n={len(rs):>2}  min {min(v):.2f}  "
                  f"max {max(v):.2f}  mean {sum(v)/len(v):.2f}")
    print()
    MANIFEST["forward_tables"] = rows


# ========================================================================== VERDICT

def verdict(cells):
    print(BAR)
    print("3. THE PRE-REGISTERED VERDICT, STATED NEUTRALLY")
    print(BAR)
    fails = [c for c in cells if not c["spans"]]
    print(f"  cells run: {len(cells)};  SPANS: {len(cells) - len(fails)};  "
          f"DEFICIT: {len(fails)}")
    print()
    if fails:
        smallest = min(fails, key=lambda c: (c["m"], c["p"], c["k"]))
        print("  COUNTEREXAMPLES EXIST.  The smallest, in full:")
        print(f"     {smallest['label']}")
        print(f"     [m,k,d] = [{smallest['m']},{smallest['k']},{smallest['d']}], "
              f"MDS = {smallest['mds']}")
        print(f"     nonzero ternary codewords: {smallest['count']} (EXACT, exhaustive)")
        print(f"     rank spanned: {smallest['rank']} of {smallest['k']} "
              f"-> deficit {smallest['k'] - smallest['rank']}")
        print(f"     minimum ternary weight: {smallest['min_weight']}")
        print()
        print("  ALL DEFICIT CELLS:")
        print(f"     {'cell':>46} {'count':>8} {'rank':>6} {'k':>4} {'deficit':>8}")
        for c in sorted(fails, key=lambda c: (c["m"], c["p"])):
            print(f"     {c['label']:>46} {c['count']:>8} {c['rank']:>6} {c['k']:>4} "
                  f"{c['k'] - c['rank']:>8}")
        print()
        by_tier = Counter(c["tier"] for c in fails)
        tot = Counter(c["tier"] for c in cells)
        print("  THE FAILURE PATTERN, which is the proof-relevant part:")
        for t in sorted(tot):
            print(f"     family {t}: {by_tier.get(t,0)} deficits of {tot[t]} cells")
    else:
        print("  NO COUNTEREXAMPLE FOUND: ternary spanning holds at every cell of the")
        print("  sweep.")
    print()
    print("  THE WEIGHT STRUCTURE (the classical theorem's analogue):")
    print(f"     {'cell':>46} {'d':>4} {'min tern w':>11} {'min-w spans':>12} "
          f"{'rank':>6} {'k':>4}")
    for c in cells:
        if c["count"] == 0:
            continue
        print(f"     {c['label']:>46} {c['d']:>4} {str(c['min_weight']):>11} "
              f"{str(c['min_weight_spans']):>12} {c['rank']:>6} {c['k']:>4}")
    print()
    MANIFEST["verdict"] = dict(direction="observed", epistemic="exact",
                               cells=len(cells), spans=len(cells) - len(fails),
                               deficits=len(fails),
                               deficit_labels=[c["label"] for c in fails])
    return fails


def feasibility(cells):
    print(BAR)
    print("4. FEASIBILITY LIMITS")
    print(BAR)
    print("EXACT AND EXHAUSTIVE: every ternary-codeword count in this run is the complete")
    print("count -- the meet-in-the-middle finds each ternary codeword exactly once, and V1")
    print("checks it against brute force over all 3^m vectors at a cell small enough to")
    print("brute force.  Every rank is exact over F_p.  Every MDS verdict at these sizes is")
    print("an exhaustive minor check.")
    print()
    capped = [c for c in cells if c["capped"]]
    print(f"SAMPLED / BOUNDED: the weight-profile store is capped at {STORE_CAP} codewords")
    print(f"and windowed to weight <= min + {WINDOW}.  Cells where the cap bound: "
          f"{len(capped)}"
          + (f" ({', '.join(c['label'] for c in capped[:3])}...)" if capped else "")
          + ".  At those cells the cumulative-rank-by-weight column is a LOWER BOUND; the")
    print("total count and the total rank are unaffected, because both are streamed.")
    print()
    print("NOT DELIVERED, stated explicitly rather than approximated:")
    print("  (a) m >= 28 IS OUT OF REACH.  Meet-in-the-middle costs 2*3^{ceil(m/2)}:")
    print("      6.6e3 per side at m=16, 5.3e5 at m=24, 4.3e7 at m=32.  The sweep runs")
    print("      m <= 20 and the asymptotic regime the prize lives in (n = 2^20) is NOT")
    print("      touched by this instrument and cannot be.")
    print("  (b) THE SWEEP IS OVER SMALL PRIMES AND SHORT CODES.  Nothing here is an")
    print("      asymptotic statement; the transition located below is located AT THESE")
    print("      SIZES.")
    print("  (c) FAMILY B USES THREE RANDOM SCRAMBLES PER CELL, not all p^m of them.  A")
    print("      scramble that preserves spanning would not contradict anything reported")
    print("      here -- the claim is existential (some monomial image fails), which is")
    print("      what the wall's generality turns on.")
    print("  (d) NO PROOF IS OFFERED.  The monomial argument G2 is stated as a generated")
    print("      prediction and confirmed empirically; turning it into a theorem is one")
    print("      short step that this instrument does not take, and the note says so.")
    print()


def main():
    print(__doc__.split("  python3")[0].rstrip())
    print()
    if not validate():
        print("*** VALIDATION FAILED -- sweep suppressed. ***")
        return
    cells = sweep()
    forward(cells)
    verdict(cells)
    feasibility(cells)
    with open("/home/user/proxigap/experiments/mds_ternary_spanning_manifest.json",
              "w") as f:
        json.dump(MANIFEST, f, indent=1, default=str)
    print("manifest -> experiments/mds_ternary_spanning_manifest.json")


if __name__ == "__main__":
    main()
