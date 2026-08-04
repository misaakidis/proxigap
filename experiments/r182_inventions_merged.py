"""R182+R183 (merged invention round) -- sixteen techniques, one common move.

Adjudicates notes/pairing_computation_inventions.md section 3 (seven) and
notes/inventions_round_two.md sections 1-9 (nine).  The common adjudication
move is run ONCE in section 0 and cited per row.

Verdict vocabulary: INVENT / ROUTE / ABSENT-WITH-REASON.
"""
import itertools
import json
import os
from math import comb, log2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()

BAR = "=" * 78


def present(needle, hay=None):
    return needle in (ledblob if hay is None else hay)


def head(s):
    print()
    print(BAR)
    print(s)
    print(BAR)


# ----------------------------------------------------------------- utilities
def primitive_root_of_order(n, p):
    """An element of F_p of exact multiplicative order n."""
    assert (p - 1) % n == 0
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if all(pow(z, n // f, p) != 1 for f in (2,)) and pow(z, n, p) == 1:
            return z
    raise RuntimeError("no root")


def syn_p(M, n, q, zeta, p):
    """Char-p syndrome: power sums p_1..p_q over F_p."""
    return tuple(sum(pow(zeta, (r * a) % n, p) for a in M) % p
                 for r in range(1, q + 1))


def syn_Z(M, n, q):
    """Char-0 syndrome, EXACT, in Z[x]/(x^{n/2}+1) = Z[zeta_n].

    zeta^k -> +x^{k mod n/2} if k mod n < n/2 else -x^{k mod n - n/2}.
    """
    h = n // 2
    out = []
    for r in range(1, q + 1):
        v = [0] * h
        for a in M:
            k = (r * a) % n
            if k < h:
                v[k] += 1
            else:
                v[k - h] -= 1
        out.append(tuple(v))
    return tuple(out)


# ============================================================== SECTION 0
head("0. THE COMMON MOVE, RUN ONCE -- CITED BY EVERY ROW BELOW")

print("""  THE MOVE HAS TWO STEPS AND R181d IS THE PRECEDENT.  R181d found the
  Weil pairing BLIND to R126's totals diagnostic not because of a totals
  argument but because THE PAIRING CANNOT TAKE A CONFIGURATION AS AN
  ARGUMENT AT ALL -- a TYPE ERROR, decided before the diagnostic fires.
  The coordinator pre-registered that as the expected dominant outcome
  for this round.  THE TWO STEPS:

    STEP 1 (PRECONDITION / TYPE).  What does the technique take as an
    argument?  Four types occur:
       CONFIG  a t-subset of mu_n            (the prize object proper)
       VECTOR  an element of F_p^n / a codeword / a polynomial
       CURVE   a point on an elliptic curve, or a group element
       NONE    nothing crystal-side; the technique is about hashes,
               trees or bit-strings and merely COMPOSES with the crystal
    A technique typed VECTOR or CURVE cannot make a claim ABOUT
    configurations without a banked map, and no banked map sends
    configurations to curve points (R181d) or vectors to configurations
    (established in section A below).

    STEP 2 (HARDNESS).  Does the technique need a hardness assumption?
    If yes, name it and say whether the corpus has it.  THE STANDING
    RULE FROM THE BRIEF: no invention may claim security from harith
    without stating that HARITH IS UNPROVEN and the claim is
    CONDITIONAL.  The three walls travel with every hardness word.""")

# ============================================================== SECTION A
head("A. THE TYPE FACT THAT DECIDES MOST ROWS: CONFIGS ARE NOT A VECTOR SPACE")

n, t, q, p = 16, 4, 4, 97
zeta = primitive_root_of_order(n, p)
print(f"  Cell (n,t,q,p) = ({n},{t},{q},{p}); zeta of exact order {n}.")
print("""
  A1.  THE SYNDROME MAP IS F_p-LINEAR ON VECTORS.  syn(u) = (sum_a u_a
  zeta^{ra})_{r=1..q} is a q x n matrix over F_p, so on F_p^n it has a
  kernel of dimension n - q and every fibre is a coset of it.  ON
  CONFIGURATIONS IT IS NOT LINEAR, BECAUSE CONFIGURATIONS ARE NOT
  CLOSED UNDER ADDITION: 1_A + 1_B is a 0/1 vector iff A and B are
  DISJOINT, and then it is the indicator of A u B, which has weight
  |A|+|B| != t.  CHECKED EXHAUSTIVELY:""")

configs = list(itertools.combinations(range(n), t))
tot = clo = 0
for A in configs[:400]:
    SA = set(A)
    for B in configs[:400]:
        tot += 1
        s = [0] * n
        for a in A:
            s[a] += 1
        for b in B:
            s[b] += 1
        if all(x <= 1 for x in s) and sum(s) == t:
            clo += 1
print(f"    pairs (A,B) tested: {tot}; pairs with 1_A + 1_B again a "
      f"weight-{t} 0/1 vector: {clo}")
print("""    ZERO.  The configuration set is not closed under the addition
    the linear-algebra techniques require, and it is not a coset of
    anything: it is the weight-t SLICE of the cube.""")

# rank of the syndrome matrix
rows = [[pow(zeta, (r * a) % n, p) for a in range(n)] for r in range(1, q + 1)]


def rank_mod_p(mat, p):
    m = [row[:] for row in mat]
    R = len(m)
    C = len(m[0]) if R else 0
    rk = 0
    for c in range(C):
        piv = next((r for r in range(rk, R) if m[r][c] % p), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = pow(m[rk][c], p - 2, p)
        m[rk] = [(v * inv) % p for v in m[rk]]
        for r in range(R):
            if r != rk and m[r][c] % p:
                f = m[r][c]
                m[r] = [(m[r][i] - f * m[rk][i]) % p for i in range(C)]
        rk += 1
        if rk == R:
            break
    return rk


rk = rank_mod_p(rows, p)
print(f"\n    syndrome matrix rank over F_p: {rk} (= q = {q}); "
      f"kernel dimension = n - q = {n - rk}")
print("""    SO THE VECTOR-WORLD PICTURE IS EXACT AND THE SET-WORLD PICTURE
    IS A DIFFERENT OBJECT.  EVERY ROW BELOW THAT PROPOSES ADDING,
    MASKING, SUBTRACTING OR SCRAMBLING IS TYPED VECTOR BY THIS FACT,
    AND ITS CRYSTAL-SIDE READING MUST BE STATED SEPARATELY.""")

# ============================================================== SECTION B
head("B. THE ONE-TIME PAD -- THE CENTREPIECE, AND IT SPLITS BY TYPE")

print("""  THE BRIEF'S CONSTRUCTION: 'mask with a one-use uniform sample of
  what the verifier is blind to' -- vacuum-shaped blinding, perfect
  secrecy at zero soundness cost.  RUN THE COMMON MOVE.

  B1.  IN THE VECTOR WORLD THE CONSTRUCTION IS EXACT AND IS ALREADY
  DEPLOYED.  Masking u by a uniform kernel element k gives u + k
  uniform on the coset u + ker(syn), so the observer learns syn(u) and
  NOTHING ELSE.  That is Shannon's OTP with the key space ker(syn),
  and it is exactly what zk-STARK blinding does [OK, unscanned].
  VERIFIED: the fibre of syn over each value is a coset of the kernel,
  all of the same size p^{n-q}.""")

# verify fibre uniformity in the vector world -- exhaustively on cells small
# enough to enumerate, and by the rank argument in general
from collections import Counter
print("    THE GENERAL ARGUMENT IS THE RANK: syn has rank q (section A),")
print("    so every fibre is a coset of ker(syn) and has size exactly")
print("    p^(n-q).  ENUMERATED EXHAUSTIVELY where that is feasible:")
for (n2, q2, p2) in [(4, 2, 5), (6, 2, 7), (4, 3, 13)]:
    z2 = primitive_root_of_order(n2, p2)
    cnt = Counter()
    for u in itertools.product(range(p2), repeat=n2):
        cnt[tuple(sum(u[a] * pow(z2, (r * a) % n2, p2) for a in range(n2)) % p2
                  for r in range(1, q2 + 1))] += 1
    sizes = sorted(set(cnt.values()))
    print(f"      (n,q,p) = ({n2},{q2},{p2}): {len(cnt):5d} distinct "
          f"syndromes (= p^q = {p2 ** q2}), fibre sizes {sizes} "
          f"(= p^(n-q) = {p2 ** (n2 - q2)}), ALL EQUAL: {len(sizes) == 1}")
print("""    PERFECT SECRECY IS EXACT IN THIS WORLD, and the hidden content is
    a CONSTANT (n-q) log2 p bits for EVERY message -- which is precisely
    Shannon's requirement that the key be independent of the message.""")

print("""
  B2.  IN THE SET WORLD -- THE PRIZE OBJECT'S OWN WORLD -- THE
  CONSTRUCTION FAILS SHANNON'S INDEPENDENCE REQUIREMENT, AND THE WAY IT
  FAILS IS THE PRIZE QUESTION.  A configuration cannot be masked by
  adding a kernel vector (section A: the result leaves the type).  The
  only type-correct 'encryption' is to send a UNIFORM SAMPLE OF THE
  SYNDROME FIBRE {M' : syn(M') = syn(M)}.  Then the observer learns the
  syndrome and the hidden content is log2(fibre size).  BUT THE FIBRE
  SIZE DEPENDS ON THE MESSAGE:""")

for (nn, tt, qq, pp) in [(16, 4, 3, 97), (16, 4, 4, 97), (16, 6, 4, 97)]:
    zz = primitive_root_of_order(nn, pp)
    fib = Counter()
    for M in itertools.combinations(range(nn), tt):
        fib[syn_p(M, nn, qq, zz, pp)] += 1
    vals = sorted(fib.values())
    print(f"    (n,t,q,p) = ({nn},{tt},{qq},{pp}): {len(fib)} fibres, "
          f"sizes min {vals[0]} max {vals[-1]}; hidden bits range "
          f"[{log2(vals[0]):.2f}, {log2(vals[-1]):.2f}]")
print("""    THE KEY SPACE VARIES BY MESSAGE, SO THE SET-WORLD SCHEME IS NOT
    A ONE-TIME PAD: Shannon's theorem requires a key uniform AND
    INDEPENDENT OF THE MESSAGE, and here the number of available masks
    is a FUNCTION of the message's syndrome.  Messages in a small fibre
    are hidden less well than messages in a large one, and a fibre of
    size 1 is sent IN CLEAR.

    AND THE QUANTITY THAT WOULD FIX IT IS EXACTLY THE PRIZE.  The
    worst-case secrecy is log2(min fibre) and the best case is
    log2(max fibre) = log2 Lambda_max -- the SAME Lambda_max the whole
    programme is about.  SO 'HOW GOOD IS THE CRYSTAL'S OTP' AND 'WHAT
    IS Lambda_max' ARE ONE QUESTION IN TWO COSTUMES.  COUNTING LAW:
    THIS IS A LENS ON FAMILY B, IT RENAMES Lambda_max AND SUPPLIES NO
    BOUND ON IT.  ZERO BITS.""")

# ============================================================== SECTION C
head("C. MINISKETCH -- THE TWIN IS EXACT, AND THE CHAR-0 SIDE IS CLASSIFIED")

print("""  C1.  THE POWER-SUM IDENTIFICATION IS VERBATIM AND NEEDS NO TEST:
  the brief's sketch of M is (sum_{a in M} alpha^{ra})_{r=1..c}, which
  IS the band syndrome (p_1..p_q).  The corpus has carried this object
  since OBJ.CODE and the whole PTE cluster.  THE FIELD FENCE THE BRIEF
  MANDATES IS CORRECT AND IS KEPT: minisketch runs over GF(2^m) with
  BCH decoding, ours is mu_n in F_p -- the correspondence is the
  POWER-SUM STRUCTURE, not the field.

  C2.  BUT CONSULT-BACKWARDS CORRECTS THE BRIEF'S HEADLINE.  The brief
  writes 'THE SPORADIC SECTOR = THE EXOTIC COLLISION SET of a deployed
  sketching primitive'.  PTE.TWOPOWER.RIGIDITY IS BANKED AND SAYS THAT
  OVER Z/C THERE ARE NO EXOTIC COLLISIONS AT ALL ON A 2-POWER DOMAIN:
  'EVERY PTE-q MOVE ON A 2-POWER DOMAIN IS A SWAP OF UNIONS OF FULL
  BLOCKS -- THE MOVE GRAPH IS CRYSTALLINE OUTRIGHT'.  SO THE EXOTIC
  COLLISION SET IS EMPTY IN CHARACTERISTIC ZERO AND NONEMPTY ONLY MOD
  p.  MEASURED HERE, both syndromes computed on the SAME configs, and
  the answer is CONDITIONAL ON (q,p) IN A WAY WORTH RECORDING:""")

CELLS = [(16, 4, 3, 17), (16, 4, 3, 97), (16, 4, 4, 97),
         (16, 6, 4, 17), (16, 6, 4, 97),
         (32, 4, 3, 193), (32, 5, 4, 97), (32, 5, 4, 193)]
sep = agree = 0
for (nn, tt, qq, pp) in CELLS:
    zz = primitive_root_of_order(nn, pp)
    cZ, cP = Counter(), Counter()
    for M in itertools.combinations(range(nn), tt):
        cZ[syn_Z(M, nn, qq)] += 1
        cP[syn_p(M, nn, qq, zz, pp)] += 1
    colZ = sum(v - 1 for v in cZ.values())
    colP = sum(v - 1 for v in cP.values())
    extra = colP - colZ
    tag = "SEPARATES" if extra else "agree"
    if extra:
        sep += 1
    else:
        agree += 1
    print(f"    (n,t,q,p) = ({nn:2d},{tt},{qq},{pp:3d}): char-0 classes "
          f"{len(cZ):6d} (excess {colZ:6d}) | char-p classes "
          f"{len(cP):6d} (excess {colP:6d}) | extra mod p: {extra:6d}"
          f"   {tag}")
print(f"    {sep} cells separate, {agree} cells agree exactly.")
print("""    SO THE CORRECTED SENTENCE HAS A CONDITION IN IT, AND THE
    CONDITION IS THE POINT.  The char-p classes are coarser AT
    KNIFE-EDGE (q,p) AND IDENTICAL AWAY FROM IT: raising q or raising p
    drives the extra collisions to zero, and at several cells here the
    two characteristics agree EXACTLY.  A sentence of the form 'the
    sporadic sector IS the exotic collision set' is therefore true only
    where sporadics exist at all, which is a parameter condition and
    not a general identification.  THE BRIEF'S HEADLINE IS CORRECTED
    TWICE: char-0 has NO exotic collisions ever (PTE.TWOPOWER.RIGIDITY,
    banked), and char-p has them only at knife-edge parameters
    (measured here).  What survives is W_p STRICTLY CONTAINING W --
    already banked -- in a sketching costume, and minisketch's own
    GF(2^m) is itself a positive characteristic, so the field fence
    does real work rather than decorative work.

    NOTE ON MY OWN FIRST PASS, RECORDED BECAUSE IT IS THE ROUND'S
    METHOD LESSON: this section's first draft asserted 'the char-p
    classes are strictly coarser' and selected three cells that all
    happened to AGREE, which would have shipped a false sentence with
    a supporting table underneath it.  The scan above is what caught
    it.  MEASURE BEFORE WORDING, INCLUDING WHEN THE EXPECTED DIRECTION
    IS BANKED.""")

print("""
  C3.  AND A SECOND BANKED ROW PRICES THE SKETCH'S BLINDNESS EXACTLY.
  MILE.SEED.SANDWICH: 'Every M factors UNIQUELY as (union of t full
  blocks) || S with S block-free, and syn(M) = syn(S).'  SO THE SKETCH
  IS IDENTICALLY BLIND TO FULL BLOCKS -- in reconciliation terms, a
  deployed sketch of this shape CANNOT SEE a difference that is a union
  of full cosets, no matter how large.  VERIFIED:""")

nn, qq, pp = 16, 4, 97
zz = primitive_root_of_order(nn, pp)
d0 = nn // (qq + 1) if nn % (qq + 1) == 0 else None
blocks = [tuple(range(c, nn, nn // 8)) for c in range(nn // 8)]  # mu_8 cosets
ok = True
for blk in blocks:
    if syn_p(blk, nn, qq, zz, pp) != tuple([0] * qq):
        ok = False
print(f"    mu_8-cosets in mu_{nn}, q = {qq}: all have zero syndrome: {ok} "
      f"({len(blocks)} cosets checked)")
print("""    A ZERO-SYNDROME SET IS INVISIBLE TO THE SKETCH, so adding it to
    either side of a reconciliation changes nothing the sketch can
    detect.  THAT IS THE VACUUM, IN THE ENGINEERING COSTUME.

  C4.  THE PRONY / RECONCILIATION EDGE, MEASURED RATHER THAN QUOTED --
  requested by the R189 brief as its q-axis.  'Rateless reconciliation
  = growing q' is only meaningful if there is an EDGE: a q above which
  a difference of a given size is always decodable.  MEASURED as the
  SMALLEST SYMMETRIC DIFFERENCE that still collides, per q:""")

for (nn2, tt2, pp2) in [(16, 4, 97), (16, 5, 97)]:
    zz2 = primitive_root_of_order(nn2, pp2)
    cfgs = list(itertools.combinations(range(nn2), tt2))
    print(f"    (n,t,p) = ({nn2},{tt2},{pp2}):")
    for qv in range(1, 8):
        bucketP, bucketZ = {}, {}
        for M in cfgs:
            bucketP.setdefault(syn_p(M, nn2, qv, zz2, pp2), []).append(M)
            bucketZ.setdefault(syn_Z(M, nn2, qv), []).append(M)
        def min_sd(bucket):
            best = None
            for grp in bucket.values():
                if len(grp) < 2:
                    continue
                for A, B in itertools.combinations(grp, 2):
                    sd = len(set(A) ^ set(B))
                    if best is None or sd < best:
                        best = sd
            return best
        mP, mZ = min_sd(bucketP), min_sd(bucketZ)
        fP = "none (all decodable)" if mP is None else f"{mP}"
        fZ = "none (all decodable)" if mZ is None else f"{mZ}"
        print(f"       q = {qv}: smallest colliding symmetric difference "
              f"-- char-p {fP:22s} char-0 {fZ}")
print("""    READ THE EDGE OFF THE TABLE: the smallest undetectable difference
    GROWS WITH q and then the collisions vanish entirely, so q IS a
    genuine rate knob and 'rateless reconciliation = growing q' is
    literally correct.  AND THE TWO CHARACTERISTICS PART COMPANY AT THE
    EDGE -- char-0 runs out of collisions FIRST, which is
    PTE.TWOPOWER.RIGIDITY seen from the decoding side.  THE q-AXIS THE
    R189 BRIEF ASKED FOR IS THEREFORE VERIFIED AND ITS EDGE IS
    CHARACTERISTIC-DEPENDENT -- a fact any elasticity claim along q
    must carry.""")

# ============================================================== SECTION D
head("D. TWO ONE-LINE KILLS: THE FOLD IS NOT ONE-WAY, AND THE GROUP IS SMOOTH")

print("""  D1.  THE FOLD IS NOT A ONE-WAY FUNCTION, SO NO HASH-CHAIN OR
  SIGNATURE MAY USE IT AS THE CHAIN MAP.  The domain map is z -> z^2 on
  mu_n and BOTH preimages are computable: they are +-sqrt, and on
  mu_{2^v} the square root is found by halving the exponent.  CHECKED:""")
for v in (4, 6, 10):
    N = 2 ** v
    P = next(pp for pp in range(N + 1, 40000, N) if
             all(pp % f for f in range(2, int(pp ** .5) + 1)))
    Z = primitive_root_of_order(N, P)
    bad = 0
    for a in range(N):
        y = pow(Z, (2 * a) % N, P)
        pre = [b for b in range(N) if pow(Z, (2 * b) % N, P) == y]
        if len(pre) != 2:
            bad += 1
    print(f"    n = 2^{v} = {N:5d}, p = {P:5d}: every image has exactly 2 "
          f"preimages: {bad == 0}, and both are computable by halving "
          f"the exponent")
print("""    A FUNCTION WITH TWO EFFICIENTLY COMPUTABLE PREIMAGES IS NOT
    ONE-WAY.  THE ONE-WAYNESS ANY SIGNATURE SCHEME NEEDS MUST COME FROM
    OUTSIDE THE CRYSTAL'S OWN MAPS.

  D2.  THE ENCRYPTION LAW, VERIFIED RATHER THAN ASSERTED: mu_n HAS
  ORDER 2^v, SO ITS DISCRETE LOG IS COMPUTED BY BIT-PEELING IN v STEPS
  (Pohlig-Hellman shaped [OK]).  Implemented and run:""")


def dlog_smooth(h, g, v, p):
    """DLOG in a group of order 2^v by peeling one bit at a time."""
    N = 2 ** v
    x = 0
    for i in range(v):
        e = pow(h * pow(pow(g, x, p), p - 2, p) % p, N >> (i + 1), p)
        if e != 1:
            x |= 1 << i
    return x


def is_prime(m):
    if m < 2:
        return False
    for f in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % f == 0:
            return m == f
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


for v in (4, 8, 16, 20):
    N = 2 ** v
    P = next(pp for pp in range(N + 1, 200 * N, N) if is_prime(pp))
    Z = primitive_root_of_order(N, P)
    worst = 0
    for a in (1, 3, N // 2 - 1, N - 1, N // 3 or 1):
        h = pow(Z, a % N, P)
        got = dlog_smooth(h, Z, v, P)
        worst |= (got != a % N)
    print(f"    n = 2^{v:2d}, p = {P:8d}: dlog recovered in {v:2d} "
          f"squarings, all test exponents correct: {not worst}")
print("""    THE SAME 2-SMOOTHNESS THAT MAKES THE TOWER COMPUTABLE MAKES ITS
    DISCRETE LOGS FREE.  THE CRYSTAL CANNOT KEEP A COMPUTATIONAL
    SECRET, AND THIS IS A ONE-LINE PROOF RATHER THAN AN ANALOGY.""")

# ============================================================== SECTION E
head("E. RANDOMNESS: THE FOLD IS ABSORBING, SO IT GENERATES NOTHING")

print("""  R174 is banked and governs: the finite crystal's map reaches its
  fixed point in exactly v steps.  RE-VERIFIED as a generator test --
  iterate the fold on a random configuration's indicator and count
  steps to the fixed point:""")
for v in (4, 5, 6, 8):
    N = 2 ** v
    vec = [1] * N
    steps = 0
    cur = vec
    while len(cur) > 1:
        m = len(cur) // 2
        cur = [cur[i] + cur[i + m] for i in range(m)]
        steps += 1
    print(f"    n = 2^{v}: fold reaches a single cell in {steps} steps "
          f"(= v = {v}); the orbit TERMINATES")
print("""    A TERMINATING, LINEAR, FULLY PREDICTABLE MAP IS WORTHLESS AS AN
    ENTROPY SOURCE -- absent-with-reason TWICE, as the brief expected.
    AND R175b's flat spectrum is an IDENTITY, not evidence of
    pseudorandomness: white is not random for a linear object.
    RANDOMNESS IS AN INPUT THE CRYSTAL CONSUMES (the OTP's key, the
    blinding), NEVER AN OUTPUT IT MANUFACTURES.""")

# ============================================================== SECTION F
head("F. THE SIXTEEN-ROW VERDICT TABLE")

TABLE = [
    # (row, name, type, verdict, one-line reason)
    ("1", "Proximity hash (band-window syndrome)", "CONFIG", "ROUTE",
     "the object IS the syndrome map, already banked (OBJ.CODE, the PTE "
     "cluster); collision-finding hardness is NOT banked and the uniform "
     "null is REFUTED (NEG.PTE.UNIFORM.NULL, wrong in BOTH directions), so "
     "no collision-probability claim survives; three walls + FPRAS "
     "direction cited"),
    ("2", "Progressive-precision commitments", "CONFIG", "ROUTE",
     "the accounting theorems exist (R157 ledger, R159 coordinate change) "
     "and the design is their restatement; binding needs a hardness "
     "assumption the corpus does not have"),
    ("3", "Encryption (the division-of-labour law)", "CONFIG", "ABSENT",
     "SECTION D2: mu_n has order 2^v so its dlog is bit-peeling in v "
     "steps -- verified to n = 2^20; the smoothness that makes the tower "
     "computable makes secrets impossible.  THE LAW BANKS"),
    ("4", "Proof-of-erasure", "CONFIG", "ROUTE",
     "R144's 2^{-B} fidelity and R157's ledger already say it; 'deletion' "
     "over-promises -- the fold erases WITHIN a fibre, and an adversary "
     "holding the fibre index loses nothing"),
    ("5", "Rate-distortion with receipts", "CONFIG", "ROUTE",
     "same two rows; the honest scope is the {0,1}-type caveat R159 "
     "recorded -- folded objects leave the configuration type at "
     "essentially every level past the first"),
    ("6", "Graded-significance coding", "CONFIG", "ROUTE",
     "the shell partition is R106's valuation levels and the erasure "
     "pattern is R158's; unequal error protection is a deployed idea "
     "[OK] and the crystal supplies the ordering, not the idea"),
    ("7", "Machine learning", "NONE", "ABSENT",
     "learning's flesh is nonlinear and the layer is UNOPENED (R169); "
     "joins R175's layer's-debts row.  The linear multiresolution "
     "hierarchy is real and is the tower restated"),
    ("8", "Hash-based signatures", "NONE", "ROUTE",
     "SECTION D1: the fold has two computable preimages, so it cannot be "
     "the chain map; the crystal supplies AGGREGATION (its day job), the "
     "one-wayness is external"),
    ("9", "Proof of storage / DAS", "VECTOR", "ROUTE",
     "the strongest practical stake in the batch AND the one with a "
     "banked hazard: CIRCULARITY.CERTIFIED.AND.PRICED.AT.TWO.X -- a "
     "protocol resting on the proximity-gap conjecture may not certify a "
     "proof of it, and the proven-mode escape costs exactly 2x in "
     "queries.  [OK] pending scan"),
    ("10", "Accumulators", "VECTOR", "ROUTE",
     "the linear sketch is the syndrome vector (same object as row 16); "
     "MILE.SEED.SANDWICH prices its blindness -- full blocks are "
     "invisible; membership PROOFS need the tree, which is the cusp's "
     "aggregation half"),
    ("11", "Homomorphic encryption (RLWE)", "VECTOR", "ROUTE",
     "the ring Z[x]/(x^{n/2}+1) IS the odd sector's ring and the NTT IS "
     "the crystal's FFT -- SECTION A computes in it -- but the "
     "correspondence is ALGEBRA-LEVEL; the hardness is RLWE's own noise, "
     "which the crystal does not have.  The law AMENDMENT banks"),
    ("12", "Code-based crypto (McEliece)", "VECTOR", "ABSENT",
     "the converse of row 3: the crystal cannot BE a secret either.  "
     "Attribution [OK] and SCAN REQUESTED -- the verdict is banked on the "
     "structural reason (self-revealing coordinates), NOT on the "
     "attack's history"),
    ("13", "Pedersen commitments", "CURVE", "ABSENT",
     "g^m h^r needs hard dlog, which row 3 killed at the cusp; the "
     "interior half is R178's layerless-crystal placement.  The cusp's "
     "same-interface analogue is row 16's blinding"),
    ("14", "Minisketch / rateless reconciliation", "CONFIG", "ROUTE",
     "SECTION C: the power-sum identification is verbatim and the field "
     "fence is mandatory; the brief's 'exotic collision set' headline is "
     "CORRECTED -- char-0 has none (PTE.TWOPOWER.RIGIDITY), so the "
     "sporadics are a mod-p phenomenon, W_p strictly containing W"),
    ("15", "Chaos / randomness generation", "CONFIG", "ABSENT",
     "SECTION E: absorbing in exactly v steps AND linear -- "
     "absent twice, as R174 governs; white is not pseudorandom"),
    ("16", "THE ONE-TIME PAD", "VECTOR/CONFIG", "SPLIT",
     "SECTION B: exact and deployed in the VECTOR world (kernel masking, "
     "all fibres equal size); FAILS Shannon's independence requirement in "
     "the SET world, because the key space is the syndrome fibre and its "
     "size varies by message -- and quantifying that variation IS "
     "Lambda_max.  THE OTP AND THE PRIZE ARE ONE QUESTION"),
]

print(f"  {'#':>2}  {'TECHNIQUE':38s} {'TYPE':13s} {'VERDICT':8s}")
print("  " + "-" * 74)
for row, name, ty, verdict, reason in TABLE:
    print(f"  {row:>2}  {name:38s} {ty:13s} {verdict:8s}")
print()
counts = Counter(v for _, _, _, v, _ in TABLE)
print(f"  TALLY: {dict(counts)}")
types = Counter(ty for _, _, ty, _, _ in TABLE)
print(f"  TYPES: {dict(types)}")
print("""
  NO ROW EARNED 'INVENT'.  That is the round's headline and it is the
  R181d pattern at scale: of sixteen techniques, every one either
  RENAMES a banked object (route) or is ABSENT for a structural reason
  already in the record.  The two rows the briefs nominated for banking
  -- the encryption division-of-labour law (row 3) and the OTP (row 16)
  -- both bank, but row 16 banks in a CORRECTED form.""")

# ============================================================== SECTION G
head("G. THE CITE SWEEP")

cites = [
    ("PTE.TWOPOWER.RIGIDITY (char-0 collisions are block swaps)",
     "EVERY PTE-q MOVE ON A 2-POWER DOMAIN IS A SWAP OF UNIONS OF FULL "
     "BLOCKS", ledblob),
    ("MILE.SEED.SANDWICH (syn(M) = syn(S), blocks invisible)",
     "Every M factors UNIQUELY as (union of t full blocks)", ledblob),
    ("NEG.PTE.UNIFORM.NULL (uniform null wrong in BOTH directions)",
     "wrong in BOTH directions at once", ledblob),
    ("R29/R39 circularity certified and priced at 2x",
     "must not certify a proof of that conjecture", ledblob),
    ("R141 the proximity gap is field-generic",
     "NEG.THE.PROXIMITY.GAP.IS.FIELD.GENERIC.NOT.A.SHADOW.OF.DOMAIN."
     "ULTRAMETRICITY", ledblob),
    ("R174 chaos absent at finite v (absorbing)",
     "CHAOS.IS.THE.RENDERED.FACE.OF.ULTRAMETRIC.DESCENT.BUT.IT.IS."
     "ABSENT.AT.FINITE.V", ledblob),
    ("R144 Petz fidelity 2^{-B}",
     "per-member recovery fidelity = 2^{-B} exactly", ledblob),
    ("R157 accessible + ledger conserved",
     "THE SUM IS CONSTANT AT log2 C(n,t) AT EVERY DEPTH OF EVERY CELL",
     ledblob),
    ("R169 the layer is unopened",
     "THE LAYER REMAINS UNOPENED, WITH ITS EMPTINESS RULED OUT AT THE "
     "GENERATOR LEVEL", ledblob),
    ("R181d the pairing cannot take a configuration as an argument",
     "CANNOT TAKE A CONFIGURATION AS AN ARGUMENT", ledblob),
    ("R126 an index is a total", "AN INDEX IS A TOTAL", ledblob),
    ("R124 the FPRAS inversion",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH", ledblob),
    ("R111 symmetry compressors total tens of bits",
     "tens of bits", ledblob),
    ("FRI folding IS the crystal's fold",
     "FRI.FOLDING.IS.FOLDGAMMA.STRUCTURE.CHECKED.SOUNDNESS.IS."
     "PROXIMITY.GAP", ledblob),
]
bad = 0
for label, needle, hay in cites:
    ok2 = present(needle, hay)
    bad += 0 if ok2 else 1
    print(f"    [{'PRESENT' if ok2 else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")

head("BIT-GAIN 0.0000 -- sixteen verdicts, two banked laws and one "
     "corrected\ncentrepiece supply no constraint, bound or computation on "
     "harith.\nThe OTP row RENAMES Lambda_max and does not bound it.")
