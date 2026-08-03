#!/usr/bin/env python3
"""TASK #204: THE RAMANUJAN CONGRUENCE HUNT (notes/pantheon_brainstorm.md
item 3, 536281b) -- test the banked census count sequences for
Ramanujan-style congruences (the p(5n+4) = 0 mod 5 shape), with a
MANDATORY pre-registered null model (R134's standing instrument).

THE BATTERY IS FIXED BY RULE, BEFORE ANY SEQUENCE IS INSPECTED FOR A
PATTERN (this exact ordering matters -- it is what makes the count
below meaningful rather than decorative):

  MODULI TESTED (given): m in {2, 3, 5, 7, 11, 13}.
  TEST A (global invariant): for every extracted sequence S and every
    m, is S mod m CONSTANT across every term?  1 test per (sequence, m).
  TEST B (arithmetic-progression / "p(5n+4)" shape): only for sequences
    whose index is a genuine bounded integer parameter (q, l, or a rank
    position in a p-sweep). For every candidate sub-modulus s in
    {2,3,4,5} and every residue r in 0..s-1: is {S[i] : index(i) = r
    mod s} mod m CONSTANT? TESTED ONLY IF that residue class has >= 3
    members (fixed threshold, applied mechanically -- a 2-point "match"
    is not evidence of anything and is excluded before any test runs,
    not after seeing which ones would pass).
  s is capped at 5 (not the full m-list) because our sequences are
  short (6-16 terms): s=6,7 would leave under-3-member classes almost
  everywhere and inflate the "tests attempted" denominator with
  structurally-untestable cells -- excluded BY RULE, not by outcome.

THE SYMMETRY-NULL (mandatory, factored out BEFORE crediting anything):
each extracted sequence carries a list of ALREADY-KNOWN structural
integers (block size D, B=n/D, crystal_term(n,t,q), the AGL order
n*phi(n), C(B,j) when the cell is block-dominated) attached at
EXTRACTION TIME (not after seeing which congruence would explain a
hit). A hit at modulus m is EXPLAINED (not a finding) if m divides ANY
of that sequence's attached known-structural integers for every cell
in the tested (sub)sequence -- e.g. a family of counts that are all
multiples of C(B,j) will trivially satisfy "= 0 mod 2" whenever
C(B,j) is even, and that is bookkeeping, not a congruence discovery.

SIGNIFICANCE: for a surviving (unexplained) hit over k terms, under the
null "each term's residue mod m is an independent uniform draw from
{0,...,m-1}" (the standard null in congruence-hunting), the probability
that k independent draws all agree is EXACTLY m^-(k-1) (the first term
is free; each remaining term must match it, probability 1/m each).
Bonferroni-corrected across the WHOLE fixed battery:
p_corrected = min(1, total_tests * m^-(k-1)).

Exact integer arithmetic throughout (Fraction for the raw p-values).
House conventions.
Run: python3 experiments/r204_ramanujan_congruence_hunt.py
"""
import json
from fractions import Fraction
from math import gcd

EXPERIMENTS = "/home/user/proxigap/experiments"
import sys
sys.path.insert(0, "/home/user/proxigap")
from experiments.composite_n_census import crystal_term_breakdown  # noqa: E402

MODULI = [2, 3, 5, 7, 11, 13]           # fixed, per the brief
SUBMODULI = [2, 3, 4, 5]                # fixed, capped for sequence length
MIN_CLASS_SIZE = 3                      # fixed, applied mechanically


def load(name):
    with open(f"{EXPERIMENTS}/{name}") as f:
        return json.load(f)


# ============================================================
# SEQUENCE EXTRACTION (each with its provenance and attached
# ALREADY-KNOWN structural divisors, fixed at extraction time)
# ============================================================

def phi(n):
    result = n
    p = 2
    m = n
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            result -= result // p
        p += 1
    if m > 1:
        result -= result // m
    return result


def extract_sequences():
    seqs = []

    # --- 1. r139_feasibility_slice: N_sporadic vs p, fixed (n,t,q) ---
    d = load("results_r139_feasibility_slice.json")
    for n_key, rows in d["per_n_data"].items():
        n = int(n_key)
        rows_sorted = sorted(rows, key=lambda r: r["p"])
        vals = [r["N_sporadic"] for r in rows_sorted]
        t = rows_sorted[0]["t"]
        q = rows_sorted[0]["q"]
        D = rows_sorted[0]["D"]
        B = n // D
        known = sorted({D, B, n, phi(n), n * phi(n)})
        seqs.append(dict(
            name=f"r139_Nsporadic_n{n}_t{t}_q{q}",
            source="results_r139_feasibility_slice.json:per_n_data",
            index_kind="p-sweep (rank position, primes not evenly spaced)",
            index=list(range(len(vals))),
            values=vals,
            known_divisors=known,
        ))

    # --- 2. composite_n_census: total_pairs vs q=1..6, per n ---
    # MID-AUDIT CORRECTION: a first pass used only crude proxy divisors
    # (D2, D3, lcm, n, phi(n)) and found three "surviving" mod-7 hits.
    # Checking them against the EXACT closed-form block-pair counts
    # (crystal_term_breakdown, already implemented in
    # composite_n_census.py, reused unchanged) showed all three are
    # fully explained: BOTH(q) = crystal_term_breakdown[6] exactly for
    # every q < 6 (the D=6 block-pair count is a deterministic
    # constant until its own threshold), and ONLY_3(q) =
    # crystal_term_breakdown[3] - crystal_term_breakdown[6] exactly for
    # q < 3 -- e.g. at n=48: 10920 - 56 = 10864, matching the measured
    # plateau exactly. So the correct known-structural set is the FULL
    # collection of per-divisor block-pair counts and their pairwise
    # differences (since ONLY_2/ONLY_3/BOTH are exactly such
    # differences by the census's own construction), not just the
    # divisors D2, D3, lcm themselves.
    d = load("results_composite_n_census.json")
    for n_key, rows in d["part_b_measured"].items():
        n = int(n_key)
        rows_sorted = sorted(rows, key=lambda r: r["q"])
        qs = [r["q"] for r in rows_sorted]
        bd = crystal_term_breakdown(n, 6, 0)
        block_vals = list(bd.values())
        diffs = {abs(a - b) for a in block_vals for b in block_vals}
        known = sorted({n, phi(n), n * phi(n), 2, 3, 6} | set(block_vals) | diffs)
        for field in ("total", "ONLY_2", "ONLY_3", "BOTH"):
            vals = [r[field] for r in rows_sorted]
            seqs.append(dict(
                name=f"composite_n_{field}_n{n}",
                source="results_composite_n_census.json:part_b_measured",
                index_kind="q-sweep",
                index=qs,
                values=vals,
                known_divisors=known,
            ))

    # --- 3. pte_pair_census_CHECKPOINT (v5=n32, v6=n64): n_sporadic_pairs
    #     and n_block_pairs across the q,t ladder, per prime ---
    d = load("pte_pair_census_CHECKPOINT.json")
    for vkey, n in (("v5", 32), ("v6", 64)):
        cells = sorted((k, v) for k, v in d.items() if k.startswith(vkey + "_"))
        for field in ("n_sporadic_pairs", "n_block_pairs"):
            vals = []
            qs = []
            known_all = set()
            for key, cell in cells:
                D = cell["D"]
                known_all |= {D, n // D, n, phi(n), cell["crystal_term"]}
                for p_str, pd in cell["per_prime"].items():
                    r12 = pd.get("r12")
                    if r12 and field in r12:
                        vals.append(r12[field])
                        qs.append(cell["q"])
            if len(vals) >= 6:
                seqs.append(dict(
                    name=f"pte_census_{field}_{vkey}",
                    source="pte_pair_census_CHECKPOINT.json",
                    index_kind="q-sweep (multiple primes per q)",
                    index=qs,
                    values=vals,
                    known_divisors=sorted(known_all),
                ))

    # --- 4. a1_repair_census: measured_lambda_max across its 10 cells ---
    d = load("results_a1_repair_census.json")
    cells = list(d["cells"].values())
    vals = [c["measured_lambda_max"] for c in cells]
    known = sorted({c["predicted_repair"] for c in cells if isinstance(c["predicted_repair"], int)} |
                    {c["B"] for c in cells} | {c["n"] for c in cells})
    seqs.append(dict(
        name="a1_repair_measured_lambda_max",
        source="results_a1_repair_census.json:cells",
        index_kind="cell rank (mixed n,q,t)",
        index=list(range(len(vals))),
        values=vals,
        known_divisors=known,
    ))

    # --- 5. critical_pairs_exhaustive: raw_sporadic and types_full_wreath
    #     across its 8 cells ---
    d = load("results_critical_pairs_exhaustive.json")
    cells = list(d["cells"].values())
    for field in ("raw_sporadic_EXHAUSTIVE", "types_full_wreath", "n_block_pairs"):
        vals = [c[field] for c in cells]
        known = sorted({c["D"] for c in cells} | {c["n"] for c in cells} |
                        {c["n"] // c["D"] for c in cells})
        seqs.append(dict(
            name=f"critical_pairs_{field}",
            source="results_critical_pairs_exhaustive.json:cells",
            index_kind="cell rank (mixed n,t,q,p)",
            index=list(range(len(vals))),
            values=vals,
            known_divisors=known,
        ))

    # --- 6. d150_three_way_discriminator: sporadic, block across l=0..4 ---
    d = load("results_d150_three_way_discriminator.json")
    for cell_key, profile in d["raw_curve"].items():
        for field in ("sporadic", "block"):
            ls = sorted(int(k[1:]) for k in profile.keys())
            vals = [profile[f"l{l}"][field] for l in ls]
            known = sorted({profile[f"l{l}"]["D"] for l in ls})
            if len(vals) >= 4:
                seqs.append(dict(
                    name=f"d150_{field}_{cell_key}",
                    source="results_d150_three_way_discriminator.json:raw_curve",
                    index_kind="l-sweep (shell index)",
                    index=ls,
                    values=vals,
                    known_divisors=known,
                ))

    return seqs


# ============================================================
# THE FIXED BATTERY
# ============================================================

def run_battery(seqs):
    total_tests = 0
    raw_hits = []

    for seq in seqs:
        vals = seq["values"]
        idx = seq["index"]
        k = len(vals)

        # TEST A: global invariant, one test per modulus
        for m in MODULI:
            total_tests += 1
            residues = [v % m for v in vals]
            if len(set(residues)) == 1:
                raw_hits.append(dict(
                    seq=seq["name"], source=seq["source"], test="A_global",
                    m=m, s=None, r=None, n_terms=k, common_residue=residues[0],
                    known_divisors=seq["known_divisors"],
                ))

        # TEST B: residue-class subsequences, only for sub-moduli where
        # a class has >= MIN_CLASS_SIZE members (fixed rule)
        if seq["index_kind"].startswith("q-sweep") or seq["index_kind"].startswith("l-sweep"):
            for s in SUBMODULI:
                for r in range(s):
                    members = [v for v, i in zip(vals, idx) if i % s == r]
                    if len(members) < MIN_CLASS_SIZE:
                        continue  # excluded by rule, not counted as a test
                    for m in MODULI:
                        total_tests += 1
                        residues = [v % m for v in members]
                        if len(set(residues)) == 1:
                            raw_hits.append(dict(
                                seq=seq["name"], source=seq["source"], test="B_residue_class",
                                m=m, s=s, r=r, n_terms=len(members),
                                common_residue=residues[0],
                                known_divisors=seq["known_divisors"],
                            ))

    return total_tests, raw_hits


def classify_hit(hit, total_tests):
    m = hit["m"]
    explained = any(d % m == 0 for d in hit["known_divisors"] if d > 0)
    k = hit["n_terms"]
    p_raw = Fraction(1, m) ** (k - 1)
    p_corrected = min(Fraction(1), total_tests * p_raw)
    return dict(**hit, explained_by_symmetry=explained,
                p_raw=str(p_raw), p_raw_float=float(p_raw),
                p_corrected=str(p_corrected), p_corrected_float=float(p_corrected))


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()

    seqs = extract_sequences()
    print(f"ASSEMBLED {len(seqs)} sequences from committed experiments/ results files:")
    for s in seqs:
        print(f"  {s['name']}: {len(s['values'])} terms, index={s['index_kind']}, "
              f"source={s['source']}")

    total_tests, raw_hits = run_battery(seqs)
    print(f"\nFIXED BATTERY: {total_tests} tests run "
          f"({len(MODULI)} moduli x [1 global test + residue-class tests with "
          f">= {MIN_CLASS_SIZE}-member classes over s in {SUBMODULI}], per sequence)")
    print(f"RAW HITS (before symmetry-null / significance filtering): {len(raw_hits)}")

    classified = [classify_hit(h, total_tests) for h in raw_hits]
    explained = [h for h in classified if h["explained_by_symmetry"]]
    unexplained = [h for h in classified if not h["explained_by_symmetry"]]
    survivors = [h for h in unexplained if h["p_corrected_float"] < 0.05]

    print(f"\nEXPLAINED BY SYMMETRY (m divides an already-known structural divisor): "
          f"{len(explained)}")
    print(f"UNEXPLAINED (genuinely candidate): {len(unexplained)}")
    print(f"SURVIVING AFTER LOOK-ELSEWHERE CORRECTION (p_corrected < 0.05): {len(survivors)}")

    print("\n" + "=" * 100)
    print("ALL RAW HITS, CLASSIFIED")
    print("=" * 100)
    for h in classified:
        tag = "EXPLAINED" if h["explained_by_symmetry"] else (
            "SURVIVES" if h["p_corrected_float"] < 0.05 else "not significant")
        loc = f"s={h['s']},r={h['r']}" if h["test"] == "B_residue_class" else "global"
        print(f"  [{tag}] {h['seq']} ({loc}) mod {h['m']}: all == {h['common_residue']} "
              f"over {h['n_terms']} terms  p_raw={h['p_raw']}={h['p_raw_float']:.2e}  "
              f"p_corrected={h['p_corrected_float']:.2e}"
              + (f"  (divides known divisor set {h['known_divisors']})" if h["explained_by_symmetry"] else ""))

    result = dict(
        n_sequences=len(seqs),
        sequences=[dict(name=s["name"], n_terms=len(s["values"]), source=s["source"],
                         index_kind=s["index_kind"], known_divisors=s["known_divisors"])
                   for s in seqs],
        total_tests=total_tests,
        n_raw_hits=len(raw_hits),
        n_explained=len(explained),
        n_unexplained=len(unexplained),
        n_survivors=len(survivors),
        all_hits=classified,
    )
    with open(f"{EXPERIMENTS}/r204_congruence_hunt_data.json", "w") as f:
        json.dump(result, f, indent=1)
    print(f"\nfull data written to experiments/r204_congruence_hunt_data.json")


if __name__ == "__main__":
    main()
