# Research: closing the approach gaps (HM formalization)

*2026-07-24. Fills SESSION §23 gaps with concrete definitions assembled from corpus.
Status: research synthesis — ready to promote into narrative / paper skeleton.
Not new theorems; packaging + acceptance tests + meters.*

---

## 0. Contribution sentence (gap 9 — closed)

> **We model holographic machines whose computational spacetime lives on information
> crystals; we contribute worst-case melting / proximity-gap mathematics for the
> smooth-domain code crystals that host those machines, plus working artifacts.**

- **Model** (whole path): crystals → timespace → holographic UTM → Crystalware.
- **Theorem novelty** (concentrated): melting past Johnson on `μ_n` + C1 evidence.
- **Not claimed as new:** UTM universality, MDS/BFLS clean holography, optics, Pedraza gravity.

---

## 1. Formal holographic machine (gap 1 — closed)

### 1.1 The 6-tuple

A **holographic machine** is a tuple

\[
\mathsf{HM} = (C,\ S,\ \delta,\ E,\ \Sigma,\ V)
\]

| Symbol | Name | Meaning |
|--------|------|---------|
| `C` | **crystal** | information crystal hosting the record (type specimen: `(RS[F_p, μ_n, ρ], μ_n)`) |
| `S` | **spacetime** | computational spacetime = state space of a bounded run: `S ≅ F_p^{T×w}` with time indexed by `⟨g⟩ ⊂ μ_n`, `\|⟨g⟩\|=T` |
| `δ` | **transition** | AIR (or arithmetized) local rule: polynomials in `(row_t, row_{t+1})` vanishing on honest runs; time step = `x ↦ g·x` |
| `E` | **encode** | holographic encoder: LDE / RS map `S → C` (trace → low-degree word on `μ_n`) plus Merkle/hash quench of the word |
| `Σ` | **surface** | commitment root(s) + query/opening interface (the holograph the examiner reads) |
| `V` | **examiner** | IOP/FRI-style verifier: samples `Σ`, checks fold/proximity; accepts iff surface consistent with some honest low-degree spacetime near `C` |

**Organs (Crystalware reading of the same tuple):**

| Organ | Tuple slot |
|-------|------------|
| CA / CC (ALU + clock) | acts on `S` via `δ` (crystal-native or compiled) |
| M (memory = computation) | `S` itself |
| I/O | boundary constraints on `S` |
| Vitreous (quench/commit) | part of `E` → `Σ` |
| Certifying (fold/query) | `V` using `Σ` and fold on `C` |

### 1.2 Execution semantics (one line each)

1. Program `P` determines `δ` (native or via arithmetization — §5).
2. Run produces spacetime `s ∈ S` (halted, length `T`).
3. `E(s)` produces codeword + surface `σ ∈ Σ`.
4. `V(σ)` accepts with soundness error `ε` against adversarial `Ẽ` (§3).
5. Machine is **holographic** iff honest `s` is reconstructible (in the IOP sense) from few surface probes while `C` is in the clean regime; **melting** prices the failure of that property.

### 1.3 Minimal instance [MEASURED]

`(C,S,δ,E,Σ,V)` with `p=17`, `μ_8`, `T=4`, fold-as-`δ`, 23 field elements — see
`smallest_holographic_machine.md`. Every slot nonempty.

### 1.4 What this is / is not

- **Is:** formal packaging of zkVM/STARK anatomy on a named crystal.
- **Is not:** a new universality class; universality of `δ`-capable ISAs is inherited
  (`crystallic_computation_model.md`).

---

## 2. General information crystal (gap 2 — closed)

### 2.1 Definition

An **information crystal** is a pair `(L, I)` where:

- `L` is a **lattice** (discrete abelian group or multiplicative subgroup acting as
  domain / sites) with a designated symmetry group `G_L` (translations ± optional point
  group);
- `I` is a family of **information properties** on functions / codes / states on `L`
  that are **G_L-organized** — i.e. the property’s definition uses the lattice action
  (examples: evaluation code on `L`, translation-invariant constraints, NTT eigenbasis,
  holographic reconstructibility from few sites).

**Type specimen (code crystal):**
`L = μ_n ⊂ F_p^×`, `I = {RS rate-ρ code; fold/decimation; proximity/list geometry}`.

**Acceptance test (all must hold):**

1. **Sites:** data lives on (or is indexed by) `L`.
2. **Symmetry does work:** at least one nontrivial information operation is defined using
   `G_L` (encode, transform, constrain, or probe).
3. **Probeability:** there exists a well-posed local→global question (erasure recovery,
   low-degree test, syndrome, …) whose answer depends on the lattice structure.
4. **Non-metaphor:** removing `L`’s group structure breaks the definition of `I`
   (not just the intuition).

### 2.2 Non-examples (fail the test)

| Object | Why rejected |
|--------|----------------|
| “Tidy spreadsheet” / metaphor crystal | Fails (4): no lattice-organized `I` |
| Arbitrary mineral / silicon die alone | Fails (2)–(3) unless an `I` is specified (Crystalware organ ≠ crystal def) |
| Kashiwara crystal | Combinatorial representation theory; not our `I` (probe/code) |
| DTC (discrete time crystal) | Breaks time-translation; our AIR *has* unbroken temporal lattice |
| DNA tile assembly | Can grow a trace; cannot host `μ_n` projection / adversary soundness |
| Optical mask / LiNbO₃ alone | May compute linearly; fails adversarial probeability as certify-grade `I` |
| Quasicrystal patch alone | Geometric sibling of parent `ℤ[ζ_n]`; not the arithmetic code crystal |

### 2.3 Species (inside the umbrella)

| Species | `L` | Characteristic `I` |
|---------|-----|-------------------|
| Code crystal | `μ_n` / eval domain | RS, fold, melting |
| Trace crystal | `⟨g⟩` | AIR translation invariance |
| Ring crystal | `ℤ[ζ_n]/(p)`, Kyber-style | NTT incomplete / module-LWE adjacent |
| Holographic QEC | Hyperbolic / FCC tilings | Perfect–HTN / CSS; erasure | 
| Geometric sibling | cut-and-project / optical lattice | Diffraction / phason — **not** certify |
| Grid-cell (brain) | Hex modules + phases | RNS-like position code — **[ANALOGY], not certify** |

Full tagged catalog: `NARRATIVE_information_crystal_species.md`.

---

## 3. Three-meter ledger (gap 5 — closed)

Every `HM` run/proof is priced on three independent meters:

| Meter | Symbol | Meaning | Typical formula / law |
|-------|--------|---------|------------------------|
| **Prove** | `Π` | Prover cost (time, field ops, hash ops) | O(NTT + commit + folds); Crystalware/ALU dependent |
| **Query** | `t` (or bits opened) | Examiner surface samples | FRI: `t` queries; IOP query complexity |
| **Soundness** | `ε` or `λ = −log₂ ε` | Cheat acceptance probability / bits | Union bound over layers; melt enters via `Λ_max` |

### 3.1 Soundness composition [EXACT, corpus]

- Layer/query union: `ε_total ≤ Σ ε_i`.
- Equal hops: `λ_end = λ₀ − log₂ k` (`crystalware_trust_metrology.md`).
- Recursion: `ε_out ≤ ε_rec + ε_in` — **size** shrinks, **doubt** never regenerates.
- FS quench: grinding budget `B` costs ≈ `log₂ B` bits (`fiat_shamir_quench.md`).
- FRI/IT sketch: `λ ≈ t·log₂(1/(1−δ)) − log₂ Λ_max` (`it_lens_for_fri_starks.md`) —
  **melting (`Λ_max`) appears explicitly in the soundness meter**.

### 3.2 What melting buys

Melting theorems bound / structure `Λ_max` (and proximity) on `C` past Johnson →
improve or justify the **soundness meter**, not the prove meter and not Pedraza-style
circuit complexity of spacetime.

### 3.3 Explicit split from physics cousins

| Tradition | Prices | Our meter |
|-----------|--------|-----------|
| Pedraza / CV | circuit complexity → geometry | ≠ `Π` as HM prove cost; ≠ `ε` |
| BFLS / IOP | query vs soundness | = `t` and `ε` |
| Our Part I | list/proximity on `μ_n` | feeds `ε` via `Λ_max` |

---

## 4. Surface geometry (gap 4 — first pass)

### 4.1 What the surface *is*

`Σ` is not an event horizon. Combinatorial geometry:

1. **Commitment tree** — Merkle (or vector commitment) over evaluations on `μ_n`
   (or cosets). Depth `≈ log n`; leaves = crystal sites.
2. **Query set** — random (or FS-quenched) sites + FRI fold sites; a sparse subset of
   the crystal.
3. **Opening paths** — root→leaf authentication paths; the “light rays” of the holograph.
4. **Fold tower** — nested surfaces `μ_n → μ_{n/2} → …` (decimation geometry of `V`).

### 4.2 Bulk ↔ surface (dictionary refined)

| Bulk (`S`) | Surface (`Σ`) |
|------------|---------------|
| Full `T×w` table | O(`t · log n`) field + hash elements opened |
| Low-degree after `E` | Consistency checks on opened paths + fold |
| Honest run | Accepting transcript |
| Distance-to-code / ghosts | Soundness failure modes when melt |

### 4.3 Geometric quantities worth naming (IT)

- **Surface rate:** opened bits / bulk bits — the hologram compression of the examiner.
- **Tree depth:** `log n` — addressing cost on the crystal.
- **Fold depth:** `log n` for 2-power domains — linked to G4 / norm rigidity (`log p` per
  rung in prove/soundness trade).
- **Doubt path length:** hop count in recursive networks — `log₂ k` bit loss.

**Not claimed:** continuum metric / RT area on `Σ`. Surface geometry = trees + sparse
samples + fold tower.

---

## 5. Arithmetization seam (gap 6 — closed)

Two modes of placing a program on the crystal:

| Mode | Name | Meaning |
|------|------|---------|
| **Of-crystal** | crystal-native | Ops are group actions on `L`: NTT, butterfly, fold, structured `F_p` ALU |
| **On-crystal** | arithmetized | External ISA (RISC-V, Cairo, …) compiled to constraints `δ` on `S` |

**Seam statement:**

> A holographic UTM is **on-crystal** universality: any computable `P` maps to some
> `(δ, T, w)` on `S`. Crystal-native ops accelerate **of-crystal** subroutines inside
> that spacetime. Holography (`E,Σ,V`) applies equally to both; it does not require
> the ALU to be optical or exotic.

Honesty: universality lives in the on-crystal compilation; novelty of Part I lives in
`C`’s melting under `V`.

---

## 6. Clean half vs melt (gap 3 — honesty)

| Regime | Status in model | Status as *new math* |
|--------|-----------------|----------------------|
| Clean / MDS / unique decode | Required for HM to work | **Cited** (MDS, BFLS, FRI within Johnson) — not our theorem |
| Melting / ghosts / `Λ_max` | Prices HM failure | **Ours** (smooth-domain past Johnson + C1 program) |
| Chart chemistry | Host selection for `C` | Classical splitting + our atlas reading |

Page-one must say: model includes clean holography; **proofs** concentrate on melt.

---

## 7. C1 / chart → machine (gap 8 — first reading)

| Crystal chemistry | Machine reading |
|-------------------|-----------------|
| Noble column (`p≡±1`) | Good hosts: NTT/circle-friendly spacetime, deployed zkVMs |
| Mass `log p` | Soundness/prove margins (norm rigidity per fold) |
| Exceptional primes | Pathological hosts: list/proximity outliers — avoid or special-case for HM parameters |
| C1 (quenched≈annealed) | Typical host in a column behaves like the ensemble — parameter design without per-prime panic |
| ECFFT columns | Alternate spacetime hosts (sequel) |

Missing for later: quantitative “bad host ⇒ `ε` blowup” theorems beyond existing
exceptional classification — do not invent here.

---

## 8. IT-native prior map (gap 7 — citation spine)

Prefer this spine for the IT reader over Pedraza-as-lead:

| Prior | Role |
|-------|------|
| Shannon / coding | rate, distance, MDS |
| BFLS holographic proofs | surface examiner lineage |
| IOP / FRI literature | `t`, `ε`, fold |
| Min-entropy / condensers (corpus IT lens) | what IT can/cannot decide about melt |
| Landauer / reversible CA (Crystalware) | organ economy, optional |
| Pedraza 2205.05705 | optional concept-name for “computing spacetime” |
| ADH / HaPPY | optional RS→AME cousin footnote |

---

## 9. Deliverables checklist

- [x] Contribution sentence
- [x] HM 6-tuple + organs map + minimal instance pointer
- [x] `(L,I)` + acceptance test + non-examples
- [x] Three-meter ledger with melt in `ε`
- [x] Surface geometry first pass (tree / queries / fold)
- [x] Of-crystal vs on-crystal seam
- [x] Clean vs melt honesty
- [x] C1→machine reading (qualitative)
- [ ] Promote tuple into `NARRATIVE_…` Movement II (editorial)
- [ ] Optional Lean/pseudocode interface for `HM` slots (sequel)

---

## 10. One breath

Crystal `C` hosts spacetime `S` evolving under `δ`; encode `E` paints a holograph on
surface `Σ`; examiner `V` reads the surface. Prove / query / soundness are three meters;
melting feeds soundness. That is the holographic machine — formally enough to write.
