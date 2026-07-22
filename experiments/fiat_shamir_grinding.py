#!/usr/bin/env python3
"""
Fiat-Shamir-is-a-quench: two measurements.

Context: notes/fiat_shamir_quench.md, notes/crystal_lessons_security.md lesson 7.

The interactive verifier uses LIVE (annealed) randomness, fresh each round. Fiat-Shamir
freezes it into a hash of the transcript: a QUENCHED disorder the prover itself lays down.
A quench's classic danger is a glass. FS's classic danger is GRINDING: re-rolling the
transcript to reshape the frozen challenge (a best-of-B ground-state search in the frozen
landscape), and STATE-RESTORATION (Ben-Sasson-Chiesa-Spooner) re-rolls per round.

Two separable quenches:
  (Q2) grinding the frozen challenge with budget B: an energy-barrier / best-of-B search.
       Prediction (Block-Garreta ASIACRYPT'23, FS soundness <= Q*eps_RBR): security bits
       lost = log2(B). EXP 1 measures the barrier slope with a real hash oracle.
  (Q1) the prover COMMITS to the worst-case far word (adversary chooses the disorder).
       Governed by the WORST-CASE list size Lambda_max, not the average. Whether the quench
       is a fluid or a glass = whether the per-word soundness SELF-AVERAGES across the
       far-word ensemble (Var/E^2 -> 0 = fluid; heavy tail = glass). EXP 2 measures the
       self-averaging statistic for a GENERIC (gas) ensemble vs a SUBGROUP-STRUCTURED
       (condensate) ensemble under actual folding, mu_n -> mu_{n/2} -> ...

Small n, incremental JSON writes, < a few minutes. numpy + hashlib only.
"""

import hashlib
import json
import os
import time

import numpy as np

OUT = os.path.join(
    "/tmp/claude-0/-home-user-proxigap/b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad",
    "fiat_shamir_grinding.json",
)
RESULTS = {"meta": {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "n_note": "small n, toy"}}


def dump():
    with open(OUT, "w") as f:
        json.dump(RESULTS, f, indent=2)


# ---------------------------------------------------------------------------
# EXP 1: energy-barrier scaling of query-grinding, with a REAL hash oracle.
#
# Toy low-degree test: a cheating prover commits to a word that agrees with the code
# on a fraction a = 1-delta of the n positions (the "agreement set"). One FRI query
# picks a uniform position; the query passes iff it lands in the agreement set.
# t independent queries -> single-transcript acceptance eps = a^t.
#
# Fiat-Shamir: the t query positions are squeezed from SHA256(transcript || nonce).
# Grinding = try B nonces, accept if ANY nonce makes all t queries land in agreement.
# We MONTE-CARLO this with a genuine hash (not the closed form) and read off the
# security bits lambda(B) = -log2 P_accept(B). Barrier prediction: lambda drops ~1 bit
# per doubling of B until it saturates.
# ---------------------------------------------------------------------------
def fs_queries(nonce_bytes, n, t):
    """Squeeze t query indices in [0,n) from a real SHA256 stream keyed by nonce."""
    out = []
    ctr = 0
    while len(out) < t:
        h = hashlib.sha256(nonce_bytes + ctr.to_bytes(4, "little")).digest()
        for k in range(0, len(h) - 8, 8):
            out.append(int.from_bytes(h[k : k + 8], "little") % n)
            if len(out) == t:
                break
        ctr += 1
    return out


def exp1_barrier(n=256, a=0.5, t=8, budgets=(1, 2, 4, 16, 64, 256, 1024, 4096, 16384),
                 trials=4000, seed=1):
    rng = np.random.default_rng(seed)
    # agreement set = first m positions WLOG (uniform queries make structure irrelevant here).
    m = int(round(a * n))
    agree = set(range(m))
    eps = a ** t
    rows = []
    for B in budgets:
        wins = 0
        for _ in range(trials):
            won = False
            base = rng.integers(0, 2**63, dtype=np.uint64).tobytes()
            for b in range(B):
                nonce = base + b.to_bytes(4, "little")
                qs = fs_queries(nonce, n, t)
                if all(q in agree for q in qs):
                    won = True
                    break
            wins += int(won)
        p = max(wins / trials, 0.5 / trials)  # floor to avoid log2(0)
        rows.append(
            {
                "B": B,
                "log2B": float(np.log2(B)),
                "p_accept_mc": wins / trials,
                "sec_bits_mc": float(-np.log2(p)),
                "p_accept_analytic": 1 - (1 - eps) ** B,
                "sec_bits_analytic": float(-np.log2(1 - (1 - eps) ** B)) if (1 - (1 - eps) ** B) > 0 else None,
            }
        )
        RESULTS["exp1_barrier"] = {
            "n": n, "a": a, "t": t, "eps_single": eps,
            "lambda_annealed": float(-np.log2(eps)), "trials": trials, "rows": rows,
        }
        dump()
    # fit slope of (lambda_annealed - sec_bits) vs log2B in the unsaturated regime.
    lam0 = -np.log2(eps)
    xs, ys = [], []
    for r in rows:
        loss = lam0 - r["sec_bits_mc"]
        if 0.5 < loss < lam0 - 0.5:  # unsaturated band
            xs.append(r["log2B"])
            ys.append(loss)
    if len(xs) >= 2:
        slope = float(np.polyfit(xs, ys, 1)[0])
        RESULTS["exp1_barrier"]["barrier_slope_bits_per_log2B"] = slope
    dump()
    return RESULTS["exp1_barrier"]


# ---------------------------------------------------------------------------
# EXP 2: glass diagnostic. Does per-word soundness SELF-AVERAGE across the
# far-word ensemble? (the Q1 quench: prover chooses the disorder).
#
# We fold error vectors over a small prime field and track the surviving relative
# agreement across the decimation tower. Under one step mu_m -> mu_{m/2}, position i
# folds with its antipode i+m/2. We use the fold f_e = (f_lo+f_hi)/2 acting on the
# ERROR e = committed - codeword; an error coordinate "survives" (stays nonzero) at
# the folded position unless it cancels.
#
#  - GENERIC ensemble (the gas): random error support -> surviving support shrinks
#    fold-over-fold (generic cancellation), and concentrates -> should SELF-AVERAGE.
#  - CONDENSATE ensemble: error supported on a subgroup mu_s < mu_n (antipodal-
#    symmetric coset unions). stark_playbook C.12 [THM]: folds to mu_{s/2} with
#    EXACTLY preserved relative weight -> fold-invariant, heavy-tailed survival
#    -> should FAIL self-averaging (a glass channel the grinder can ride).
#
# Per-word soundness proxy: lambda_w = t * log2(1 / a_final(w)), where a_final is the
# relative agreement of the word with the code at the BOTTOM layer (what the query
# phase ultimately tests). Self-averaging statistic R = Var(A)/E[A]^2 over the
# ensemble, A = a_final (relative surviving agreement). R -> 0 : fluid. R = Theta(1):
# glass. We report R for both ensembles at matched error weight.
# ---------------------------------------------------------------------------
def fold_survivors(support, n):
    """Fold an error-support set down the tower over the rationals-as-Z/p is not needed:
    a coordinate at folded pos j (in mu_{m/2}) survives iff EXACTLY ONE of {lo, hi}
    is in the support (the generic no-cancellation case); if BOTH are in support they
    may cancel. We take the honest antipodal rule: survive iff |{lo,hi} cap support|
    is odd for the generic model (random signs cancel w.p. 1/2 when both present, so
    we model 'both present' as surviving w.p. 1/2). Returns list of relative weights
    per layer.
    """
    m = n
    cur = set(support)
    rels = [len(cur) / m]
    rng = np.random.default_rng(hash(frozenset(support)) & 0xFFFFFFFF)
    while m > 2:
        half = m // 2
        nxt = set()
        for j in range(half):
            lo, hi = j, j + half
            a_in = lo in cur
            b_in = hi in cur
            if a_in ^ b_in:
                nxt.add(j)  # exactly one -> survives
            elif a_in and b_in:
                if rng.random() < 0.5:  # both -> random cancellation
                    nxt.add(j)
        cur = nxt
        m = half
        rels.append(len(cur) / m if m else 0.0)
    return rels


def subgroup_support(n, s, rng):
    """Support = a union of cosets of the order-s subgroup mu_s < mu_n (antipodal,
    condensate-like). Pick which cosets are 'full' to hit a target weight ~ s.
    mu_s = {i : i mod (n//s) == 0}? Concretely the subgroup of index n/s is
    {0, n/s, 2n/s, ...}; its cosets are translates. Fill one full coset -> weight s."""
    step = n // s
    shift = int(rng.integers(0, step))
    return set((shift + k * step) % n for k in range(s))


def exp2_selfaverage(n=256, weight=16, samples=300, t=8, seed=7):
    rng = np.random.default_rng(seed)
    # subgroup order s = weight (one full mu_s coset), so condensate weight == generic weight.
    s = weight
    while n % s != 0:
        s //= 2
    gen_finals, con_finals = [], []
    gen_lam, con_lam = [], []
    for _ in range(samples):
        # generic: random support of the matched weight
        gsup = set(rng.choice(n, size=weight, replace=False).tolist())
        grel = fold_survivors(gsup, n)
        ga = max(grel[-1], 1e-9)
        gen_finals.append(ga)
        gen_lam.append(t * np.log2(1.0 / max(1 - ga, 1e-9)) if ga < 1 else 0.0)
        # condensate: one full subgroup coset (antipodal / fold-invariant)
        csup = subgroup_support(n, s, rng)
        crel = fold_survivors(csup, n)
        ca = max(crel[-1], 1e-9)
        con_finals.append(ca)
        con_lam.append(t * np.log2(1.0 / max(1 - ca, 1e-9)) if ca < 1 else 0.0)

    def stats(x):
        x = np.asarray(x, float)
        e = float(x.mean())
        v = float(x.var())
        return {
            "E": e,
            "Var": v,
            "R_selfavg": (v / e**2) if e > 0 else None,
            "max": float(x.max()),
            "max_over_mean": (float(x.max()) / e) if e > 0 else None,
            "p95": float(np.percentile(x, 95)),
        }

    RESULTS["exp2_selfaverage"] = {
        "n": n, "weight": weight, "subgroup_order_s": s, "samples": samples, "t": t,
        "generic_final_agreement": stats(gen_finals),
        "condensate_final_agreement": stats(con_finals),
        "note": "R_selfavg = Var/E^2 of surviving relative agreement across the far-word "
                "ensemble. Small R = fluid (worst word ~ typical). Theta(1) R or large "
                "max_over_mean = glass (a worst-case word the grinder can commit to).",
    }
    dump()
    return RESULTS["exp2_selfaverage"]


def exp2b_nsweep(ns=(64, 128, 256, 512, 1024), density=16, samples=400, t=8, seed=11):
    """The real self-averaging test: does R = Var/E^2 SHRINK with n for the generic
    ensemble (fluid) while staying Theta(1) for the condensate ensemble (glass)?
    Weight scaled with n (weight = n/density) so density is fixed across the sweep."""
    sweep = []
    for n in ns:
        weight = max(4, n // density)
        e = exp2_selfaverage(n=n, weight=weight, samples=samples, t=t, seed=seed + n)
        sweep.append(
            {
                "n": n,
                "weight": weight,
                "generic_R": e["generic_final_agreement"]["R_selfavg"],
                "condensate_R": e["condensate_final_agreement"]["R_selfavg"],
                "generic_max_over_mean": e["generic_final_agreement"]["max_over_mean"],
                "condensate_max_over_mean": e["condensate_final_agreement"]["max_over_mean"],
            }
        )
        RESULTS["exp2b_nsweep"] = {"density": density, "samples": samples, "rows": sweep}
        dump()
    return RESULTS["exp2b_nsweep"]


if __name__ == "__main__":
    t0 = time.time()
    print("EXP 1: energy-barrier scaling of query-grinding (real hash oracle) ...")
    e1 = exp1_barrier()
    print(f"  lambda_annealed = {e1['lambda_annealed']:.2f} bits, "
          f"barrier slope = {e1.get('barrier_slope_bits_per_log2B')}")
    print("EXP 2: self-averaging of per-word soundness (generic vs condensate) ...")
    e2 = exp2_selfaverage()
    print(f"  generic  R = {e2['generic_final_agreement']['R_selfavg']}, "
          f"max/mean = {e2['generic_final_agreement']['max_over_mean']}")
    print(f"  condens. R = {e2['condensate_final_agreement']['R_selfavg']}, "
          f"max/mean = {e2['condensate_final_agreement']['max_over_mean']}")
    print("EXP 2b: self-averaging TREND in n (fluid shrinks, glass stays Theta(1)) ...")
    e2b = exp2b_nsweep()
    for r in e2b["rows"]:
        print(f"  n={r['n']:5d}  generic R={r['generic_R']:.3f}  "
              f"condensate R={r['condensate_R']:.3f}")
    RESULTS["meta"]["elapsed_sec"] = round(time.time() - t0, 1)
    dump()
    print(f"done in {RESULTS['meta']['elapsed_sec']}s -> {OUT}")
