#!/usr/bin/env python3
"""THE TERMINAL-CHECK ADVERSARY -- the analysis half.

Commission item 2.  `notes/syndrome_probe_audit.md` section 6(c) named exactly one thing
as undelivered:

  "The adaptive adversary is the simplest one.  It zeroes the probes and does nothing
   else, and is still rejected by the terminal-constancy check.  The question *can the
   probes be zeroed while also passing the terminal check* is NOT ANSWERED here -- that
   is the next thing to build, and it is the one that would decide whether the filter has
   any adversarial value at all."

THE PRE-REGISTERED DICHOTOMY, from the commission and fixed before any number:

  SOLVABLE   -> the filter has no adversarial value even with the terminal check.
  INFEASIBLE -> the filter + terminal check together have real adversarial content,
                and the adversary's remaining options must be quantified honestly.

The measuring half is `rust/crystalline/src/bin/terminal_adversary.rs`, which runs the
REAL prover and the REAL verifier.  This half re-derives the probe set and the constraint
geometry independently, aggregates, builds the forward tables and writes the manifest.

  cd rust && cargo run --release -p crystalline --bin terminal_adversary -- ../experiments 16 32
  cd experiments && python3 terminal_check_adversary.py > terminal_check_adversary_out.txt
"""
import csv
import json
import math
import time
from collections import Counter, defaultdict

T0 = time.time()
OUT = {"instrument": "terminal_check_adversary", "stats": {}}
LOG_N, LOG_BLOWUP, SYN_LEN, NUM_QUERIES, SEEDS = 16, 3, 8, 32, 32


def tag(key, value, epistemic, direction=None, note=None):
    assert epistemic in ("exact", "lift_dependent", "sampled")
    e = {"value": value, "epistemic": epistemic}
    if direction:
        assert direction in ("G", "O")
        e["direction"] = direction
    if note:
        e["note"] = note
    OUT["stats"][key] = e
    return value


def rule(s=""):
    print("=" * 78)
    if s:
        print(s)
        print("=" * 78)


# ------------------------------------------------------- the probe set, re-derived here
def forced_probes(m, log_blowup=LOG_BLOWUP, syn_len=SYN_LEN):
    band = 1 << log_blowup
    return [s for s in range(1, syn_len + 1) if (2 * m - s % m) % m >= m // band]


def probe_freq(m, s):
    return (2 * m - s % m) % m


LAYERS = []
m = 1 << LOG_N
while True:
    LAYERS.append(m)
    if m <= (1 << LOG_BLOWUP):
        break
    m //= 2
FINAL_LEN = 1 << LOG_BLOWUP
TOTAL_PROBES = sum(len(forced_probes(m)) for m in LAYERS)

# ================================================================ 0. FEASIBILITY
rule("0.  FEASIBILITY AND PRE-REGISTRATION -- BEFORE ANY RESULT")
print(f"""
  WHAT IS EXACT.  The probe enumeration; the rank of every constraint matrix (Gaussian
  elimination over the real BabyBear and Goldilocks fields, in the Rust half); the
  spectral trajectory census, which is EXHAUSTIVE over all n = {1<<LOG_N} frequencies;
  the cost arithmetic.  The proofs are produced by the REAL Crystalline prover and
  checked by the REAL verifier -- nothing is mocked.

  WHAT IS SAMPLED.  The detection RATES: {SEEDS} seeds per (field, adversary), so 1.000
  means {SEEDS}/{SEEDS} with an exact one-sided 95% lower bound of 0.909 and 0.000 means
  0/{SEEDS} with upper bound 0.091.

  WHAT IS NOT ATTEMPTED.  One parameter point (log n = {LOG_N}, rate 1/{1<<LOG_BLOWUP},
  s = {NUM_QUERIES} queries, {SYN_LEN} syndrome entries).  Two fields, both with the same
  2-adic structure.  No soundness statement: the adversaries are CONSTRUCTED, and a rate
  against a construction is not a bound.

  THE PRE-REGISTERED DICHOTOMY (the commission's, fixed before any number):
    SOLVABLE   -> the filter has no adversarial value even with the terminal check.
    INFEASIBLE -> the filter + terminal check together have real adversarial content.
  Either outcome is the result.  The adversary's remaining options are quantified in
  section 5 whichever way it falls.
""")

# ================================================================ 1. VALIDATION
rule("1.  VALIDATION -- RUN FIRST, PRINTED FIRST")
VAL = {}
print(f"  V1  the banked probe total, regenerated from (log n, log_blowup, syndrome len)")
print(f"      alone: {TOTAL_PROBES} -- the audit banked 111 -- "
      f"{'AGREE' if TOTAL_PROBES == 111 else 'DISAGREE'}")
VAL["V1_probe_total_111"] = TOTAL_PROBES == 111

ranks = list(csv.DictReader(open("terminal_adversary_ranks.csv")))
rust_rows = [r for r in ranks if r["layer"] != "TOTAL"]
bad = 0
for r in rust_rows:
    if int(r["probe_rows"]) != len(forced_probes(int(r["m"]))):
        bad += 1
print(f"  V2  the Rust and Python probe enumerations agree layer for layer: "
      f"{len(rust_rows)} rows, {bad} disagreements")
VAL["V2_enumerations_agree"] = bad == 0

inst = list(csv.DictReader(open("terminal_adversary_instances.csv")))
hon = [r for r in inst if r["adv"] == "honest"]
hv = sum(1 for r in hon if r["verify_ok"] == "true")
ha = sum(1 for r in hon if r["audit_fires"] == "true")
ht = sum(1 for r in hon if r["terminal_constant"] == "true")
print(f"  V3  honest control: verify accepts {hv}/{len(hon)}, audit fires {ha}/{len(hon)},"
      f" terminal constant {ht}/{len(hon)}")
VAL["V3_honest_control"] = (hv == len(hon) and ha == 0 and ht == len(hon))

pf = set(int(r["total_forced"]) for r in inst)
print(f"  V4  every instance carries the full probe set: total_forced values seen "
      f"{sorted(pf)} over {len(inst)} instances")
VAL["V4_full_probe_set"] = pf == {TOTAL_PROBES}
print(f"\n  ALL VALIDATION CHECKS: "
      f"{'PASS' if all(VAL.values()) else 'FAILURE -- ' + str(VAL)}")
OUT["validation"] = VAL
tag("validation_all_pass", all(VAL.values()), "exact", "O")

# ================================================================ 2. THE GEOMETRY
rule("2.  THE JOINT CONSTRAINT SYSTEM -- SOLVED BEFORE IT IS ATTACKED")
print("""
  THE QUESTION, restated as linear algebra.  The adversary must satisfy, on the vector it
  is about to commit at each layer:
    (P) the layer's `forced` probe conditions  -- syndrome[s-1] = 0, one linear
        functional per forced s, reading DFT frequency (-s) mod m;
    (T) at the FINAL layer only, terminal constancy -- v_i = v_0 for i = 1..final_len-1.
  If rank(P u T) = rank(P) + rank(T) the adversary pays for both.  If rank(P u T) =
  rank(P) the terminal check is FREE for the adversary -- it demands nothing new.

  THE ANSWER IS FORCED BY A ONE-LINE IDENTITY, stated before the measurement:
  at the final layer m = final_len = 8 the forced set is s = 1..7, reading frequencies
  7,6,...,1 -- EVERY frequency except 0.  A vector whose DFT is supported on frequency 0
  alone IS a constant.  So (P) and (T) are the SAME subspace, of codimension 7.
""")
byf = defaultdict(list)
for r in ranks:
    byf[r["field"]].append(r)
print(f"  {'field':<12}{'layer':>6}{'m':>8}{'probe rows':>11}{'rank(P)':>9}"
      f"{'term rows':>10}{'rank(T)':>9}{'rank(P u T)':>12}{'solution dim':>13}")
for f, rows in byf.items():
    for r in rows:
        if r["layer"] == "TOTAL":
            print(f"  {f:<12}{'TOTAL':>6}{'':>8}{'':>11}{r['probe_rank']:>9}"
                  f"{'':>10}{r['terminal_rank']:>9}{r['joint_rank']:>12}{'':>13}")
        else:
            print(f"  {f:<12}{r['layer']:>6}{r['m']:>8}{r['probe_rows']:>11}"
                  f"{r['probe_rank']:>9}{r['terminal_rows']:>10}{r['terminal_rank']:>9}"
                  f"{r['joint_rank']:>12}{r['solution_dim']:>13}")
tot = {f: [r for r in rows if r["layer"] == "TOTAL"][0] for f, rows in byf.items()}
same = all(int(t["joint_rank"]) == int(t["probe_rank"]) for t in tot.values())
print(f"""
  READ IT.  rank(P) = {tot['babybear']['probe_rank']} over the tower,
  rank(T) = {tot['babybear']['terminal_rank']}, and rank(P u T) =
  {tot['babybear']['joint_rank']} -- IDENTICAL to rank(P), in BOTH fields.
  THE TERMINAL CHECK IMPOSES NOTHING THE PROBE SET DOES NOT ALREADY IMPOSE.  The joint
  system has rank {tot['babybear']['joint_rank']}, not {int(tot['babybear']['probe_rank'])+int(tot['babybear']['terminal_rank'])}.
  Per layer the solution space has dimension m - 8 (m - 7 at the final layer, i.e.
  dimension 1: exactly the constants).  The system is SOLVABLE AT EVERY LAYER, with room
  to spare, and the terminal constraint is free.
""")
tag("joint_rank", int(tot["babybear"]["joint_rank"]), "exact", "O")
tag("probe_rank", int(tot["babybear"]["probe_rank"]), "exact", "O")
tag("terminal_rank", int(tot["babybear"]["terminal_rank"]), "exact", "O")
tag("terminal_check_is_free_for_adversary", same, "exact", "O")

# ================================================================ 3. THE CENSUS
rule("3.  THE gamma-INDEPENDENT ATTACK SURFACE -- EXHAUSTIVE FREQUENCY CENSUS")
traj = {r["statistic"]: int(r["value"]) for r in
        csv.DictReader(open("terminal_adversary_trajectory.csv"))}
n, band = traj["n"], traj["band"]
print(f"""
  THE OTHER ADVERSARY, and the one the rank analysis does not cover.  An adversary that
  FOLDS FAITHFULLY -- every fold relation exact, every Merkle path valid -- controls only
  the committed codeword.  Its layers are then determined, and the fold acts on DFT
  indices by j -> j >> 1 (mixing partners with a gamma factor).  A single out-of-band
  frequency j evades the audit iff j >> r is never one of layer r's probed frequencies.

  This is the attack surface that survives Fiat-Shamir, because it needs no knowledge of
  the challenges.  It is enumerated exhaustively over all {n} frequencies:
""")
print(f"    band (in-code frequencies)                       : {band}")
print(f"    frequencies evading EVERY probe                  : "
      f"{traj['frequencies_evading_all_probes']}")
print(f"    of those, OUT OF BAND (i.e. real corruptions)    : "
      f"{traj['frequencies_evading_all_probes_out_of_band']}")
print(f"    frequencies evading every NON-FINAL probe        : "
      f"{traj['frequencies_evading_nonfinal_probes']}")
print(f"    of those, OUT OF BAND                            : "
      f"{traj['frequencies_evading_nonfinal_probes_out_of_band']}")
oob = n - band
frac = traj["frequencies_evading_nonfinal_probes_out_of_band"] / oob
print(f"""
  TWO FACTS, AND THEY POINT OPPOSITE WAYS.

  (a) ZERO out-of-band frequencies evade the full probe set.  The reason is a theorem,
      not a coincidence: the final layer has m = {FINAL_LEN} and its probes kill every
      frequency but 0, so surviving them requires j >> {LOG_N - LOG_BLOWUP} = 0, i.e.
      j < {band} -- IN THE CODE.  For a faithfully folding prover the 111 probes are
      EQUIVALENT TO CODE MEMBERSHIP, and that is the strongest statement in this run.

  (b) {traj['frequencies_evading_nonfinal_probes_out_of_band']} of the {oob} out-of-band
      frequencies ({100*frac:.1f} %) evade EVERY NON-FINAL probe.  So the 104 probes that
      `fri::verify` does NOT already perform have a blind spot covering {100*frac:.1f} %
      of the single-frequency attack surface, and the entire spectral detection power of
      the audit sits in the 7 FINAL-layer probes -- which are the terminal constancy
      check, a check the verifier already runs.
""")
tag("frequencies_evading_all_probes_out_of_band",
    traj["frequencies_evading_all_probes_out_of_band"], "exact", "O")
tag("frequencies_evading_nonfinal_out_of_band_fraction", round(frac, 4), "exact", "O")

# ================================================================ 4. DETECTION
rule("4.  DETECTION -- THE CONSTRAINED ADVERSARY, RUN AGAINST THE REAL PIPELINE")
agg = defaultdict(Counter)
foldl = defaultdict(lambda: [0] * len(LAYERS))
patchl = defaultdict(lambda: [0] * len(LAYERS))
for r in inst:
    k = (r["field"], r["adv"])
    a = agg[k]
    a["n"] += 1
    a["verify"] += r["verify_ok"] == "true"
    a["audit"] += r["audit_fires"] == "true"
    a["term"] += r["terminal_constant"] == "true"
    a["viol"] += int(r["total_violated"])
    a["fviol"] += int(r["final_violated"])
    a["foldf"] += int(r["fold_failures"])
    a["foldc"] += int(r["fold_checks"])
    a["merk"] += int(r["merkle_failures"])
    a["patch"] += int(r["patched_positions"])
    a["term_fail_inst"] += r["terminal_constant"] != "true"
    a["fold_fail_inst"] += int(r["fold_failures"]) > 0
    a["merk_fail_inst"] += int(r["merkle_failures"]) > 0
    for i, v in enumerate(r["fold_fail_by_layer"].split()):
        foldl[k][i] += int(v)
    for i, v in enumerate(r["patched_by_layer"].split()):
        patchl[k][i] += int(v)

order = ["honest", "corrupt_k4096", "patchall_k4096", "patchfinalonly_k4096",
         "spectral_j8192"]
order += [f"patchdown_k4096_L{i}" for i in range(len(LAYERS))]
print(f"  {'adversary':<22}{'verify':>8}{'AUDIT':>7}{'terminal':>9}{'probes':>8}"
      f"{'final':>7}{'fold fail':>10}{'merkle':>7}{'patched':>8}")
print(f"  {'':<22}{'accepts':>8}{'fires':>7}{'constant':>9}{'violated':>8}"
      f"{'probes':>7}{'/ 416':>10}{'fails':>7}{'posns':>8}")
for adv in order:
    for f in ("babybear", "goldilocks"):
        k = (f, adv)
        if k not in agg:
            continue
        a = agg[k]
        nn = a["n"]
        lbl = adv if f == "babybear" else ""
        print(f"  {lbl:<22}{a['verify']/nn:>8.3f}{a['audit']/nn:>7.3f}"
              f"{a['term']/nn:>9.3f}{a['viol']/nn:>8.1f}{a['fviol']/nn:>7.1f}"
              f"{a['foldf']/nn:>10.1f}{a['merk']/nn:>7.1f}{a['patch']/nn:>8.0f}"
              f"   {'BB' if f == 'babybear' else 'GL'}")
OUT["detection"] = {f"{f}|{adv}": {kk: v for kk, v in a.items()}
                    for (f, adv), a in agg.items()}

pa = agg[("babybear", "patchall_k4096")]
pfo = agg[("babybear", "patchfinalonly_k4096")]
print(f"""
  THE HEADLINE, and it answers the registered question directly.

  `patchall` corrupts {4096} positions of the committed codeword and then, at EVERY
  layer including the final one, patches 8 positions (7 at the final layer) so that the
  layer's forced probes vanish.  Measured over {pa['n']} seeds in each field:

      AUDIT FIRES              : {pa['audit']/pa['n']:.3f}   (0 of 111 probes violated)
      TERMINAL CONSTANCY HOLDS : {pa['term']/pa['n']:.3f}
      MERKLE FAILURES          : {pa['merk']/pa['n']:.1f}

  SO THE ANSWER TO THE REGISTERED QUESTION IS **YES**: the 111 probes CAN be zeroed while
  ALSO passing the terminal constancy check, at rate 1.000 in both fields, and it costs
  the adversary NOTHING EXTRA -- because section 2 shows the terminal check IS the final
  layer's probe set.  `patchfinalonly` makes the point in isolation: patching only the
  final layer's 7 probes leaves {pfo['viol']/pfo['n']:.0f} probe violations elsewhere and
  yet makes the final layer constant at rate {pfo['term']/pfo['n']:.3f}.

  THE AUDIT NOTE'S OWN GUESS WAS WRONG, AND THIS IS THE CORRECTION.  Section 6(c) of
  `syndrome_probe_audit.md` wrote that the probe-zeroing adversary "is still rejected by
  the terminal-constancy check".  It is not.  It is rejected by a THIRD channel the
  question did not name.
""")
tag("patchall_audit_fires", [pa["audit"], pa["n"]], "sampled", "O")
tag("patchall_terminal_constant", [pa["term"], pa["n"]], "sampled", "O")
tag("patchall_verify_accepts", [pa["verify"], pa["n"]], "sampled", "O")

rule("4b.  WHICH CHANNEL ACTUALLY REJECTS -- THE DECOMPOSITION")
print("""
  `verify` is a conjunction.  Reporting "verify rejects" without saying which conjunct
  did it is exactly the reading error this section exists to prevent.  Per adversary,
  the channel that fires:
""")
print(f"  {'adversary':<22}{'terminal fails':>16}{'fold fails':>12}{'merkle fails':>14}"
      f"{'audit fires':>13}{'verify accepts':>16}")
print(f"  {'':<22}{'(rate over instances, both fields pooled)':>67}")
for adv in order:
    ka, kb = ("babybear", adv), ("goldilocks", adv)
    if ka not in agg:
        continue
    nn = agg[ka]["n"] + agg[kb]["n"]
    tf = agg[ka]["term_fail_inst"] + agg[kb]["term_fail_inst"]
    ff = agg[ka]["fold_fail_inst"] + agg[kb]["fold_fail_inst"]
    mf = agg[ka]["merk_fail_inst"] + agg[kb]["merk_fail_inst"]
    au = agg[ka]["audit"] + agg[kb]["audit"]
    vo = agg[ka]["verify"] + agg[kb]["verify"]
    print(f"  {adv:<22}{tf/nn:>16.3f}{ff/nn:>12.3f}{mf/nn:>14.3f}{au/nn:>13.3f}"
          f"{vo/nn:>16.3f}")
print(f"""
  READ IT.
  * `corrupt` alone is caught by TERMINAL CONSTANCY -- a corrupted codeword folds to a
    non-constant final layer.  The audit also fires, on all 111 probes.
  * `spectral` -- an honest codeword plus ONE out-of-band frequency, folded FAITHFULLY --
    passes Merkle and every fold check, and violates exactly ONE probe, at the FINAL
    layer.  It is caught by terminal constancy and by nothing else.  That single number
    is the whole of the audit's marginal spectral value against this adversary, and the
    verifier already had it.
  * `patchall` is caught ONLY by FOLD CONSISTENCY: it passes the audit, passes terminal
    constancy, passes Merkle, and fails {pa['foldf']/pa['n']:.1f} of {pa['foldc']//pa['n']}
    fold checks.
""")

rule("4c.  WHY THE PATCH IS CHEAP IN POSITIONS AND EXPENSIVE IN FOLD CHECKS")
print(f"""
  The patch costs 111 modified positions out of {sum(LAYERS)} committed values across the
  tower = {100*111/sum(LAYERS):.4f} % -- the audit note's number, unchanged.  But the SAME
  8 positions are a vanishing fraction of a 65536-element layer and 50 % of a 16-element
  one, and the fold-consistency check samples POSITIONS, not values.  The failures are
  therefore concentrated at the bottom of the tower:
""")
k = ("babybear", "patchall_k4096")
nn = agg[k]["n"]
print(f"  {'layer':>6}{'m':>8}{'patched':>9}{'patch frac':>12}{'fold fails / 32':>17}"
      f"{'predicted [G]':>15}")
pred_tot = 0.0
for i, mm in enumerate(LAYERS):
    p = patchl[k][i] / nn
    if i + 1 < len(LAYERS):
        # a round-i check fails if either opened position of layer i is patched or the
        # target position in layer i+1 is patched
        pr = 1 - (1 - p / mm) ** 2 * (1 - patchl[k][i + 1] / nn / LAYERS[i + 1])
        pred = NUM_QUERIES * pr
        pred_tot += pred
        ps = f"{pred:.1f}"
    else:
        ps = "n/a (no fold out of the final layer)"
    print(f"  {i:>6}{mm:>8}{p:>9.1f}{p/mm:>12.4f}{foldl[k][i]/nn:>17.1f}"
          f"{ps:>15}")
print(f"  {'TOTAL':>6}{'':>8}{sum(patchl[k])/nn:>9.0f}{'':>12}"
      f"{agg[k]['foldf']/nn:>17.1f}{pred_tot:>15.1f}")
tag("patchall_fold_failures_observed", round(agg[k]["foldf"] / nn, 1), "sampled", "O")
tag("patchall_fold_failures_predicted", round(pred_tot, 1), "exact", "G")

# ================================================================ 5. OPTIONS
rule("5.  THE ADVERSARY'S REMAINING OPTIONS, QUANTIFIED")
print(f"""
  The frontier the `patchdown` sweep traces: patch layers 0..L and leave the rest alone.
  Patching more layers buys audit silence and pays fold-consistency failures.
""")
print(f"  {'cutoff L':>9}{'patched':>9}{'probes violated':>17}{'audit fires':>13}"
      f"{'terminal ok':>13}{'fold fails':>12}{'verify accepts':>16}")
frontier = []
for i in range(len(LAYERS)):
    k = ("babybear", f"patchdown_k4096_L{i}")
    if k not in agg:
        continue
    a = agg[k]
    nn = a["n"]
    frontier.append({"L": i, "patched": a["patch"] / nn, "violated": a["viol"] / nn,
                     "audit": a["audit"] / nn, "terminal": a["term"] / nn,
                     "fold_fails": a["foldf"] / nn, "verify": a["verify"] / nn})
    print(f"  {i:>9}{a['patch']/nn:>9.0f}{a['viol']/nn:>17.1f}{a['audit']/nn:>13.3f}"
          f"{a['term']/nn:>13.3f}{a['foldf']/nn:>12.1f}{a['verify']/nn:>16.3f}")
OUT["frontier"] = frontier
print(f"""
  NO CUTOFF ACCEPTS.  At every L the proof is rejected -- below L = {len(LAYERS)-1} by
  terminal constancy (the final layer is left non-constant), and at L = {len(LAYERS)-1}
  by fold consistency.  The trade is not a trade: the adversary swaps one certain
  rejection for another.

  THE FOUR ROUTES THE ADVERSARY HAS, AND WHAT EACH COSTS.

  (R1) FOLD FAITHFULLY, corrupt the spectrum.  Section 3: ZERO out-of-band frequencies
       survive the full probe set, because the final layer's probes are code membership
       at that layer.  This route is EMPTY -- not improbable, empty.

  (R2) PATCH THE FINAL LAYER (the only way to make it constant when the fold does not).
       A non-constant 8-vector agrees with its best constant in generically 1 position,
       so 7 must be changed, and the last fold round then fails unless all {NUM_QUERIES}
       queries land on the 1 surviving residue: probability (1/8)^{NUM_QUERIES} =
       2^-{3*NUM_QUERIES} = {8.0**-NUM_QUERIES:.3g}.  MEASURED at 0/{SEEDS} in both fields.

  (R3) GRIND.  Choose the corruption so that the honestly folded final layer HAPPENS to
       be constant.  That is {FINAL_LEN-1} field equations in a value the adversary
       cannot see before committing, since every challenge is drawn after its layer's
       root and syndrome are absorbed.  Cost {FINAL_LEN-1} * log2 |F| bits:
       ~{(FINAL_LEN-1)*31} bits at BabyBear, ~{(FINAL_LEN-1)*64} at Goldilocks.
       NOT ATTEMPTED, and named as not attempted.

  (R4) PATCH THE LARGE LAYERS ONLY and accept the audit firing at the small ones.  The
       frontier above: the audit fires at every cutoff below {len(LAYERS)-1}.

  WHAT THIS DOES **NOT** SHOW.  R2 and R3 are the adversary's options against THIS
  verifier at THESE parameters.  A different query count, a different blowup, or a
  larger final layer moves both numbers, and no asymptotic claim is made.
""")
tag("R2_survival_probability", 8.0 ** -NUM_QUERIES, "exact", "G")
tag("R3_grinding_bits_babybear", (FINAL_LEN - 1) * 31, "exact", "G")

# ================================================================ 6. VERDICT
rule("6.  THE VERDICT ON THE PRE-REGISTERED DICHOTOMY")
print(f"""
  **SOLVABLE.**  The probes can be zeroed while also passing the terminal constancy
  check.  Measured: audit fires {pa['audit']}/{pa['n']}, terminal constancy holds
  {pa['term']}/{pa['n']}, in both fields.  And the reason is structural rather than
  fortunate: the joint constraint system has rank {tot['babybear']['joint_rank']}, not
  {int(tot['babybear']['probe_rank'])+int(tot['babybear']['terminal_rank'])} -- THE
  TERMINAL CHECK IS THE FINAL LAYER'S PROBE SET, restated.  Killing DFT frequencies
  1..7 of an 8-point vector IS making it constant.

  BY THE COMMISSION'S OWN DICHOTOMY: **the filter has no adversarial value even with the
  terminal check.**  "The filter + the terminal check" is not a stronger object than the
  filter; it is the same object, because one is contained in the other.

  BUT THE HONEST ACCOUNT HAS A SECOND HALF, and it cuts the other way for the
  TERMINAL CHECK rather than for the filter:

  * The audit's marginal content over `fri::verify` is the {TOTAL_PROBES - (FINAL_LEN-1)}
    NON-FINAL probes, not {TOTAL_PROBES}.  The other {FINAL_LEN-1} duplicate a check the
    verifier already performs.
  * Against the only adversary that survives Fiat-Shamir without patching -- the
    faithfully folding spectral one -- those {TOTAL_PROBES - (FINAL_LEN-1)} probes are
    blind to {100*frac:.1f} % of the single-frequency attack surface, and the terminal
    check catches 100 % of it.  Measured: `spectral` violates exactly 1 probe, at the
    final layer.
  * What defeats the probe-zeroing adversary is `verify`'s QUERY PHASE, which the audit
    was proposed as a cheap alternative to.

  THE ONE-LINE ANSWER: the terminal check already contains the part of the syndrome
  filter that has adversarial content, and the part that is genuinely free -- the
  {TOTAL_PROBES - (FINAL_LEN-1)} non-final probes -- is the part an adaptive adversary
  zeroes for {100*111/sum(LAYERS):.4f} % of the committed values.  Nothing here upgrades
  the filter, and nothing here is a soundness claim.
""")

# ================================================================ 7. FORWARD
rule("7.  FORWARD-VALIDATION TABLES -- THE INVERSION WALL AND WHAT REPLACES IT")
print("""
  THE WALL, NAMED.  Given an observed violation pattern there is no route back to the
  corruption: the probes are 8 linear functionals of an m-dimensional layer, so the map
  from corruptions to patterns has a kernel of dimension m - 8.  Every law below is
  generated forward from the parameters and the adversary's definition alone.
  [G] generated, [O] observed.
""")
FW = []


def fw(name, src, g, o, ok=None):
    ok = (g == o) if ok is None else ok
    FW.append({"law": name, "generated_from": src, "G": g, "O": o, "holds": bool(ok)})
    print(f"  {name:<5}{src:<44}[G] {str(g):<12}[O] {str(o):<12}{'OK' if ok else 'FAIL'}")


print(f"  {'law':<5}{'generated from':<44}{'[G]':<16}{'[O]':<16}")
fw("T1", "probe total from (log n, blowup, syn len)", 111, TOTAL_PROBES)
fw("T2", "rank(P u T) = rank(P) (terminal in probes)",
   int(tot["babybear"]["probe_rank"]), int(tot["babybear"]["joint_rank"]))
fw("T2b", "same, Goldilocks", int(tot["goldilocks"]["probe_rank"]),
   int(tot["goldilocks"]["joint_rank"]))
fw("T3", "final-layer solution dim = 1 (the constants)", 1,
   int([r for r in byf["babybear"] if r["m"] == str(FINAL_LEN)][0]["solution_dim"]))
fw("T4", "faithful fold + all probes <=> in the code", 0,
   traj["frequencies_evading_all_probes_out_of_band"])
fw("T5", "spectral(j) violates exactly 1 probe, at the final layer",
   [1, 1], [round(agg[("babybear", "spectral_j8192")]["viol"] / SEEDS),
            round(agg[("babybear", "spectral_j8192")]["fviol"] / SEEDS)])
fw("T6", "patchall: 0 probe violations, terminal constant",
   [0, SEEDS], [round(pa["viol"] / pa["n"]), pa["term"]])
fw("T7", "patchfinalonly: 7 patched, 104 probes still violated",
   [7, 104], [round(pfo["patch"] / pfo["n"]), round(pfo["viol"] / pfo["n"])])
kf = ("babybear", "patchfinalonly_k4096")
fw("T8", "patchfinalonly round-12 fold fails = 32*7/8", 28.0,
   round(foldl[kf][len(LAYERS) - 2] / agg[kf]["n"], 1))
fw("T9", "patchall fold failures, from the patch fractions",
   round(pred_tot), round(agg[k]["foldf"] / nn),
   ok=abs(pred_tot - agg[k]["foldf"] / nn) < 0.15 * pred_tot)
fw("T10", "honest: verify accepts, audit silent, terminal ok",
   [2 * SEEDS, 0, 2 * SEEDS], [hv, ha, ht])
OUT["forward_laws"] = FW
nok = sum(1 for x in FW if x["holds"])
print(f"\n  {nok} of {len(FW)} forward laws hold as generated.")
tag("forward_laws", [nok, len(FW)], "exact", "G")

# ================================================================ 8. LIMITS
rule("8.  FEASIBILITY LIMITS -- WHAT IS NOT DELIVERED")
print(f"""
  EXACT: the probe enumeration; every rank, by Gaussian elimination over the real fields;
  the frequency census, exhaustive over all {n} frequencies; the cost arithmetic.  The
  proofs come from the REAL prover and are checked by the REAL verifier; the honest
  control passes `verify` {hv}/{len(hon)}.

  SAMPLED: every detection RATE.  {SEEDS} seeds per (field, adversary); 1.000 means
  {SEEDS}/{SEEDS}, exact one-sided 95 % lower bound 0.909.

  NOT DELIVERED, named rather than approximated:

  (a) NO SOUNDNESS STATEMENT.  The adversaries are constructed.  "SOLVABLE" is a
      statement about the constraint system's rank, which IS exact; the detection rates
      around it are rates against constructions.

  (b) THE FREQUENCY CENSUS IS OVER SINGLE FREQUENCIES.  A general out-of-band corruption
      is a combination, and a combination could in principle cancel at a probed frequency
      for the SPECIFIC challenge vector.  Section 5 (R3) prices that as grinding, but the
      census itself does not cover it: what is proved exhaustively is the
      gamma-INDEPENDENT statement.

  (c) ONE PARAMETER POINT: log n = {LOG_N}, rate 1/{FINAL_LEN}, {NUM_QUERIES} queries,
      {SYN_LEN} syndrome entries.  The probe total is 111 there and 95 at log n = 14.  A
      LARGER final layer would separate the terminal check from the final probe set --
      with final_len = 16 the probes s = 1..8 kill only 8 of the 15 non-zero frequencies,
      so rank(P u T) would exceed rank(P) and the dichotomy could land differently.  THAT
      IS THE FIRST THING A FOLLOW-UP SHOULD MEASURE, and it is not measured here.

  (d) TWO FIELDS ONLY (BabyBear, Goldilocks), both with the same 2-adic structure.

  (e) THE ADVERSARY THAT COMMITS ONE VECTOR AND FOLDS ANOTHER is modelled through the
      library's layer hook, which patches the committed layer while the fold continues
      from the untouched one.  A prover that patched and then folded the patched vector
      would move the fold failures one layer up but not remove them: the patched layer
      still disagrees with the fold of its PARENT.  That variant is not run.

  (f) NO ROUTE, CORPUS OR DEEP CONSEQUENCE IS DRAWN.  This is an instrument note.
""")

OUT["runtime_seconds"] = round(time.time() - T0, 1)
OUT["stats"]["_epistemic_legend"] = {
    "exact": "enumeration, rank over the real field, or closed-form arithmetic",
    "lift_dependent": "depends on a representative choice (none used here)",
    "sampled": "estimated from a finite number of seeds",
}
with open("terminal_check_adversary_manifest.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True)
print(f"\n  manifest written; runtime {OUT['runtime_seconds']} s")
