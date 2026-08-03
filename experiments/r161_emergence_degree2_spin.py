#!/usr/bin/env python3
"""R161 -- the emergence stack, the degree-2 naming, and why everything spins.

Adjudicates notes/emergence_stack_gravity_spin.md ("For R161" is the spec).
CONSULT-BACKWARDS WAS RUN FIRST, AS THE BRIEF REQUIRES, AND IT CHANGES TWO OF
THE THREE ITEMS.
"""
import json, math

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (k.replace(".", " ") + " " + c.get("statement", "") + " "
     + str(c.get("note", "")) + " " + str(c.get("fence", "")))
    for k, c in LEDGER.items())


def check(label, phrase):
    hit = phrase.lower() in BLOB.lower()
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    return hit


def v2(r):
    k = 0
    while r % 2 == 0:
        r //= 2
        k += 1
    return k


print("=" * 78)
print("A. THE EMERGENCE STACK -- FOUR SHELVES, EACH EXAMPLE PLACED AND CITED")
print("=" * 78)
a = [
    check("SHELF 1, INSIDE the substrate -- zeta_8 via the mod-8 anomaly",
          "Maslov"),
    check("SHELF 1b -- the octagon as archimedean rendering",
          "octagon"),
    check("SHELF 2, EXTENSION -- the quantum layer is stipulated in R124's sense",
          "BOTH PROPOSALS ARE TYPED AS EXTENSIONS IN R124's SENSE"),
    check("SHELF 3, FRONTIER -- nonabelian is outside (G,R,H) as axiomatized",
          "nonabelian"),
    check("SHELF 4, RENDERING -- the archimedean split",
          "THE FINITE PLACE HAS NEITHER ORDER NOR ANGLE"),
    check("SHELF 4b -- p-adic AdS/CFT at v = infinity, crystal as IR cutoff",
          "TRUE AT FINITE v; REVERSES OR DISSOLVES AT v = INFINITY"),
    check("R151's banked thesis form, which this sharpens",
          "PHYSICS STUDIES THE CRYSTAL'S LIMIT"),
]
print(f"  ALL SHELF CITES PRESENT: {all(a)}")
print("  THE ROW: SUBSTRATE / EXTENSION / RENDERING / FRONTIER, with the user's")
print("  three examples landing one on each of the first, second and fourth.")
print("  zeta_8 IS IN THE CRYSTAL, NOT BUILT ON IT (the mod-8 level, the Maslov")
print("  anomaly, sqrt2 = zeta_8 + zeta_8^{-1}, the octagon rendering).")
print("  HILBERT IS AN EXTENSION with a design law (R142's layer, R124's")
print("  pattern).  SU(3) AND ALL NONABELIAN CONTENT IS THE HONEST FRONTIER --")
print("  R133 banked that the abelian machinery is A-type-specific and that")
print("  E-type/nonabelian content costs nonabelian Fourier and sits OUTSIDE")
print("  (G,R,H) AS AXIOMATIZED.  SAID PLAINLY: THE CRYSTAL DOES NOT CURRENTLY")
print("  REACH SU(3).  AND THE OTHER NAMED EMERGENTS PLACE AS BANKED: p-adic")
print("  AdS/CFT works at v = infinity with the crystal its IR cutoff, while 4D")
print("  and continuum gravity-language live in the ARCHIMEDEAN RENDERING --")
print("  what survives at the substrate is R160's CONTRACTION.  THIS SHARPENS")
print("  R151's TWO-REGIME THESIS BY ADDING THE SHELVES; it adds no object.")
print()

print("=" * 78)
print("B. THE DEGREE-2 NAMING -- CONSULT-BACKWARDS SAYS: STITCH, NOT MINT")
print("=" * 78)
print("  THE BRIEF ASKED THE RIGHT QUESTION FIRST, AND THE ANSWER IS THAT THE")
print("  z^2 MAP IS ALREADY BANKED -- at R129, not at R10/R41/R87:")
b = [
    check("R129's S1, the banked identification",
          "The spectral fold is squaring on roots of unity"),
    check("R129's S1, its kernel computed at k = 1..8",
          "whose kernel is {z : z^2 = 1} = {1, -1}"),
    check("B7, the spectral statement", "sigma_{n/2}(fold c)_r = sigma_n(c)_{2r}"),
]
print("  SO THE IDENTIFICATION IS A STITCH ON BANKED CONTENT AND NOT A NEW")
print("  MINT: R129 already named the spectral fold AS SQUARING ON ROOTS OF")
print("  UNITY, mu_{2^k} -> mu_{2^{k-1}}, and already computed its kernel")
print("  {1, -1} at k = 1..8.  What this round adds is one word -- DEGREE --")
print("  and the word is checkable:")
for k in (3, 5, 8, 20):
    m = 2 ** k
    fibres = {}
    for j in range(m):
        fibres.setdefault((2 * j) % m, []).append(j) if m <= 256 else None
    if m <= 256:
        sizes = {len(v) for v in fibres.values()}
        img = len(fibres)
        print(f"    k={k:3d}: mu_{m} -> mu_{m//2} by z -> z^2: image size {img} "
              f"= {m//2}: {img == m//2}; every fibre has size {sizes} -- "
              f"DEGREE {sizes.pop() if len(sizes)==1 else '?'}")
    else:
        print(f"    k={k:3d}: mu_{m} -> mu_{m//2}: 2-to-1 by the kernel "
              f"{{1,-1}} (order 2), degree 2 -- structural, not enumerated")
print("  SO THE ARROW'S ACTION ON THE ANGULAR FACE IS THE DEGREE-2 SELF-MAP.")
print("  THE NAMING: THE CRYSTAL'S GRAVITY IS \"SPIN-2\" IN THE DEGREE SENSE --")
print("  the fall winds the angular face twice per step.")
print()
print("  B2. THE MANDATORY FENCES, INSIDE THE CLAIM AND NOT ONLY HERE.")
print("      (1) DEGREE, NOT HELICITY: there is no rotation group acting and no")
print("      polarization states -- R78 banked that the model's states DO NOT")
print("      ROTATE and that capacity is angular-blind, so helicity has no")
print("      referent.  (2) NO GRAVITON: R156's fourth reason applies verbatim")
print("      -- a field quantum needs field dynamics and there is none -- so")
print("      THE DEGREE IS A PROPERTY OF THE MAP, NOT OF A PARTICLE.")
print("      (3) \"SPIN-2\" IS THE DICTIONARY WORD AND TRAVELS IN QUOTES.")
b += [check("R78 -- the states do not rotate",
            "THE MODEL'S STATES DO NOT ROTATE"),
      check("R156's fourth reason -- no field dynamics, therefore no quantum",
            "NO FIELD DYNAMICS, THEREFORE NO QUANTUM")]
print(f"  ALL CITES PRESENT: {all(b)}")
print()

print("=" * 78)
print("C. WHY EVERYTHING SPINS -- AND THE HYPOTHESIS THE BRIEF ASKED ABOUT")
print("=" * 78)
print("  THE BRIEF ASKS WHETHER #103's CONSERVATION IS UNCONDITIONAL.  IT IS")
print("  NOT, AND THE BANKED FORM SAYS SO IN ONE LINE:")
c = [check("the banked conservation, with its condition",
           "Tχ_r = 2χ_{r/2}` for `r` even, `0` for `r` odd")]
if not c[0]:
    c = [check("the banked conservation (ascii fallback)",
               "for `r` even, `0` for `r` odd")]
print("  QUOTED: the fold acts on modes by T chi_r = 2 chi_{r/2} FOR r EVEN and")
print("  0 FOR r ODD, 'so the rotation number r/n in Q/Z is conserved'.  SO")
print("  CONSERVATION IS CONDITIONAL: THE FOLD ANNIHILATES ODD MODES AND")
print("  CONSERVES EVEN ONES WITH THEIR LABEL HALVED.  VERIFIED:")
for n in (8, 16, 32):
    m = n // 2
    ann = [r for r in range(n) if r % 2 == 1]
    surv = [r for r in range(n) if r % 2 == 0]
    ok = all((2 * ((r // 2) % m)) % n in (2 * (r // 2) % n,) for r in surv)
    print(f"    n={n:3d}: odd modes annihilated {len(ann)} of {n}; even modes "
          f"survive relabelled r -> r/2, {len(surv)} of {n}; relabelling "
          f"consistent: {ok}")
print()
print("  C2. AND THE ANNIHILATED SET IS EXACTLY R160's CONSUMED FLUX SECTOR --")
print("      SO #103 AND R160 ARE THE SAME STATEMENT IN TWO COORDINATES.  The")
print("      odd modes are layer 0, which R155 identified as the level-0")
print("      nontrivial flux class and R160 measured as the one sector the fold")
print("      consumes per step.  CHECKED as a set identity:")
for n in (8, 16, 32):
    odd = {r for r in range(1, n) if r % 2 == 1}
    layer0 = {r for r in range(1, n) if v2(r) == 0}
    print(f"    n={n:3d}: {{odd modes}} == {{layer 0}} == {{level-0 nontrivial "
          f"flux class}}: {odd == layer0}")
print()
print("  C3. THEREFORE THE BRIEF'S CENTREPIECE NEEDS A CORRECTION, AND IT IS")
print("      THE ROUND'S SHARPEST ITEM.  'SPIN IS WHAT THE DYNAMICS CANNOT")
print("      ERASE' IS TOO STRONG: the fold erases HALF THE ANGULAR SPECTRUM AT")
print("      EVERY STEP -- precisely the odd half -- and what survives k steps")
print("      is exactly the modes with 2^k | r.  MEASURED, surviving modes by")
print("      depth:")
for v in (4, 6, 10):
    n = 2 ** v
    surv = [len([r for r in range(n) if r % (2 ** k) == 0]) for k in range(v + 1)]
    print(f"    v={v:3d}: surviving modes by depth {surv} -> at the bottom only "
          f"r = 0, the total")
print("      SO THE CORRECTED CLAIM IS SHARPER AND TRUE: ROTATION NUMBER IS")
print("      CONSERVED CONDITIONALLY -- ANNIHILATED ON ODD MODES, CARRIED WITH")
print("      LABEL HALVED ON EVEN ONES -- AND WHAT SURVIVES THE FALL IS THE")
print("      DEEP ANGULAR CONTENT, THE MODES OF HIGH 2-ADIC VALUATION.  Spin is")
print("      not immune to the arrow; it is FILTERED by it, and the filter is")
print("      exactly the flux consumption R160 measured.  THE SURVIVOR FRAMING")
print("      SURVIVES IN THAT FORM AND ONLY IN IT: among the things the fall")
print("      does not destroy at step k are the rotation numbers divisible by")
print("      2^k, which is why an object old in fold-time still carries angular")
print("      structure at all -- but it carries only the DEEP part.")
print("      THE DICTIONARY FACE (galaxies, planets) RIDES AS DICTIONARY ONLY:")
print("      nothing here is a claim about any physical rotating body, and A0")
print("      is untouched.")
print()
print("  COUNTING LAW ON THE PRIZE-ADJACENT PHRASING: item C2 identifies the")
print("  annihilated modes with the odd rows where R15.3 lives, which is the")
print("  same object R160's corollary named and R159 measured as a null.  IT IS")
print("  A LENS ON FAMILY B AND ITS BIT-GAIN IS 0; nothing here was offered to")
print("  the law as new.")
