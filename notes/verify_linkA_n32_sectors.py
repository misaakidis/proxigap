"""Link A T-C continuation: dissect n=32 fiber lists into sectors.

Goal [M1]: explain fiber max ≫ Even-slot at (32,5,1) by counting
Even / Mixed-like / Quarter-like / Other, then blind-predict at a fresh p.

PREDICTIONS (written before measurements below):
  P1. Even sector size ≈ C(16,3) − corrections = O(560), not the bulk of Λ.
  P2. Non-even sectors dominate: Λ_max / Even ≳ 10 at p=97 (from prior run).
  P3. Sector formula Λ = E + N_even_complement holds with E = #{even c in L}.
  P4. Blind: at p=193 (v2=6, ≡1 mod 32), fiber max at (32,5,1) lies in
      [7000, 8500] (same ballpark as p=97's 7488..7732; gas small vs condensate).
      Fail if max < 5000 or max > 12000 on NW=3.

Word class: r = f ∘ x^8 on μ_32 (same as verify_linkA_recursion.py).
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations
from math import comb
import time

import numpy as np
import sympy as sp

from verify_linkA_recursion import build_domain_n, fiber_words, lam_set_n, v2


def eval_poly(c, x, p):
    v = 0
    for cf in reversed(c):
        v = (v * x + cf) % p
    return v


def is_even_codeword(c) -> bool:
    """deg < 5: even iff odd coefficients vanish."""
    return all((c[k] if k < len(c) else 0) == 0 for k in (1, 3))


def fiber_partition(D, p, t=8):
    """Partition μ_n into fibers of x^t → μ_{n/gcd(t,n)}."""
    fibers: dict[int, list[int]] = {}
    for idx, x in enumerate(D):
        fibers.setdefault(pow(x, t, p), []).append(idx)
    return fibers


def agreement_profile(c, r, D, p, fibers):
    """Per-fiber agreement counts (sorted tuple) and antipodal/quarter tags."""
    Z = []
    tags = []
    for v, idxs in fibers.items():
        A = [j for j in idxs if eval_poly(c, D[j], p) == int(r[j])]
        Z.append(len(A))
        # pair type among agreed points (if exactly 2)
        if len(A) == 2:
            x, y = D[A[0]], D[A[1]]
            if (x + y) % p == 0:
                tags.append("A")
            else:
                tags.append("Q")
        elif len(A) == 0:
            tags.append("0")
        else:
            tags.append(f"Z{len(A)}")
    return tuple(sorted(Z)), tuple(sorted(tags)), sum(Z)


def dissect(p, n, m, g, nw, seed=7):
    D = build_domain_n(p, n)
    fibers = fiber_partition(D, p, t=n // 4)
    rows = []
    t0 = time.time()
    for r in fiber_words(p, D, n, nw, seed, t=n // 4):
        L = lam_set_n(r, D, p, m, g, n)
        E = sum(1 for c in L if is_even_codeword(c))
        profiles = Counter()
        tag_hist = Counter()
        for c in L:
            if is_even_codeword(c):
                continue
            Zs, tags, _ = agreement_profile(c, r, D, p, fibers)
            profiles[Zs] += 1
            tag_hist[tags] += 1
        rows.append({
            "lam": len(L),
            "even": E,
            "non_even": len(L) - E,
            "profiles": profiles,
            "tags": tag_hist,
        })
    return {
        "rows": rows,
        "sec": time.time() - t0,
        "n_fibers": len(fibers),
        "fiber_sizes": sorted(len(v) for v in fibers.values()),
    }


def main():
    print("=== T-C n=32 sector dissection ===\n", flush=True)
    print("PREDICTIONS:", flush=True)
    print("  P1 Even = O(560); P2 non-even dominate; P3 Λ=E+rest;", flush=True)
    print("  P4 blind p=193 max in [7000,8500] on NW=3.\n", flush=True)

    slot = comb(16, 3)
    print(f"[DERIV] even-slot C(16,3)={slot}\n", flush=True)

    # --- Discovery at p=97 ---
    p = 97
    assert (p - 1) % 32 == 0 and v2(p - 1) >= 5
    print(f"--- Discovery p={p}, (32,5,1), NW=4 ---", flush=True)
    st = dissect(p, 32, 5, 1, nw=4, seed=7)
    print(f"  fibers: {st['n_fibers']} of sizes {st['fiber_sizes']} ({st['sec']:.0f}s)",
          flush=True)
    for i, row in enumerate(st["rows"]):
        print(f"  word{i}: Λ={row['lam']} Even={row['even']} "
              f"nonE={row['non_even']} top_Z={row['profiles'].most_common(5)}",
              flush=True)
        print(f"         top_tags={row['tags'].most_common(5)}", flush=True)
        assert row["lam"] == row["even"] + row["non_even"]
        assert row["even"] <= slot + 50  # allow mild excess over slot
        assert row["non_even"] > row["even"]  # P2

    evens = [r["even"] for r in st["rows"]]
    nons = [r["non_even"] for r in st["rows"]]
    lams = [r["lam"] for r in st["rows"]]
    print(f"  [FACT-C] Even range {min(evens)}..{max(evens)} "
          f"(slot={slot}); nonE {min(nons)}..{max(nons)}; "
          f"Λ {min(lams)}..{max(lams)}", flush=True)
    print(f"  [FACT-C] mean nonE/Λ = {np.mean(nons)/np.mean(lams):.3f}", flush=True)

    # Aggregate profile law
    all_prof = Counter()
    for r in st["rows"]:
        all_prof.update(r["profiles"])
    print(f"  [FACT-C] aggregate non-even Z-profiles: {all_prof.most_common(8)}",
          flush=True)

    # Candidate Cond: max ≈ max(Even) + max(nonE) observed (not a proof)
    cand_cap = max(lams)
    print(f"\n[DERIV] empirical Cond_cap(32,5,6) observed = {cand_cap} "
          f"= Even({max(evens)})+nonE({cand_cap - max(evens)}?) "
          f"per-word sums {[r['even']+r['non_even'] for r in st['rows']]}",
          flush=True)

    # --- Blind predict-then-run at p=193 ---
    p2 = 193
    assert (p2 - 1) % 32 == 0
    print(f"\n--- BLIND p={p2} (v2={v2(p2-1)}): predict max ∈ [7000,8500], NW=3 ---",
          flush=True)
    print("  PREDICTION recorded. Running...", flush=True)
    st2 = dissect(p2, 32, 5, 1, nw=3, seed=7)
    lams2 = [r["lam"] for r in st2["rows"]]
    ev2 = [r["even"] for r in st2["rows"]]
    ne2 = [r["non_even"] for r in st2["rows"]]
    mx = max(lams2)
    print(f"  [FACT-C] p={p2}: Λ={lams2} max={mx} Even={ev2} nonE={ne2} "
          f"({st2['sec']:.0f}s)", flush=True)
    for i, row in enumerate(st2["rows"]):
        print(f"  word{i}: top_Z={row['profiles'].most_common(4)}", flush=True)

    if 7000 <= mx <= 8500:
        print(f"  P4 PASS: max={mx} in [7000,8500]", flush=True)
        p4 = "PASS"
    else:
        print(f"  P4 FAIL: max={mx} outside [7000,8500] — HEADLINE", flush=True)
        p4 = "FAIL"

    print("\n=== VERDICT ===", flush=True)
    print(f"  Even ≪ Λ confirmed; non-even fraction "
          f"~{np.mean(nons)/np.mean(lams):.0%} at p=97.", flush=True)
    print(f"  Blind p=193: {p4} (max={mx}).", flush=True)
    print("  Next: closed-form count of dominant Z-profiles at n=32 "
          "(generalize T-A pair LA from 4-pt to 8-pt fibers).", flush=True)
    return 0 if p4 == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
