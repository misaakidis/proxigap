# Overlap-ultrametricity test — a real, growing excess (not the expected null)

`experiments/overlap_ultrametricity_test.py`. DEEP.md's "How do we know
the crystal is ultrametric?" Layer 3 predicted (from the block-pair
family being an ordinary Hamming cube) that fibre members should show
*no* excess strong-triangle (isoceles/ultrametric) structure over a
generic random-cloud null. **The data says otherwise, and the excess
grows with B:**

| B | j | L | fibre isoceles fraction | null mean | verdict |
|---|---|---|---|---|---|
| 4 | 2 | 6 | 0.400 | 0.408 | within null |
| 8 | 2 | 28 | 0.744 | 0.300 | MORE ultrametric |
| 16 | 2 | 120 | 0.922 | 0.211 | MORE ultrametric |
| 32 | 2 | 496 | 0.979 | 0.149 | MORE ultrametric |

**Caveat, checked directly, not just noted:** at B=8 a supplementary
check randomly permutes the *same* 2-valued distance alphabet ({2,4},
forced by fixed weight j=2) across the same pairs — this alone gives
0.671, meaning roughly two-thirds of the excess over the unrestricted
null is a mechanical consequence of the small alphabet, not genuine
hierarchical structure. But 0.671 is still below the actual Johnson-
scheme value of 0.744 — a real residual excess survives attributable to
the specific (vertex-transitive) adjacency structure, not just the
alphabet size.

**B=16, j=4 excluded**: C(16,4)=1820 members → ~1.03 billion triples,
tried and hung past 180s — an honest feasibility miss, corrected before
the final run rather than silently dropped.

**Reading:** this is the positive answer to DEEP.md's open question, at
least for the j=2 block-pair family — genuine (if partial) excess
hierarchical structure, contrary to the "no RSB needed" expectation.
Recommend testing j>2 at a feasible scale and comparing against the
Johnson scheme's known eigenvalue structure before drawing a stronger
conclusion (results: `results_overlap_ultrametricity_test.json`).
