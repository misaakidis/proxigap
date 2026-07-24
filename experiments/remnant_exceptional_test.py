#!/usr/bin/env python3
"""TEST the black-hole conjecture: are the classified exceptional primes
{1217,1249,2113,2273,2657} "remnants" = super-thermal outliers of the connected
period pQ_NP?

Method: all five exceptional primes are == 1 mod 32, so mu_32 subset F_p^x and
the natural n=32 domain is d=32. Compute the connected/disconnected split at
d=32 for the exceptional primes AND for a control set of NON-exceptional primes
== 1 mod 32 spanning the same s-range. If exceptional => remnant, the normalized
|pQ_NP|/(d^4 p^3) should be a systematic OUTLIER (larger) at the exceptional set.

CAVEAT: this is w=2 (the pQ_NP machinery); the exceptional family is defined at
w=4/n=32. A null result here points to the heavier w=4 test, does not settle it.
A POSITIVE result (exceptional pop out even at w=2) would be strong and suggest
weight-robustness.
"""
import math
import statistics as st
from period_core_split import measure

# all == 1 mod 32; s = (p-1)/32
EXCEPTIONAL = [1217, 1249, 2113, 2273, 2657]
CONTROL = [1153, 1409, 1601, 1697, 1889, 2017, 2081, 2593, 2689, 2753]

D = 32


def norm(p, d, S):
    return S / (d ** 4 * p ** 3)


def run(primes, tag):
    rows = []
    for p in primes:
        assert (p - 1) % D == 0, p
        r = measure(p, D)
        r["Sn"] = norm(p, D, r["S_NP"])
        r["pQn"] = norm(p, D, r["pQ_NP"])
        r["Dn"] = norm(p, D, r["D_NP"])
        rows.append(r)
    return rows


print("=" * 74)
print("REMNANT-vs-EXCEPTIONAL TEST (w=2 connected period at d=32)")
print("=" * 74)
print("\n--- EXCEPTIONAL primes (== 1 mod 32) ---")
exc = run(EXCEPTIONAL, "exc")
print("\n--- CONTROL primes (== 1 mod 32, non-exceptional) ---")
ctl = run(CONTROL, "ctl")


def summarize(rows, tag):
    Sn = [r["Sn"] for r in rows]
    pQn = [r["pQn"] for r in rows]
    print(f"\n[{tag}]  |S_NP|/d4p3:  mean={st.mean(abs(x) for x in Sn):.3f} "
          f"sd={st.pstdev(abs(x) for x in Sn):.3f}  "
          f"range=[{min(abs(x) for x in Sn):.2f},{max(abs(x) for x in Sn):.2f}]")
    print(f"[{tag}]  |pQ_NP|/d4p3: mean={st.mean(abs(x) for x in pQn):.3f} "
          f"sd={st.pstdev(abs(x) for x in pQn):.3f}  "
          f"range=[{min(abs(x) for x in pQn):.2f},{max(abs(x) for x in pQn):.2f}]")
    return [abs(x) for x in Sn], [abs(x) for x in pQn]


print("\n" + "=" * 74)
print("VERDICT")
print("=" * 74)
eS, epQ = summarize(exc, "EXCEPTIONAL")
cS, cpQ = summarize(ctl, "CONTROL   ")

# is the exceptional set a super-thermal outlier?
cmean, csd = st.mean(cpQ), st.pstdev(cpQ)
print(f"\ncontrol |pQ_NP|/d4p3: {cmean:.3f} +/- {csd:.3f}")
print("z-score of each EXCEPTIONAL prime vs the control distribution:")
for r, v in zip(EXCEPTIONAL, epQ):
    z = (v - cmean) / csd if csd else float("nan")
    flag = "  <-- REMNANT (super-thermal)" if z > 2 else ""
    print(f"  p={r:5d}  |pQ|/d4p3={v:.3f}  z={z:+.2f}{flag}")
emean = st.mean(epQ)
print(f"\nexceptional mean {emean:.3f} vs control mean {cmean:.3f}: "
      f"ratio {emean/cmean:.3f}")
if emean > cmean + 2 * csd / math.sqrt(len(epQ)):
    print("=> exceptional set is a SUPER-THERMAL outlier: conjecture SUPPORTED at w=2.")
else:
    print("=> exceptional set is NOT distinguishable from control at w=2:")
    print("   the w=2 connected period does NOT flag the exceptional family.")
    print("   (consistent with the family being a w=4 phenomenon; heavier w=4")
    print("    test needed to settle -- or the remnant picture is decoration.)")
