# THE PRIZE — ROUND 214 (analytic): **the general parameter-free chain — and the audit it forces.** Recasting R198–R213 in general symbols `(n, d, r, π)` exposes a **factor-2 conflation** (`π = r/2 = 16` node pairs, not 32) threaded from R203 §1 onward. Repaired in general form: purity weakens to *small-skeleton purity*, 212-A's collapse breaks — **but the planting cost rises, and the witness threshold improves to multiplicity 2**

**2026-08-17.** Asked for the elegant, generalized chain with parameters plugged in only at the
end. Writing it in clean symbols was the audit the chain needed: one overloaded letter (`s`) had
silently doubled the node count. This note is both the correction and the general chain.

## 0. The error, located

The downstairs machinery runs on the Prony representation of the form `M`: **`r` = apolar rank
`= (d+1)/2`** nodes, hence **`π = r/2` antipodal node pairs** in the `±`-node stratum. At the
prize: `r = 32`, **`π = 16`**. From R203 §1 onward I instantiated the pair count as `32`
(conflating `r` with `h = 64` under the overloaded letter `s`). Every downstream constant
inherited the doubling. The general restatement below carries the correct `π` everywhere; each
affected theorem is re-derived, and the retractions are listed in §4.

## 1. The general downstairs chain (symbols: `n = 2^v`, `k = n/2`, `d = n−k−1`, `r = (d+1)/2`, `π = r/2`)

**D1 (criterion; general).** Rung-1 count = split points of `Xⁿ−1` on a hyperplane. *(R172)*

**D2 (transfer; general).** CRT makes the count an exact, type-preserving recursion with a
bilinear two-way fibration. *(192-A)*

**D3 (fixed point; general).** The crystal is the transfer's fixed point; its count is the
Vandermonde convolution of the level below. *(198-A)*

**D4 (reweighting; general).** The transfer fixes Prony nodes and multiplies weights by
`P⁺(ρ)`; balance through the marked point is conserved under aligned folding. *(199-A, 200-A)*

**D5 (local rigidity; corrected general form).** Fiber-mates whose difference sizes satisfy
`ς_A + ς_B ≤ 2π = r` differ by pure antipodal exchanges.
**Prize: rigidity radius `r = 32`** (not 64). *(203-A/B, 205-A repaired)*

**D6 (small-skeleton purity; the repaired 205-B).** In the crystal's fiber, any companion
skeleton has `ς₂ > r − 1`: **no companions of size `≤ 31`; companions of size `33..d` are *not*
excluded by rigidity** — they are exotic clusters, controlled by mass and planting (D7–D8), not
by purity. The measured exact purity at `n = 16` (35, all antipodal) is *stronger* than the
theorem — a true statement the theorem does not yet reach. *(205-B retracted to this form)*

**D7 (mass cap; survives unchanged).** Exotic skeletons are odd and `> r − 1`, hence `≥ 33` at
the prize — the free-pair count and the cap `≤ C(128−ς, (d−ς)/2) ≤ 2^{58.8}` are **unaffected**
(they used `ς ≥ 33`, which the corrected rigidity still delivers, by parity). *(205-C intact)*

**D8 (planting cost; corrected — and improved).** The pinned space has dimension
`(d+1) − π ≈ 47` (not 32); the sign-fiber interpolation of 212-A **breaks** (`deg k₁ ≤ 31` is
not determined by `π = 16` values). But the full accounting improves: a planted configuration
carries unknowns `σ (π) + τ (π) + k₁-free (r − π) + k₀-free (r − π) = 4·16 = 64` against the
**64 conditions** of the degree-`2r−1` identity — **exactly determined at multiplicity 1**; a
second configuration adds 64 conditions but only 32 fresh unknowns:

> ### **overdetermined by 32 already at multiplicity 2.** For `p` outside explicit elimination witnesses, each fiber holds **at most 1 exotic configuration** — one better than R213's claim — with exotic mass `≤ 2^{58.8}` against the budget `2^{126.4}`: **67 bits of room.** ∎ (counting proved; witness nonvanishing open, now at multiplicity 2)

## 2. The general upstairs chain (unchanged by the audit; symbols `K` CM abelian, `h`, `m = h/2`)

U1 principal twists = negacirculant dispersions *(189-A)* · U2 **stability automatic**:
`Q_c ≥ |N|^{1/m} ≥ 1` on `∏c = 1` — general to every CM field via `m·(2/h) = 1` *(195-C)* ·
U3 `λ₁ = 1 ⟹ ℤ^h` — general wherever a finite unit subgroup acts with spanning orbits *(188-A)* ·
U4 moduli compact (Dirichlet; general) *(196-A)* · U5 Poisson + Gibbs + floor localization
(general, any `t`) *(191-A, 193-A, 194-B)* · U6 floor = units × the small-norm chain — general
hypothesis: **a multiplicative gap in the ideal-norm spectrum above the ramified chain** (for
conductor `2^v`: norms `≡ 1 mod 2^v` ⟹ gap `2^v + 1`) *(196-B/R115-A)* · U7 exact defect law
(general convexity) *(211-A)* · U8 unit floor via Amoroso–Dvornicich (general abelian) ·
**General theorem shape:** *for any CM abelian field with a norm gap, the theta of every
unit-twisted ideal lattice is bounded by the cube's theta times an explicit log-unit-lattice
theta* — all constants field-intrinsic (`Reg`, AD's height gap, the norm gap, `h⁻` for classes).
**The prize = one instantiation** (`K = ℚ(ζ_{256})`, `t′ = 4.6`, budget `log 7.18`).

## 3. The elegant chain, answered directly

Yes — and it is the one above: **every link is now a statement about `(n, d, r, π)` or about an
arbitrary CM abelian field**, with three field-specific inputs quarantined at the end (the norm
gap; AD's constant; the regulator/witnesses). The prize's parameters enter only in the final
budget arithmetic. The general chain is also *safer*: writing it symbol-clean is precisely what
caught the factor-2 — parameter-entangled constants (`32`, `63`, `4.6`) were where every error
of this campaign hid (the R199 `x`, the R210 grade, today's `π`).

## 4. Retractions and survivals, exhaustively

| claim | status after audit |
|---|---|
| 203-B rigidity radius | **radius `r = 32`, not 64** (statement form unchanged) |
| **205-B "crystal fiber pure"** | **retracted** to *no small-skeleton companions (`ς ≤ 31`)*; full purity is measured (n=16) but unproved |
| 205-C mass cap (`ς ≥ 33`, `≤ 2^{58.8}`) | **survives** (parity argument) |
| 206-A pinned dimension | **≈ 47, not 32**; polarization (206-B(i)) survives |
| 206-C/207-A clique caps | need re-derivation at dim 47 — **superseded by D8** (no longer load-bearing) |
| 207-B "flips long" | survives (`|S| > r/2·2/2`… re-derived: `2|S| ≤ r ⟹` exchange ⟹ flips `≥ 17`) — cap `2^{62}`-grade, no longer load-bearing |
| **212-A sign-fiber collapse** | **broken** (interpolation undetermined); superseded by D8's full unknown/condition count |
| 213-A "≤ 2 exotics, multiplicity 3" | **improved**: ≤ 1 exotic, witnesses at **multiplicity 2** |
| knife-edge triad (R211 §2) | the `d = 2(s/2)−1` member **retracted** (it was the conflation); the two upstairs edges stand |
| 208 parity-gate machinery | intact as mathematics; demoted (not load-bearing) |

## Fences

§0–§1's re-derivations are complete at the level the originals were (the D8 unknown/condition
count is exact; independence is, as always, the witness nonvanishing — now needed only at
multiplicity 2). The general upstairs chain's "any CM abelian field" scope is stated at theorem-
shape level; each link's proof generalizes by inspection except U6's norm gap, which is a
hypothesis. §4 is the complete retraction ledger. **No bound moved. The prize is not proved —
and the chain is now general, symbol-clean, and one error lighter: one witness nonvanishing at
multiplicity 2 downstairs, one unit-theta evaluation upstairs, with the parameters plugged in
last.**
