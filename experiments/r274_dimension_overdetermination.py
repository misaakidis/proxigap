#!/usr/bin/env python3
"""R274 -- d IS OVERDETERMINED: the joint constraint on any stage-2 calibration.

Pure composition, no builder.  Two banked rendered exponents are affine in the
rendered spatial dimension d with DIFFERENT coefficients, so any stage-2
calibration must return the SAME d to both.  This round (A) derives both
citations fresh from the ledger's own text, (B) sweeps the ledger for every
OTHER banked rendered exponent that carries d, so the constraint is as
overdetermined as the corpus actually supports, (C) states the constraint and
counts its independent conditions, (D) tests whether it has any power to SELECT
d, (E) audits whether the three exponents inherit d from a common source, and
(F) exhibits the falsifier that survives.

Every section prints a CONSISTENT column.  Nothing here derives d; nothing here
routes an observed exponent.  The scope is the MAP, not the model.
"""

import json
import re
import os
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "corpus", "ledger.json")
ROUTES = os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md")

claims = json.load(open(LEDGER))["claims"]
routes = open(ROUTES, encoding="utf-8").read()


def blob(cid):
    c = claims[cid]
    return " ".join(str(c.get(k, "")) for k in
                    ("statement", "note", "fence", "payoff", "why_closed", "null"))


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# ---------------------------------------------------------------------------
rule("A  THE TWO CITATIONS, DERIVED FRESH (standing practice: never carried)")

COULOMB = "COULOMB.IS.RENDERING.THE.VLADIMIROV.KERNEL.IS.THE.SUBSTRATE.TWIN.AND.BOTH.ARE.STATICS"
PACING = "THE.THIRD.PACING.BOOK.IS.DIMENSION.COUPLED.BECAUSE.THE.MATTER.ERA.EXPONENT.IS.D.OVER.TWO"

A_CHECKS = [
    ("R167c1 row is present and THM", claims.get(COULOMB, {}).get("status"), "THM"),
    ("R167c1 says the exponent is the dimension minus one",
     "The exponent 2 is the dimension minus one" in blob(COULOMB), True),
    ("R167c1 places 1/r^2 as RENDERING DATA, never substrate",
     "RENDERING DATA -- PART 14 -- AND NEVER SUBSTRATE" in blob(COULOMB), True),
    ("R273 row is present and DERIV", claims.get(PACING, {}).get("status"), "DERIV"),
    ("R273's home anchor is in ROUTES verbatim",
     routes.count("THE REQUIRED MATTER-ERA EXPONENT IS d/2, EXACTLY, AT d = 3"), 1),
    ("R265e's measured pacing target +1.5000 is in ROUTES",
     "+1.5000 through the matter era" in routes, True),
]
for name, got, want in A_CHECKS:
    print(f"  {name:<62} got={str(got):<10} want={str(want):<6} "
          f"CONSISTENT={got == want}")

print()
print("  e_C := the Coulomb FORCE exponent      = d - 1   (banked as 2, R167c1)")
print("  e_P := the matter-era PACING exponent  = d / 2   (banked as 3/2, R273 on R265e)")

# ---------------------------------------------------------------------------
rule("B  THE SWEEP: every OTHER banked rendered exponent that carries d")

# mechanical pass over the whole ledger for scale-factor and radial exponents
scale = re.compile(r"a\^\{?-?(\d+)\}?")
radial = re.compile(r"1/r\^\{?(\d+)\}?|r\^\{?-(\d+)\}?")
found = {}
for cid in claims:
    b = blob(cid)
    hits = set()
    for m in scale.finditer(b):
        hits.add(("a^-" + m.group(1)))
    for m in radial.finditer(b):
        hits.add("1/r^" + (m.group(1) or m.group(2)))
    if hits:
        found[cid] = sorted(hits)

print(f"  SYNTACTIC hits (a^-N or 1/r^N anywhere in the row): {len(found)}")
print("  -- most are algebraic (lambda^-2, p^-2, resultant heights), not rendered")
print("     exponents.  Second pass: keep only rows that ALSO carry cosmological")
print("     or radial-law context, which is what a d-linear exponent needs.")
cosmo = re.compile(r"(Friedmann|Omega_|scale factor|dilut|Hubble|de Sitter|"
                   r"matter era|matter-era|expansion history|Green's function|"
                   r"inverse[- ]square|Coulomb|pacing)", re.I)
kept = {cid: h for cid, h in found.items() if cosmo.search(blob(cid))}
print(f"  CONTEXT-FILTERED candidates: {len(kept)}")
for cid, h in sorted(kept.items()):
    print(f"    {', '.join(h):<28} {cid[:64]}")

FRIED = "CONSTANTS.SORT.FOUR.WAYS.EULER.IS.THE.ANTIPODE.RENDERED.THE.MOMENT.MAP.IS.A.PUN.AND.THE.CRYSTAL.IS.PURE.DE.SITTER"
B_CHECKS = [
    ("R163e (the Friedmann budget) is present and THM",
     claims.get(FRIED, {}).get("status"), "THM"),
    ("R163e carries the radiation term a^-4", "a^{-4}" in blob(FRIED), True),
    ("R163e carries the matter term a^-3", "a^{-3}" in blob(FRIED), True),
    ("R163e carries the curvature term a^-2", "a^{-2}" in blob(FRIED), True),
    ("R163e's verdict is pure de Sitter (Omega_Lambda = 1)",
     "PURE DE SITTER" in blob(FRIED).upper(), True),
]
for name, got, want in B_CHECKS:
    print(f"  {name:<62} got={str(got):<10} want={str(want):<6} "
          f"CONSISTENT={got == want}")

print()
print("  THIRD PASS -- read each candidate; four of the seven are RE-CITES of one")
print("  exponent and one is a false positive:")
RECITE = [
    ("THE.ROUTING.LAW.AND.THE.TWENTY.TWO.PART.MAP", "R167's own map row -- same 1/r^2"),
    ("THE.SMALL.UNIVERSE.FRAME", "quotes R167c1 verbatim as debt (ii)"),
    ("THE.3D.DEBT.CLOSES.BY.CRITERION.TWO", "R267c3 quotes R167c1 as a stage-2 input"),
    ("THE.HUBBLE.SWITCH.STAYS.ONE.SIDED", "R249's geometric squares: 4 pi r^2, "
     "'the 2 being a DIMENSION COUNT forced by d = 3'"),
    ("VALIDATION.TABLE.HAS.NO.LOAD.BEARING.ROW",
     "FALSE POSITIVE -- the a^-1 is alpha^-1 = 137.03..., not a scale factor"),
]
for cid, why in RECITE:
    print(f"    {cid[:44]:<46} {why}")
print("  the four re-cites all carry the SAME exponent d-1 and all agree, so they")
print("  are extra INSTANCES of e_C and not a fourth independent condition.")
print("  (R249's sphere-area 4 pi r^2 is r^{d-1} too -- same exponent, not new.)")
print()
print("  THE CENSUS, sorted by whether the exponent carries d at all:")
print("    d-LINEAR (joins the constraint):")
print("      e_C = d - 1     Coulomb force        banked 2    R167c1")
print("      e_R = d + 1     radiation dilution   banked 4    R163e")
print("      e_P = d / 2     matter-era pacing    banked 3/2  R273 on R265e")
print("    d-FREE (CANNOT join -- the round's negative control, same row as e_R):")
print("      curvature       a^-2, in every dimension        R163e")
print("      Lambda          a^0,  in every dimension        R163e")
print("    NOT INDEPENDENT (the parent of e_P, not a fourth condition):")
print("      matter dilution rho_m ~ a^-d -- e_P = d/2 IS this fact halved")

# ---------------------------------------------------------------------------
rule("C  THE JOINT CONSTRAINT, AND HOW MANY INDEPENDENT CONDITIONS IT IS")

# each exponent is affine in d:  e = slope*d + intercept
EXPS = {
    "e_C": (Fraction(1), Fraction(-1), Fraction(2), "R167c1"),
    "e_R": (Fraction(1), Fraction(1), Fraction(4), "R163e"),
    "e_P": (Fraction(1, 2), Fraction(0), Fraction(3, 2), "R273/R265e"),
}
print("  THE CONDITION.  Let d be the rendered spatial dimension a stage-2")
print("  calibration produces.  Every banked d-linear rendered exponent must be")
print("  the value of its own affine function AT THAT ONE d:")
for k, (s, i, v, src) in EXPS.items():
    print(f"      {k} = {str(s)}*d + {str(i):>2}   banked value {str(v)}   [{src}]")
print()
print("  THREE affine functions, ONE unknown => 2 INDEPENDENT d-FREE IDENTITIES.")
print("  Eliminating d pairwise (the identities are testable WITHOUT knowing d):")

def val(k, d):
    s, i, _, _ = EXPS[k]
    return s * d + i

IDENT = [
    ("e_R - e_C = 2", lambda eC, eR, eP: eR - eC, Fraction(2)),
    ("e_C - 2*e_P = -1", lambda eC, eR, eP: eC - 2 * eP, Fraction(-1)),
    ("e_R - 2*e_P = +1", lambda eC, eR, eP: eR - 2 * eP, Fraction(1)),
]
eC0, eR0, eP0 = (EXPS[k][2] for k in ("e_C", "e_R", "e_P"))
print(f"  at the BANKED values (e_C, e_R, e_P) = ({eC0}, {eR0}, {eP0}):")
for name, f, want in IDENT:
    got = f(eC0, eR0, eP0)
    print(f"    {name:<20} got={str(got):<6} want={str(want):<6} "
          f"CONSISTENT={got == want}")
print("  (the third is the sum of the first two -- so 2 independent, not 3)")

# ---------------------------------------------------------------------------
rule("D  DOES THE CONSTRAINT SELECT d?  (the honest test of its power)")

print("   d   e_C   e_R   e_P    e_R-e_C  e_C-2e_P  ALL THREE IDENTITIES HOLD")
allhold = []
for d in range(1, 11):
    eC, eR, eP = (val(k, Fraction(d)) for k in ("e_C", "e_R", "e_P"))
    ok = all(f(eC, eR, eP) == w for _, f, w in IDENT)
    allhold.append(ok)
    print(f"  {d:>2}  {str(eC):>4}  {str(eR):>4}  {str(eP):>4}     "
          f"{str(eR-eC):>4}     {str(eC-2*eP):>4}      {ok}")
print()
print(f"  identities hold at EVERY d tested: {all(allhold)}")
print("  => THE CONSTRAINT HAS ZERO SELECTING POWER OVER d.  It is satisfied")
print("     identically in every dimension.  IT IS A COHERENCE CONDITION ON THE")
print("     MAP AND NOT A SELECTOR FOR THE MODEL -- which is exactly the scope")
print("     R267 requires (spatial dimensionality is NOT POSABLE in-model).")

# solving for d from the banked values, one exponent at a time
print()
print("  INVERTING each banked value for d (this is the calibration's own job):")
ds = []
for k, (s, i, v, src) in EXPS.items():
    d_k = (v - i) / s
    ds.append(d_k)
    print(f"    {k}: d = ({str(v)} - ({str(i)})) / ({str(s)}) = {str(d_k)}    [{src}]")
print(f"  all three return the same d: {len(set(ds)) == 1}   value = {ds[0]}")

# ---------------------------------------------------------------------------
rule("E  IS THE AGREEMENT EVIDENCE?  (R167d's own pricing rule, applied)")

R167D = "consistency priced as consistency and NEVER as evidence"
print(f"  R167d's rule is in ROUTES verbatim: {R167D in routes}")
print()
print("  PROVENANCE AUDIT -- where does each exponent get its d?")
prov = [
    ("e_C = 2", "the Green's function of 3-SPACE (R167c1 names 3-space itself)"),
    ("e_R = 4", "the LambdaCDM budget's radiation term, an OBSERVED decomposition"),
    ("e_P = 3/2", "the OBSERVED matter-era expansion history, via rho_m ~ a^-d"),
]
for k, s in prov:
    print(f"    {k:<9} <- {s}")
print()
print("  ALL THREE INHERIT d FROM THE SAME EXTERNAL SOURCE: the observed universe.")
print("  So the three-way agreement is NOT three independent measurements of d")
print("  agreeing; it is one number entering three times.  UNDER R167d THE PASS")
print("  IS PRICED AT ZERO.  BIT-GAIN 0.0000.")

# ---------------------------------------------------------------------------
rule("F  WHAT THE CONSTRAINT DOES BUY: a falsifier that fires before d is known")

print("  A candidate map is not obliged to be self-consistent -- each exponent")
print("  currently arrives from a SEPARATE banked row, computed separately, and")
print("  nothing until now has required them to share a d.  The failure mode is")
print("  a map that produces them from DIFFERENT dimensions.  Detected without")
print("  ever learning d:")
print()
print("   d_C  d_R  d_P |  e_C  e_R  e_P |  e_R-e_C  e_C-2e_P |  DETECTED")
cases = [(3, 3, 3), (3, 4, 3), (3, 3, 2), (2, 2, 2), (4, 4, 4), (3, 4, 2)]
for dC, dR, dP in cases:
    eC, eR, eP = val("e_C", Fraction(dC)), val("e_R", Fraction(dR)), val("e_P", Fraction(dP))
    bad = any(f(eC, eR, eP) != w for _, f, w in IDENT)
    tag = "-- (coherent)" if not bad else "VIOLATION"
    print(f"   {dC:>3}  {dR:>3}  {dP:>3} | {str(eC):>4} {str(eR):>4} {str(eP):>4} | "
          f"{str(eR-eC):>7} {str(eC-2*eP):>8}  |  {tag}")
print()
print("  Every mixed-d case is caught; every single-d case passes at ANY d.")
print("  THAT is the content, and it is a SPEC-SHEET item, not a physics result.")

# ---------------------------------------------------------------------------
rule("G  THE GATE THAT GOVERNS: R188's law -- does this ROUTE an exponent?")

NS = "NO.OBSERVED.EXPONENT.MAY.BE.ROUTED.WITHOUT.A.RENDERING.MAP.SO.N.S.IS.ABSENT.AT.THE.PRECONDITION"
G_CHECKS = [
    ("R188's law is banked and THM", claims.get(NS, {}).get("status"), "THM"),
    ("its wording is 'NO OBSERVED EXPONENT MAY BE ROUTED'",
     "NO OBSERVED EXPONENT MAY BE ROUTED" in blob(NS), True),
    ("R265 spec sheet stands at TEN constraints",
     "THE SPEC SHEET BANKS AT TEN CONSTRAINTS" in routes, True),
    ("R267 closed 3D as NOT POSABLE in-model",
     "THE.3D.DEBT.CLOSES.BY.CRITERION.TWO.SPATIAL.DIMENSIONALITY.IS.NOT.POSABLE.IN.MODEL.WITH.THE.DISCRETE.RESIDUE.SCOPED"
     in claims, True),
]
for name, got, want in G_CHECKS:
    print(f"  {name:<62} got={str(got):<10} want={str(want):<6} "
          f"CONSISTENT={got == want}")
print()
print("  R188 forbids ROUTING an observed exponent to the layer, to a liability")
print("  or to anything, until a rendering map exists for the quantity it is an")
print("  exponent of.  THIS ROUND ROUTES NOTHING.  It assigns no exponent to any")
print("  part, derives no d, and touches no substrate row: it states a condition")
print("  that any FUTURE map must meet.  Specifying is not routing -- and R188 is")
print("  precisely why the honest home is the SPEC SHEET (constraint 11) rather")
print("  than a physics row.")
print()
print("  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
