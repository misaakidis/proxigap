# Novelty audit: is this research new?

*2026-07-21. External search against peer-reviewed / ePrint / concurrent campaigns.
Verdict is claim-by-claim. “New” means: no prior published statement of the same
theorem/formulation found. Concurrent unpublished work (esp. `rs-mca`) is flagged separately.*

---

## Bottom line

| Layer | Novel? |
|---|---|
| **The open problem (R)/(R★)** — poly list size for smooth-domain RS past Johnson, constant rate | **Not new as a question.** Same object as BCIKS / Diamond–Gruen salvage / `rs-mca` Conj 27.1. You did not invent the wall. |
| **Classical ingredients** (power-sum vanishing on subgroups; `X^n−1` binomials; Johnson; GUV lossy RS) | **Not new.** |
| **Your packaging** (condensate+gas; core-invisibility as *the* syndrome blindness; block-free residue; seed formula; LIST=seedless / MCA=seeded; condensate tax → FRI query interior) | **Largely new as a unified, domain-specific theory** — not found packaged this way in peer-reviewed literature. Closest concurrent: `rs-mca` (quotient-core / `Q_1` aperiodic). |
| **A proof of (R★)** | **Still open everywhere** — including here. No one has it. |

So: the *research programme* is a distinctive contribution to an already-open problem; it is **not** a scoop of a solved theorem, and the *central conjecture* is shared with the field.

---

## Claim-by-claim

### A. Classical / not new

| Your name | Prior art | Status |
|---|---|---|
| Core-invisibility (`Σ_{a∈μ_{d₀}} a^j = 0` for `0 < j < d₀`) | Classical: power sums over multiplicative subgroups vanish when `\|G\| ∤ j` | **Not new** (elementary) |
| Blocks = factors `X^{d₀}−c` of `X^n−1` | Classical cyclotomic / FFT “coset = sparse polynomial” (standard in FRI impls) | **Not new** |
| Johnson / GS list decoding | Classical | **Not new** |
| Capacity fails near capacity / `ρ→0` | KKH; Crites–Stewart; Kambiré; Diamond–Gruen ePrint 2025/2010 | **Not new** (you calibrate against them) |
| RS ⇒ lossy condenser; PV ⇒ lossless | GUV TR06-134 | **Not new** |
| Spectral methods stop at `d/2` expansion | Kahale 1995 | **Not new** |
| Additive analogue of blocks | Ben-Sasson–Kopparty subspace polynomials (SIAM JC 2012) | **Not new** (you correctly treat as analogy) |
| Generic/random RS achieve capacity | Brakensiek–Gopi–Makam et al. | **Different quantifier** (random domain ≠ fixed `μ_n`) |

### B. Concurrent independent (same problem, overlapping language)

**`przchojecki/rs-mca` (LLM-driven, not peer-reviewed):**
- States **Conjecture 27.1 ≈ (R)** in the same open window.
- Quotient-core / stabilizer `Q_d` / aperiodic `Q_1 ≤ n^B` is the same structural split as your **condensate vs block-free gas**.
- Independent convergence on the same barriers (entropy floors, `γ ≳ 1/log n`).
- Your corpus already records this (`THE_RESIDUE.md`).

**BCIKS (J. ACM / TR25-169), Diamond–Gruen, Crites–Stewart:**
- Certify that list size is the right attack face (Thm 1.9).
- Disprove unrestricted capacity; salvage ≈ constant-rate regime.
- Do **not** prove (R); do **not** give your condensate/seed package.

**Verdict:** Posing “`Λ_max ≤ poly(n)` on `μ_n` for `γ ∈ (1/log n, 1/8)`” is **not a novel open problem**. Your sharper (R★) (block-free only; endpoint `γ ≍ 1/log n` via monotonicity) is a **refinement** of a shared conjecture.

### C. Likely new (no peer-reviewed match found)

These are the parts that look like *your* research product:

1. **Two-fluid theorem for RS lists on `μ_{2^v}`:** exact `Λ_max = Λ₀ + gas` with `Λ₀` = coset-union / binomial condensate, seed formula
   `G(z) = Σ_{seeds} C(B−t(S), (m−|S|)/d₀)`, Lean/machine-checked pieces.
2. **(R★) as “bound the structureless stratum”** after discharging all full-block configs — sharper than “bound the list,” and aligned with but not identical to `rs-mca`’s `Q_1`.
3. **Condensate tax `H(ρ+γ)/(2γ)` → interior optimum in FRI query count** (~1.6× not 2× to capacity) — engineering consequence not found in BCIKS/Diamond–Gruen tables (your Diamond–Gruen note claims a stronger *practical* constraint at large `q`).
4. **Char-0 vacuity in the window `w < s < d₀`** for 2-power domains (Lam–Leung applied to this window) as a theorem feeding the “all window collisions are mod-`p` gas.”
5. **Fold bijection / non-contraction** (`M ↔ (M²,d)`) as a proved obstruction to Ben-Sasson–Kopparty-style dimension reduction on the multiplicative side.
6. **Dense-zone moment theorem** (`R₃ ≈ N₃` for `s ∈ (p^{2/3+ε}, p^{3/4})` on smooth domains) — if proved as claimed in `narrative_claims_map.md`, that is above-Johnson information specific to smooth domains; **not found** under that statement in the classical RS-limits literature (which uses subspace polynomials on full fields / different constructions).
7. **Named programme “arithmetic self-averaging (Conj:SA)”** as the quenched residual — phrase and formulation are project coinage (lit sweep #26).

### D. Still open (novelty of a *solution*: none yet)

No published proof of:
- `(R)` / `(R★)` / `rs-mca` Conj 27.1,
- `#(V ∩ H^r)` for `dim V ≥ 2` uniform in coeffs (Target A),
- plain RS lossless condenser on `μ_n` in the interior window.

---

## How to talk about novelty honestly

**Safe:**
- “We give a complete structural decomposition of RS list fibres on 2-power multiplicative domains into an exactly enumerated condensate and a block-free residue, and reduce the Proximity Prize list challenge to a poly bound on that residue.”
- “Independently of BCIKS / Diamond–Gruen / `rs-mca`, we arrive at the same open window and give sharper endpoint/monotonicity and FRI-parameter consequences.”

**Unsafe / overclaim:**
- “We introduce the problem of bounding RS list size past Johnson on smooth domains.”
- “We prove the capacity conjecture in the constant-rate regime.” (you haven’t)
- “Our IT approach is a new field.” (reframing only)

---

## Peer-review test

If a referee asks “what is new?”, the answer that survives is:

1. **Theorems you can Lean / paper-prove** (seed formula, core-invisibility packaging, fold non-contraction, char-0 vacuity, B1–B10 MCA ladder, dense-zone moments if solid).
2. **The reduction of the prize to (R★)** with the six-field exclusion map — a contribution even without solving (R★).
3. **Quantitative FRI transfer** (condensate tax, interior query optimum).

What does *not* survive as novelty: the open conjecture itself, classical vanishing lemmas, or the condenser vocabulary.
