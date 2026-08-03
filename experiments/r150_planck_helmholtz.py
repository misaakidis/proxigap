#!/usr/bin/env python3
"""R150 -- Planck's law and Stokes-Helmholtz reciprocity, adjudicated.

Adjudicates notes/planck_helmholtz.md ("For R150" is the spec) with the
scanner's transcription notes/planck_helmholtz_scan.md consumed, and scores
the pre-registered melt-spectrum prediction against the CMB instrument's
committed data (experiments/stark_cmb_*).
"""
import csv, glob, math
from collections import defaultdict
from fractions import Fraction as F

print("=" * 78)
print("A. THE FERMI-DIRAC THEOREM -- THE REARRANGEMENT, DONE EXACTLY")
print("=" * 78)
print("  THE BANKED INPUT, at the R140-corrected scale: the Boltzmann")
print("  inversion reads  B / (n/2 - B) = exp(-(n/2)/T).  Solve for B/(n/2):")
print("      B = (n/2 - B) e^{-x} with x = (n/2)/T")
print("      B (1 + e^{-x}) = (n/2) e^{-x}")
print("      B/(n/2) = e^{-x} / (1 + e^{-x}) = 1 / (e^{x} + 1).")
print("  THAT IS THE FERMI-DIRAC OCCUPATION, exactly, with no approximation")
print("  and no new object.  CHECKED NUMERICALLY at three points, both")
print("  directions (from the banked form to the FD form and back):")
print(f"    {'n':>6} {'T':>10} {'x=(n/2)/T':>12} {'B/(n/2) via banked':>20} "
      f"{'1/(e^x+1)':>14} {'|diff|':>10}")
for (n, T) in ((64, 8.0), (256, 40.0), (2 ** 20, 100000.0)):
    m = n / 2
    x = m / T
    # banked form: B/(m - B) = e^{-x}  =>  B = m e^{-x}/(1 + e^{-x})
    B = m * math.exp(-x) / (1 + math.exp(-x))
    lhs = B / m
    rhs = 1.0 / (math.exp(x) + 1.0)
    print(f"    {n:>6} {T:>10.1f} {x:>12.6f} {lhs:>20.12f} {rhs:>14.12f} "
          f"{abs(lhs-rhs):>10.2e}")
print("  AND THE INVERSE CHECK: starting from B/(n/2) = 1/(e^x + 1), the")
print("  banked ratio B/(n/2 - B) must return exp(-x):")
for (n, T) in ((64, 8.0), (256, 40.0), (2 ** 20, 100000.0)):
    m = n / 2
    x = m / T
    B = m / (math.exp(x) + 1.0)
    print(f"    n={n:>8} T={T:>9.1f}: B/(m-B) = {B/(m-B):.12e}  vs  "
          f"exp(-x) = {math.exp(-x):.12e}")
print()
print("  THE CAUSE IS BANKED AND IS NOW SOURCED ON THE SEEDED PAGE ITSELF.")
print("  The scan CORRECTS the brief's expectation: Fermi-Dirac is PRESENT on")
print("  the Planck's-law page -- 'There is another fundamental equilibrium")
print("  energy distribution: the Fermi-Dirac distribution, which describes")
print("  fermions ... The two distributions differ because multiple bosons can")
print("  occupy the same quantum state, while multiple fermions cannot.'  SO")
print("  THE CAUSE SENTENCE (hard-core exclusion implies FD) HAS A SAME-PAGE")
print("  SOURCE.  In-model the exclusion is INTEGRALITY: occupancies are 0/1,")
print("  a bond is broken or not, and no double occupation is definable.")
print("  THE R123 IRONY, WORTH ONE SENTENCE AND NO MORE: spin-statistics is")
print("  DECOUPLED here -- R123's fence quoted whole, DOUBLE COVER YES, SPIN")
print("  STRUCTURE ON A RIEMANNIAN MANIFOLD NO, CHIRALITY NOT DEFINABLE, the")
print("  Fermi negative being about STATISTICS ONLY -- and yet the THERMAL")
print("  statistics is Fermi-Dirac purely from hard-core counting.")
print("  STATISTICS-FROM-EXCLUSION WITHOUT STATISTICS-FROM-SPIN.  This does")
print("  NOT reopen R123: FD here is the statistics of the BOND/DEFECT")
print("  occupation numbers, not of particles with exchange phases.")
print()

print("=" * 78)
print("B. THE FLAT QUANTUM, AND THE MODE COUNT")
print("=" * 78)
print("  Every broken antipodal pair costs the same n/2 (R107/R140), so the")
print("  dispersion is FLAT: all modes at one frequency.  The historical")
print("  sibling of Planck's law with a constant quantum is Einstein's 1907")
print("  solid.  THE SCAN FENCES THIS: Einstein solid / phonons CONFIRMED")
print("  ABSENT from the Planck page, so THE EINSTEIN-SOLID NAMING KEEPS ITS")
print("  OWN-KNOWLEDGE FLAG and is banked as a flagged naming, not a sourced")
print("  one.  THE MODE COUNT is geometric rather than quadratic: the layer")
print("  decomposition gives n/2^{j+1} rows in layer j, so the density of")
print("  states halves per scale where 3D Rayleigh-Jeans grows as nu^2.")
for v in (4, 8, 16):
    n = 2 ** v
    sizes = [n // 2 ** (j + 1) for j in range(v)]
    print(f"    v={v:3d} n={n:7d}: layer sizes {sizes[:8]}{' ...' if v > 8 else ''}"
          f"  sum = {sum(sizes)} = n - 1 = {n-1}")
print()

print("=" * 78)
print("C. THE PRE-REGISTERED MELT-SPECTRUM PREDICTION, SCORED")
print("=" * 78)
print("  PRE-REGISTERED (notes/planck_helmholtz.md, before the instrument")
print("  landed): 'the melt's per-scale Haar power should be (modes per scale)")
print("  x (flat FD occupation) -- i.e. per-MODE flat, per-SCALE geometric.'")
print("  THE INSTRUMENT HAS LANDED (experiments/stark_cmb_*_wavelet.csv), so")
print("  the prediction is scored rather than left standing.")
for path in sorted(glob.glob("experiments/stark_cmb_*_wavelet.csv")):
    per = defaultdict(list)
    cells = {}
    with open(path) as fh:
        for row in csv.DictReader(l for l in fh if not l.startswith("#")):
            k = int(row["scale"])
            per[k].append(float(row["mean_intensity"]))
            cells[k] = int(row["cells_total"])
    if not per:
        continue
    ks = sorted(per)
    tag = path.split("stark_cmb_")[1].replace("_wavelet.csv", "")
    vals = [sum(per[k]) / len(per[k]) for k in ks]
    fine = [v for k, v in zip(ks, vals) if k <= 13]
    print(f"    {tag:>28}: scales {ks[0]}..{ks[-1]}; per-cell power over "
          f"scales 1-13: min {min(fine):.4f} max {max(fine):.4f} "
          f"mean {sum(fine)/len(fine):.4f}")
    geo = all(cells[ks[i + 1]] * 2 == cells[ks[i]] for i in range(len(ks) - 1))
    print(f"    {'':>28}  cells per scale halve exactly (geometric): {geo}; "
          f"cells = {[cells[k] for k in ks[:6]]} ...")
print("  VERDICT ON THE PRE-REGISTRATION: THE SHAPE IS A HIT AND THE CAUSE IS")
print("  NOT TESTED, AND BOTH HALVES MUST BE SAID.  HIT: per-MODE (per-cell)")
print("  power is FLAT across the fine scales and the mode count per scale is")
print("  EXACTLY geometric (cells halve, verified above), so the predicted")
print("  factorization (modes per scale) x (flat per mode) is the measured")
print("  shape.  NOT TESTED: the flat level is 1/12 = 0.0833, which is the")
print("  VARIANCE OF A UNIFORM DISTRIBUTION -- the equidistribution level a")
print("  low-degree polynomial's values give over F_p -- and it is the same")
print("  for crystal and melt alike.  SO THE MEASURED FLATNESS IS EXPLAINED BY")
print("  EQUIDISTRIBUTION AND DOES NOT EVIDENCE AN FD OCCUPATION NUMBER.  The")
print("  prediction's geometry lands; its thermodynamic attribution does not,")
print("  and claiming otherwise would be reading a banked counting identity")
print("  into a measurement that cannot see it.")
print()

print("=" * 78)
print("D. STOKES-HELMHOLTZ RECIPROCITY -- KERNEL YES, DYNAMICS NO")
print("=" * 78)
print("  ATTRIBUTION, CORRECTED BY THE SCAN: Stokes (1849, partial) plus")
print("  Helmholtz (1856, Handbuch der physiologischen Optik) -- use")
print("  STOKES-HELMHOLTZ, never Helmholtz alone.")
print("  THE KERNEL HALF, CHECKED: the pairing omega^{rx} is symmetric under")
print("  r <-> x, i.e. the DFT matrix is its own transpose.  VERIFIED exactly")
print("  in the exponent lattice (r x = x r mod n), which is the statement")
print("  without floating point:")
for n in (8, 16, 64):
    bad = sum(1 for r in range(n) for x in range(n)
              if (r * x) % n != (x * r) % n)
    print(f"    n={n:4d}: exponent mismatches over all {n*n} (r,x) pairs = {bad}")
print("  AND THE SCAN SOURCES THE NAMING AT ITS STANDARD HOME: reciprocity is")
print("  derived there from GREEN'S-FUNCTION SYMMETRY -- 'switching r_A and")
print("  r_O ... will not change the result; that is to say, Psi(r_A,r_O) =")
print("  Psi(r_O,r_A) ... which is the mathematical statement of the")
print("  reciprocity theorem'.  Our omega^{rx} symmetry is the finite-abelian")
print("  instance, and the corpus already banked its structural content as the")
print("  S/T Stone-von Neumann pair (#53) and R125's functional equation.")
print()
print("  THE DYNAMICS HALF, AND THE SPLIT IS THE CONTENT.  Ray reversal is a")
print("  TIME-REVERSAL statement, and the fold is a semigroup, so dynamical")
print("  reciprocity FAILS in-model.  THE SCAN GIVES THE OPTICS-SIDE TWIN")
print("  EXACTLY: reciprocity 'only truly applies in situations of elastic")
print("  scattering ... where electrons lose energy ... there is not")
print("  time-reversal symmetry'.  AND THE SCAN ALSO CORRECTS THE BRIEF'S")
print("  ONE-CONDITION PICTURE: there are THREE breaking conditions on the")
print("  page -- magnetic fields in the path, nonlinearity of the medium, and")
print("  moving objects -- so 'non-reciprocal media' must not be reduced to")
print("  the magnetic case, and Faraday rotation is NOT confirmed as a term.")
print("  THE ADDED LAYER GOES THE OTHER WAY: Glauber has detailed balance BY")
print("  DESIGN (R124's design law), so the ADDED drive is reciprocal while")
print("  the INTRINSIC dynamics is not.  NOTE THE SCAN'S GAP: detailed balance")
print("  is CONFIRMED ABSENT from the reciprocity page, so that half is stated")
print("  in-model with no external warrant.")
print()

print("=" * 78)
print("E. THE KIRCHHOFF CANDIDATE -- BOOKKEEPING IDENTITY OR ASSUMPTION?")
print("=" * 78)
print("  THE BRIDGE IS ON THE PAGE ITSELF, which is the round's nicest scan")
print("  result: 'In his magisterial proof of the validity of Kirchhoff's law")
print("  of equality of radiative emissivity and absorptivity, PLANCK makes")
print("  repeated and essential use of the Stokes-Helmholtz reciprocity")
print("  principle.'  The user's two seeds meet there.")
print("  THE IN-MODEL CANDIDATE: the fold's EMISSION (the bits pushed into the")
print("  environment register) and the unfold's ABSORPTION (the bits restored")
print("  from it) are the SAME B bits, so Kirchhoff's balance would be an")
print("  EXACT BOOKKEEPING IDENTITY rather than an equilibrium assumption.")
print("  ADJUDICATED: THE IDENTITY IS TRUE AND IT IS TRIVIAL, AND THE HONEST")
print("  VERDICT SAYS BOTH.  It is true because the dilation is unitary --")
print("  R142's U|c>|0> = |fold c>|d(c)> with (fold c, d) determining c -- so")
print("  the register's size on the way out equals its size on the way back:")
for (n, t) in ((8, 4), (16, 4), (16, 6)):
    from itertools import combinations
    m = n // 2
    cls = defaultdict(list)
    for M in combinations(range(n), t):
        S = set(M)
        cls[tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                  for y in range(m))].append(M)
    sizes = sorted({len(v) for v in cls.values()})
    bits = sorted({int(round(math.log2(s))) for s in sizes})
    print(f"    n={n:3d} t={t:2d}: class sizes {sizes} -> emitted bits {bits}"
          f" = absorbed bits {bits} (the same register, read twice)")
print("  IT IS TRIVIAL BECAUSE THE EQUALITY IS DEFINITIONAL: the same register")
print("  appears on both sides of one unitary, so no balance is being derived")
print("  and no equilibrium is being assumed -- there is nothing that could")
print("  have come out unequal.  SO THE CANDIDATE BANKS AS A NAMING WITH THE")
print("  MODALITY STATED: in-model, KIRCHHOFF'S EQUALITY IS AN IDENTITY RATHER")
print("  THAN A LAW, and what that buys is not a new result but a precise")
print("  statement of WHY the physical version needs an equilibrium hypothesis")
print("  and ours does not -- the dilation is explicit here and implicit")
print("  there.  Naming bar met; no mechanism claimed.")
