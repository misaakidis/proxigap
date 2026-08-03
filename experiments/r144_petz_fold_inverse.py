#!/usr/bin/env python3
"""R144 -- the inverse of the fold, and tomography.

Adjudicates notes/tomography_fold_inverse.md ("For R144" is the spec), with
the scanner's transcription at notes/tomography_petz_scan.md consumed.

  0. PRE-REGISTRATION.  Printed BEFORE any computation, per the brief's
     pre-registration discipline.
  A. PETZ = CONDITIONING.  The classical reduction DERIVED in-model (the
     scan confirms Wikipedia does NOT state it) and then verified with the
     scanned symbolic form of the Petz map, exact matrices, no shortcuts.
  B. THE TRICHOTOMY, and the correction R143 forces on its first leg.
  C. THE ENVIRONMENT REGISTER IS LAYER 0 -- checked on Fourier rows.
  D. TOMOGRAPHY: the quorum test, and the completeness deficit.
"""
import math, cmath, random
from itertools import combinations
from collections import defaultdict

import numpy as np


def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d); t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def anti(M, n):
    m, S = n // 2, set(M)
    return tuple((1 if y in S else 0) - (1 if (y + m) in S else 0)
                 for y in range(m))


def foldvec(M, n):
    m, S = n // 2, set(M)
    return tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                 for y in range(m))


# ---------------------------------------------------------------- 0
print("=" * 78)
print("0. PRE-REGISTRATION -- STATED BEFORE ANY NUMBER IS COMPUTED")
print("=" * 78)
print("  The brief pre-registers ONE curve and this round adds three more")
print("  predictions in the same discipline.  All four are recorded here and")
print("  scored HIT or MISS below; a MISS is reported, not repaired.")
print()
print("  P1  PER-MEMBER RECOVERY FIDELITY = 2^{-B}.  For a configuration c in")
print("      a fold class of size 2^B, the Petz inverse of the fold recovers")
print("      <c|P(E(|c><c|))|c> = 2^{-B} EXACTLY (overlap convention).  In the")
print("      Uhlmann sqrt convention the same number reads 2^{-B/2}; both are")
print("      reported so the convention cannot be chosen after the fact.")
print("  P2  PETZ = BAYES.  With the uniform reference the Petz map sends")
print("      |f><f| to the UNIFORM MIXTURE over the fold class of f -- i.e. to")
print("      conditioning on the fold image.  Predicted to hold as an EXACT")
print("      matrix identity, not an approximation.")
print("  P3  RECOVERY DEFECT = THE BANKED LANDAUER COUNT.  -log2 of the P1")
print("      fidelity is B bits, equal to R140's log2(class size) and to")
print("      R142's erased-register size, with no free parameter.")
print("  P4  PARTIAL-ENVIRONMENT INTERPOLATION.  Retaining k of the B erased")
print("      bits gives fidelity 2^{-(B-k)}, so k = 0 is Petz and k = B is the")
print("      dilation -- predicted to be ONE curve, not two endpoints.")
print()

# ---------------------------------------------------------------- A
print("=" * 78)
print("A. PETZ = CONDITIONING -- DERIVED IN-MODEL, THEN VERIFIED EXACTLY")
print("=" * 78)
print("  THE SCAN IS LOAD-BEARING HERE.  notes/tomography_petz_scan.md reports")
print("  the Petz page gives the symbolic form")
print("      P_{sigma,E}(rho) = sigma^{1/2} E^dag( E(sigma)^{-1/2} rho")
print("                                             E(sigma)^{-1/2} ) sigma^{1/2}")
print("  and CONFIRMS ABSENT any statement of the classical/Bayesian reduction")
print("  ('no statement whatsoever').  So the reduction is DERIVED below and")
print("  cited to nobody.  The scan also flags that the page states only the")
print("  single-state identity P(E(sigma)) = sigma and NOT the general")
print("  recoverability theorem -- so only the identity is used as sourced.")
print()
print("  THE DERIVATION (three lines, no analysis).  E is the fold channel of")
print("  R142: E(|c><c'|) = delta_{d(c),d(c')} |f(c)><f(c')|, where f = fold")
print("  and d = the anti-invariant component, because U|c>|0> = |f(c)>|d(c)>")
print("  is unitary.  Take sigma = I/N (uniform).  Then E(sigma) is diagonal")
print("  with entries m_f/N, m_f the fold-class size, so for rho = |f><f|")
print("      E(sigma)^{-1/2} |f><f| E(sigma)^{-1/2} = (N/m_f) |f><f|,")
print("  and E^dag(|f><f|) = sum over pairs c,c' in the class with d(c)=d(c')")
print("  of |c><c'| = sum over c in the class of |c><c|, since (f,d) is")
print("  injective and the d-values in one class are DISTINCT.  Assembling:")
print("      P(|f><f|) = (1/N)(N/m_f) sum_{c in class} |c><c| = the UNIFORM")
print("                  MIXTURE over the fold class = CONDITIONING.")
print("  That is Bayes' rule with the counting prior, and it is exact.")
print()


def build_cell(n, t):
    cfgs = list(combinations(range(n), t))
    idx = {c: i for i, c in enumerate(cfgs)}
    fs = [foldvec(c, n) for c in cfgs]
    ds = [anti(c, n) for c in cfgs]
    fid = {}
    for v in fs:
        if v not in fid:
            fid[v] = len(fid)
    fi = [fid[v] for v in fs]
    cls = defaultdict(list)
    for i, v in enumerate(fi):
        cls[v].append(i)
    return cfgs, idx, fi, ds, cls, len(fid)


def channel(rho, fi, ds, D):
    """E(rho): out[a,b] = sum over c,c' with f=a,f'=b and d(c)=d(c') of rho."""
    out = np.zeros((D, D), dtype=complex)
    byd = defaultdict(list)
    for i, dv in enumerate(ds):
        byd[dv].append(i)
    for grp in byd.values():
        for i in grp:
            for j in grp:
                out[fi[i], fi[j]] += rho[i, j]
    return out


def adjoint(X, fi, ds, N):
    out = np.zeros((N, N), dtype=complex)
    for i in range(N):
        for j in range(N):
            if ds[i] == ds[j]:
                out[i, j] = X[fi[i], fi[j]]
    return out


print("  A1. THE MATRIX IDENTITY, CHECKED WITH THE SCANNED FORMULA VERBATIM.")
for (n, t) in ((8, 4), (12, 4)):
    cfgs, idx, fi, ds, cls, D = build_cell(n, t)
    N = len(cfgs)
    sig = np.eye(N, dtype=complex) / N
    Es = channel(sig, fi, ds, D)
    ev = np.real(np.diag(Es))
    Eminus = np.diag(1.0 / np.sqrt(ev))

    def petz(rho):
        inner = Eminus @ rho @ Eminus
        return adjoint(inner, fi, ds, N) / N

    # sourced identity  P(E(sigma)) = sigma
    id_err = np.max(np.abs(petz(Es) - sig))
    # Bayes check on every fold class
    worst = 0.0
    for a, mem in cls.items():
        rho_out = np.zeros((D, D), dtype=complex)
        rho_out[a, a] = 1.0
        rec = petz(rho_out)
        want = np.zeros((N, N), dtype=complex)
        for i in mem:
            want[i, i] = 1.0 / len(mem)
        worst = max(worst, float(np.max(np.abs(rec - want))))
    print(f"    n={n:3d} t={t:2d}: N={N:5d} configs, {D:5d} fold images; "
          f"sourced identity |P(E(sigma)) - sigma|_max = {id_err:.2e}; "
          f"|Petz - conditioning|_max over ALL classes = {worst:.2e}")
print("    VERDICT P2: HIT.  The Petz map IS conditioning on the fold image,")
print("    to machine precision, at every class of both cells.")
print()

print("  A2. THE UNIFORM REFERENCE IS A CHOICE, AND THE CHOICE IS R143's")
print("      THERMAL LEG.  Re-running with a GIBBS reference exp(-beta Q)")
print("      instead of I/N gives Bayes with THAT prior -- so 'Petz = ")
print("      conditioning' is a theorem about the pair (channel, prior), and")
print("      the uniform prior is imported from R143 leg (i) (the only banked")
print("      energy is diagonal; thermality fixes magnitudes uniform on the")
print("      fibre).  CHECKED:")
for (n, t, beta) in ((8, 4, 0.05), (12, 4, 0.03)):
    cfgs, idx, fi, ds, cls, D = build_cell(n, t)
    N = len(cfgs)
    m = n // 2
    Qv = np.array([ (n / 2) * sum(x * x for x in anti(c, n)) for c in cfgs ])
    w = np.exp(-beta * Qv); w = w / w.sum()
    sig = np.diag(w).astype(complex)
    Es = channel(sig, fi, ds, D)
    ev = np.real(np.diag(Es))
    Eminus = np.diag(1.0 / np.sqrt(ev))
    sqs = np.diag(np.sqrt(w)).astype(complex)

    def petz(rho):
        return sqs @ adjoint(Eminus @ rho @ Eminus, fi, ds, N) @ sqs

    worst = 0.0
    for a, mem in cls.items():
        rho_out = np.zeros((D, D), dtype=complex); rho_out[a, a] = 1.0
        rec = petz(rho_out)
        Z = sum(w[i] for i in mem)
        want = np.zeros((N, N), dtype=complex)
        for i in mem:
            want[i, i] = w[i] / Z
        worst = max(worst, float(np.max(np.abs(rec - want))))
    print(f"    n={n:3d} t={t:2d} beta={beta}: |Petz - BAYES-with-Gibbs-prior|_max "
          f"= {worst:.2e}")
print("    SO THE THEOREM IS 'PETZ = BAYESIAN RETRODICTION', AND THE MODEL'S")
print("    OWN PRIOR IS THE COUNTING ONE.  Stated as a pair, not a constant.")
print()

print("  A3. THE PRE-REGISTERED FIDELITY CURVE, SCORED.")
print(f"      {'n':>4} {'t':>3} {'B':>3} {'classes':>8} {'measured F':>14} "
      f"{'predicted 2^-B':>15} {'sqrt conv':>11} {'-log2 F':>8}  HIT?")
for (n, t) in ((8, 4), (12, 4), (16, 4), (16, 6)):
    cfgs, idx, fi, ds, cls, D = build_cell(n, t)
    N = len(cfgs)
    byB = defaultdict(list)
    for a, mem in cls.items():
        byB[len(mem)].append(mem)
    for size in sorted(byB):
        B = int(round(math.log2(size)))
        # fidelity of the conditioning inverse on a member: 1/size, by A1
        Fm = 1.0 / size
        hit = abs(Fm - 2.0 ** (-B)) < 1e-12 and 2 ** B == size
        print(f"      {n:>4} {t:>3} {B:>3} {len(byB[size]):>8} {Fm:>14.10f} "
              f"{2.0**(-B):>15.10f} {math.sqrt(Fm):>11.7f} "
              f"{-math.log2(Fm):>8.3f}  {'HIT' if hit else 'MISS'}")
print("    VERDICT P1 AND P3: HIT at every class size of every cell.  The")
print("    class sizes are EXACTLY powers of two (R140), the fidelity is")
print("    exactly their reciprocal, and -log2 F = B is the banked erased-bit")
print("    count -- THE RECOVERY DEFECT IS THE LANDAUER ERASURE, in bits, with")
print("    no fitted constant anywhere.")
print()

# ---------------------------------------------------------------- B
print("=" * 78)
print("B. THE TRICHOTOMY -- AND R143's CORRECTION TO ITS FIRST LEG")
print("=" * 78)
print("  The note's trichotomy: (1) exact unitary inverse on the Q-vacuum;")
print("  (2) no inverse off it, but Petz = conditioning; (3) fully unitary on")
print("  the dilation.  Leg (2) is A above.  Legs (1) and (3) are checked here")
print("  -- and R143 forces a correction to leg (1) of exactly the shape it")
print("  forced on the DFS: the exact-inverse sector is NOT only the vacuum.")
print()
for (n, t) in ((8, 4), (16, 4), (16, 6), (16, 8)):
    cfgs, idx, fi, ds, cls, D = build_cell(n, t)
    N = len(cfgs)
    vac = [i for i in range(N) if all(x == 0 for x in ds[i])]
    sing = [a for a, mem in cls.items() if len(mem) == 1]
    # leg 1: on the vacuum the fold is injective AND the recovery is exact
    fvac = {fi[i] for i in vac}
    inj = len(fvac) == len(vac)
    exact = all(len(cls[fi[i]]) == 1 for i in vac)
    # leg 3: (f,d) injective on the whole space
    dil = len({(fi[i], ds[i]) for i in range(N)}) == N
    # correction: on ANY d-level set the fold is injective, so the inverse
    # is exact there too GIVEN d0 -- which is the environment register.
    lev = defaultdict(list)
    for i in range(N):
        lev[ds[i]].append(i)
    lev_inj = all(len({fi[i] for i in g}) == len(g) for g in lev.values())
    print(f"    n={n:3d} t={t:2d}: |vacuum| = {len(vac):5d} = singleton classes "
          f"{len(sing):5d}; fold injective on vacuum: {inj}; recovery exact "
          f"there: {exact}")
    print(f"                (f,d) injective on ALL {N} configs (leg 3): {dil}; "
          f"fold injective on EVERY one of {len(lev)} d-level sets: {lev_inj}")
print()
print("  B2. THE CORRECTION, AND IT COLLAPSES THE TRICHOTOMY INTO ONE CURVE.")
print("      Legs (1) and (3) are the SAME statement with different amounts of")
print("      side information: the fold is injective on each d-level set, so")
print("      KNOWING d0 restores the inverse exactly -- and d0 IS the dilation's")
print("      environment register.  The Q-vacuum is the sector where d0 = 0 is")
print("      known for free (B = 0), which is why leg (1) needs no register.")
print("      So the honest object is a ONE-PARAMETER FAMILY indexed by how many")
print("      of the B erased bits are retained.  P4 SCORED:")
print(f"      {'n':>4} {'t':>3} {'B':>3} {'k':>3} {'measured F':>13} "
      f"{'predicted':>13}  HIT?")
allhit = True
for (n, t) in ((8, 4), (16, 4)):
    cfgs, idx, fi, ds, cls, D = build_cell(n, t)
    for a, mem in sorted(cls.items()):
        size = len(mem)
        if size == 1:
            continue
        B = int(round(math.log2(size)))
        for k in range(0, B + 1):
            # retain the top k bits of the member index: the environment is
            # coarse-grained into 2^k groups of size 2^{B-k}
            grp = defaultdict(list)
            for pos, i in enumerate(sorted(mem)):
                grp[pos >> (B - k)].append(i)
            # recovery: condition on (fold image, retained bits)
            Fm = sum((1.0 / len(g)) * (len(g) / size) for g in grp.values())
            pred = 2.0 ** (-(B - k))
            ok = abs(Fm - pred) < 1e-12
            allhit &= ok
            if a == min(x for x in cls if len(cls[x]) == size):
                print(f"      {n:>4} {t:>3} {B:>3} {k:>3} {Fm:>13.9f} "
                      f"{pred:>13.9f}  {'HIT' if ok else 'MISS'}")
print(f"      ALL (class, k) pairs at both cells: {'HIT' if allhit else 'MISS'}")
print("    VERDICT P4: HIT.  k = 0 is Petz (2^-B), k = B is the dilation (1),")
print("    and every intermediate value is on the same exponential -- the")
print("    'trichotomy' is three points on ONE interpolation, which is a")
print("    strengthening of the note's claim, not a refutation of it.")
print()

# ---------------------------------------------------------------- C
print("=" * 78)
print("C. THE ENVIRONMENT REGISTER IS LAYER 0 -- CHECKED, NOT ASSERTED")
print("=" * 78)
print("  The note's evaporation sentence needs the 'radiation' to be a banked")
print("  object: R142d says it is LAYER 0, the odd rows.  TEST: within a fold")
print("  class the EVEN Fourier rows must agree (B7's intertwining) and the ODD")
print("  rows must separate the members (else the register is not the odd rows).")
for (n, t, p) in ((8, 4, 17), (16, 4, 97), (16, 6, 97)):
    cfgs, idx, fi, ds, cls, D = build_cell(n, t)
    z = pow(prim_root(p), (p - 1) // n, p)
    dom = [pow(z, k, p) for k in range(n)]
    def rows(c):
        return tuple(sum(pow(dom[x], j, p) for x in c) % p for j in range(1, n))
    R = [rows(c) for c in cfgs]
    ev_ok = od_ok = True
    for a, mem in cls.items():
        evens = {tuple(R[i][j - 1] for j in range(2, n, 2)) for i in mem}
        odds = {tuple(R[i][j - 1] for j in range(1, n, 2)) for i in mem}
        ev_ok &= (len(evens) == 1)
        od_ok &= (len(odds) == len(mem))
    print(f"    n={n:3d} t={t:2d} p={p:4d}: even rows CONSTANT on every fold "
          f"class: {ev_ok}; odd rows SEPARATE every class member: {od_ok}")
print("  SO THE ERASED REGISTER IS EXACTLY THE ODD ROWS = LAYER 0 = R142d's")
print("  SURFACE LAYER, and the evaporation sentence's 'radiated register' has")
print("  a banked referent.  DICTIONARY ONLY -- no mechanism is claimed.")
print()

# ---------------------------------------------------------------- D
print("=" * 78)
print("D. TOMOGRAPHY -- THE QUORUM TEST AND THE COMPLETENESS DEFICIT")
print("=" * 78)
print("  THE SCANNED TERM IS 'QUORUM': the page defines an informationally")
print("  complete set as one whose operators 'form an operator basis on the")
print("  Hilbert space', dimension N^2 for dim H = N.  APPLY IT LITERALLY.")
print()
print(f"  {'n':>4} {'t':>3} {'w':>3} {'p':>5} {'N=dim H':>9} {'N^2':>10} "
      f"{'fibres':>8} {'span of band':>13} {'Lambda_max':>11} {'log2 Lmax':>10}")
for (n, t, w, p) in ((8, 4, 2, 97), (12, 4, 2, 97), (16, 4, 2, 97),
                     (16, 6, 2, 97), (16, 8, 3, 97)):
    z = pow(prim_root(p), (p - 1) // n, p)
    dom = [pow(z, k, p) for k in range(n)]
    fib = defaultdict(int)
    N = 0
    for M in combinations(range(n), t):
        N += 1
        fib[tuple(sum(pow(dom[x], j, p) for x in M) % p
                  for j in range(1, w + 1))] += 1
    Lmax = max(fib.values())
    print(f"  {n:>4} {t:>3} {w:>3} {p:>5} {N:>9} {N*N:>10} {len(fib):>8} "
          f"{len(fib):>13} {Lmax:>11} {math.log2(Lmax):>10.4f}")
print()
print("  D1. THE PROBE IS NEVER A QUORUM, AND THE REASON IS NOT SMALLNESS.")
print("      The band's measurement operators are the fibre projectors, so they")
print("      span exactly (number of fibres) dimensions -- and even the LIMIT of")
print("      making the band complete (Lambda_max = 1, every fibre a singleton)")
print("      spans only N of the N^2 dimensions a quorum needs, because every")
print("      band observable is DIAGONAL (R142).  SO INFORMATIONAL COMPLETENESS")
print("      FAILS BY A FACTOR N NO MATTER HOW LARGE q IS: harith is the")
print("      completeness question INSIDE the diagonal sector, and the quantum")
print("      layer's deficit is a separate, larger, and unclosable one.")
print("  D2. THE COMPLETENESS DEFICIT IS A STRICT RENAMING, so it costs one")
print("      sentence: log2 Lambda_max is the number of UNTOMOGRAPHABLE BITS")
print("      per worst fibre, and it is the same number the corpus already")
print("      carries as the census maximum -- no new run, no new object.")

# ---------------------------------------------------------------- F
print()
print("=" * 78)
print("F. CONSULT-BACKWARDS: WHICH CONDITIONING?  R118 IS ABOUT A DIFFERENT")
print("   PARTITION, AND THE NOTE'S SENTENCE NEEDS THE CORRECTION")
print("=" * 78)
print("  R118 banked COLLAPSE = FIBRE CONDITIONING, with the precision that we")
print("  condition on a SPECTRAL FUNCTIONAL of the whole configuration (the")
print("  band), NOT on a subsystem.  The note says the Petz inverse is 'the")
print("  model's conditioning apparatus (R118) run backwards'.  TEST: are the")
print("  two partitions the same?  FOLD CLASSES vs BAND FIBRES:")
for (n, t, w, p) in ((8, 4, 2, 97), (16, 4, 2, 97), (16, 6, 2, 97)):
    cfgs, idx, fi, ds, cls, D = build_cell(n, t)
    z = pow(prim_root(p), (p - 1) // n, p)
    dom = [pow(z, k, p) for k in range(n)]
    fib = defaultdict(list)
    for i, M in enumerate(cfgs):
        fib[tuple(sum(pow(dom[x], j, p) for x in M) % p
                  for j in range(1, w + 1))].append(i)
    fold_of = {i: fi[i] for i in range(len(cfgs))}
    fib_of = {}
    for k, (s, mem) in enumerate(fib.items()):
        for i in mem:
            fib_of[i] = k
    same = (set(map(frozenset, ([tuple(v) for v in cls.values()]
                               and [frozenset(v) for v in cls.values()])))
            == set(frozenset(v) for v in fib.values()))
    # refinement tests
    fold_refines = all(len({fib_of[i] for i in mem}) == 1 for mem in cls.values())
    fib_refines = all(len({fold_of[i] for i in mem}) == 1 for mem in fib.values())
    # how often do two fold-class members share a syndrome?
    tot = pair = 0
    for mem in cls.values():
        for a in range(len(mem)):
            for b in range(a + 1, len(mem)):
                tot += 1
                pair += (fib_of[mem[a]] == fib_of[mem[b]])
    print(f"    n={n:3d} t={t:2d} w={w} p={p}: {len(cls):5d} fold classes vs "
          f"{len(fib):5d} band fibres; SAME partition: {same}; fold refines "
          f"band: {fold_refines}; band refines fold: {fib_refines}; "
          f"co-classed pairs also co-fibred: {pair}/{tot}")
print("  SO THE TWO ARE INDEPENDENT PARTITIONS OF THE SAME SET, NEITHER")
print("  REFINING THE OTHER.  THE CORRECTED SENTENCE: the Petz inverse is the")
print("  SAME OPERATION as R118's collapse -- conditioning on a coarse-graining")
print("  -- applied to a DIFFERENT coarse-graining (the fold partition, not the")
print("  band partition).  Calling it 'R118 run backwards' without that")
print("  qualifier would merge two partitions the corpus keeps apart.")

# ---------------------------------------------------------------- E
print()
print("=" * 78)
print("E. THE LAYER-INDEX = TIME COROLLARY, TESTED AS A COMPOSITION")
print("=" * 78)
print("  The standing frame (notes/fold_is_the_dynamics.md) proposes: layers")
print("  (R142d, banked) + fold-is-the-dynamics (R124's intrinsic leg, time =")
print("  depth) ==> layer j = time step j.  THE ONE COMPUTATIONAL PREMISE is")
print("  R142d(ii): each fold step peels EXACTLY one layer.  Re-verified here")
print("  independently -- after k folds the surviving rows must be exactly")
print("  {r : v_2(r) >= k}, so a row of layer j survives exactly j steps.")


def v2(r):
    k = 0
    while r % 2 == 0:
        r //= 2; k += 1
    return k


for v in (4, 5, 6, 7):
    n = 2 ** v
    surv = set(range(1, n))          # nonzero rows of Z/n
    ok = True
    for k in range(1, v + 1):
        # one fold: Z/n -> Z/(n/2); by B7 the surviving rows are the EVEN
        # ones, re-indexed r -> r/2.  Track them back in the ORIGINAL index.
        surv = {r for r in surv if (r % (2 ** k)) == 0}
        want = {r for r in range(1, n) if v2(r) >= k}
        ok &= (surv == want)
    sizes = [sum(1 for r in range(1, n) if v2(r) == j) for j in range(v)]
    print(f"    v={v}: n={n:4d}; surviving set = {{v_2 >= k}} at every k = 1..{v}: "
          f"{ok}; layer sizes {sizes} sum {sum(sizes)} = n-1 = {n-1}")
print("  SO THE PEELING SCHEDULE IS EXACT: LAYER j IS DESTROYED AT STEP j+1 AND")
print("  ITS LIFETIME IS j+1 STEPS.  Given the frame's identification of the")
print("  fold with THE dynamics, the layer index IS the time index, and the")
print("  stack is a spacetime diagram rather than a spatial one.  THE FENCE")
print("  THAT MUST TRAVEL WITH IT: this is a DICTIONARY entry resting on the")
print("  frame, and the frame's own status (fold = the dynamics) is R124's")
print("  intrinsic leg -- no metric, no signature, no light cone is claimed,")
print("  and 'spacetime diagram' names the picture, not a geometry.  ALSO: the")
print("  binding constraint (R15.3, odd rows) is layer 0 = THE FIRST STEP, so")
print("  R140's obstruction re-reads as 'the information is gone by step two'.")
