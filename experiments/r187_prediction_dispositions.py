"""R187 appendix -- prediction-registry dispositions.

Adjudicates the FIRED and TENSION rows of notes/prediction_registry.md
(curator, a10369f).  A5's named escape is checked FIRST, as instructed.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78


def head(s):
    print()
    print(BAR)
    print(s)
    print(BAR)


slice_path = os.path.join(ROOT, "experiments",
                          "results_r139_feasibility_slice.json")
D = json.load(open(slice_path))

head("A5 -- THE NAMED ESCAPE IS CHECKED FIRST")

print("""  THE ESCAPE, as the curator states it: 'whether sporadic_frac and the
  slice's count are not the same observable -- that last possibility is
  the one thing that would save it and it should be checked first.'

  TWO HALVES, BOTH CHECKED.
  (i) THE COUNT HALF IS TRIVIALLY THE SAME: sporadic_frac is a fraction
      of sporadic pairs, so sporadic_frac = 0 <=> N_sporadic = 0.  No
      normalisation can separate a zero from a zero.
  (ii) THE ANNEALED HALF IS THE ONE THAT COULD HAVE DIFFERED, and does
      not.  The slice's method line, quoted from the results file:""")
print(f"      '{D['method']}'")
print("""      So E_sporadic = (C(n,t)*C(n-t,t) - crystal_term) / p^q, which is
      the DISJOINT-pair annealed count minus the classified family.
      A5's registering claim uses 'annealed_disj'.  THE SAME OBSERVABLE,
      differing by an O(1) normalisation -- the unordered factor 2 and
      the crystal-term subtraction.  AN O(1) FACTOR CANNOT SPAN FOUR
      ORDERS OF MAGNITUDE.

  THE ESCAPE FAILS.  A5 IS ANSWERABLE FOR THE SLICE.""")

head("A5 -- THE MEASUREMENT, FROM RAW SLICE DATA")

rows = [r for k in D["per_n_data"] for r in D["per_n_data"][k]]
collapsed = [r for r in rows if r["N_sporadic"] == 0]
viol = [r for r in collapsed if r["E_sporadic_float"] >= 1]
print(f"  total cells {len(rows)}; collapsed (N = 0) {len(collapsed)}; "
      f"VIOLATING A5 (N = 0 but E >= 1): {len(viol)}")
print(f"\n  {'n':>5}{'t':>4}{'q':>3}{'p':>12}  {'N':>3}  {'E':>12} "
      f"{'log2E':>8}")
for r in sorted(viol, key=lambda r: -r["E_sporadic_float"])[:8]:
    print(f"  {r['n']:>5}{r['t']:>4}{r['q']:>3}{r['p']:>12}  "
          f"{r['N_sporadic']:>3}  {r['E_sporadic_float']:>12.2f} "
          f"{r['log2_E_sporadic']:>8.2f}")
print("  ... (largest 8 shown)")
print(f"\n  MAX E AMONG VIOLATING CELLS: "
      f"{max(r['E_sporadic_float'] for r in viol):.2f} "
      f"(log2 = {max(r['log2_E_sporadic'] for r in viol):.2f})")
print("""  AGAINST THE REGISTERING CLAIM'S OWN BRACKET: 'the largest A among
  the collapsed cells is 0.0957 ... WITH NO CELL INSIDE THE GAP.'
  FOUR ORDERS OF MAGNITUDE ABOVE IT.""")

head("A5 -- THE REVERSE DIRECTION SURVIVES")
lo = [r for r in rows if r["E_sporadic_float"] < 1]
rev = [r for r in lo if r["N_sporadic"] != 0]
print(f"  cells with E < 1: {len(lo)}; of those with N != 0 "
      f"(reverse violations): {len(rev)}")
print("""  SO 'A < 1 ==> COLLAPSE' HOLDS ON EVERY CELL THAT TESTS IT, AND
  'COLLAPSE ==> A < 1' IS DEAD.  The biconditional is withdrawn; the
  sufficient direction is retained as OPEN ON WEAK EVIDENCE -- three
  cells is not a trial series, and saying so is part of the
  disposition.""")

head("A5 -- AND THE SERIES IS NON-MONOTONE, WHICH KILLS ANY THRESHOLD FORM")
ser = [r for r in D["per_n_data"]["16"] if r["t"] == 8 and r["q"] == 1]
print(f"  n = 16, t = 8, q = 1, across p:")
print("    " + "  ".join(f"p={r['p']}:N={r['N_sporadic']}" for r in ser))
zeros = [i for i, r in enumerate(ser) if r["N_sporadic"] == 0]
back = [i for i in range(1, len(ser))
        if ser[i]["N_sporadic"] > 0 and ser[i - 1]["N_sporadic"] == 0]
print(f"  first zero at p = {ser[zeros[0]]['p']} "
      f"(E = {ser[zeros[0]]['E_sporadic_float']:.2f}); "
      f"count RETURNS to {ser[back[0]]['N_sporadic']} at "
      f"p = {ser[back[0]]['p']} "
      f"(E = {ser[back[0]]['E_sporadic_float']:.2f})")
print("""  A BICONDITIONAL WITH A THRESHOLD CANNOT HOLD ACROSS A NON-MONOTONE
  SERIES, INDEPENDENTLY OF THE BRACKET ARGUMENT.  Two independent
  reasons, either sufficient.""")

head("THE OTHER FOUR -- DISPOSED WITHOUT NEW MEASUREMENT")
print("""  A1  REFUTED AND STALE.  R71 banked "FALSE AS STATED, BY A CHAR-0
      COUNT", the repair C(B, floor(t/D)), and the degeneracy: all 19
      checkpoint cells at t/D = 1 exactly, WHERE THE TWO LAWS COINCIDE.
      The 26/26 was not 26 trials.  Status appended.
  A3  SCOPE NARROWED AND NOW CARRIED.  R71 killed the l = 12 signature
      as decorative and narrowed A3 to a q-prediction; the row did not
      carry the narrowing.  Still OPEN in narrowed form; saturation
      reading WITHDRAWN.  Not a firing.
  G2  NOT FIRED, TRIGGER NOT DECIDABLE.  R71 falsified A1-as-stated but
      supplied a repair in the same breath, so the classification's
      GENERALITY -- what G2 kills -- survived.  And "beyond slack" is
      undefined: task #57's excesses are 3.5%, 1.8%, 6.3%.  Registered
      as needing a numerical slack definition before it can fire.
  G3  DISPOSED, NOT FIRED.  R112 already adjudicated the prime-to-prime
      variation as "ordinary instance-to-instance arithmetic
      fluctuation".  G3 needs the LAW to be p-dependent, not the
      instance.  R186's retyping sharpens it: the average IS over
      primes, so spread is expected and is evidence AGAINST G3.""")

head("THE PATTERN -- THE REGISTRY'S REAL YIELD")
print("""  NOT ONE OF THE FIVE DISPOSITIONS REQUIRED A NEW MEASUREMENT.
  A5 fell to data measured for #139; A1 to a refutation banked at R71;
  A3 to a narrowing banked at R71; G2 to reading its own trigger; G3 to
  R112's own words.  THE CORPUS ALREADY CONTAINED EVERY ANSWER AND
  NOTHING POINTED THE ROWS AT IT -- P-ODD's failure mode, four more
  times.  The curator's cross-check is therefore not a one-off sweep
  but a STANDING OBLIGATION, and it should run before any round that
  cites a prediction as open.""")

head("BIT-GAIN 0.0000 -- disposing of predictions supplies no\n"
     "constraint, bound or computation on harith.  A5's surviving\n"
     "direction is retained on weak evidence and bounds nothing.")
