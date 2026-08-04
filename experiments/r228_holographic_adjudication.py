#!/usr/bin/env python3
"""
R228 -- THE HOLOGRAPHIC ADJUDICATION, the CMB inventory, and the
past-cone/Landauer schedule repair (R224 item vi's correction-grade flag).

Sections
  1. The comparand table at v = 408, typed bits-to-bits.
  2. THE PROVENANCE CHAIN: is v = 408 downstream of the holographic
     number?  Reconstructs the two banked steps and checks each.
  3. The residual decomposition: what IS the factor ~1.6?
  4. The counterfactual null, priced BY CLASS and BY POINT (R227's law),
     and stamped MOOT by section 2.
  5. R53's sensitivity method re-run on the modern input.
  6. The low-ell inventory arithmetic (R165a1/R166a4 recomputed).
  7. THE LANDAUER SCHEDULE (R224 item vi repair): per-tick erasure is
     GEOMETRIC and the tower is FINITE; the ln-2 in that row is a
     PER-BIT PRICE, not a per-tick rate.

No external data is fetched.  The de Sitter entropy is used as an
ORDER-OF-MAGNITUDE INPUT exactly as DEEP's recipe used it, and every
cosmological word is dictionary (R152/R165 fences).
"""

from math import log, log2, log10, ceil
from fractions import Fraction

LN2 = log(2.0)


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ---------------------------------------------------------------- section 1
rule("1. THE COMPARAND TABLE AT v = 408, TYPED BITS-TO-BITS")

v = 408
n = 1 << v
p_star = 3 * (1 << v) + 1
log2_p = log2(3.0) + v          # log2(3*2^408 + 1), exact to > 100 digits

print(f"v                      = {v}")
print(f"n = 2^v                : log10 = {v*log10(2):.4f}   ({v*log10(2):.2f})")
print(f"n/2 = 2^(v-1)          : log10 = {(v-1)*log10(2):.4f}")
print(f"p* = 3*2^408+1         : log10 = {log10(3)+v*log10(2):.4f}"
      f"   digits = {len(str(p_star))}")
print(f"n*log2(p*)             : log10 = {v*log10(2)+log10(log2_p):.4f}")
print(f"sqrt(n) = 2^204        : log10 = {204*log10(2):.4f}")
print()
print("TYPE OF EACH COMPARAND (this is the load-bearing step):")
print("  n            = the boundary register in BITS.  Banked, not invented:")
print("                 R52's Landauer row cites 'the boundary register being")
print("                 n BITS (because every configuration is a SUBSET --")
print("                 R48.5's audit)', and states that the OTHER convention")
print("                 (n*log2 p bits of F_p-symbols) makes the identity fail.")
print("                 So the register convention was FIXED BEFORE this round.")
print("  n*log2 p     = the F_p-symbol register.  R52 says this convention")
print("                 'would give total cost n with the identity playing no")
print("                 role' -- it is the convention the corpus already")
print("                 declined.  It is NOT an available comparand.")
print("  S_dS         = a dimensionless entropy, i.e. a count of NATS.")
print("                 Bits = nats / ln 2.  A nats-count compared to a")
print("                 bits-count without dividing is a UNITS ERROR of")
print("                 log2(1/ln2) = %.4f bits of v." % log2(1/LN2))

# The holographic input, order of magnitude only.
# ATTRIBUTION: the de Sitter/holographic entropy figure is OWN-KNOWLEDGE
# and UNSCANNED, used ONLY as an order-of-magnitude input exactly as
# DEEP's recipe used "S ~ 10^122".  No observational-data claim is made.
S_nats_lo, S_nats_mid, S_nats_hi = 2.6e122, 2.9e122, 3.1e122
print()
for lab, S in (("low  2.6e122", S_nats_lo),
               ("mid  2.9e122", S_nats_mid),
               ("high 3.1e122", S_nats_hi)):
    S_bits = S / LN2
    print(f"  S_dS {lab} nats -> {S_bits:.4e} bits  "
          f"log10 = {log10(S_bits):.4f}   log2 = {log2(S_bits):.4f}")

S_bits = S_nats_mid / LN2
print()
print(f"THE BRIEF'S HEADLINE, RECOMPUTED:")
print(f"  2^408      = 10^{v*log10(2):.2f} bits")
print(f"  S_dS(bits) = 10^{log10(S_bits):.2f} bits")
print(f"  ratio      = {(2.0**v)/S_bits:.4f}   = 2^{v - log2(S_bits):.4f}")
print(f"  -> the '~1.6 across 122 orders' figure REPRODUCES: "
      f"{(2.0**v)/S_bits:.3f}")
print()
print("BUT THE BRIEF'S 'n/2 SITS EQUALLY CLOSE' IS WRONG -- IT SITS CLOSER,")
print("AND THAT MATTERS FOR THE PRICING:")
for lab, val in (("n   = 2^408", 2.0 ** v),
                 ("n/2 = 2^407", 2.0 ** (v - 1)),
                 ("p*  ~ 3*2^408", 3 * 2.0 ** v)):
    r = val / S_bits
    print(f"   {lab:14s} / S_dS(bits) = {r:7.4f}   "
          f"|log2 error| = {abs(log2(r)):.4f}")
print("   -> n/2 is off by a factor 1.26, n by 1.58.  THE SURFACE-MODE")
print("      COUNT IS THE BETTER MATCH, so the flag would have fired at")
print("      least as loudly on a DIFFERENT comparand -- which is exactly")
print("      the condition R227's class-pricing law was written for.")
print()
print("SENSITIVITY OF THE HEADLINE RATIO TO THE INPUT:")
for lab, S in (("2.6e122", S_nats_lo), ("2.9e122", S_nats_mid),
               ("3.1e122", S_nats_hi)):
    print(f"   S_dS = {lab} nats -> n/S_dS(bits) = "
          f"{(2.0**v)/(S/LN2):.4f}  (residual {v - log2(S/LN2):.4f} in v)")
print("   -> the '1.6' is really 1.48-1.76 and the residual 0.56-0.82 in v;")
print("      it may never be quoted as a single figure.")

# ---------------------------------------------------------------- section 2
rule("2. THE PROVENANCE CHAIN -- IS v = 408 DOWNSTREAM OF THIS NUMBER?")

print("STEP ONE (banked, DEEP 'Instantiating a code crystal over the")
print("cosmological constants'):  the recipe's stated INPUTS are, verbatim,")
print("  'Cosmological inputs (standard order-of-magnitude): scale-factor")
print("   doublings since the Planck epoch = 202; de Sitter entropy")
print("   log2 S = 405; log2(1/Lambda) = 405.'")
print("and the constants map's row reads, verbatim,")
print("  '| de Sitter entropy S_dS ~ 2^405 | boundary dimension n | RECIPE |'")
print("with R54's price on that very row, verbatim,")
print("  'de Sitter entropy S_dS <-> n    RECIPE    an INPUT. 0 bits'.")
print()
print("CHECK: does log2 of the order-of-magnitude entropy give 405?")
for S in (1e122, 2.6e122, 2.9e122):
    print(f"   log2({S:.1e} as if BITS) = {log2(S):.3f}"
          f"      log2({S:.1e}/ln2 = true bits) = {log2(S/LN2):.3f}")
print(f"   -> log2(1e122) = {log2(1e122):.2f}.  THE RECIPE'S 405 IS "
      f"log2(1e122), i.e. the")
print("      one-significant-digit entropy read AS IF IT WERE A BIT COUNT.")

print()
print("STEP TWO (banked, R53/R131): the least prime = 1 mod 2^405 has a")
print("2-part that OVERSHOOTS to 408.  DEEP, verbatim:")
print("  'the least admissible prime for the entropy-scale domain is a Proth")
print("   prime whose 2-part overshoots to 408, giving three spare shells.'")
print("and R53 item (6), verbatim:")
print("  'by the model's own selection principle (least admissible prime,")
print("   maximal domain) the canonical instance is v = 408, not 405 ... THE")
print("   CHOICE v = 405 IS AN EXTERNAL PHYSICAL INPUT, which is exactly why")
print("   the leftover three shells looked like a discovery.'")
print()
print("CHECK the overshoot arithmetic independently (R131's one-liner):")
c1 = pow(2, 408, 257) + 1
print(f"   408 = 8*51 with 51 odd  ->  257 | 2^408+1 ?   "
      f"(2^408+1) mod 257 = {(pow(2,408,257)+1) % 257}")
print(f"   so c = 1 is composite; c must be odd; next candidate c = 3.")
# Proth check for 3*2^408+1 with witness a = 11 (R53's certificate).
a = 11
proth = pow(a, (p_star - 1) // 2, p_star)
print(f"   Proth test on p* = 3*2^408+1 with a = 11: "
      f"a^((p-1)/2) mod p == p-1 ?  {proth == p_star - 1}")
print(f"   v_2(p*-1) = {(p_star-1 & -(p_star-1)).bit_length()-1}  "
      f"odd part = {(p_star-1)//(1<<v)}")
print()
print("SO THE CHAIN IS:  S_dS ~ 10^122  ->  (log2, nats-read-as-bits, one")
print("significant digit)  ->  v = 405  ->  (least prime at that depth")
print("overshoots)  ->  v = 408.  BOTH ARROWS ARE BANKED.")
print()
print("VERDICT: **CALIBRATION**.  v = 408 is not independent of the")
print("holographic number; it is TWO BANKED STEPS DOWNSTREAM of it.")

# ---------------------------------------------------------------- section 3
rule("3. WHAT THE FACTOR ~1.6 ACTUALLY IS")

v_recipe = log2(1e122)                    # what the recipe computed: 405.28
v_true = log2(S_nats_mid / LN2)           # correctly converted modern value
print(f"  v as the recipe computed it (log2 of 1e122, nats-as-bits) "
      f"= {v_recipe:.4f}  -> taken as 405")
print(f"  v from a CORRECT conversion of 2.9e122 nats to bits         "
      f"= {v_true:.4f}")
print(f"  banked v                                                    "
      f"= {v}")
print()
print("  DECOMPOSITION OF (banked v) - (correctly converted v):")
d_oom = log2(S_nats_mid / 1e122)
d_nats = log2(1 / LN2)
d_shoot = 3.0
d_floor = 405.0 - v_recipe
print(f"    order-of-magnitude truncation (1e122 vs 2.9e122): "
      f"{-d_oom:+.4f} in v")
print(f"    nats-read-as-bits slip           (÷ ln 2 omitted): "
      f"{-d_nats:+.4f} in v")
print(f"    floor 405.28 -> 405                              : "
      f"{d_floor:+.4f} in v")
print(f"    least-prime overshoot            (405 -> 408)    : "
      f"{d_shoot:+.4f} in v")
print(f"    ---------------------------------------------------------")
print(f"    net                                               "
      f"{-d_oom-d_nats+d_floor+d_shoot:+.4f} in v")
print(f"    check: {v} - {v_true:.4f} = {v - v_true:+.4f}")
print(f"    2^({v - v_true:.4f}) = {2**(v-v_true):.4f}  <-- THE FACTOR ~1.6")
print()
print("  SO THE RESIDUAL HAS NO PHYSICAL CONTENT.  It is the sum of an")
print("  order-of-magnitude truncation, a nats-as-bits units slip, a floor,")
print("  and a purely arithmetic least-prime overshoot -- three errors and")
print("  one number-theoretic accident that happen to nearly cancel.")

# ---------------------------------------------------------------- section 4
rule("4. THE COUNTERFACTUAL NULL -- PRICED BY CLASS AND BY POINT, THEN MOOT")


def comparands(vv):
    """Log10 of every crystal quantity that a flag of this shape could
    have fired on, at depth vv."""
    lg2 = log10(2)
    out = {
        "n = 2^v": vv * lg2,
        "n/2 = 2^(v-1)": (vv - 1) * lg2,
        "p* ~ 3*2^v": log10(3) + vv * lg2,
        "n*log2(p*)": vv * lg2 + log10(log2(3.0) + vv),
    }
    return out


target = log10(S_bits)
V_RANGE = range(1, 501)
for F, lab in ((2.0, "factor 2"), (10.0, "factor 10")):
    w = log10(F)
    fires_class = sum(
        1 for vv in V_RANGE
        if any(abs(x - target) <= w for x in comparands(vv).values()))
    fires_point = sum(
        1 for vv in V_RANGE
        if abs(comparands(vv)["n = 2^v"] - target) <= w)
    pc, pp = fires_class / len(V_RANGE), fires_point / len(V_RANGE)
    print(f"  window = {lab:9s}  v a priori uniform on 1..500")
    print(f"     CLASS (any of 4 comparands fires): {fires_class:3d}/500 "
          f"= {pc:.4f}  ->  {-log2(pc):.2f} bits")
    print(f"     POINT (only n = 2^v fires)       : {fires_point:3d}/500 "
          f"= {pp:.4f}  ->  {-log2(pp):.2f} bits")
print()
print("  R227's LAW APPLIED: the flag is not 'n matches S_dS' but 'SOME")
print("  simple crystal quantity matches S_dS', and a naming of equal charm")
print("  was available at n, n/2 and p*.  THE CLASS PRICE IS THE HONEST ONE")
print("  and it is roughly HALF the point price the brief anticipated.")
print()
print("  AND IT IS MOOT.  Section 2 shows the observation is not a")
print("  coincidence at all -- it is a ROUND TRIP through the model's own")
print("  input -- so pricing it as a coincidence would REPORT A SIGNIFICANCE")
print("  THAT DOES NOT EXIST.  The number above is a counterfactual, computed")
print("  because the brief asked for it, and it may never be quoted as the")
print("  price of the actual observation.  The actual price is ZERO BITS by")
print("  R54's own row: an INPUT.")

# ---------------------------------------------------------------- section 5
rule("5. R53'S SENSITIVITY METHOD, RE-RUN ON THE MODERN INPUT")

print("R53's reusable method, verbatim: 'before pricing a numerical")
print("coincidence, vary the least-pinned input by one unit and measure the")
print("swing.'  R53 applied it and found the input uncertainty EXCEEDS the")
print("effect explained.  Re-running with the tighter modern input:")
print()
for S in (2.6e122, 2.9e122, 3.1e122):
    print(f"   S_dS = {S:.1e} nats -> implied v = {log2(S/LN2):8.4f}")
span = log2(3.1e122 / LN2) - log2(2.6e122 / LN2)
span_r53 = log2(1.5e122 / LN2) - log2(0.5e122 / LN2)
print(f"   SPAN over the quoted range          = {span:.4f} in v"
      f"   (a factor {2**span:.3f})")
print(f"   SPAN of R53's own one-sig-fig input = {span_r53:.4f} in v"
      f"   (S in [0.5,1.5]e122)")
print(f"   RESIDUAL being 'explained'          = {v - v_true:.4f} in v"
      f"   (a factor {2**(v-v_true):.3f})")
print()
print("   THE HONEST READING, AGAINST THIS ROUND'S OWN CONVENIENCE:")
print(f"     R53's sensitivity argument worked because ITS input span")
print(f"     ({span_r53:.2f} in v) EXCEEDED the effect.  At the tighter modern")
print(f"     input the span is only {span:.2f} in v, which is "
      f"{span/(v-v_true):.2f}x the {v-v_true:.2f}")
print("     residual -- SMALLER, not larger.  SO R53'S SENSITIVITY LEG DOES")
print("     NOT SURVIVE THE TIGHTER INPUT and must not be re-cited for this")
print("     comparison.  The kill in this round rests on PROVENANCE")
print("     (section 2) and on the RESIDUAL DECOMPOSITION (section 3), not")
print("     on input uncertainty.  Recording this is a correction to the")
print("     brief's expectation that R53's argument would simply carry over.")

# ---------------------------------------------------------------- section 6
rule("6. THE LOW-ell INVENTORY ARITHMETIC (R165a1 / R166a4 RECOMPUTED)")

print("R165a1's extinct-shell count, re-derived: shell j = {r : v_2(r) = j}")
print("has smallest element 2^j, so the shell is entirely outside the band")
print("{r < D} exactly when 2^j >= D.  Count = v - ceil(log2 D).")
print()
for (vv, D) in ((10, 1 << 7), (16, 1 << 13), (20, 1 << 17), (20, 1 << 18),
                (10, 100), (16, 5000), (20, 300000)):
    cnt = sum(1 for j in range(vv) if (1 << j) >= D)
    formula = vv - ceil(log2(D))
    rate = D / (1 << vv)
    lo, hi = 2.0 ** (-(cnt + 1)), 2.0 ** (-cnt)
    twop = (D & (D - 1)) == 0
    print(f"   v={vv:2d} D={D:7d} ({'2-power' if twop else 'not 2-pow'}): "
          f"count={cnt} formula={formula}  rate={rate:.6f}  "
          f"in ({lo:.6f},{hi:.6f}] ? {lo < rate <= hi}")
print()
print("  R166a4's correction confirmed at non-2-power band edges: the count")
print("  PINS THE RATE ONLY TO A DYADIC INTERVAL.  Exact 2^-s needs the")
print("  2-power hypothesis, which is a design condition of the protocol.")
print()
print("  AND R166a's NEGATIVE governs the brief's 's = 3': there is NO")
print("  banked (n,t) at the cosmological instance, hence no D and no rate,")
print("  so s CANNOT BE READ FORWARD.  The meter runs backward only.")

# ---------------------------------------------------------------- section 7
rule("7. THE LANDAUER SCHEDULE -- R224 ITEM vi'S CORRECTION-GRADE FLAG")

print("THE FLAGGED ROW is PAST.CONE.ULTRAMETRIC.NO.COMMON.PAST.AND.LANDAUER")
print(".EQUALS.Q, whose item (5) reads, verbatim:")
print("  'the Landauer energy per bit erased is k_B T ln 2 = ln2/ln p =")
print("   1/log2 p = 1/256, and with the boundary register being n BITS ...")
print("   the total cost of erasing it is n/log2 p = 4096 = q EXACTLY.'")
print("R224 item vi: 'THE ONE GENUINE FLAG IS THE PAST-CONE/LANDAUER ROW,")
print("which quotes the rate in a context where the finite schedule is")
print("relevant and does not stamp it.  A CORRECTION-GRADE FLAG.'")
print()
print("THE REPAIR, COMPUTED.  The fold halves the dimension each tick, so")
print("the erasure schedule is GEOMETRIC and the tower is FINITE:")
print()
for vv in (4, 6, 8, 20):
    nn = 1 << vv
    per = [nn >> k for k in range(1, vv + 1)]   # dims erased at tick k
    print(f"   v={vv:2d} n={nn:7d}: per-tick erased = {per}"
          f"   sum = {sum(per)} = n-1 ? {sum(per) == nn-1}")
print()
# the prize cell
v_pr, q_pr, log2p_pr = 20, 4096, 256
n_pr = 1 << v_pr
print(f"   AT THE PRIZE CELL n = 2^20, log2 p = {log2p_pr}, q = {q_pr}:")
print(f"     total bits erased        = n - 1 = {n_pr - 1}")
print(f"     total Landauer cost      = (n-1)/log2 p "
      f"= {(n_pr-1)/log2p_pr:.6f} = q - 1/{log2p_pr}"
      f"  ({q_pr - 1/log2p_pr:.6f})")
print(f"     cost at tick 1           = (n/2)/log2 p "
      f"= {(n_pr//2)/log2p_pr:.4f}  ({(n_pr//2)/log2p_pr/((n_pr-1)/log2p_pr)*100:.2f}% of the total)")
print(f"     cost at tick v = {v_pr}       = 1/log2 p "
      f"= {1/log2p_pr:.6f}")
print(f"     ratio first tick : last  = {(n_pr//2):d} : 1")
print()
print("  SO THE MISSING STAMP IS THIS: ln 2 in that row is a PER-BIT PRICE")
print("  (nats per bit erased, a units constant), NOT A PER-TICK RATE.  The")
print("  per-tick Landauer cost is (n/2^k)/log2 p, which HALVES EVERY TICK,")
print("  and the schedule TERMINATES at tick v.  Half the total is spent on")
print("  the first tick alone.  The row's own residue -- 'the tower actually")
print("  erases n-1 dimensions, giving q - 1/256' -- is the finite-schedule")
print("  fact ALREADY PRESENT in the row; what was missing is the statement")
print("  that the rate is NOT constant and that the process STOPS.")
print()
print("  AND THE COLLECT-BY-NUMERAL PRE-CHECK (R217) FIRES: the corpus's two")
print("  ln 2's are the SAME NUMERAL COUNTING DIFFERENT THINGS --")
print("    (i)  Landauer's ln 2 = nats per BIT erased          [a unit]")
print("    (ii) R165b's H = ln 2 per FOLD-STEP                 [a rate]")
print("  Only (ii) is a rate, and only (ii) needs the constant-rate-vs-")
print("  termination stamp in the sense R224 meant.  (i) needed the SCHEDULE")
print("  stamp, which is what is supplied above.")

rule("BIT-GAIN 0.0000 -- nothing here constrains, bounds or computes harith")
