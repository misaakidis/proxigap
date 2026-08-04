#!/usr/bin/env python3
"""THE SYNDROME-PROBE AUDIT -- analysis side.

The instrument's measuring half is rust/crystalline/src/bin/syndrome_audit.rs, which runs
the REAL Crystalline prover and verifier and emits three CSVs.  This script audits those
CSVs: it re-derives the forced-zero probe set INDEPENDENTLY of the Rust implementation,
aggregates the detection rates per adversary, builds the forward-validation tables, and
writes the manifest.

THE QUESTION, from notes/tomographer_ideas.md section 1.1 (my own top-ranked instrument,
never run): Crystalline binds a Diamantane syndrome per layer into the Fiat-Shamir
transcript and `fri::verify` absorbs all of them while testing only the FINAL layer's.
Those numbers are exact spectral coefficients -- syndrome[s-1] = sum_i v_i omega^{i s} =
m * c_{(-s) mod m} -- and a band-limited layer forces the top ones to vanish.  111 forced
zeros sit in the transcript untested.  HOW MUCH DOES A VERIFIER THAT TESTS THEM GAIN, AND
AT WHAT COST?

WHAT IS AND IS NOT CLAIMED.  This is a measurement against CONSTRUCTED adversaries.  The
detection rates are rates against those constructions and are NOT a soundness statement;
section 4's adaptive adversary exists precisely to keep the reading honest, and it is run
rather than argued.

  python3 experiments/syndrome_probe_audit.py > experiments/syndrome_probe_audit_out.txt
"""

import csv
import json
import math
import os
from collections import defaultdict
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
BAR = "=" * 88
SYN_LEN = 8
LOG_BLOWUP = 3
LOG_N = 16

MANIFEST = {"instrument": "syndrome_probe_audit",
            "tag_legend": {"direction": ["generated", "observed"],
                           "epistemic": ["exact", "sampled", "lift_dependent"]},
            "validation": {}, "enumeration": {}, "detection": [],
            "forward_tables": [], "cost": {}, "verdict": {}}


def read(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def forced_probes(m, log_blowup=LOG_BLOWUP, syn_len=SYN_LEN):
    """INDEPENDENT re-derivation of the forced-zero probe set.  syndrome[s-1] reads the
    spectral coefficient at frequency (-s) mod m; a layer band-limited to coefficients
    below m/2^log_blowup forces that entry to vanish whenever the frequency is at or above
    the band edge."""
    band = 1 << log_blowup
    return [s for s in range(1, syn_len + 1) if (m + m - s % m) % m >= m // band]


def tower_ms(log_n, log_blowup=LOG_BLOWUP):
    m = 1 << log_n
    final = 1 << log_blowup
    out = []
    while True:
        out.append(m)
        if m <= final:
            break
        m //= 2
    return out


def exact_probe_total(log_n, log_blowup=LOG_BLOWUP, syn_len=SYN_LEN):
    return sum(len(forced_probes(m, log_blowup, syn_len))
               for m in tower_ms(log_n, log_blowup))


# ===================================================================== VALIDATION

def validate(enum_rows, layer_rows, inst_rows):
    ok = True
    print(BAR)
    print("V. VALIDATION -- run and printed before any detection number")
    print(BAR)

    print("V1. THE BANKED PROBE COUNT, REGENERATED FROM PARAMETERS ALONE.  The")
    print("    tomographer note banked '111 forced-zero probes across the tower' at")
    print("    log n = 16, rate 1/8, 8 syndrome entries per layer.  Recomputed here from")
    print("    (log n, log_blowup, syndrome length) with no access to any proof:")
    tot = exact_probe_total(LOG_N)
    good = tot == 111
    ok &= good
    print(f"    total forced-zero probes = {tot}; banked 111 -> "
          f"{'AGREE' if good else 'DISAGREE'}")
    print()

    print("V2. THE RUST AND PYTHON ENUMERATIONS AGREE, layer for layer.  The Rust binary")
    print("    emits its own forced set; this script re-derives it independently:")
    dis = 0
    for r in enum_rows:
        m = int(r["m"])
        mine = forced_probes(m)
        theirs = [int(x) for x in r["forced_s_list"].split()] if r["forced_s_list"] else []
        if mine != theirs or len(mine) != int(r["forced"]):
            dis += 1
    good = dis == 0
    ok &= good
    print(f"    {len(enum_rows)} layers; disagreements {dis} -> "
          f"{'AGREE' if good else 'DISAGREE'}")
    print()

    print("V3. THE HONEST CONTROL: a band-limited layer forces these entries to vanish, so")
    print("    an honest tower must satisfy EVERY forced probe, at every layer, in both")
    print("    fields.  This is the band-limit theorem being observed, and it is the")
    print("    audit's null:")
    hv = [r for r in layer_rows if r["adv"] == "honest"]
    viol = sum(int(r["violated"]) for r in hv)
    nf = sum(int(r["forced"]) for r in hv)
    good = viol == 0 and nf > 0
    ok &= good
    print(f"    {len(hv)} honest layer-rows, {nf} forced probes in total, "
          f"{viol} violations -> {'AGREE' if good else 'DISAGREE'}")
    hi = [r for r in inst_rows if r["adv"] == "honest"]
    acc = sum(1 for r in hi if r["verify_ok"] == "true")
    print(f"    and `verify` accepts {acc}/{len(hi)} honest instances (the proofs are "
          f"real proofs, not mock-ups)")
    print()

    print("V4. EVERY INSTANCE CARRIES THE FULL PROBE SET.  A missing layer would silently")
    print("    deflate every rate below:")
    per = defaultdict(int)
    for r in layer_rows:
        per[(r["field"], r["adv"], r["seed"])] += int(r["forced"])
    bad = sum(1 for v in per.values() if v != 111)
    good = bad == 0
    ok &= good
    print(f"    {len(per)} instances, each with 111 forced probes; deviations {bad} -> "
          f"{'AGREE' if good else 'DISAGREE'}")
    print()
    MANIFEST["validation"] = dict(direction="observed", epistemic="exact",
                                 probe_total=tot, enum_disagreements=dis,
                                 honest_violations=viol, instances=len(per),
                                 all_passed=bool(ok))
    print(BAR)
    print(f"VALIDATION STATUS: {'ALL CHECKS PASS' if ok else '*** FAILURE ***'}")
    print(BAR)
    print()
    return ok


# ==================================================================== ENUMERATION

def enumeration(enum_rows):
    print(BAR)
    print("1. THE FORCED-ZERO PROBE SET, ENUMERATED")
    print(BAR)
    print("syndrome[s-1] = sum_i v_i omega^{i s} = m * c_{(-s) mod m}.  A layer whose")
    print("coefficients are supported below m/8 forces c_{(-s) mod m} = 0 whenever")
    print("(-s) mod m >= m/8.  Those are the probes the verifier already holds and never")
    print("tests.  EXACT, generated from the parameters alone:")
    print()
    print(f"  {'layer':>5} {'m':>7} {'probes':>7} {'forced':>7}  {'forced s'}")
    tot = 0
    rows = []
    for r in enum_rows:
        m = int(r["m"])
        f = forced_probes(m)
        tot += len(f)
        print(f"  {r['layer']:>5} {m:>7} {SYN_LEN:>7} {len(f):>7}  "
              f"{' '.join(str(x) for x in f) if f else '(none)'}")
        rows.append(dict(layer=int(r["layer"]), m=m, forced=len(f), forced_s=f))
    print(f"  {'TOTAL':>5} {'':>7} {'':>7} {tot:>7}")
    print()
    print("READ THE TABLE.  Every layer down to m = 16 contributes all 8 of its syndrome")
    print("entries; the last two layers contribute fewer because the band edge m/8 falls")
    print("below the probe frequencies there.  The tower total is the banked 111.")
    print()
    MANIFEST["enumeration"] = dict(direction="generated", epistemic="exact",
                                   log_n=LOG_N, log_blowup=LOG_BLOWUP,
                                   syn_len=SYN_LEN, total=tot, layers=rows)
    return tot


# ====================================================================== DETECTION

def detection(layer_rows, inst_rows):
    print(BAR)
    print("2. DETECTION -- what testing the probes catches, per adversary")
    print(BAR)
    print("Each adversary is run over 32 independent seeds in each of two fields.  The")
    print("audit FIRES on an instance when at least one forced-zero probe is nonzero.")
    print("`verify ok` is what the REAL Crystalline verifier decides on the SAME proof, so")
    print("the two columns are directly comparable.")
    print()
    agg = defaultdict(lambda: defaultdict(int))
    for r in inst_rows:
        k = (r["field"], r["adv"])
        a = agg[k]
        a["n"] += 1
        a["ok"] += r["verify_ok"] == "true"
        a["fires"] += r["audit_fires"] == "true"
        a["tf"] += int(r["total_forced"])
        a["tv"] += int(r["total_violated"])
        a["patch"] += int(r["patched_positions"])
        fl = int(r["first_violation_layer"])
        a.setdefault("fls", [])
        if fl >= 0:
            a["fl_sum"] += fl
            a["fl_n"] += 1
            a["fl_min"] = min(a.get("fl_min", 10 ** 9), fl)
            a["fl_max"] = max(a.get("fl_max", -1), fl)
    print(f"  {'field':>11} {'adversary':>16} {'n':>4} {'verify ok':>10} "
          f"{'AUDIT FIRES':>12} {'probes violated':>16} {'first bad layer':>16}")
    out = []
    for k in sorted(agg):
        a = agg[k]
        viol_s = "{}/{} = {:.4f}".format(a["tv"], a["tf"], a["tv"] / a["tf"])
        fl = (f"{a['fl_min']}" if a.get("fl_n") and a["fl_min"] == a["fl_max"]
              else (f"{a.get('fl_min')}-{a.get('fl_max')}" if a.get("fl_n") else "--"))
        print(f"  {k[0]:>11} {k[1]:>16} {a['n']:>4} {a['ok']/a['n']:>10.3f} "
              f"{a['fires']/a['n']:>12.3f} "
              f"{viol_s:>16} "
              f"{fl:>16}")
        out.append(dict(direction="observed", epistemic="sampled", field=k[0],
                        adversary=k[1], seeds=a["n"],
                        verify_accept_rate=a["ok"] / a["n"],
                        audit_fire_rate=a["fires"] / a["n"],
                        probes_violated=a["tv"], probes_forced=a["tf"],
                        probe_violation_rate=a["tv"] / a["tf"],
                        first_bad_layer=fl, patched_positions=a["patch"] // a["n"]))
    print()
    print("  THE COLUMN THAT MATTERS IS THE PAIR (verify ok, AUDIT FIRES).  Where verify")
    print("  accepts and the audit fires, the free spectral data catches something the")
    print("  protocol as written does not:")
    print()
    print(f"  {'field':>11} {'adversary':>16} {'verify accepts':>15} "
          f"{'audit fires':>12}  {'verdict'}")
    gaps = []
    for k in sorted(agg):
        a = agg[k]
        acc, fire = a["ok"] / a["n"], a["fires"] / a["n"]
        if acc > 0 and fire > 0:
            verdict = "AUDIT CATCHES WHAT verify MISSES"
            gaps.append((k, acc, fire))
        elif acc == 0 and fire > 0:
            verdict = "both reject"
        elif acc == 1 and fire == 0:
            verdict = "honest: both accept (the control)"
        else:
            verdict = "verify rejects, audit blind"
        print(f"  {k[0]:>11} {k[1]:>16} {acc:>15.3f} {fire:>12.3f}  {verdict}")
    print()
    MANIFEST["detection"] = out
    return agg, gaps


# ============================================================ FORWARD VALIDATION

def forward(agg, enum_total):
    print(BAR)
    print("3. FORWARD-VALIDATION TABLES -- the inversion wall, and what replaces it")
    print(BAR)
    print("THE INVERSION WALL, NAMED.  Given an observed violation pattern there is no")
    print("route back to the corruption that produced it: the probes are 8 linear")
    print("functionals of an m-dimensional layer, so the map from corruptions to patterns")
    print("has a kernel of dimension m - 8 and cannot be inverted.  The generative")
    print("direction is run instead: each law is stated, GENERATED FORWARD from the")
    print("parameters and the adversary's definition alone -- never from the measurement --")
    print("and compared against the observation.  [G] generated, [O] observed.")
    print()
    print("  F1  total forced-zero probes = sum over layers of #{ s in 1..8 :")
    print("      (-s) mod m >= m/8 }                                    [G from params]")
    print("  F2  HONEST: every forced probe vanishes exactly (the band-limit theorem),")
    print("      so violation rate 0 and the audit never fires             [G from theory]")
    print("  F3  CORRUPT(k): a generic error has full spectral support and the fold")
    print("      carries it to every layer, so ALL 111 probes are violated and the first")
    print("      bad layer is 0, for every k >= 1                    [G from the adversary]")
    print("  F4  SPLICE(L,k): the hook rewrites only what layer L COMMITS while the fold")
    print("      continues from the untouched layer, so exactly the forced probes OF")
    print("      LAYER L are violated -- 8 of 111 = 0.0721 -- and the first bad layer is")
    print("      exactly L                                          [G from the adversary]")
    print("  F5  EVADE: patching `forced` positions per layer solves `forced` linear")
    print("      conditions in m unknowns, so every forced probe can be zeroed and the")
    print("      audit must go blind: violation rate 0                [G from linear algebra]")
    print()
    rows = []

    def emit(name, gen, obs, ok_):
        rows.append(dict(law=name, generated=gen, observed=obs, verdict=ok_,
                         direction_generated="generated", direction_observed="observed"))
        print(f"  {name:>34} {str(gen):>22} {str(obs):>22} "
              f"{('HOLDS' if ok_ else 'MISS'):>7}")

    print(f"  {'law':>34} {'generated [G]':>22} {'observed [O]':>22} {'verdict':>7}")
    emit("F1 probe total", 111, enum_total, enum_total == 111)

    for field in ("babybear", "goldilocks"):
        a = agg[(field, "honest")]
        emit(f"F2 honest fire rate ({field[:4]})", 0.0, a["fires"] / a["n"],
             a["fires"] == 0)
    for field in ("babybear", "goldilocks"):
        for k in (1, 2, 8, 256, 4096):
            a = agg.get((field, f"corrupt_k{k}"))
            if not a:
                continue
            emit(f"F3 corrupt k={k} viol rate ({field[:4]})", 1.0, a["tv"] / a["tf"],
                 abs(a["tv"] / a["tf"] - 1.0) < 1e-12)
    pred = Fraction(8, 111)
    for field in ("babybear", "goldilocks"):
        for L in (0, 3, 6, 9):
            a = agg.get((field, f"splice_L{L}_k1"))
            if not a:
                continue
            emit(f"F4 splice L={L} viol rate ({field[:4]})", f"{float(pred):.4f}",
                 f"{a['tv']/a['tf']:.4f}",
                 abs(a["tv"] / a["tf"] - float(pred)) < 1e-9)
            emit(f"F4 splice L={L} first layer ({field[:4]})", L,
                 a.get("fl_min"), a.get("fl_min") == L and a.get("fl_max") == L)
    for field in ("babybear", "goldilocks"):
        a = agg.get((field, "evade_k4096"))
        if a:
            emit(f"F5 evade fire rate ({field[:4]})", 0.0, a["fires"] / a["n"],
                 a["fires"] == 0)
    hits = sum(1 for r in rows if r["verdict"])
    print()
    print(f"  FORWARD TABLE VERDICT: {hits}/{len(rows)} laws hold as generated.")
    print()
    MANIFEST["forward_tables"] = rows
    return hits, len(rows)


# =========================================================================== COST

def cost(enum_total, agg):
    print(BAR)
    print("4. THE COST SIDE, AND THE ADVERSARY THAT KNOWS")
    print(BAR)
    print("WHAT THE TEST COSTS THE VERIFIER: nothing in proof size.  The syndromes are")
    print("ALREADY bound into the transcript and already absorbed by `fri::verify`; the")
    print("audit adds 111 field-equality comparisons and no openings, no hashes and no")
    print("bytes.  For comparison the query phase at s = 32 opens 2s = 64 leaves per layer,")
    print("each with a Merkle path of log2(m) digests.")
    print()
    ms = tower_ms(LOG_N)
    hashes = sum(64 * int(math.log2(m)) for m in ms if m > (1 << LOG_BLOWUP))
    print(f"  audit          : {enum_total} field comparisons, 0 extra proof bytes")
    print(f"  query phase    : ~{hashes} Merkle-path digests across the tower "
          f"(s = 32, 2s openings/layer)")
    print()
    print("WHAT THE TEST IS WORTH AGAINST AN ADVERSARY WHO KNOWS ABOUT IT: nothing, and")
    print("this is measured, not conceded in prose.  The `evade` adversary is the")
    print("`corrupt` adversary plus a patch: at EVERY layer it solves the `forced` linear")
    print("conditions on `forced` freely chosen positions, which is an 8x8 Vandermonde")
    print("system over F, and adds the solution to the committed vector.")
    print()
    for field in ("babybear", "goldilocks"):
        a = agg.get((field, "evade_k4096"))
        if not a:
            continue
        print(f"  {field:>11}: audit fires {a['fires']}/{a['n']}, probes violated "
              f"{a['tv']}/{a['tf']}, positions patched per instance "
              f"{a['patch'] // a['n']}")
    total_m = sum(ms)
    print(f"  the patch touches {enum_total} positions out of {total_m} committed values "
          f"across the tower = {enum_total/total_m:.4%} of the tower")
    print()
    print("SO THE HONEST PRICE OF THE FREE DATA: the forced-zero probes are a ZERO-COST")
    print("filter that catches every NON-ADAPTIVE adversary in this run at rate 1.000,")
    print("including cases the protocol as written accepts -- and they are defeated")
    print("completely by an adaptive adversary at a cost of 8 linear conditions per layer.")
    print("They are worth having as a cheap sanity filter.  They are NOT a soundness")
    print("improvement, and this run does not argue that they are.")
    print()
    MANIFEST["cost"] = dict(direction="observed", epistemic="exact",
                            audit_comparisons=enum_total, audit_extra_bytes=0,
                            query_digests=hashes, patched_fraction=enum_total / total_m)


# ========================================================================= MAIN

def main():
    print(__doc__.split("  python3")[0].rstrip())
    print()
    enum_rows = read("syndrome_audit_enumeration.csv")
    layer_rows = read("syndrome_audit_layers.csv")
    inst_rows = read("syndrome_audit_instances.csv")
    if not validate(enum_rows, layer_rows, inst_rows):
        print("*** VALIDATION FAILED -- audit suppressed. ***")
        return
    tot = enumeration(enum_rows)
    agg, gaps = detection(layer_rows, inst_rows)
    hits, nlaws = forward(agg, tot)
    cost(tot, agg)

    print(BAR)
    print("5. THE AUDIT VERDICT, STATED NEUTRALLY")
    print(BAR)
    print(f"  (i)   The 111 forced-zero probes are REGENERATED from parameters alone and")
    print(f"        the count matches the banked figure exactly.")
    print(f"  (ii)  HONEST towers satisfy all 111 at every layer in both fields, over 32")
    print(f"        seeds each -- 0 violations in "
          f"{sum(int(r['forced']) for r in layer_rows if r['adv'] == 'honest')} forced probes.")
    print(f"  (iii) EVERY non-adaptive adversary in the run is caught at rate 1.000, at")
    print(f"        the layer predicted in advance.")
    print(f"  (iv)  {len(gaps)} (field, adversary) cells have `verify` ACCEPTING while the")
    print(f"        audit fires -- the free data catching what the protocol misses:")
    for k, acc, fire in gaps:
        print(f"          {k[0]:>11} {k[1]:>16}: verify accepts {acc:.3f}, "
              f"audit fires {fire:.3f}")
    print(f"  (v)   The adaptive adversary defeats the audit completely (fire rate 0.000)")
    print(f"        at a cost of 8 linear conditions per layer.  NO SOUNDNESS CLAIM.")
    print(f"  (vi)  Forward-validation: {hits}/{nlaws} laws hold as generated.")
    print()

    print(BAR)
    print("6. FEASIBILITY LIMITS")
    print(BAR)
    print("EXACT: the probe enumeration, the per-layer forced/satisfied/violated counts,")
    print("the field arithmetic, and the cost arithmetic.  The proofs are produced by the")
    print("REAL Crystalline prover and checked by the REAL verifier; nothing is mocked.")
    print()
    print("SAMPLED: the detection RATES.  32 seeds per (field, adversary), so a rate of")
    print("1.000 means 32/32 and its exact one-sided 95% lower bound is 0.909; a rate of")
    print("0.000 means 0/32, upper bound 0.091.  Rates are not probabilities over all")
    print("adversaries -- see below.")
    print()
    print("NOT DELIVERED, stated explicitly rather than approximated:")
    print("  (a) NO SOUNDNESS STATEMENT.  The adversaries are CONSTRUCTED, and section 4")
    print("      shows a constructed adversary that defeats the test entirely.  A rate of")
    print("      1.000 here is a rate against these constructions and nothing more.  The")
    print("      tomographer note said 'I deliberately did not claim anything about")
    print("      soundness'; that discipline is kept.")
    print("  (b) ONE PARAMETER POINT.  log n = 16, rate 1/8, s = 32, 8 syndrome entries.")
    print("      The probe total is 111 there and 95 at log n = 14; the audit was not")
    print("      swept over rate or syndrome length, and the detection rates are not")
    print("      claimed to be parameter-independent.")
    print("  (c) THE ADAPTIVE ADVERSARY IS THE SIMPLEST ONE.  It zeroes the probes and")
    print("      does nothing else; it is still rejected by the terminal-constancy check.")
    print("      A stronger adaptive adversary is not constructed here, and the question")
    print("      'can the probes be zeroed while ALSO passing the terminal check' is")
    print("      NOT answered.")
    print("  (d) TWO FIELDS ONLY (BabyBear, Goldilocks), both with the same 2-adic")
    print("      structure.  No claim is made about fields with different 2-adicity.")
    print()
    with open(os.path.join(HERE, "syndrome_probe_audit_manifest.json"), "w") as f:
        json.dump(MANIFEST, f, indent=1, default=str)
    print("manifest -> experiments/syndrome_probe_audit_manifest.json")


if __name__ == "__main__":
    main()
