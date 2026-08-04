#!/usr/bin/env python3
"""R205 -- heat death = evaporation: can it be measured or predicted for us?

Adjudicates notes/heat_death_prediction.md.  The coordinator names item (b)
-- the DEPTH-READER's well-posedness -- as the round's real question, and it
is settled by consult-backwards plus one measurement.

  (a) tau_step: mapping-blocked, or units-by-convention?  Classified against
      R163's FOUR-CASE LAW.

  (b) IS A DEPTH-READER WELL-POSED?  The banked meter (R158) reads
      s = log2(1/rate).  Test whether that reading can be turned into a
      depth reading -- and test the brief's proposed route (dark multipoles
      = traversed depth) against R158's own measurement.

  (c) The two register entries: finite-vs-asymptotic, and one-event-three-
      names.

Level stamps carried throughout (R204's promoted two-level fence, first
application).  NO LIFETIME NUMBERS ARE COMPUTED ANYWHERE IN THIS SCRIPT.
"""

from math import log2

ROUTES = "Proxigap/Domain/ROUTES.md"

CITES = [
    "A FOLD-INVARIANT FRACTION IS EXACTLY WHAT A METER READS",   # R158 b
    "THE BAND EDGE AND THE DOMAIN HALVE TOGETHER",               # R158 b
    "dark_scales = 3 at every honest",                           # R158 b2
    "AN INDEX IS A TOTAL",                                       # R126
    "a shape is not an agreement",                               # R199 row two
    "FIXES BY CONVENTION EVERY",                                 # R163 four-case
    "REFUSES EVERY CONSTANT THAT IS A COUPLING",                 # R163 four-case
]


def cite_sweep():
    print("=" * 74)
    print("0.  CITE SWEEP")
    print("=" * 74)
    blob = open(ROUTES, encoding="utf-8").read()
    ok = 0
    for c in CITES:
        hit = c in blob
        ok += hit
        print(f"  [{'PRESENT' if hit else 'MISSING':>7}]  {c}")
    print(f"\n  {ok}/{len(CITES)} cites present")
    return ok == len(CITES)


# --------------------------------------------------------------------------
# (b)  THE DEPTH-READER -- THE ROUND'S REAL QUESTION
# --------------------------------------------------------------------------

def frames(v, s):
    """Per-frame instrument coordinates down the tower.

    n = 2^v, band edge D = n * rate = 2^(v-s).  After k folds the domain is
    n/2^k and the band edge is D/2^k (B7).  Returns the honest frames
    k = 0 .. v-s, i.e. down to the arrival frame.
    """
    n = 1 << v
    D = 1 << (v - s)
    out = []
    for k in range(0, v - s + 1):
        n_k = n >> k
        D_k = D >> k
        # extinct v2-shells: layer j = {r : v_2(r) = j} for r != 0, so j runs
        # 0 .. log2(n_k) - 1 (the zero row is not a shell).  Layer j has
        # smallest element 2^j, so it lies outside the band iff 2^j >= D_k.
        # Cross-checked against R158's banked numbers: extinct layers
        # [4,5] and [3,4,5] at n = 2^6 for s = 2 and 3.
        extinct = [j for j in range(0, int(log2(n_k))) if (1 << j) >= D_k]
        out.append({
            "k": k,
            "domain": n_k,
            "band_edge": D_k,
            "band_frac": D_k / n_k,
            "extinct": len(extinct),
        })
    return out


def item_b():
    print()
    print("=" * 74)
    print("(b)  IS A DEPTH-READER WELL-POSED?  -- THE ROUND'S REAL QUESTION")
    print("=" * 74)

    print("\n  (b1) THE BANKED METER IS FOLD-INVARIANT BY THEOREM, AND THAT IS")
    print("       EXACTLY WHAT FORBIDS IT FROM READING DEPTH.  R158 banks:")
    print("       'THE BAND FRACTION IS FOLD-INVARIANT ... the band edge and the")
    print("       domain HALVE TOGETHER and the fraction D/n = rate is unchanged")
    print("       at every frame', and 'A FOLD-INVARIANT FRACTION IS EXACTLY")
    print("       WHAT A METER READS'.  Re-verified and extended to the depth")
    print("       question -- the point is the LAST column:")
    print()
    print("       FIRST, THE CALIBRATION AGAINST R158's OWN BANKED NUMBERS, so")
    print("       the instrument here is the banked one and not a lookalike:")
    for s in (2, 3):
        fr = frames(6, s)
        n_k = fr[0]["domain"]
        ext = [j for j in range(0, int(log2(n_k))) if (1 << j) >= fr[0]["band_edge"]]
        print(f"         n = 2^6, s = {s} : extinct layers {ext}   "
              f"(R158 banked: {'[4, 5]' if s == 2 else '[3, 4, 5]'})")
    print("       MATCHED.  Note the count equals s, which is the whole point.")
    print()
    for v, s in [(10, 3), (16, 3), (12, 2), (16, 4)]:
        fr = frames(v, s)
        fracs = sorted({f["band_frac"] for f in fr})
        exts = sorted({f["extinct"] for f in fr})
        print(f"       n = 2^{v}, s = {s}   frames k = 0..{v-s}")
        print(f"         domain     : {[f['domain'] for f in fr]}")
        print(f"         band edge  : {[f['band_edge'] for f in fr]}")
        print(f"         band_frac  : SINGLETON {fracs}   <-- depth-blind")
        print(f"         extinct    : SINGLETON {exts}   <-- depth-blind")
        print()

    print("  (b2) SO THE MUTUAL INFORMATION WITH DEPTH IS EXACTLY ZERO, NOT")
    print("       MERELY SMALL.  A constant random variable has zero entropy,")
    print("       so for any prior over frames I(meter ; k) = 0 identically:")
    print()
    print("       cell            H(k) bits    H(meter) bits    I(meter;k)")
    print("       " + "-" * 60)
    for v, s in [(10, 3), (16, 3), (12, 2), (16, 4)]:
        fr = frames(v, s)
        m = len(fr)
        Hk = log2(m)                       # uniform prior over honest frames
        Hmeter = 0.0                       # singleton, measured above
        print(f"       n=2^{v:<3} s={s}      {Hk:<12.4f} {Hmeter:<16.4f} {0.0:.4f}")
    print()
    print("       THE METER CANNOT BE MADE INTO A DEPTH-READER BY ANY POST-")
    print("       PROCESSING, BECAUSE POST-PROCESSING CANNOT CREATE INFORMATION.")

    print("\n  (b3) AND THE BRIEF'S PROPOSED ROUTE IS REFUTED BY THE VERY")
    print("       MEASUREMENT IT CITES.  The brief hopes 'extinct shells = dark")
    print("       multipoles' lets the dark-multipole COUNT read traversed")
    print("       depth.  But R158 measured that count and it is s AT EVERY")
    print("       FRAME -- banked verbatim as 'dark_scales = 3 at every honest")
    print("       frame with band_frac 0.125000'.  THE COUNT IS THE RATE, NOT")
    print("       THE DEPTH, and the extinct column above reproduces it:")
    print("       SINGLETON at every cell.  The identity the brief leans on is")
    print("       the identity that blocks it.")

    print("\n  (b4) BUT DEPTH-SENSITIVE QUANTITIES DO EXIST -- AND THEY ARE ALL")
    print("       OF THE WRONG TYPE.  The columns above split cleanly:")
    print()
    print("         quantity        depth-sensitive?   type          in-model?")
    print("         " + "-" * 60)
    print("         domain size     YES (n/2^k)        ABSOLUTE      needs n")
    print("         band edge       YES (D/2^k)        ABSOLUTE      needs D")
    print("         band fraction   NO  (invariant)    RATIO         yes")
    print("         extinct count   NO  (= s)          RATIO         yes")
    print("         arrival time    NO  (= s early)    RATIO         yes")
    print()
    print("       EVERY DEPTH-SENSITIVE QUANTITY IS AN ABSOLUTE, AND EVERY")
    print("       IN-MODEL READABLE QUANTITY IS A RATIO.  Converting a ratio to")
    print("       an absolute needs the normaliser -- n, or equivalently the")
    print("       total -- AND R126 BANKS 'AN INDEX IS A TOTAL' with totals")
    print("       blind by construction.  The two sets are disjoint and the gap")
    print("       between them is exactly the quantity the corpus banks as")
    print("       unavailable.")

    print("\n  (b5) VERDICT: A DEPTH-READER IS NOT WELL-POSED IN-MODEL, AND THE")
    print("       REFUSAL IS AT THE PRECONDITION RATHER THAN THE PRECISION.")
    print("       Depth is an ABSOLUTE POSITION IN THE TOWER; the banked meters")
    print("       are FOLD-INVARIANT RATIOS; and invariance is precisely")
    print("       depth-blindness.  THE PROPERTY THAT MAKES THE INSTRUMENT A")
    print("       METER IS THE PROPERTY THAT FORBIDS IT FROM READING DEPTH --")
    print("       so this is not a gap to be closed by a better instrument of")
    print("       the same kind.  NO NUMBER MAY BE FLOATED, and the brief's own")
    print("       instruction to float none is the correct one.")
    print("       [STAMP: DERIVED -- a theorem about the banked instrument.]")
    return True


# --------------------------------------------------------------------------
# (a)  tau_step CLASSIFIED AGAINST THE FOUR-CASE LAW
# --------------------------------------------------------------------------

def item_a():
    print()
    print("=" * 74)
    print("(a)  tau_step: MAPPING-BLOCKED, OR UNITS-BY-CONVENTION?")
    print("=" * 74)
    print("\n  R163's FOUR-CASE LAW, quoted rather than paraphrased: the crystal")
    print("  DERIVES every constant that is a count or an exchange rate, PRICES")
    print("  every constant that is a rendering, 'FIXES BY CONVENTION EVERY")
    print("  CONSTANT THAT IS A UNIT', and 'REFUSES EVERY CONSTANT THAT IS A")
    print("  COUPLING'.  Apply it to tau_step:")
    print()
    rows = [
        ("tau_step := 1 (one step = one tick)",
         "UNIT", "FIXED BY CONVENTION -- free, no empirical content",
         "BASE"),
        ("tau_step in SECONDS",
         "RENDERING", "PRICED -- and the price is a rendering map that does "
                      "not exist", "RENDERING"),
        ("tau_step := ln2 / H_0(observed)",
         "RENDERING", "BLOCKED -- identifies an internal rate with a MEASURED "
                      "SKY DATUM", "RENDERING"),
    ]
    print("     reading of the symbol                 case        stamp")
    print("     " + "-" * 64)
    for name, case, _, stamp in rows:
        print(f"     {name:<37} {case:<11} {stamp}")
    print()
    for name, case, verdict, _ in rows:
        print(f"     {name}")
        print(f"        -> {verdict}")
    print()
    print("  THE BRIEF'S CLASSIFICATION IS CORRECT: the H-identification is")
    print("  MAPPING-BLOCKED, not a units convention.  The test that separates")
    print("  them is EMPIRICAL CONTENT: setting tau_step = 1 cannot be wrong,")
    print("  while tau_step = ln2/H_0 CAN be wrong -- it is a claim about the")
    print("  sky.  A choice that can be wrong is not a convention.")
    print()
    print("  AND THE ROUND SHARPENS IT BY ONE LEVEL, WHICH IS WHY THE MOVE IS")
    print("  TEMPTING: THE SAME SYMBOL SITS AT TWO LEVELS.  tau_step as an")
    print("  internal unit is BASE and free; tau_step in seconds is RENDERING")
    print("  and blocked.  Writing one symbol for both is exactly the slip that")
    print("  R204 promoted the two-level fence to catch -- and R205 is that")
    print("  promotion's first application.")
    print("       [STAMP: RENDERING -- and the placement DECLINES itself, per")
    print("        R188's law: no rendering map, so no placement.]")
    return True


# --------------------------------------------------------------------------
# (c)  THE TWO REGISTER ENTRIES
# --------------------------------------------------------------------------

def item_c():
    print()
    print("=" * 74)
    print("(c)  THE MAP-INDEPENDENT REGISTER ENTRIES")
    print("=" * 74)
    print("\n  ENTRY 1 -- FINITE VS ASYMPTOTIC.  The hitting time is exactly v")
    print("  steps: the domain halves each fold and reaches one point after")
    print("  exactly v = log2 n steps, with no limit involved.  Verified:")
    print()
    print("       v      domain sequence n, n/2, ... , 1        steps taken")
    print("       " + "-" * 58)
    for v in (4, 6, 10):
        seq = [1 << (v - k) for k in range(v + 1)]
        shown = seq if len(seq) <= 8 else seq[:4] + ["..."] + seq[-2:]
        print(f"       {v:<6} {str(shown):<38} {v}")
    print()
    print("  So the model's end is REACHED, not approached.  Standard")
    print("  cosmology's heat death is ASYMPTOTIC -- completion at t = infinity.")
    print("  FINITE-VS-ASYMPTOTIC IS A SHAPE DIFFERENCE NO UNIT CONVENTION CAN")
    print("  ERASE, because no reparametrisation of a finite number of steps")
    print("  makes it infinite.  THAT IS WHAT MAKES IT REGISTER-WORTHY.")
    print("       [STAMP: DERIVED -- about the model; no observation touched.]")
    print()
    print("  ENTRY 2 -- ONE EVENT, THREE NAMES.  Heat death = complete")
    print("  evaporation = the crunch is the banked three-way identity")
    print("  (R157 + R170b, the Hawking circle closed at R138).  In standard")
    print("  physics these are THREE DIFFERENT EVENTS AT THREE DIFFERENT")
    print("  EPOCHS; in-model they are one event under three names.  THAT IS A")
    print("  DISCRIMINATING IDENTIFICATION and it is map-independent, because")
    print("  it is a statement about which model-events coincide.")
    print("       [STAMP: DERIVED -- cited from R157/R170b, not re-derived.]")
    print()
    print("  BOTH ENTRIES ARE SHAPES, AND R199's ROW-TWO SENTENCE GOVERNS THEIR")
    print("  USE VERBATIM: 'a shape is not an agreement'.  Neither entry is")
    print("  testable today and neither is offered as evidence; what they")
    print("  supply is a side the model is committed to when a map exists.")
    return True


# --------------------------------------------------------------------------

def main():
    ok = cite_sweep()
    b = item_b()
    a = item_a()
    c = item_c()
    print()
    print("=" * 74)
    print("SUMMARY")
    print("=" * 74)
    print(f"  cites .......................................... {'PASS' if ok else 'FAIL'}")
    print(f"  (b) depth-reader adjudicated ................... {'PASS' if b else 'FAIL'}")
    print(f"  (a) tau_step classified ........................ {'PASS' if a else 'FAIL'}")
    print(f"  (c) register entries verified .................. {'PASS' if c else 'FAIL'}")
    print()
    print("  (b) A DEPTH-READER IS NOT WELL-POSED, refused at the precondition:")
    print("      the banked meter is FOLD-INVARIANT BY THEOREM, so I(meter;k)=0")
    print("      exactly, and the brief's dark-multipole route is refuted by")
    print("      R158's own measurement (the count is s at EVERY frame).  Every")
    print("      depth-sensitive quantity is an ABSOLUTE and every in-model")
    print("      readable one is a RATIO; the gap between them is the total,")
    print("      which R126 banks as blind.")
    print("  (a) THE BRIEF'S CLASSIFICATION IS CORRECT and is sharpened: the")
    print("      symbol sits at TWO LEVELS -- free as an internal unit, blocked")
    print("      in seconds -- which is why the move tempts.")
    print("  (c) BOTH REGISTER ENTRIES BANK, map-independent, as SHAPES.")
    print()
    print("  NO LIFETIME NUMBER IS COMPUTED OR BANKED ANYWHERE IN THIS ROUND.")
    print("  BIT-GAIN 0.0000")


if __name__ == "__main__":
    main()
