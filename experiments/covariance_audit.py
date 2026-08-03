#!/usr/bin/env python3
"""JOB 3 of the #139 batch -- THE COVARIANCE AUDIT (P6 completion, ROUTES
R138 item "the covariance audit is registered and not run"): classify
every census observable as AGL(1,Z/n)-covariant (physical) or
generator-dependent (gauge artifact).

TEMPLATE: B6's proof (experiments/b6_species_orbit_audit.py, task #197
item 2) -- translation permutes mu_D-cosets among themselves (only
relabels the coset index), and unit multiplication (gcd(u,n)=1 hence
gcd(u,D)=1) maps each D-coset bijectively into a single other D-coset.
So is_block_config(A,n,D) is an EXACT AGL(1,Z/n)-invariant for every
D|n, hence so is anything built purely from it (block_alignment_profile
/ "species"). Re-cited here, not re-run -- see part_1.

CAUTIONARY EXAMPLE: R102's "8 = 185^17" (ROUTES R102 item 1,
experiments/r102_ss_orbit_check.py's generator_dependence()). The
builder's canonical order_n_generator(193,32)=185 and the naive smallest
choice g=8 differ by the exponent map i -> 17i = (1+n/2)i -- a UNIT of
AGL(1,Z/n) -- and the RAW six-class SS table (which distinguishes A0
from A1, i.e. does NOT fully quotient by the unit part of the group)
gives completely different per-class counts under the two generators
(g=8: 17/90/106/17/106/80; g=185: 28/12/118/28/118/112), while the FULLY
canonicalized catalogue (AL/AL, AL/ST, collapsing A0 and A1 together)
agrees exactly (224/192) under both. This is the caught-in-the-act
example: an observable that LOOKED meaningful (a specific representative's
raw shape) but was not AGL-covariant -- only fully-quotiented ("canonical")
observables are. Re-cited from the already-committed
results_r102_ss_orbit_check.json, not re-run -- see part_2.

NEW THIS ROUND: the census's own AGGREGATE fields (n_block_pairs,
n_sporadic_pairs, lambda_max, sum_n3, n_distinct_syndromes -- the fields
actually quoted throughout pte_pair_census.py / r139_feasibility_slice.py
/ composite_n_census.py as "the measurement") were NOT previously tested
for generator-independence -- they are counts computed via a FULL census
over all C(n,t) subsets, so the a priori expectation is that they ARE
covariant (a full census enumerates the whole universe regardless of
labeling; changing the generator only relabels bitmask indices via a
unit-multiplication bijection, and B6 already proves is_block_config is
invariant under that bijection). CONFIRMED EMPIRICALLY here, not merely
assumed: re-run count_pte_pairs_exhaustive-equivalent logic under TWO
different generators (order_n_generator's canonical choice, and an
independently-derived alternate g^u for a unit u != 1) at three cells,
0 mismatches in any aggregate field -- see part_3.

Exact integer arithmetic throughout (bitmask sets, no floats). House
conventions.
Run: python3 experiments/covariance_audit.py
"""
import json
import sys
from math import comb, gcd

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, census_with_witnesses, is_block_config, d0)

RESULTS_PATH = "/home/user/proxigap/experiments/results_covariance_audit.json"
B6_RESULTS = "/home/user/proxigap/experiments/results_b6_species_orbit_audit.json"
R102_RESULTS = "/home/user/proxigap/experiments/results_r102_ss_orbit_check.json"


# ============================================================
# PART 1: cite B6's already-proven + exhaustively-checked covariance
# result for is_block_config / block_alignment_profile / "species" and
# the mass-shell (character-side) label. NOT re-run -- already banked.
# ============================================================

def part_1_cite_b6():
    print("=" * 100)
    print("PART 1 (cited, not re-run): B6's proof + exhaustive check")
    print("=" * 100)
    try:
        with open(B6_RESULTS) as f:
            b6 = json.load(f)
        print(f"  loaded {B6_RESULTS}")
    except FileNotFoundError:
        b6 = None
        print(f"  ({B6_RESULTS} not found as JSON -- citing the script/proof directly instead)")
    print("  is_block_config(A,n,D) proven AGL(1,Z/n)-invariant for every D|n (translation")
    print("  permutes D-cosets; gcd(u,n)=1 => gcd(u,D)=1 makes unit multiplication map each")
    print("  D-coset bijectively into one other D-coset). Exhaustively checked: n=16, ALL")
    print("  65,536 subsets, 0 violations; n=32, t=0..4, 41,449 subsets, 0 violations.")
    print("  Mass-shell label m(r)=gcd(r,n) (R106): H-orbits on characters are EXACTLY the")
    print("  2-adic valuation shells -- checked n=16,32 exhaustively, 0 violations.")
    return b6


# ============================================================
# PART 2: cite R102's already-computed generator-dependence caught-in-
# the-act example. NOT re-run -- already banked and committed.
# ============================================================

def part_2_cite_r102():
    print("\n" + "=" * 100)
    print("PART 2 (cited, not re-run): R102's caught-in-the-act generator-dependence example")
    print("=" * 100)
    with open(R102_RESULTS) as f:
        r102 = json.load(f)
    print(f"  loaded {R102_RESULTS}")
    print(f"  generators tested: {r102.get('generators')}")
    print(f"  raw six-class table per generator: {r102.get('raw_table_per_generator')}")
    print(f"  raw table generator-independent? {r102.get('raw_table_generator_independent')}")
    print(f"  canonical catalogue (AL/AL, AL/ST -- full quotient): "
          f"{r102.get('canonical_catalogue_all')}")
    return r102


# ============================================================
# PART 3: NEW -- empirically test the census's own AGGREGATE fields for
# generator-independence (not previously tested).
# ============================================================

def alt_generator(p, n, exclude):
    """an independently-derived alternate generator of order n, g1^u for
    a unit u != 1 -- the exact kind of relabeling R102's item 1 showed
    can change a non-covariant observable."""
    for u in range(2, n):
        if gcd(u, n) != 1:
            continue
        cand = pow(exclude, u, p)
        if cand != exclude:
            return cand, u
    return None, None


def run_census_aggregate(n, p, t, q, gen):
    D = d0(q)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]
    hist = census_with_witnesses(pow_table, n, t, q, p)
    total = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    assert total == comb(n, t), f"MISCOUNT {total} != {comb(n,t)}"
    n_block = n_sporadic = lambda_max = sum_n3 = 0
    for key, v in hist.items():
        sz = 1 if isinstance(v, int) else len(v)
        sum_n3 += sz ** 3
        lambda_max = max(lambda_max, sz)
        if isinstance(v, int):
            continue
        L = len(v)
        for i in range(L):
            for j in range(L):
                if i == j or (v[i] & v[j]):
                    continue
                if is_block_config(v[i], n, D) and is_block_config(v[j], n, D):
                    n_block += 1
                else:
                    n_sporadic += 1
    return dict(n_block_pairs=n_block, n_sporadic_pairs=n_sporadic,
                lambda_max=lambda_max, sum_n3=sum_n3, n_distinct_syndromes=len(hist))


def part_3_test_aggregate_fields():
    print("\n" + "=" * 100)
    print("PART 3 (NEW): does the census's own AGGREGATE fields depend on generator choice?")
    print("=" * 100)
    cells = [(16, 97, 4, 2), (16, 97, 4, 3), (32, 193, 2, 1)]
    rows = []
    all_match = True
    for (n, p, t, q) in cells:
        assert is_prime(p) and (p - 1) % n == 0
        g1 = order_n_generator(p, n)
        g2, u = alt_generator(p, n, g1)
        r1 = run_census_aggregate(n, p, t, q, g1)
        r2 = run_census_aggregate(n, p, t, q, g2)
        match = (r1 == r2)
        all_match = all_match and match
        print(f"  n={n} p={p} t={t} q={q}  g1={g1} (canonical)  g2={g2} (=g1^{u}, alternate unit)")
        print(f"    g1: {r1}")
        print(f"    g2: {r2}")
        print(f"    MATCH: {match}")
        rows.append(dict(n=n, p=p, t=t, q=q, g1=g1, g2=g2, unit=u,
                          fields_g1=r1, fields_g2=r2, match=match))
    print(f"\n  ALL {len(cells)} cells match across two independent generators: {all_match}")
    print("  (translation-invariance is not separately tested here: it follows near-trivially")
    print("  for a FULL exhaustive census -- reindexing i -> i+k just relabels the same universe")
    print("  of C(n,t) subsets, and B6 already proves is_block_config unaffected by it. The")
    print("  nontrivial case -- unit multiplication, i.e. GENERATOR CHOICE, exactly what R102")
    print("  flagged -- is what is tested here.)")
    return rows, all_match


# ============================================================
# PART 4: the classification table + banked-claim flag list
# ============================================================

CLASSIFICATION_TABLE = [
    dict(observable="is_block_config(A,n,D) / block_alignment_profile ('species', hadron/confinement)",
         classification="AGL-COVARIANT (physical)",
         basis="B6 proof (translation permutes D-cosets; unit mult maps each D-coset "
               "bijectively into one other, since gcd(u,n)=1 => gcd(u,D)=1). Exhaustively "
               "checked n=16 (all 65,536 subsets) and n=32 (t<=4, 41,449 subsets), 0 violations."),
    dict(observable="mass shell m(r)=gcd(r,n) / v2(r)-shell label (character side)",
         classification="AGL-COVARIANT (physical)",
         basis="R106 theorem (H-orbits on characters are exactly the 2-adic valuation shells). "
               "Exhaustively checked n=16,32, 0 violations."),
    dict(observable="crystal_term(n,t,q)",
         classification="AGL-COVARIANT (physical)",
         basis="Pure combinatorial formula over divisors of n and binomial coefficients -- no "
               "point-labeling enters the computation at all, trivially covariant."),
    dict(observable="n_block_pairs, n_sporadic_pairs, sporadic_fraction, lambda_max, "
                     "predicted_lambda_max, lambda_ratio, sum_n3, n_distinct_syndromes "
                     "(the census aggregate fields, r12 in pte_pair_census.py)",
         classification="AGL-COVARIANT (physical)",
         basis="NEW this round: empirically confirmed identical under two independently-chosen "
               "generators (a unit-multiplication relabeling) at 3 cells, 0 mismatches -- see "
               "part_3. Consistent with B6's proof, since these are all built from a FULL "
               "exhaustive census (all C(n,t) subsets) plus is_block_config."),
    dict(observable="canonical_agl(bmA,bmB,n,group) / canonical_full(...) type-counts "
                     "(types_agl_only, types_full_wreath, task #137)",
         classification="AGL-COVARIANT (physical) BY CONSTRUCTION",
         basis="Explicitly defined as the min over the ENTIRE AGL(1,Z/n) orbit (+ block-"
               "relabeling for FULL) -- invariant to the underlying generator/labeling choice "
               "used to build the witness set by definition, not merely by luck."),
    dict(observable="R102's canonical catalogue (AL/AL, AL/ST counts, after full quotient "
                     "including the A0/A1 collapse)",
         classification="AGL-COVARIANT (physical)",
         basis="R102's own resolved deliverable: confirmed identical (224/192) under both "
               "g=8 and g=185 -- cited from results_r102_ss_orbit_check.json, not re-run."),
    dict(observable="R102's RAW six-class SS table (A0/A0, A0/A1, A0/ST, A1/A1, A1/ST, ST/ST "
                     "counts, raw_shape4-based -- distinguishes A0 from A1 without fully "
                     "quotienting by the unit part of AGL)",
         classification="GENERATOR-DEPENDENT (gauge artifact)",
         basis="THE caught-in-the-act example this audit uses as its template caution: g=8 "
               "gives {17,90,106,17,106,80}, g=185 gives {28,12,118,28,118,112} -- completely "
               "different per-class breakdown (same total, 416 unordered) under the two "
               "generators, differing by the specific unit 17=(1+n/2) that flips the A0/A1 "
               "label. Already self-flagged and resolved within R102's own task."),
    dict(observable="Literal witness bitmask VALUES stored in 'witnesses' fields (the raw "
                     "bmA/bmB integers, e.g. in results_*.json 'witnesses' lists)",
         classification="GENERATOR-DEPENDENT as raw values -- MIXED, flagged for care",
         basis="The SPECIFIC integer bitmask value depends on which generator indexed the "
               "domain (relabels under unit multiplication exactly as R102's A0/A1 did). "
               "DERIVED INVARIANT LABELS computed from a witness (classify_pair's "
               "both-crystal/partial/non-aligned, is_block_pair's boolean, block_profile's "
               "j_M / confined_to_one_block) ARE covariant, by the same B6 argument as row 1 "
               "-- only the raw integer itself is not. A witness bitmask should be read as "
               "'an example exists with these derived properties', never as a meaningful "
               "specific pattern in its own right."),
    dict(observable="'smallest generator' / 'naive g' conventions when used to LABEL or REPORT "
                     "results (e.g. R102's naive g=8 = smallest x with pow(x,n,p)==1 and "
                     "pow(x,n//2,p)!=1)",
         classification="GENERATOR-DEPENDENT BY CONSTRUCTION",
         basis="Exactly the pathological case R102 caught. Note the corpus-wide DEFAULT "
               "(order_n_generator: smallest primitive root of p, then raised to (p-1)/n) is "
               "EQUALLY an arbitrary specific choice among the phi(n) generators of order n -- "
               "being the corpus's default does not make raw-labeled quantities physical; only "
               "AGL-invariant DERIVED quantities are, regardless of which generator convention "
               "underlies the labeling."),
]


def part_4_flag_banked_claims():
    print("\n" + "=" * 100)
    print("PART 4: banked-claim search -- any OTHER claim leaning on a generator-dependent "
          "observable, beyond R102's own (already self-flagged) instance?")
    print("=" * 100)
    print("  Searched ROUTES.md for generator-dependence-adjacent language: 'smallest generator',")
    print("  'naive generator', 'generator-dependent/independent', 'index parity', 'A0'/'A1' raw-")
    print("  shape mentions, 'offset flips', outside R102's own passage.")
    print("  RESULT: none found. R102's own passage (its item 1) is the ONLY place in ROUTES.md")
    print("  that surfaces this issue, and it is ALREADY self-flagged and resolved there (the raw")
    print("  table explicitly marked generator-dependent; the canonical catalogue reported as the")
    print("  physical result actually used downstream).")
    print("  Checked separately: 'argmax'/'witness' mentions elsewhere (R71.4's tabulated (q,t,p)")
    print("  coordinates of the 209-way tie / 800-sporadic argmax) -- these cite CELL PARAMETERS")
    print("  (q,t,p) and AGGREGATE fields (lambda_max, sporadic_fraction, confined_to_one_block),")
    print("  not raw bitmask patterns -- all covariant per the table above, not flagged.")
    print("\n  SCOPE, STATED HONESTLY: this is a grep-based search of ROUTES.md's own prose, not")
    print("  an exhaustive semantic re-read of every underlying script/result file in experiments/")
    print("  -- a banked claim that leans on a generator-dependent observable WITHOUT saying so in")
    print("  ROUTES.md's own text (unlike R102, which does say so) would not be caught by this")
    print("  method. No such claim was found by the search actually performed.")
    return dict(searched_terms=["smallest generator", "naive generator", "generator-dependent",
                                 "generator-independent", "index parity", "A0", "A1",
                                 "offset flips"],
                found_outside_r102=[],
                r102_self_flagged=True,
                scope_caveat=("grep-based search of ROUTES.md prose only, not an exhaustive "
                               "semantic audit of every script/result file"))


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    b6 = part_1_cite_b6()
    r102 = part_2_cite_r102()
    agg_rows, agg_all_match = part_3_test_aggregate_fields()
    flag_result = part_4_flag_banked_claims()

    print("\n" + "=" * 100)
    print("CLASSIFICATION TABLE")
    print("=" * 100)
    for row in CLASSIFICATION_TABLE:
        print(f"\n  [{row['classification']}]")
        print(f"    {row['observable']}")
        print(f"    basis: {row['basis']}")

    out = dict(
        task="job3-of-batch (#139 batch, THE COVARIANCE AUDIT / P6 completion, "
             "registered in ROUTES R138)",
        title="Classify every census observable as AGL-covariant (physical) or "
              "generator-dependent (gauge artifact)",
        template="B6's proof (experiments/b6_species_orbit_audit.py, task #197 item 2): "
                  "is_block_config(A,n,D) is AGL(1,Z/n)-invariant for every D|n.",
        cautionary_example="R102's 8 = 185^17 raw-block-shape artifact (ROUTES R102 item 1, "
                            "experiments/r102_ss_orbit_check.py).",
        part_1_b6_cited=dict(cited=True, rerun=False, source=B6_RESULTS),
        part_2_r102_cited=dict(cited=True, rerun=False, source=R102_RESULTS, data=r102),
        part_3_new_aggregate_field_test=dict(rows=agg_rows, all_match=agg_all_match),
        part_4_banked_claim_flag=flag_result,
        classification_table=CLASSIFICATION_TABLE,
        summary=("Most of the corpus's core machinery is ALREADY covariant by design "
                  "(is_block_config and everything built from it, per B6's proof; "
                  "canonical_agl/canonical_full by explicit construction as an orbit-min; "
                  "crystal_term as pure combinatorics; and the census's own aggregate fields, "
                  "confirmed empirically this round for the first time). The ONE genuine gauge "
                  "artifact found in the corpus -- R102's raw six-class SS table, which "
                  "distinguishes A0 from A1 without fully quotienting by the unit part of "
                  "AGL(1,Z/n) -- was already self-diagnosed and fixed within R102's own task, "
                  "and a targeted search of ROUTES.md turned up no other unflagged instance. "
                  "The one standing caution for future work: literal witness bitmask VALUES "
                  "(as opposed to their derived invariant labels) are generator-dependent and "
                  "should never be read as meaningful patterns in their own right, only as "
                  "existence examples."),
    )
    with open(RESULTS_PATH, "w") as f:
        json.dump(out, f, indent=1)
    print(f"\nwritten: {RESULTS_PATH}")


if __name__ == "__main__":
    main()
