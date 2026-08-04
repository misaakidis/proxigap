#!/usr/bin/env python3
"""
R240 -- SCHWARZSCHILD CELLS, THE TWO-CALIBRATIONS CROSS-CHECK, AND THE
CLOCK TABLE.

  A. THE HORIZON-LEVEL-vs-WEIGHT CANDIDATE, decided from R148's OWN two
     banked cells: does min{w : Lambda_max(w) = 1} move with t?
  B. THE TWO-CALIBRATIONS CROSS-CHECK, run ONCE with the arithmetic
     shown, after fixing the naive mapping explicitly.  Both inputs are
     CALIBRATIONS (inputs), so a consistent outcome would move nothing;
     an inconsistent one kills the naive mapping.
  C. THE CLOCK TABLE's six cites, checked one by one.
"""

from math import log2, log


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ----------------------------------------------------------------- section A
rule("A. DOES THE COLLAPSE LEVEL MOVE WITH THE WEIGHT?  R148's OWN DATA")

print("  R148 banked TWO cells, verbatim:")
print("    (16,4,97): Lambda_max by w = 44, 4, 4, 1, 1, 1 for w = 1..6")
print("               (hidden bits 5.46, 2.00, 2.00, 0.00, 0.00, 0.00)")
print("    (16,6,97): 136, 5, 3, 1, 1, 1  (7.09, 2.32, 1.58, 0.00, 0.00, 0.00)")
print()
cells = {4: [44, 4, 4, 1, 1, 1], 6: [136, 5, 3, 1, 1, 1]}
print("      t    Lambda_max(w=1..6)          min{w : Lambda_max = 1}")
levels = {}
for t, lam in cells.items():
    lvl = min(w for w, L in enumerate(lam, start=1) if L == 1)
    levels[t] = lvl
    print(f"     {t:2d}    {str(lam):26s}  {lvl}")
print()
print(f"  -> the collapse level is {levels[4]} at t = 4 and {levels[6]} at "
      f"t = 6: IDENTICAL.")
print("  THE HORIZON LEVEL DOES NOT MOVE WITH THE WEIGHT in the banked data,")
print("  so THE CANDIDATE MISTYPES -- and mistype-is-the-result.")
print()
print("  WHAT DOES MOVE WITH t is Lambda_max AT SMALL w -- 44 vs 136, i.e.")
print("  hidden bits 5.46 vs 7.09 -- the DEPTH OF THE AMBIGUITY, not the")
print("  BUDGET AT WHICH IT CLOSES.  So the weight sets HOW MUCH is hidden")
print("  from an under-budgeted observer, NOT WHERE the horizon sits.")
print("  GR's r_s = 2GM has the mass setting the LOCATION; in-model the")
print("  weight sets the DEPTH.  DIFFERENT ROLES, so the analogy fails at")
print("  the very feature it was built on.")
print()
print("  AND THE CANDIDATE WAS DOUBLY BLOCKED ANYWAY: it rests on")
print("  'mass = the weight t', which R194 item (6) DECLINED to VOCABULARY")
print("  ('place OBSERVED quantities onto in-model ones with no map")
print("  exhibited, so BOTH ARE DECLINED and kept as VOCABULARY') -- so even")
print("  a t-dependent level would have inherited vocabulary grade.")

# ----------------------------------------------------------------- section B
rule("B. THE TWO-CALIBRATIONS CROSS-CHECK -- MAPPING FIXED, RUN ONCE")

print("  THE PRIOR FRAME, stated plainly before any arithmetic:")
print("   * internal meters cannot read depth: I(meter;k) = 0 (R205);")
print("   * the coherence curve is depth-blind (R231);")
print("   * the entropy clock hit TWO walls (R230): a growth law the model")
print("     CANNOT POSE at the universe instance, and a MISSING rendering map;")
print("   * and the 2^408 <-> de Sitter match is a CALIBRATION, not a")
print("     prediction (R228) -- so 'the entropy given by the universal prime")
print("     EXPLAINS the age' is CIRCULAR AS STATED: the entropy number is an")
print("     INPUT, and an input cannot explain what it was fitted to.")
print()
print("  THE MAPPING, FIXED EXPLICITLY FROM BANKED ROWS BEFORE RUNNING.")
print("  R230 warned that 'what doubles per fold' is not one quantity, so the")
print("  two candidates are separated and named:")
print("    MAPPING (i)  SCALE: one fold = one DOUBLING of the scale factor")
print("                 (R153's expansion reading; H = ln 2 per fold-step).")
print("    MAPPING (ii) LEDGER: one fold adds the per-step branch bits")
print("                 (R157's ACCESSIBLE/LEDGER split).")
print("  THESE ARE DIFFERENT QUANTITIES AND ARE NOT MULTIPLIED TOGETHER.")
print()

# --- calibration B: step duration from H0
MPC_KM = 3.0856775814913673e19
GYR_S = 3.1557e16
H0_kms_mpc = 70.0                      # [OK] own-knowledge, order of magnitude
H0_s = H0_kms_mpc / MPC_KM
hubble_time_s = 1.0 / H0_s
hubble_time_gyr = hubble_time_s / GYR_S
tau_step_gyr = log(2.0) * hubble_time_gyr

print("  CALIBRATION B (expansion rate -> step duration):")
print(f"    H0 = {H0_kms_mpc} km/s/Mpc  [OK]  ->  1/H0 = {hubble_time_gyr:.3f} Gyr")
print(f"    H = ln 2 per fold-step (R153/R165b)  ->  tau_step = ln2 / H0")
print(f"    tau_step = {log(2.0):.6f} x {hubble_time_gyr:.3f} = "
      f"{tau_step_gyr:.4f} Gyr per fold")
print()

# --- calibration A via mapping (i)
doublings_since_planck = 202           # DEEP's own recipe input [OK]
age_gyr = 13.8                         # [OK]
print("  CALIBRATION A via MAPPING (i) (elapsed folds from the scale):")
print(f"    DEEP's own recipe input: 'scale-factor doublings since the Planck")
print(f"    epoch = {doublings_since_planck}'  ->  k_S = {doublings_since_planck} folds elapsed")
print()
print("  THE CROSS-CHECK, RUN ONCE:")
pred_age = doublings_since_planck * tau_step_gyr
print(f"    predicted age = k_S x tau_step = {doublings_since_planck} x "
      f"{tau_step_gyr:.4f} = {pred_age:.1f} Gyr")
print(f"    measured age  = {age_gyr} Gyr  [OK]")
print(f"    RATIO         = {pred_age/age_gyr:.1f}")
print()
print("  AND THE SAME CONTRADICTION READ THE OTHER WAY, which is the sharper")
print("  form because it needs no age input at all:")
d_from_H0 = age_gyr / tau_step_gyr
print(f"    doublings implied by H0 over the measured age = "
      f"{age_gyr} / {tau_step_gyr:.4f} = {d_from_H0:.3f}")
print(f"    doublings required by the expansion history      = "
      f"{doublings_since_planck}")
print(f"    THE SAME QUANTITY -- 'doublings' -- READ TWO WAYS DIFFERS BY "
      f"{doublings_since_planck/d_from_H0:.0f}x")
print()
print("  VERDICT ON MAPPING (i): **INCONSISTENT**, by a factor of about "
      f"{pred_age/age_gyr:.0f}.")
print("  THE NAIVE FOLD-PER-HUBBLE-TIME MAPPING IS DEAD.")
print()
print("  AND THE CAUSE IS BANKED, SO THIS IS NOT A NEW LIABILITY: the model's")
print("  H is CONSTANT with ZERO DRIFT -- 'THE INFINITE CODE CRYSTAL IS PURE")
print("  de SITTER' (R163e) -- and a constant-H history cannot deliver 202")
print("  doublings within one Hubble time, because at constant H the number")
print("  of doublings in one Hubble time is exactly 1/ln2 = "
      f"{1/log(2.0):.3f}.")
print("  A universe with 202 doublings and an age of ~1 Hubble time REQUIRES")
print("  H to have been far larger in the past.  THE DISCREPANCY IS THE")
print("  PURE-de-SITTER SHAPE MEETING A NON-de-SITTER EXPANSION HISTORY, which")
print("  the corpus already carries as a registered falsifiable shape.")
print()
print("  MAPPING (ii) DOES NOT EVEN RUN: the ledger's per-step increment needs")
print("  (n,t), and R230 (following R132) established that (n,t) is NOT POSABLE")
print("  at the cosmological instance -- about 2^407 free pairs.  SO THE")
print("  SECOND NATURAL MAPPING IS NOT EVALUABLE AT ALL.")
print()
print("  THE ROUND'S PRODUCT: BOTH NATURAL MAPPINGS FAIL, FOR TWO DIFFERENT")
print("  REASONS -- one runs and self-contradicts by ~142x, the other cannot")
print("  be posed -- SO R230's WALL IS CONFIRMED QUANTITATIVELY.  The rendering")
print("  gate does NOT move: both calibrations are INPUTS, and an inconsistency")
print("  between two inputs kills a MAPPING, not a model.")

# ----------------------------------------------------------------- section C
rule("C. THE CLOCK TABLE -- SIX ROWS, EACH CITE CHECKED")

rows = [
    ("THE FOLD TICK", "the only dynamical time: global, synchronous, "
     "irreversible", "R231 (layer = global now) + the arrow", True,
     "stands as cited"),
    ("THE MACHINE INDEX", "an INDEX, not a time -- computation's counter on "
     "the angular axis", "R181, as corrected and re-verified in R231", True,
     "stands as cited"),
    ("REMAINING BUDGET v - k", "REFUSED as a clock: unreadable, and 'an "
     "unreadable quantity is not a clock'", "R233 section 3 (I(meter;k)=0, "
     "R205)", True, "stands as cited"),
    ("THE ENTROPY CLOCK", "external-reader only, two walls", "R230", True,
     "stands as cited"),
    ("THE RATE METER", "a METER of rate, not a clock of elapsed time; the "
     "three appearances are ONE NUMBER in three instrument coordinates",
     "R158", True, "stands as cited -- R158's own words are 'The three "
     "appearances are one number in three instrument coordinates'"),
    ("THE REDSHIFT LADDER", "direction-independent: expansion-redshift and "
     "infall-redshift are the same data", "brief cites R154", False,
     "MISATTRIBUTED: R154 is the no-assembly-clock round; the "
     "direction-independence is R153 item e1 ('THE REDSHIFT LADDER IS "
     "B7-EXACT ... EXPANSION-REDSHIFT AND INFALL-REDSHIFT ARE THE SAME "
     "DATA'), checked at v = 4, 8, 16"),
]

print(f"  {'row':24s} {'cite as briefed':34s} stands?")
print("  " + "-" * 74)
for (name, _, cite, ok, note) in rows:
    print(f"  {name:24s} {cite:34s} {'YES' if ok else 'NO'}")
print()
for (name, desc, cite, ok, note) in rows:
    if not ok:
        print(f"  CORRECTION -- {name}: {note}")
print()
print("  THE BRIEF'S OWN RULE: 'the synthesis banks only if all six rows stand")
print("  as cited'.  FIVE STAND; ONE IS MISATTRIBUTED.  So the synthesis banks")
print("  ONLY AFTER THE SIXTH CITE IS CORRECTED to R153e1 -- a correction, not")
print("  a refusal, since the CONTENT is banked and only the round number was")
print("  wrong.")

rule("BIT-GAIN 0.0000 -- a mistype, a dead mapping, and a corrected table")
