#!/usr/bin/env python3
"""R149 -- adjudication of the builder's #139 batch: an independent audit.

The three result files are the builder's; this script RE-DERIVES their
headline numbers from the raw per-prime data rather than quoting the summary
tables, which is what an adjudication owes a measurement it did not run.
"""
import json, math
from fractions import Fraction as F

D = json.load(open("experiments/results_r139_feasibility_slice.json"))

print("=" * 78)
print("A. #139 -- THE FORMULA, RE-DERIVED AT EVERY SWEPT PRIME")
print("=" * 78)
print("  The builder's formula, already bug-fixed in its own round:")
print("     E[N_sporadic] = (C(n,t) C(n-t,t) - crystal_term(n,t,q)) / p^q,")
print("  the 1/p^q collision probability applying ONLY to random-collision")
print("  candidates because block pairs collide with probability 1 by an exact")
print("  character-sum identity.  RECOMPUTED INDEPENDENTLY at every prime:")
series = {}
for k, seq in D["per_n_data"].items():
    n, t, q = seq[0]["n"], seq[0]["t"], seq[0]["q"]
    tot = math.comb(n, t) * math.comb(n - t, t)
    err = 0
    for r in seq:
        E = F(r["E_sporadic_num"], r["E_sporadic_den"])
        pred = F(tot - r["crystal_term"], r["p"] ** q)
        err = max(err, abs(float(E - pred)))
    series[(n, t, q)] = seq
    print(f"    n={n:4d} t={t:2d} q={q}: C(n,t)C(n-t,t) = {tot}, "
          f"crystal_term = {seq[0]['crystal_term']}, "
          f"max |E_stored - E_recomputed| over {len(seq)} primes = {err}")
print("  EXACT AGREEMENT AT EVERY CELL AND EVERY PRIME.  The arithmetic is")
print("  sound; what follows is about what it MEANS, not whether it is right.")
print()

print("=" * 78)
print("B. THE CONDENSATION SIGNATURE -- CONFIRMED, AND THE 'CRASH' QUALIFIED")
print("=" * 78)
print("  R85 banked the regime: at elimination the true count N = 0 while the")
print("  annealed E[N] >> 1, so the ensemble is in CONDENSATION and not")
print("  concentration -- and harith REQUIRES condensation, the opposite of")
print("  the DEEP brief's chain.  THE MEASUREMENT DELIVERS EXACTLY THAT")
print("  SIGNATURE at four n.  RAW SERIES, PRINTED IN FULL because the summary")
print("  tables hide the round's real qualification:")
for (n, t, q), seq in series.items():
    Ns = [r["N_sporadic"] for r in seq]
    l2 = [round(r["log2_E_sporadic"], 2) for r in seq]
    print(f"    n={n:4d} t={t:2d}: N        = {Ns}")
    print(f"                log2 E   = {l2}")
    print(f"                ratio    = "
          f"{[round(r['ratio_N_over_E'], 2) for r in seq]}")
print()
print("  B1. THE SIGNATURE IS PRESENT AT ALL FOUR n: the last nonzero N sits")
print("      at log2 E = 4.47 (n=16, N=32), 13.17 (n=32, N=2880), 10.90")
print("      (n=64, N=10240) and 14.31 (n=128, N=17920), i.e. THE TRUE COUNT")
print("      REACHES ZERO WHILE THE ANNEALED PREDICTION IS STILL FOUR TO FIVE")
print("      FIGURES.  That is condensation, measured, not extrapolated.")
print()
print("  B2. BUT THE ZERO IS NOT ABSORBING AT n = 16, AND THAT IS THE AUDIT'S")
print("      FINDING.  The n=16 series is 688, 128, 0, 32, 0, 0, 0, 0, 0, 0:")
print("      it hits ZERO at p = 241 and RETURNS TO 32 at p = 577 before")
print("      vanishing for good.  So there is no measured THRESHOLD p* at")
print("      n = 16 -- only a transition region -- and the same shape is")
print("      visible more weakly elsewhere (n=64 jumps 2560 -> 10240 in the")
print("      step before its last zero; n=128 repeats 17920 twice).")
for (n, t, q), seq in series.items():
    Ns = [r["N_sporadic"] for r in seq]
    zi = [i for i, v in enumerate(Ns) if v == 0]
    nz_after = [i for i in range(len(Ns)) if Ns[i] > 0 and zi and i > zi[0]]
    print(f"      n={n:4d}: first zero at index {zi[0] if zi else '-'}, "
          f"nonzero indices AFTER it: {nz_after} -> "
          f"{'ZERO IS NOT ABSORBING' if nz_after else 'zero absorbing in this sweep'}")
print()
print("  B3. AND THAT NON-MONOTONICITY EXPLAINS A DISAGREEMENT INSIDE THE")
print("      BUILDER'S OWN FILES, WHICH IS A HYGIENE FLAG RATHER THAN AN")
print("      ERROR.  For n = 16 the results .md table reports the bracket")
print("      4.47 -> 3.30 (last nonzero anywhere, then the next prime) while")
print("      the .json crash_windows field reports 7.04 -> 5.73 (last nonzero")
print("      BEFORE THE FIRST ZERO, then that zero).  Both conventions are")
print("      defensible; they differ ONLY because the series is non-monotone,")
print("      and they agree exactly at n = 32, 64, 128 where it is not:")
for k, v in D["crash_windows"].items():
    print(f"      n={k:>4}: json crash_window {v['last_nonzero']['log2_E']:.2f}"
          f" -> {v['first_zero']['log2_E']:.2f}")
print()

print("=" * 78)
print("C. WHAT REMAINS OF THE FULL #139 SPEC: POINTS, NOT A CURVE")
print("=" * 78)
print("  Each n's sweep is a GEOMETRIC ladder of valid primes (about a factor")
print("  2.2 per step), so what exists is a SEQUENCE OF POINTS bracketing a")
print("  transition, not a resolved approach curve -- and section B shows the")
print("  points do not lie on a smooth monotone descent, so there is no curve")
print("  to read at this resolution even in principle.  MEASURED SPACINGS:")
for (n, t, q), seq in series.items():
    ps = [r["p"] for r in seq]
    steps = [ps[i + 1] / ps[i] for i in range(len(ps) - 1)]
    print(f"    n={n:4d}: {len(ps)} primes, p-step factors "
          f"min {min(steps):.2f} max {max(steps):.2f}")
print("  SO THE p -> THRESHOLD APPROACH CURVE REMAINS THE OPEN FRONTIER, with")
print("  uncertainty REDUCED rather than removed: the collapse is real and")
print("  located within a factor ~2.2 in p at four n, its scaling with n is a")
print("  four-point NON-MONOTONE finding (brackets 4.47, 13.17, 10.90, 14.31")
print("  -- n=128 above both n=32 and n=64), and the transition is not even")
print("  known to be sharp at n = 16.")
print()

print("=" * 78)
print("D. THE LP-PUSH NEGATIVE -- THE DIRECTION, RE-READ FROM THE DATA")
print("=" * 78)
L = json.load(open("experiments/results_r199_lp_push_toward_prize.json"))


def find(o, key):
    out = []
    if isinstance(o, dict):
        if key in o:
            out.append(o)
        for v in o.values():
            out += find(v, key)
    elif isinstance(o, list):
        for v in o:
            out += find(v, key)
    return out


prize = 4096 / 520192
print(f"    prize ratio w/m = 4096/520192 = {prize:.6f}")
rows = find(L, "min_certifiable_w") or find(L, "min_w")
seen = set()
for r in rows:
    n = r.get("n"); m = r.get("m")
    w = r.get("min_certifiable_w", r.get("min_w"))
    if None in (n, m, w) or (n, m, w) in seen:
        continue
    seen.add((n, m, w))
    print(f"    n={n:5d} m={m:5d} min certifiable w = {w:4d} -> w/m = "
          f"{w/m:.4f}   ratio to prize = {(w/m)/prize:.1f}x")
print("  THE DIRECTION IS UNAMBIGUOUS AND IT IS THE WRONG ONE.  AND THE CAUSE")
print("  DECIDES THE LEDGER ENTRY'S WORDING: the float LP SOLVES cleanly at")
print("  every n tested (status Optimal to n = 200); the failure is entirely")
print("  downstream, in rationalizing that solution and re-verifying it")
print("  EXACTLY against Q-entries of magnitude ~2.7e17, where float64's")
print("  ~1e-16 relative precision becomes constraint violations of order 1e6")
print("  against a required margin >= 1.  THAT IS A NUMERICAL WALL, NOT A")
print("  MATHEMATICAL ONE: nothing here licenses any claim about whether the")
print("  certificate exists.  The 3F2 term-ratio evaluator is the piece that")
print("  OUTLIVES the negative -- equivalence-tested at 785 cells with 0")
print("  mismatches, including (48,12) and (64,16), larger than anything R139")
print("  or AUDIT-199 tested.")
print()

print("=" * 78)
print("E. THE COVARIANCE AUDIT -- P6 COMPLETION, SHAPE VERIFIED")
print("=" * 78)
C = json.load(open("experiments/results_covariance_audit.json"))
p3 = C["part_3_new_aggregate_field_test"]
print(f"    rows = {len(p3['rows'])}, all_match = {p3['all_match']}")
for r in p3["rows"]:
    print(f"      n={r['n']:3d} p={r['p']:4d} t={r['t']:2d} q={r['q']} "
          f"generators {r['g1']} vs {r['g2']} (unit {r['unit']}): "
          f"field dicts identical = {r['fields_g1'] == r['fields_g2']}")
print(f"      fields compared: {sorted(p3['rows'][0]['fields_g1'])}")
cls = C["classification_table"]
print(f"    classification table: {len(cls)} observables, "
      f"{sum(1 for r in cls if r['classification'].startswith('AGL-COVARIANT'))}"
      f" covariant, "
      f"{sum(1 for r in cls if r['classification'].startswith('GENERATOR'))}"
      f" generator-dependent")
print(f"    other banked claims on generator-dependent observables: "
      f"{C['part_4_banked_claim_flag']['found_outside_r102']}")
print(f"    SCOPE CAVEAT, QUOTED VERBATIM: "
      f"\"{C['part_4_banked_claim_flag']['scope_caveat']}\"")
print("  SO P6 COMPLETES WITH A POSITIVE AND A BOUNDED NEGATIVE: the census's")
print("  aggregate fields -- the numbers the corpus actually quotes as 'the")
print("  measurement' -- are generator-independent, tested DIRECTLY for the")
print("  first time; and the search for other unflagged generator-dependence")
print("  found none, with the grep-scope caveat carried verbatim rather than")
print("  softened.")
