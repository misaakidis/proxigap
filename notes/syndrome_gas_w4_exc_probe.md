# w=4 Exc condensation probe — forced pairs, not macroscopic BEC

*2026-07-24. Script: `experiments/syndrome_gas_w4_exc.py`. Follow-up to
`syndrome_gas_behavior_probe.md` (w=2 projection was inconclusive). C1 [OPEN].*

---

## Setup

- Design: n=32, m=8, **w=4** (the census weight of the classified Exc set).
- Object: `G(z) = #{m-subsets : (Σa,Σa²,Σa³,Σa⁴)≡z ∈ F_p^4}`.
- Method: encode syndromes as uint64, sort + run-length count (no `p^4` array).
- Compare classified Exc `{1217,1249,2113,2273,2657}` vs matched smooth Ctrl
  (`≡1 mod 32`, same p-band) and small denser references.

## Results

| class | p | N̄ | n_coll | coll_mass | note |
|---|---|---|---|---|---|
| EXC | 1217 | **2** | 32 | 64 | |
| EXC | 1249 | **2** | **608** | 1216 | known outlier |
| EXC | 2113 | **2** | 32 | 64 | |
| EXC | 2273 | **2** | 32 | 64 | |
| EXC | 2657 | **1** | 0 | 0 | off-pattern (matches remnant R4=0) |
| CTRL | 1153…2017 (6) | **1** | **0** | **0** | fully injective |
| SMALL | 97,193,353 | 3–4 | many | — | denser; collisions expected |

Summary: Exc mean N̄=1.80, Ctrl mean N̄=1.00; Exc has collisions, **Ctrl has zero**.

## Verdict

**Supported, with corrected wording:** at the census weight w=4, the classified Exc
set is exactly the primes where the full m-subset gas develops **forced pairs**
(`N̄≥2`, nonzero collision mass). Matched smooth controls remain **injective**
(`N̄=1`, no collisions). This matches the Target-C remnant framing
(`COMPLETION_PLAN_C1.md` §Target C): empty/nonempty collision dichotomy — not a
macroscopic Bose condensate.

**Honesty fences:**
1. `N̄=2` is a **pair**, not a macroscopic occupation. Keep “condensation” as analogy;
   the literal statement is **collision locus / forced pairs**.
2. 2657 is injective at this (n,m,w) — already flagged off-m=8 / R4=0; Exc list is
   not perfectly uniform at the gas level.
3. 1249’s 608 colliding syndromes is the known strength outlier — still `N̄=2`
   (many disjoint pairs, not one huge pile).
4. Site-mean λ is ~10⁻⁶–10⁻⁷ (ultra-sparse); `R=N̄/λ` is meaningless here. Compare
   raw `N̄` / collision counts, not dense-regime Fano.

## Ontology update

| claim | status |
|---|---|
| Literal object = `G(z)` | unchanged |
| Exc = w=2 condensation | **refuted** (prior probe) |
| Exc = w=4 forced-pair / collision locus | **supported** (this probe) |
| Exc = macroscopic BEC | **overclaim** — do not use |
| C1 / L4 | still **[OPEN]** |

## Next

L4 / Lemma X remains the theorem. Empirically, Exc is now pinned as the w=4
collision locus of the gas — consistent with the remnant census, independent of
the pair-resultant discriminator.
