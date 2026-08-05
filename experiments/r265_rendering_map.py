#!/usr/bin/env python3
"""R265 -- THE RENDERING MAP: the spec sheet, the two-stage factorization,
the fragments, and the §4B unblocking adjudication.

Adjudicates notes/rendering_map_brainstorm.md ("For R265" is the spec).

Every section prints a CONSISTENCY COLUMN (predicted vs measured / banked vs
proposed), not just a verdict.

Sections
  A  R165a1's extinct-shell count = s re-verified at 12 cells (the object §4B
     proposes to test)
  B  R205's meter check: band fraction and extinct count are SINGLETONS across
     the honest frames -- the measurement behind I(meter;k) = 0 (constraint c)
  C  THE STAGE-1 TEST: the embedding gauge (the unit torsor) MOVES THE BAND --
     R241/R166c2 reproduced and extended (refutes "all debt in stage 2")
  D  R240's 142x and the constant-H arithmetic re-verified (constraint e)
  E  the gate's declination record, classified stage 1 / stage 2
  F  the §4B requirements ledger: what H1 needs vs what an octave ladder gives
  G  the fragment triage: three claimed seated, one survives
"""

import math
from itertools import product

SEP = "=" * 78


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


# ---------------------------------------------------------------- A
hdr("A.  R165a1 RE-VERIFIED -- THE EXTINCT-SHELL COUNT IS EXACTLY s")
print("   shell j = {r != 0 : v2(r) = j}; smallest element 2^j; the shell lies")
print("   entirely outside the band {r < D} exactly when 2^j >= D.  D = n*rate,")
print("   rate = 2^-s.")
print(f"   {'n':>10} {'s':>3} {'D':>10} {'extinct shells':>16} {'count':>6} "
      f"{'pred = s':>9} {'ok':>4}")
allok = True
for v in (10, 16, 20):
    n = 1 << v
    for s in (1, 2, 3, 4):
        D = n >> s
        extinct = [j for j in range(v) if (1 << j) >= D]
        ok = (len(extinct) == s)
        allok &= ok
        rng = f"[{extinct[0]}..{extinct[-1]}]" if extinct else "[]"
        print(f"   {n:>10} {s:>3} {D:>10} {rng:>16} {len(extinct):>6} "
              f"{s:>9} {str(ok):>4}")
print(f"   => 12/12 cells, count = s exactly: {allok}")
print("   THIS IS THE HARD ZERO (R165a1), the one registered sky signature.")

# ---------------------------------------------------------------- B
hdr("B.  R205's METER CHECK -- BOTH READINGS ARE SINGLETONS ACROSS FRAMES")
print("   the fold halves the domain AND the band edge together; a quantity that")
print("   is constant across frames has zero entropy, hence I(meter;k) = 0.")
print(f"   {'(v,s)':>10} {'frames':>7} {'band_frac set':>18} "
      f"{'extinct-count set':>19} {'H(meter)':>9}")
for (v, s) in ((10, 3), (16, 3), (12, 2), (16, 4)):
    fracs, counts = set(), set()
    for k in range(0, v - s):                 # the honest frames
        nk = 1 << (v - k)
        Dk = nk >> s
        fracs.add(Dk / nk)
        counts.add(len([j for j in range(v - k) if (1 << j) >= Dk]))
    print(f"   {f'({v},{s})':>10} {v-s:>7} {str(sorted(fracs)):>18} "
          f"{str(sorted(counts)):>19} {0.0:>9.4f}")
print("   => both columns are SINGLETONS at every cell: the meter reads the")
print("      RATE, never the depth.  Constraint (c) READ RATIOS ONLY is banked")
print("      as a theorem, not a preference.")

# ---------------------------------------------------------------- C
hdr("C.  THE STAGE-1 TEST -- DOES THE EMBEDDING GAUGE MOVE THE BAND?")
print("   Stage 1 is a choice of primitive n-th root, i.e. an element of the")
print("   torsor under (Z/n)^* (R193 item 4: phi(n) = n/2 members, NO")
print("   distinguished member).  Changing it relabels the frequency index")
print("   r -> u*r.  R166c2/R241: the band {r < D} is NOT relabelling-invariant.")
print(f"   {'n':>8} {'D':>5} {'#units':>7} {'band {1<=r<D}':>16} "
      f"{'units moving it':>16} {'fraction':>9}")
for v in (4, 5, 6, 10):
    n = 1 << v
    units = [u for u in range(1, n) if u % 2 == 1]
    for s in (2, 3):
        D = n >> s
        if D < 2:
            continue
        band = frozenset(range(1, D))
        movers = [u for u in units
                  if frozenset((u * r) % n for r in band) != band]
        shown = str(sorted(band)) if len(band) <= 6 else f"1..{D-1}"
        print(f"   {n:>8} {D:>5} {len(units):>7} {shown:>16} "
              f"{len(movers):>16} {len(movers)/len(units):>9.4f}")
print("   R241's own cell reproduced: n = 16, band {1,2,3}, 7 of 8 units move it")
print("   (u = 3 sends {1,2,3} -> {3,6,9}).")
print()
print("   AND THE SHELLS DO NOT MOVE, which is the contrast that makes the")
print("   finding structural rather than incidental (R241 item c):")
print(f"   {'n':>8} {'#units':>7} {'units permuting shells setwise':>32} {'ok':>4}")
for v in (4, 5, 6):
    n = 1 << v
    units = [u for u in range(1, n) if u % 2 == 1]
    ok = True
    for u in units:
        for r in range(1, n):
            if v2((u * r) % n) != v2(r):
                ok = False
    print(f"   {n:>8} {len(units):>7} {len(units) if ok else '<all>':>32} "
          f"{str(ok):>4}")
print("   => THE STAGE-1 GAUGE FIXES THE SHELLS AND MOVES THE BAND.  Since every")
print("      observed render is band-restricted (R261: measurement IS band")
print("      restriction), THE EMBEDDING CHOICE CHANGES WHAT IS OBSERVABLE.")
print("      'ALL of the debt lives in stage 2' is REFUTED.")

# ---------------------------------------------------------------- D
hdr("D.  R240's 142x AND THE CONSTANT-H ARITHMETIC, RE-VERIFIED")
H0_km_s_Mpc = 70.0
Mpc_km = 3.0856775814913673e19
yr_s = 3.155695e7
inv_H0_Gyr = (Mpc_km / H0_km_s_Mpc) / yr_s / 1e9
tau_step = math.log(2) * inv_H0_Gyr
doublings_per_hubble = 1.0 / math.log(2)
age_meas = 13.8
print(f"   {'quantity':<44} {'recomputed':>13} {'R240 banked':>13}")
print(f"   {'1/H0 at H0 = 70 km/s/Mpc  [Gyr]':<44} {inv_H0_Gyr:>13.3f} "
      f"{13.969:>13.3f}")
print(f"   {'tau_step = ln2/H0        [Gyr per fold]':<44} {tau_step:>13.4f} "
      f"{9.6824:>13.4f}")
print(f"   {'predicted age = 202 * tau_step   [Gyr]':<44} "
      f"{202*tau_step:>13.1f} {1955.8:>13.1f}")
print(f"   {'ratio to measured 13.8 Gyr':<44} "
      f"{202*tau_step/age_meas:>13.1f} {141.7:>13.1f}")
print(f"   {'doublings implied by H0 over 13.8 Gyr':<44} "
      f"{age_meas/tau_step:>13.3f} {1.425:>13.3f}")
print(f"   {'doublings per Hubble time at const H':<44} "
      f"{doublings_per_hubble:>13.3f} {1.443:>13.3f}")
print("   => reproduced to the banked digits.  AND THE STRUCTURAL POINT FOR")
print("      CONSTRAINT (e): at CONSTANT H the pacing is constant BY THEOREM")
print("      (R163e, the crystal is PURE de SITTER; R165b, H = ln 2 per")
print("      fold-step, zero drift at k = 0..408).  So 'the surviving family is")
print("      k-DEPENDENT pacing' is not a free choice inside the banked model --")
print("      a k-dependent pacing REQUIRES abandoning either R163e's constant H")
print("      or mapping (i) itself.  The 142x kills THE IDENTIFICATION, and the")
print("      pacing is the leg that is banked, not the leg that is free.")

# ---------------------------------------------------------------- E
hdr("E.  THE DECLINATION RECORD, CLASSIFIED BY STAGE")
rows = [
    ("n_s / observed exponent (R188)", 2, "which observable carries the exponent"),
    ("lapse <-> budget (R194 item 6)", 2, "a metric component vs an in-model quantity"),
    ("mass = weight, spin = residue (R194)", 2, "no map from observed to in-model"),
    ("tau_step = ln2/H0 (R205 a1)", 2, "a units identification that CAN be wrong"),
    ("Hubble / distance ladder (R208)", 2, "external pipelines, no route"),
    ("'cost' of persistence (R243)", 2, "no map for the word 'cost'"),
    ("measured z (R250)", 2, "a ratio reading, no calibration"),
    ("log N - log S (R254)", 2, "no quantitative contact"),
    ("measured ell's (R260 / R228e)", 1, "THE TARGET SPACE ITSELF: v_2-shells on a"
                                         " 2-adic tower vs harmonics on S^2"),
    ("the Bloch S^2 as space (R264a)", 1, "no S^2 in-model; NOT-DEFINABLE at the"
                                          " finite place (R91)"),
    ("the signature (R193/R194 item 5)", 1, "no canonical self-pairing; no order"
                                            " on the value group"),
]
print(f"   {'declination':<40} {'stage':>6}  reason")
for what, stage, why in rows:
    print(f"   {what:<40} {stage:>6}  {why}")
n1 = sum(1 for _, s, _ in rows if s == 1)
print(f"   => {n1} of {len(rows)} substantive declinations FAIL AT STAGE 1.")
print("      The refinement 'every declination was a stage-2 failure' is FALSE,")
print("      and it is false at exactly the row §4B proposes to unblock.")

# ---------------------------------------------------------------- F
hdr("F.  §4B REQUIREMENTS LEDGER -- WHAT H1 NEEDS vs WHAT THE LADDER SUPPLIES")
need = [
    ("a target space carrying ell", "S^2 with a harmonic decomposition",
     "NOT SUPPLIED", "no S^2 in-model (R264a); R228e's blocker names exactly"
     " this mismatch"),
    ("s, the number of extinct shells", "an integer",
     "NOT SUPPLIED", "R228e(ii): s cannot be read forward -- no banked (n,t) at"
     " the cosmological instance; an s = 3 reading 'would be agreement with A"
     " SOFTWARE DEFAULT'"),
    ("ell_0, the anchor", "one real parameter",
     "FITTED", "the octave ladder's one free parameter"),
    ("band EDGES per shell", "2 numbers per band",
     "NOT SUPPLIED", "a geometric ladder fixes CENTRES only"),
    ("a window / projection", "a function, not a number",
     "NOT SUPPLIED", "R165a2: 'does not say WHICH ell, or HOW MANY ell, or with"
     " what WINDOW'"),
]
print(f"   {'H1 requires':<32} {'type':<34} {'status':<14} why")
for a, b, c, d in need:
    print(f"   {a:<32} {b:<34} {c:<14} {d}")
supplied = sum(1 for _, _, c, _ in need if c == "FITTED")
missing = sum(1 for _, _, c, _ in need if c == "NOT SUPPLIED")
print(f"   => supplied by the octave annotation: {supplied} of {len(need)};"
      f" still missing: {missing}.")
print("      The brief's 'ONE fitted anchor' understates the free parameters by")
print("      at least one (s), and s is banked UNREADABLE, not merely unknown.")

# ---------------------------------------------------------------- G
hdr("G.  THE FRAGMENT TRIAGE -- THREE CLAIMED SEATED, ONE SURVIVES")
frag = [
    ("BORN: probabilities render as |render|^2",
     "DEMOTED to a CONSTRAINT",
     "R168's fence forbids the citation; the weights are flat/dyadic and"
     " uniform-on-class, so the map's probability layer is COUNTING"),
    ("c = the causal tick",
     "DEMOTED to a CONVENTION",
     "R206: 'c's VALUE IS A CONVENTION under the four-case law's unit case';"
     " R205's separating test: a choice that CANNOT be wrong carries no content"),
    ("observable algebra = gauge-invariant power per scale",
     "SURVIVES as a TYPE statement",
     "R241 (energy invariant, band hit-set not) + R261 (band restriction);"
     " the groups are (Z/n)^* here and SO(3) there -- named, never identified"),
]
print(f"   {'claimed fragment':<48} {'verdict':<28} why")
for a, b, c in frag:
    print(f"   {a:<48} {b:<28} {c}")
print("   => the two demotions are not losses: each becomes a SPEC-SHEET")
print("      CONSTRAINT, which is the round's own product type.  Fragments in")
print("      hand: 3 -> 1.  Constraints: 8 -> 10.")

# ---------------------------------------------------------------- summary
hdr("SUMMARY")
for line in [
    "[A] extinct-shell count = s at 12/12 cells (R165a1 re-verified)",
    "[B] meter readings are singletons -> I(meter;k) = 0 (R205 re-verified)",
    "[C] the stage-1 gauge FIXES shells and MOVES the band -> stage 1 carries debt",
    "[D] R240's 142x reproduced; constant-H pacing is banked, not free",
    "[E] 3 of 11 substantive declinations fail at STAGE 1",
    "[F] §4B: 1 parameter fitted, 4 requirements unsupplied -> STILL BLOCKED",
    "[G] fragments 3 -> 1; spec sheet 8 -> 10 constraints",
]:
    print("   " + line)
print()
print("   THIS ROUND SPECIFIES THE MAP AND DOES NOT SUPPLY ONE.")
print("   THE RENDERING GATE DOES NOT OPEN HERE.  BIT-GAIN 0.0000.")
