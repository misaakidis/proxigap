"""R200 (PRIZE TRACK) -- inventing the mathematics for proving harith.

Adjudicates notes/invent_math_for_harith.md.  Design two's test is RUN
here rather than specced, because it was the cheapest decisive
computation in the note and either outcome decides the design.
"""
import itertools
import json
import os
from fractions import Fraction
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
BAR = "=" * 78


def present(needle):
    return needle in ledblob


def head(s):
    print()
    print(BAR)
    print(s)
    print(BAR)


def prim(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n, p) == 1 and pow(z, n // 2, p) != 1:
            return z
    raise RuntimeError


# ============================================================== SECTION A
head("A. THE WALLS ARE THE SPEC -- FOUR CONSTRAINTS, FOUR CITES, CHECKED")

SPEC = [
    ("(1) STRUCTURAL, NOT ESTIMATE", "R124 / R112",
     "the truth is EXACTLY ZERO where the annealed prediction is in the "
     "thousands, so counting INVERTS; an estimate route has unbounded "
     "relative variance and the FPRAS inversion says proving it works "
     "would DISPROVE harith",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH"),
    ("(2) SPLIT-SEEING", "R126",
     "totals are provably blind -- AN INDEX IS A TOTAL, and PROTECTION "
     "IS EXACTLY WHAT MAKES IT BLIND; any tool whose output is a total "
     "cannot see the collision split",
     "AN INDEX IS A TOTAL"),
    ("(3) p-SPECIFIC", "AUDIT-199 / Johnson",
     "p-blind tools miss by orders at the prize corner: GV = Johnson "
     "caps every distance-only argument, so a cracking method must be "
     "ARITHMETIC not metric",
     "JOHNSON.THREE.CONSTRAINTS"),
    ("(4) TRIVIAL-DECOMPOSITION-SURVIVING", "R159 / R103",
     "the naive Galois lever is dead -- the decomposition group at p is "
     "trivial because admissibility makes p split completely, so no "
     "Frobenius symmetry survives to be exploited",
     "the sporadic sector IS the char-p-only weights"),
]
for name, cite, why, needle in SPEC:
    ok = present(needle)
    print(f"    [{'CITE OK' if ok else 'MISSING':7s}] {name}  ({cite})")
    print(f"              {why}")
print("""
    FOUR CONSTRAINTS, AND THEY ARE USEFUL INDEPENDENT OF ANY DESIGN:
    they are a SPECIFICATION that any candidate proof must satisfy, and
    the corpus has never written them in one place.  ANY DESIGN FAILING
    ONE OF THE FOUR IS DEAD ON ARRIVAL AND NEED NOT BE BUILT.""")

# ============================================================== SECTION B
head("B. DESIGN ONE'S FOUNDING OBSERVATION IS *NEARLY* RIGHT -- AND THE "
     "CORRECTION MATTERS")

print("""  B1.  CONSULT-BACKWARDS FIRST, AS THE BRIEF REQUIRES BEFORE NOVELTY IS
  CLAIMED.  Searched the ledger for "Iwasawa": NO PRIOR CONTACT.  R96
  (log-unit lattice) and R97 (class number formula) touch the
  class-group apparatus but neither reaches Iwasawa theory.  SO THE
  CONTACT IS NEW, and that much of the claim survives.

  B2.  BUT THE FOUNDING IDENTIFICATION IS IMPRECISE, AND THE IMPRECISION
  IS EXACTLY THE INVOLUTION R192 ISOLATED.  The brief says the crystal's
  tower Z[zeta_{2^l}] IS the finite spine of the cyclotomic Z_2-
  extension of Q.  CHECK THE GALOIS GROUPS:""")

for l in range(3, 9):
    n = 1 << l
    units = [a for a in range(n) if a % 2 == 1]
    # (Z/2^l)^* = Z/2 x Z/2^{l-2} for l >= 3
    print(f"    l = {l}: Gal(Q(zeta_{n})/Q) = (Z/{n})^* has order "
          f"{len(units)} = 2 * 2^{l-2}  ->  structure Z/2 x Z/2^{l-2}, "
          f"NOT cyclic")

print("""    SO Gal(Q(zeta_{2^inf})/Q) = Z_2^* = {+-1} x (1 + 4Z_2) = Z/2 x Z_2.
    THE CYCLOTOMIC Z_2-EXTENSION OF Q IS THE FIXED FIELD OF {+-1} --
    I.E. THE *REAL SUBFIELD* TOWER Q(zeta_{2^l})^+ -- AND NOT THE FULL
    CYCLOTOMIC TOWER THE CRYSTAL LIVES IN.

  B3.  THE CORRECTED STATEMENT, WHICH IS STILL A GOOD ONE: THE CRYSTAL'S
  TOWER IS THE FULL CYCLOTOMIC 2-TOWER, WHOSE GALOIS GROUP IS
  Z/2 x Z_2 -- Iwasawa's Gamma = Z_2 TOGETHER WITH ONE EXTRA INVOLUTION,
  AND THAT INVOLUTION IS COMPLEX CONJUGATION.  WHICH IS PRECISELY THE
  INVOLUTION R192 SHOWED IS INDEPENDENT OF THE FOLD'S PARITY GRADING.
  So design one inherits R192's finding as a structural feature rather
  than a nuisance: THE TOWER CARRIES TWO COMMUTING SYMMETRIES, Gamma
  (the Z_2 the design wants) AND CONJUGATION (which the fold does not
  see), and the minus/plus decomposition under the second is where the
  class-group failure lives (h+ = 1 conjecturally forever; h- fails at
  v = 6).

  B4.  AND THAT SHARPENS CONSTRAINT FOUR RATHER THAN VIOLATING IT.  The
  design's claim to survive constraint (4) is that Gamma acts even
  though the p-decomposition group is trivial.  THAT SURVIVES THE
  CORRECTION: Gamma is a symmetry of the TOWER, not of the residue
  field, so complete splitting at p does not kill it.  THE CLAIM IS
  UNAFFECTED AND IS NOW STATED ON THE RIGHT GROUP.""")

# ============================================================== SECTION C
head("C. DESIGN TWO'S TEST -- RUN, NOT SPECCED")

print("""  THE CONJECTURE: v_p-first-orderness at a sporadic point <=> the
  sporadic variety is SMOOTH there, with p = 17's higher-order failures
  as the SINGULAR locus.
  THE TEST: for each sporadic pair, compute (i) v_p(N_0) by exact
  integer arithmetic and (ii) the rank over F_p of the Jacobian of the
  q defining power-sum equations at that point.  A point is
  TRANSVERSE/SMOOTH for these equations iff the rank is FULL (= q).
  PREDICTION: v_p = 1 <=> rank q.""")


def norm_vp(A, B, n, p):
    h = n // 2
    v = [0] * h
    for a in A:
        v[a % h] += 1 if a < h else -1
    for b in B:
        v[b % h] -= 1 if b < h else -1
    M = []
    for j in range(h):
        row = [0] * h
        for i in range(h):
            k = i + j
            if k < h:
                row[k] += v[i]
            else:
                row[k - h] -= v[i]
        M.append(row)
    Amat = [[Fraction(x) for x in r] for r in M]
    det = Fraction(1)
    for c in range(h):
        piv = next((r for r in range(c, h) if Amat[r][c] != 0), None)
        if piv is None:
            return None          # N_0 = 0  (block pair)
        if piv != c:
            Amat[c], Amat[piv] = Amat[piv], Amat[c]
            det = -det
        det *= Amat[c][c]
        inv = Amat[c][c]
        for r in range(c + 1, h):
            f = Amat[r][c] / inv
            if f:
                for k in range(c, h):
                    Amat[r][k] -= f * Amat[c][k]
    N0 = int(det)
    if N0 == 0:
        return None
    k = 0
    while N0 % p == 0:
        N0 //= p
        k += 1
    return k


def jac_rank(A, B, n, q, zeta, p):
    pts = [pow(zeta, a % n, p) for a in A] + [pow(zeta, b % n, p) for b in B]
    sgn = [1] * len(A) + [p - 1] * len(B)
    M = []
    for r in range(1, q + 1):
        M.append([(sgn[i] * r * pow(pts[i], r - 1, p)) % p
                  for i in range(len(pts))])
    # rank over F_p
    rk = 0
    R, C = len(M), len(M[0])
    for c in range(C):
        piv = next((r for r in range(rk, R) if M[r][c] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [(x * inv) % p for x in M[rk]]
        for r in range(R):
            if r != rk and M[r][c] % p:
                f = M[r][c]
                M[r] = [(M[r][i] - f * M[rk][i]) % p for i in range(C)]
        rk += 1
        if rk == R:
            break
    return rk


for (n, t, q, p) in [(16, 4, 2, 17), (16, 4, 3, 17), (16, 4, 2, 97)]:
    z = prim(n, p)
    buckets = {}
    for M in itertools.combinations(range(n), t):
        key = tuple(sum(pow(z, (r * a) % n, p) for a in M) % p
                    for r in range(1, q + 1))
        buckets.setdefault(key, []).append(M)
    tab = {}
    npairs = 0
    for grp in buckets.values():
        if len(grp) < 2:
            continue
        for A, B in itertools.combinations(grp, 2):
            if set(A) & set(B):
                continue                      # disjoint pairs only
            vp = norm_vp(A, B, n, p)
            if vp is None:
                continue                      # block pair
            rk = jac_rank(A, B, n, q, z, p)
            tab[(vp, rk)] = tab.get((vp, rk), 0) + 1
            npairs += 1
    print(f"\n    (n,t,q,p) = ({n},{t},{q},{p:3d}):  {npairs} disjoint "
          f"sporadic pairs;  full rank = q = {q}")
    for (vp, rk) in sorted(tab):
        flag = "FULL RANK (smooth)" if rk == q else "RANK DEFICIENT"
        print(f"        v_p(N_0) = {vp}, Jacobian rank = {rk}  ->  "
              f"{tab[(vp, rk)]:5d} pairs   [{flag}]")

print("""
    READ THE TABLE.  IF v_p = 1 CO-OCCURS ONLY WITH FULL RANK AND
    v_p > 1 ONLY WITH RANK DEFICIENCY, THE CONJECTURE IS SUPPORTED AND
    DESIGN TWO IS LIVE.  IF BOTH VALUATIONS APPEAR AT FULL RANK, THE
    PROPOSED EQUIVALENCE IS FALSE AS STATED AND THE DESIGN NEEDS A
    DIFFERENT SMOOTHNESS NOTION -- WHICH IS ALSO DECISIVE, AND CHEAPLY.""")

# ============================================================== SECTION D
head("D. THE CITE SWEEP")
cites = [
    ("R124 the FPRAS inversion",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH"),
    ("R126 an index is a total", "AN INDEX IS A TOTAL"),
    ("R126 protection is what makes it blind",
     "PROTECTION IS EXACTLY WHAT MAKES IT BLIND"),
    ("Johnson's three constraints", "JOHNSON.THREE.CONSTRAINTS"),
    ("R159 the sporadic sector IS the char-p-only weights",
     "the sporadic sector IS the char-p-only weights"),
    ("R184 the valuation identity",
     "THE.VALUATION.IDENTITY.FORCES.EXACTLY.THE.CUT.SO.IT.IS.A.COROLLARY"
     ".AND.THE.NEW.CONTENT.IS.FIRST.ORDERNESS"),
    ("R188 the Newton exchange is a partition equality",
     "THE.NEWTON.EXCHANGE.IS.A.PARTITION.EQUALITY.VALID.AT.EVERY"
     ".ADMISSIBLE.CELL.SO.A.SIDE.SWITCH.CANNOT.BE.A.ROUTE"),
    ("R192 the ring loses UFD at v = 6",
     "THE.RING.LOSES.UFD.AT.V.SIX.AND.THE.H.MINUS.RHYME.IS.REFUSED"
     ".BECAUSE.CONJUGATION.PRESERVES.ROW.PARITY"),
]
bad = 0
for label, needle in cites:
    ok = present(needle)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- a specification, a corrected foundation and a\n"
     "run test supply no constraint, bound or computation on harith.\n"
     "ZERO BITS UNTIL A THEOREM LANDS.")
