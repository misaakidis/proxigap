#!/usr/bin/env python3
"""R168 -- the misfit re-attachments, adjudicated.

Adjudicates notes/misfits_reattachment.md ("For R168" is the spec), plus the
orchestrator's mid-round addendum (the misfit registry gains a sixth row: the
OBSERVED HIGGS BOSON; reference assembly notes/particle_standings.md, 026a987).

CONSULT-BACKWARDS IS RUN FIRST AND IN FULL, because it changes three of the
five items:

  A.  A1, BORN -> THE DILATION.  The re-address lands, and the price is
      measured: the retrodiction weights are 2^{-B} with B the broken-bond
      count, so they are UNIFORM ON THE CLASS and DYADIC.  R48's identity
      reappears one level up rather than being escaped.
  B.  A2, ASYMMETRY -> THE FOLD.  The brief's gate is MISREAD: R105 KILLED
      the doubler and proved the zone-edge mode sigma-EVEN, so there is no
      "odd sector's banked particle reading" to consult.  The same misread
      is committed in notes/particle_standings.md line 22.  The dictionary
      identification is refused three ways; the theorem half is a STITCH on
      R40 (which the brief's cite list omits).
  C.  A3, RENORMALIZATION.  The flow half is ALREADY BANKED at R116 as
      EARNED VOCABULARY with a fence the brief drops.
  D.  A4, INTERACTIONS.  The premise "interactions are refused" is wrong:
      the interaction ENERGY exists and is machine-checked; what is absent
      is any map from energies to evolutions.  Verified numerically here.
  E.  ABSENCE CHECKS (recursive, no head) + the mechanical cite sweep.
"""
import os
import re
import glob
import json
from itertools import combinations
from collections import defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78


def anti(M, n):
    m, S = n // 2, set(M)
    return tuple((1 if y in S else 0) - (1 if (y + m) in S else 0)
                 for y in range(m))


def foldvec(M, n):
    m, S = n // 2, set(M)
    return tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                 for y in range(m))


def build_cell(n, t):
    cfgs = list(combinations(range(n), t))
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
    inv = {v: k for k, v in fid.items()}
    return cfgs, fi, ds, cls, len(fid), inv


def channel(rho, fi, ds, D):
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


# ==================================================================== 0
print(BAR)
print("0. CONSULT-BACKWARDS, RUN FIRST -- WHAT THE BRIEF DID NOT KNOW")
print(BAR)
print("  Four banked rows govern this round and three of them contradict a")
print("  premise of the brief.  Each is checked mechanically in section E.")
print()
print("  (i)  R48  BORN.IS.COUNTING.IDENTICALLY.GAP.NOT.APPLICABLE:")
print("       'Born = counting IDENTICALLY on the whole of this object's")
print("       state space ... the object has NO Born-rule phenomenology to")
print("       explain -- no interference between unequal amplitudes, no")
print("       probability structure beyond counting.'")
print("  (ii) R105 NO.DOUBLER.THE.ZONE.EDGE.IS.SIGMA.EVEN...:  the doubler is")
print("       KILLED TWICE, the zone-edge mode is proved sigma-EVEN, and")
print("       fence 3 forbids citing the chirality naming 'as evidence that a")
print("       fermionic structure exists'.  THERE IS NO ODD-SECTOR PARTICLE")
print("       READING BANKED AT R105 -- the brief and notes/particle_standings")
print("       line 22 both assert the opposite of the record.")
print("  (iii)R116 ...NATIVE.RG.SCALE.EARNED...:  'THE RADIAL DIRECTION IS RG")
print("       SCALE: CRYSTAL-NATIVE' is banked, as EARNED VOCABULARY, with the")
print("       fence 'it names the banked fold filtration and adds nothing to")
print("       it; it may be used as language and must not be cited as a")
print("       result.'  A3's flow half is a STITCH, and it inherits a fence.")
print("  (iv) INTERACTION.EXISTS.AND.IS.INTERFERENCE.AND.VANISHES.ON.THE")
print("       .CRYSTAL (Lean, sorry-free):  'THE MODEL HAS AN INTERACTION")
print("       ENERGY ... INTERACTION ENERGY WITHOUT INTERACTION DYNAMICS ...")
print("       the binding constraint on the programme is not the absence of")
print("       an interaction term but the absence of any map from energies to")
print("       evolutions.'  A4's premise is wrong and its question is sharper.")
print()

# ==================================================================== A
print(BAR)
print("A. ITEM (a) -- BORN'S PROBABILITY RE-ADDRESSED TO THE DILATION")
print(BAR)
print("  THE CANDIDATE: Born weights are retrodiction fidelities 2^{-B}, so")
print("  the probabilistic content lives on part 7 (the dilation/memory) and")
print("  not on part 11 (the probe).  R48 + R144 are asked to compose.")
print()
print("  A1.  THE STRUCTURE OF THE WEIGHTS.  A fold class is determined by the")
print("  fold image; the positions carrying a 1 are exactly the free bits, so")
print("  the class size is 2^{#ones} and #ones is R156's broken-bond count B.")
print("  CHECKED as a set equality at five cells, together with the achieved")
print("  B-spectrum (R167e's parity law re-verified as a by-product).")
print()
cells = ((8, 4), (8, 3), (12, 4), (16, 4), (16, 6))
allB = {}
for (n, t) in cells:
    cfgs, fi, ds, cls, D, inv = build_cell(n, t)
    okpow, okB = True, True
    Bs = set()
    for a, mem in cls.items():
        fv = inv[a]
        B = sum(1 for x in fv if x == 1)
        Bs.add(B)
        if len(mem) != 2 ** B:
            okpow = False
        if (B - t) % 2 != 0 or B > min(t, n - t):
            okB = False
    allB[(n, t)] = sorted(Bs)
    pred = sorted(b for b in range(0, min(t, n - t) + 1) if (b - t) % 2 == 0)
    print(f"    n={n:3d} t={t:2d}: {len(cfgs):5d} configs, {D:5d} classes; "
          f"class size = 2^B at every class: {okpow}; "
          f"B = t mod 2 and B <= min(t,n-t): {okB}")
    print(f"              achieved B = {sorted(Bs)}   predicted = {pred}   "
          f"SET EQUALITY: {sorted(Bs) == pred}")
print()
print("  A2.  THE PETZ OUTPUT IS FLAT ON EVERY CLASS -- so the 'probability'")
print("  the re-address buys is the UNIFORM counting measure on the class.")
print("  Diagonal max/min ratio over every class of two cells:")
for (n, t) in ((8, 4), (12, 4)):
    cfgs, fi, ds, cls, D, inv = build_cell(n, t)
    N = len(cfgs)
    sig = np.eye(N, dtype=complex) / N
    Es = channel(sig, fi, ds, D)
    ev = np.real(np.diag(Es))
    Em = np.diag(1.0 / np.sqrt(ev))

    def petz(rho):
        return adjoint(Em @ rho @ Em, fi, ds, N) / N

    worst_flat, worst_val = 0.0, 0.0
    for a, mem in cls.items():
        rho_out = np.zeros((D, D), dtype=complex)
        rho_out[a, a] = 1.0
        rec = np.real(np.diag(petz(rho_out)))
        sup = rec[mem]
        worst_flat = max(worst_flat, float(sup.max() - sup.min()))
        worst_val = max(worst_val, float(abs(sup.max() - 1.0 / len(mem))))
    print(f"    n={n:3d} t={t:2d}: max spread of the diagonal inside a class = "
          f"{worst_flat:.2e}; |weight - 1/|class||_max = {worst_val:.2e}")
print("    So <c|Petz(fold(c))|c> = 1/|class| = 2^{-B} at every member of")
print("    every class: A BORN-SHAPED NUMBER THAT IS THE COUNTING MEASURE.")
print()
print("  A3.  THE PRICE, WHICH IS THE ITEM'S REAL CONTENT.  The achievable")
print("  weight set is EXACTLY {2^{-B}} with B in the parity-constrained")
print("  spectrum above -- a finite set of DYADIC rationals, per cell:")
for (n, t) in cells:
    vals = [f"2^-{b}" for b in allB[(n, t)]]
    print(f"    n={n:3d} t={t:2d}: {len(vals)} distinct weights: {', '.join(vals)}")
print("    NO NON-DYADIC WEIGHT IS REPRESENTABLE, and no weight is non-uniform")
print("    within its class.  R48's finding is therefore NOT escaped by moving")
print("    the address: |amplitude|^2 = counting measure held on the state")
print("    space, and 1/|class| = counting measure holds on the memory.  ONE")
print("    IDENTITY, TWO PARTS.  What the re-address DOES buy is an")
print("    OPERATIONAL MEANING (a success rate for reconstructing the erased")
print("    past) where R48 had only a shape.")
print()

# ==================================================================== B
print(BAR)
print("B. ITEM (b) -- ASYMMETRY AS THE FILTER")
print(BAR)
print("  B1.  THE GATE THE BRIEF NAMES DOES NOT EXIST.  The brief says")
print("  'consult R105's doubler round FIRST -- the odd sector's banked")
print("  particle reading is the gate'.  R105 banked the OPPOSITE, twice:")
print("  the doubler is killed, and the zone-edge mode m = n/2 is sigma-EVEN.")
print("  RE-VERIFIED INDEPENDENTLY HERE (chi_{n/2}(x+n/2) = chi_{n/2}(x) *")
print("  zeta_n^{n^2/4}, trivial iff n | n^2/4 iff 4 | n):")
for v in range(2, 12):
    n = 2 ** v
    m = n // 2
    print(f"    n=2^{v:<2d}={n:5d}: zone-edge mode m={m:5d}, m even = {m % 2 == 0}, "
          f"twist exponent (n^2/4)/n = {(n * n // 4) // n:5d} integer = "
          f"{(n * n // 4) % n == 0}  -> sigma-EVEN")
print("    SO THE 'ANTIPODAL DOUBLER' IS NOT IN THE ODD SECTOR AT ALL, and")
print("    R105 fence 3 forbids reading the parity grading as particle")
print("    content.  The misread is committed twice in the repository:")
print("    notes/misfits_reattachment.md ('R105's doubler round banked the odd")
print("    sector's particle reading') and notes/particle_standings.md line 22")
print("    ('The odd sector's particle reading: the lattice doubler at the")
print("    antipode (R105)').  BOTH ARE CORRECTED BY THIS ROUND.")
print()
print("  B2.  WHAT IS TRUE IS ALREADY BANKED, AND EARLIER THAN THE BRIEF SAYS.")
print("  The brief cites R161/#103/R160 for the maximal parity asymmetry; the")
print("  ORIGIN is R40 -- 'maximal parity violation is a THEOREM here, not an")
print("  analogy' -- which also settles WHY even and not odd (the even sector")
print("  is a unital pointwise subalgebra iso to F[mu_{n/2}]; the odd sector")
print("  omits the unit, so it is not the function ring of any domain).")
print("  THE FILTER, RE-VERIFIED, WITH THE PAIRING MADE EXPLICIT:")
for v in (3, 4, 5, 6, 10):
    n, m = 2 ** v, 2 ** (v - 1)
    # apply the fold to each character vector and MEASURE the image norm
    amp = []
    for r in range(n):
        vec = np.exp(2j * np.pi * r * np.arange(n) / n)
        img = vec[:m] + vec[m:]
        amp.append(float(np.max(np.abs(img))))
    survive = [r for r in range(n) if amp[r] > 1e-9]
    killed = [r for r in range(n) if amp[r] <= 1e-9]
    pairs = [(2 * j, 2 * j + 1) for j in range(m)]
    one_each = all((amp[a] > 1e-9) != (amp[b] > 1e-9) for a, b in pairs)
    # post-fold asymmetry of a pair: (surviving amplitude - annihilated)
    #                                / (surviving + annihilated)
    asym = float(np.mean([(amp[a] - amp[b]) / (amp[a] + amp[b])
                          for a, b in pairs]))
    print(f"    n={n:5d}: modes {n:5d}, survive {len(survive):5d}, "
          f"annihilated {len(killed):5d}; pairing r <-> r+1 gives "
          f"{len(pairs):5d} pairs, exactly one survivor per pair: {one_each}; "
          f"mean post-fold pair asymmetry (S-K)/(S+K) = {asym:.6f}")
print("    THE SURVIVING FRACTION OF EACH PAIR IS 1.000000 EXACTLY: the arrow")
print("    is maximally parity-asymmetric, at every step, by theorem.")
print()
print("  B3.  AND THAT IS THE WRONG SHAPE FOR THE PHENOMENON.  Baryogenesis's")
print("  entire content is that the asymmetry is TINY AND NONZERO: the")
print("  observed baryon-to-photon ratio is eta ~ 6.1e-10.  The crystal's")
print("  filter gives 1 -- one survivor per pair, everywhere, always.")
print(f"    ratio of the model's shape to the observed one: "
      f"{1.0 / 6.1e-10:.3e}")
print("    A MODEL THAT ANNIHILATES 100% OF ONE SECTOR DOES NOT EXPLAIN A")
print("    10^{-9} RESIDUAL; IT DELETES THE PUZZLE.  The re-attachment matches")
print("    the qualitative outcome (one sector survives) and misses the only")
print("    quantitative content there is, in the direction that removes it.")
print()
print("  B4.  THE PRECONDITION TEST, WHICH THE BRIEF DID NOT RUN.  Sakharov's")
print("  three conditions, tested for POSABILITY in-model:")
print("    (1) BARYON-NUMBER VIOLATION -- NOT POSABLE.  R50 banks that")
print("        BARYON-LIKE SINGLETS ARE IMPOSSIBLE IN ANY CHAIN-CONDITION")
print("        INSTANCE (a 3-constituent minimal singlet needs 3 | m and")
print("        q = 2, while the chain condition forces m a prime power), and")
print("        R50/R122 bank NO FERMIONIC SECTOR at three independent levels.")
print("        There is no baryon number to violate and no antiparticle to")
print("        pair with a particle.")
print("    (2) C AND CP VIOLATION -- NOT POSABLE.  Charge conjugation has no")
print("        in-model referent: there is no charge (no couplings, four-case")
print("        law) and no particle/antiparticle involution.")
print("    (3) DEPARTURE FROM EQUILIBRIUM -- POSABLE AND SATISFIED: the fold")
print("        is a semigroup, irreversible by T*T != TT*.")
print("    ONE OF THREE CONDITIONS IS EVEN POSABLE.  The import dies at the")
print("    precondition, before the dictionary question is reached.")
print()
print("  B5.  AND THE DICTIONARY SLOT IS OCCUPIED TWICE OVER.  The odd sector")
print("  already carries TWO banked dictionary readings: R40's P_odd = the")
print("  annihilated chirality sector (the weak-interaction analogue, [VOCAB],")
print("  fenced 'nothing about gauge structure, coupling strength, or V-A")
print("  current algebra transfers'), and R50/R39.7's odd sector = the AIR")
print("  constraint sector at blowup 2, 'radially sterile and boundary-ACTIVE'")
print("  -- the NEUTRINO row, [VOCAB].  A third, incompatible name on the same")
print("  object would make the dictionary many-to-one in the direction that")
print("  destroys it: mirror chirality, sterile neutrino and antimatter are")
print("  not the same physical concept.")
print()

# ==================================================================== C
print(BAR)
print("C. ITEM (c) -- RENORMALIZATION: THE SPLIT IS RIGHT, THE MINT IS NOT")
print(BAR)
print("  The brief calls A3 'cheap, the cites exist'.  The cites do more than")
print("  exist: R116 phenomenon 2 ALREADY BANKS the flow half, verbatim --")
print("  'PHENOMENON 2, THE RADIAL DIRECTION IS RG SCALE: CRYSTAL-NATIVE, AND")
print("  THIS IS THE ROUND'S ONE EARNED IMPORT' -- and attaches a fence the")
print("  brief drops: 'Phenomenon 2 is an EARNED VOCABULARY entry, not new")
print("  content -- it names the banked fold filtration and adds nothing to")
print("  it; it may be used as language and must not be cited as a result.'")
print("  SO A3 IS A STITCH.  What R168 adds is (i) the PLACEMENT (part 5, the")
print("  tower = the v_2 shells = the flux classes, which is where R116 put")
print("  the filtration) and (ii) the explicit SPLIT: the RUNNING half is")
print("  refused with all couplings by the four-case law (R163/R164), exactly")
print("  as R167e refused asymptotic freedom -- 'a running coupling needs a")
print("  coupling and a scale to run in'.  The misfit was a conflation of")
print("  FLOW (native, banked, vocabulary-only) with RUNNING (refused).")
print()

# ==================================================================== D
print(BAR)
print("D. ITEM (d) -- THE INTERACTION LAYER: THE PREMISE IS WRONG")
print(BAR)
print("  The brief re-addresses interactions from 'refused' to 'an UNOPENED")
print("  EXTENSION'.  Consult-backwards says the starting point is wrong in a")
print("  way that makes the address SHARPER, not weaker: the model already HAS")
print("  an interaction energy, machine-checked in Lean.  H is NOT additive,")
print("  and the defect is exactly the interference cross term")
print("      H(A u B) = H(A) + H(B) + sum_{r=1..q} 2 Re(p_r(A) conj(p_r(B))).")
print("  RE-VERIFIED NUMERICALLY HERE over the complex circle:")


def psum(A, n, r):
    return sum(np.exp(2j * np.pi * r * x / n) for x in A)


def ham(A, n, q):
    return sum(abs(psum(A, n, r)) ** 2 for r in range(1, q + 1))


def inter(A, B, n, q):
    return sum(2 * np.real(psum(A, n, r) * np.conj(psum(B, n, r)))
               for r in range(1, q + 1))


print()
print("  D1.  NON-ADDITIVITY AND THE LEAN WITNESS interaction 1 {1} {-1} = -2:")
for (n, q) in ((8, 1), (8, 2), (16, 3)):
    A, B = [0], [n // 2]          # the points 1 and -1 of mu_n
    lhs = ham(A + B, n, q)
    rhs = ham(A, n, q) + ham(B, n, q) + inter(A, B, n, q)
    print(f"    n={n:3d} q={q:d}: H(AuB)={lhs:9.5f}  H(A)+H(B)+I={rhs:9.5f}  "
          f"defect={abs(lhs - rhs):.2e}   I({{1}},{{-1}})={inter(A, B, n, q):+.5f}")
print()
print("  D2.  AND IT VANISHES ON THE CRYSTAL: a dark A (power sums 0 up to q)")
print("  has zero interaction energy with EVERY B, no disjointness needed.")
for (n, q, d) in ((8, 1, 2), (8, 3, 4), (16, 3, 4), (16, 7, 8)):
    A = list(range(0, n, n // d))        # a coset of mu_d: dark for q < d
    dark = max(abs(psum(A, n, r)) for r in range(1, q + 1)) < 1e-9
    worst = 0.0
    rng = np.random.default_rng(168)
    for _ in range(200):
        k = int(rng.integers(1, n))
        B = list(rng.choice(n, size=k, replace=False))
        worst = max(worst, abs(inter(A, B, n, q)))
    print(f"    n={n:3d} q={q:d}: A = mu_{d} coset, dark = {dark}; "
          f"max |interaction(A,B)| over 200 random B = {worst:.2e}")
print()
print("  D3.  SO THE ADDRESS IS NOT 'INTERACTIONS ARE ABSENT'.  The banked")
print("  correction reads: 'INTERACTION ENERGY WITHOUT INTERACTION DYNAMICS:")
print("  the cross term exists but has no way to act, because the dynamics is")
print("  the fold and the fold is fixed by the domain's arithmetic rather than")
print("  generated by H -- there is no exp(-iHt) and no time parameter for")
print("  one'.  THE REGISTERED QUESTION IS THEREFORE SHARPER THAN THE BRIEF'S:")
print("  an interaction layer does not owe a coupling, it owes A MAP FROM")
print("  ENERGIES TO EVOLUTIONS.  And D2 fixes its first design constraint in")
print("  advance: any layer generated by H is IDENTICALLY TRIVIAL ON THE")
print("  VACUUM, because the cross term vanishes on every dark configuration.")
print("  R122's stopping line is untouched -- no forces, no bound states, no")
print("  aggregation, no chemistry -- and this round mints none of them.")
print()

# ==================================================================== E
print(BAR)
print("E. ABSENCE CHECKS (RECURSIVE, NO HEAD) AND THE CITE SWEEP")
print(BAR)
files = sorted(glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)) + \
        sorted(glob.glob(os.path.join(ROOT, "**", "*.json"), recursive=True))
files = [f for f in files if "/.git/" not in f]
blobs = {}
for f in files:
    try:
        blobs[f] = open(f, encoding="utf-8", errors="ignore").read()
    except OSError:
        pass
print(f"  {len(blobs)} .md/.json files read recursively (no head, no prefilter).")
print()
print("  E1.  IS THE BARYOGENESIS IMPORT NEW?  Term occurrences repository-wide")
print("  (excluding the two uncommitted-at-write-time R168 artefacts):")
for term in ("Sakharov", "baryogenesis", "antimatter", "baryon asymmetry",
             "CP violation", "matter-antimatter"):
    hits = []
    for f, b in blobs.items():
        if "r168" in os.path.basename(f).lower():
            continue
        c = len(re.findall(re.escape(term), b, re.I))
        if c:
            hits.append(f"{os.path.relpath(f, ROOT)}:{c}")
    print(f"    {term:22s} -> {len(hits):2d} file(s)  "
          f"{'; '.join(hits) if hits else 'ABSENT REPOSITORY-WIDE'}")
print()
print("  E2.  THE CITE SWEEP.  Every banked string this round leans on,")
print("  checked as a verbatim substring of the file that is supposed to")
print("  carry it (ledger statements are searched as one blob).")
led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = blobs[os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md")]
cites = [
    ("R48  Born = counting identically",
     "Born = counting IDENTICALLY", ledblob),
    ("R48  no Born-rule phenomenology",
     "NO Born-rule phenomenology to explain", ledblob),
    ("R144 fidelity 2^{-B} pre-registered",
     "per-member recovery fidelity = 2^{-B} exactly", ledblob),
    ("R105 doubler killed twice",
     "THERE IS NO NIELSEN-NINOMIYA DOUBLER HERE", ledblob),
    ("R105 zone edge is sigma-even",
     "THE ZONE-EDGE MODE IS sigma-EVEN", ledblob),
    ("R105 fence: not evidence of fermionic structure",
     "must not be cited as evidence that a fermionic structure exists",
     ledblob),
    ("R40  maximal parity violation is a theorem",
     "maximal parity violation is a THEOREM here", ledblob),
    ("R40  odd is not the function ring of any domain",
     "it is not the function ring of ANY domain", ledblob),
    ("R50  no fermionic sector",
     "NO FERMIONIC SECTOR at three independent levels", ledblob),
    ("R50  baryon-like singlets impossible",
     "BARYON-LIKE SINGLETS ARE IMPOSSIBLE IN ANY CHAIN-CONDITION INSTANCE",
     ledblob),
    ("R50  odd sector radially sterile (the neutrino row)",
     "radially sterile and boundary-ACTIVE", ledblob),
    ("R116 radial direction is RG scale",
     "THE RADIAL DIRECTION IS RG SCALE: CRYSTAL-NATIVE", ledblob),
    ("R116 fence: vocabulary, not a result",
     "must not be cited as a result", ledblob),
    ("R122 stopping line",
     "THE CRYSTAL HAS MATTER AND NO INTERACTIONS", ledblob),
    ("Lean interaction exists",
     "THE MODEL HAS AN INTERACTION ENERGY", ledblob),
    ("Lean interaction energy without interaction dynamics",
     "INTERACTION ENERGY WITHOUT INTERACTION DYNAMICS", ledblob),
    ("R161 fold annihilates odd modes",
     "THE FOLD ANNIHILATES ODD MODES", routes),
    ("R167e asymptotic freedom not posable",
     "a running coupling needs a coupling and a scale to run", routes),
    ("R156/R50 Higgs mechanism without a Higgs boson",
     "Higgs mechanism", ledblob),
]
bad = 0
for label, needle, hay in cites:
    ok = needle in hay
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")
print()
print("  E3.  THE MISFIT REGISTRY, SIX ROWS (the sixth added by the")
print("  orchestrator's mid-round addendum; reference assembly")
print("  notes/particle_standings.md, 026a987).  Presence of each row's")
print("  in-model anchor:")
rows = [
    ("gravitational waves", "PRESENT-TENSE LIABILITY",
     "no metric to oscillate; the nearest in-model object is the drives'"
     " perturbations"),
    ("the observed Higgs boson", "PRESENT-TENSE LIABILITY",
     "mechanism kept, particle killed four ways (R50 x3 + R156)"),
    ("3+1 dimensionality", "NAMED MISFIT",
     "the rendering takes dimension as input"),
    ("scalable quantum computation", "SOFT KILL-SWITCH",
     "superposition is gauge without dynamics (R142)"),
    ("neutrino oscillations", "UNFIT PENDING THE LAYER",
     "needs species interference; R169/R170 in flight"),
    ("chirality", "UNDEFINED (R123), half-candidate",
     "possible re-attachment to the rendering"),
]
for name, kind, why in rows:
    print(f"    - {name:28s} {kind:26s} {why}")
print()
print("  NOTE THE REGISTRY'S OWN DISCIPLINE: these are LIABILITIES stated")
print("  honestly, not problems argued away.  Two are present-tense (an")
print("  object is observed and has no in-model account); the rest are future")
print("  switches or open addresses.")
print()
print(BAR)
print("BIT-GAIN 0.0000 -- nothing here supplies a constraint, bound or")
print("computation on harith.  Every new one-sentence phrasing is a LENS on")
print("family B until inequivalence is PROVED.")
print(BAR)
