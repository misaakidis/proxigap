# Species table — general information crystals `(L, I)`

*2026-07-25. Catalog under the acceptance test in `RESEARCH_hm_formalization_gaps.md` §2.
Method: IT + math define the class; cross-discipline rows are tagged. Brain included as
a candidate geometric / modular species — **not** a Part I premise.*

---

## Definition (reminder)

An **information crystal** is a pair `(L, I)`:

- `L` — lattice / discrete domain with symmetry `G_L`
- `I` — information properties **organized by** `G_L` (encode, transform, constrain, probe)

**Acceptance:** sites on `L`; symmetry does work; local→global probe exists; removing
group structure of `L` breaks `I`.

---

## Table

| Species | `L` | `G_L` / type | Characteristic `I` | Certify / Part I? | Tag |
|---------|-----|--------------|--------------------|-------------------|-----|
| **Code crystal** (type specimen) | `μ_n ⊂ F_p^×` (or circle / ECFFT domain) | Dilations; NTT / circle / ECFFT by Chebotarev type | RS; fold; list / proximity / melting | **Yes** — contribution home | Exact |
| **Trace crystal** | AIR time×width on `⟨g⟩ ⊂ μ_n` | Time translation on the trace | Transition constraints; LDE onto domain | Medium for HM spacetime | Exact |
| **Ring crystal** | `ℤ[ζ_n]/(p)` / module lattices | Cyclotomic / NTT partial | Module-LWE–adjacent; incomplete NTT | **Yes — main-text witness** for the *type* stratum (not melt theorems) | Exact; `f=2` shared [VERIFIED] |
| **Holographic QEC crystal** | Hyperbolic tiling / FCC / etc. | Tile symmetries; bulk↔boundary | Perfect / HTN / CSS sheets; erasure reconstruction | QHM / analogy; MDS shared with RS | Shared MDS DNA; [NO-BRIDGE] to `Λ_max` |
| **Geometric sibling** | Cut-and-project / optical lattice | Euclidean / quasiperiodic | Diffraction, phason | Pedagogy / Crystalware | Dual shadow of `ℤ[ζ_n]`; not certify |
| **Grid-cell crystal** (brain) | Hexagonal module lattices; phases on tori | Hex ≈ Eisenstein geometry; multi-scale moduli | Population / **RNS-like** position code; robustness to neural noise | **No** — biology illustration | [ANALOGY] Fiete modular coding; **not** RS |

---

## Reading rules

1. **Rows are species, not proofs.** Only the code-crystal row feeds Part I melting /
   Chebotarev atlas theorems.
2. **Brain row:** cite as residue / modular population coding on a hexagonal lattice
   (Fiete et al.), optionally RRNS-like redundancy — **do not** write “the brain is a
   Reed–Solomon code” or “entorhinal cortex computes in `ℤ[ζ₆]`.”
3. **Hex vs `2^k`:** order-6 Eisenstein geometry is a Euclidean crystal class; STARK
   domains are multiplicative `2`-power crystals. Related by cyclotomic *language*,
   not by the same lattice.
4. **Holographic QEC vs brain:** both are “redundant local→global on a lattice”; both
   sit outside the melt ledger unless reduced to MDS/RS math you already control.

---

## Compact matrix (purpose only)

| Species | Stores / transmits | Protects against | Math spine |
|---------|-------------------|------------------|------------|
| Code crystal | Polynomial message on `μ_n` | Adversarial corruption (list) | RS + arithmetic |
| Trace crystal | Execution record | Constraint violations | AIR |
| Holographic QEC | Bulk logicals on boundary | Erasure / geometry cuts | AME / MDS / TN |
| Grid-cell crystal | Allocentric position | Neural noise / module loss | RNS / CRT–like modules |
| Geometric sibling | Diffraction pattern | — | Cut-and-project |

---

## Placement

- Theorems / Lean: **code crystal** (+ trace as HM medium).
- **Main-text witness paying for the class definition: ring crystal.** Kyber's incomplete NTT
  *is* `f=2` incomplete splitting (`q=3329`, `v₂(q−1)=8<9` ⇒ 128 quadratics); Dilithium
  (`v₂=13`) and Falcon (`v₂=12`) are `f=1`. ELOS/Peikert weak instances are their residue
  stratum; their worst-case-to-average-case reduction is a **theorem** where C1 is a
  **conjecture**. `[VERIFIED source, pq_crystals_connections.md]`
  **Honest gap:** their disorder is the LWE sample over a fixed ring, ours is the prime
  ensemble — no theorem ties them. Structural alignment, not a bridge.
- References / tagged analogies: holographic QEC, geometric sibling, **brain**.
- Periodic table / Chebotarev atlas: **code-crystal hosts only** — and note the fence: off
  `μ_n` (ECFFT / circle domains) **G1 breaks and most of G3 breaks**
  (`circle_ecfft_domains.md`), so the chart's non-`μ_n` columns classify transforms, not
  theorem coverage.

---

## Stratum column (added rev 2)

Which of the three strata (`NARRATIVE_general_vs_specimen_balance.md` §1) each species is
evidence for:

| Species | Type | Scale | Residue |
|---------|------|-------|---------|
| Code crystal | ✔ atlas, `(ε,t)`, T3 | ✔ T1, deployment inversion | ✔ T2/T4/T5, **C1 open** |
| Ring crystal | ✔ **`f=2` witness** | — | ✔ ELOS/Peikert (theorem there) |
| Trace crystal | partial (`⟨g⟩ ⊂ μ_n`) | — | — |
| Others | — | — | — |

Cheapest route to a **third** type-stratum witness: trace crystals. Nothing else in the table
is a candidate.
