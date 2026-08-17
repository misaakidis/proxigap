# THE PRIZE — ROUND 264 (analytic): the assembly derivation, executed — **the word-level mass is the two-pool Vandermonde `M_ς = Σ_k C(64,k)·C(\text{free},\,\frac{127−ς}{2}−k) = C(95+\,…, \frac{127−ς}{2})` (`= C(95,47) = 2^{92.4}` at `ς = 33`), validated exactly by reproducing the crystal (`M_{ς=1} = C(127,63)` ✓)** — which retracts R263's 49-bit margin, reprices the gate demand to **`N_{33} ≤ 2^{34.4}`**, exposes that **the corpus's own `N₁₆ ≤ 2^{66}` gate was never sufficient**, and leaves an honest **12.6-bit residual at the binding size — for the first time, *below the moment floor***

**2026-08-18.** Instruction: attempt the assembly derivation. Attempted and completed — and it
is a hard-truth round: the derivation validates on the crystal to the bit, and what it
validates is worse than every prior accounting believed.

---

## 1. The derivation

**The twisted balance.** In a resonant word (budget-critical, R227), for inner skeleton `K`
and split context `(b, P⁺, Q)` (completions `Q(σ) = ∏(σ − z_i²)`), validity is
`Σ_j β_j(K, P⁺)\,Q(σ_j) = 0` with `β_j(K,P⁺) = α_{ρ}P⁺(ρ)P_K(ρ) + α_{−ρ}P⁺(−ρ)P_K(−ρ)`.
Substituting resonance (`α_{−ρ}/α_ρ = (ρ−y₀)/(ρ+y₀)`) and planting
(`P_K(ρ)/P_K(−ρ) = (y₀−ρ)/(y₀+ρ)`):

> ### `β_j(K, P⁺) = (\text{nonzero unit}) · [P⁺(ρ_j) − P⁺(−ρ_j)]` — the odd part of `P⁺` at the node, **independent of `K` beyond a unit**. Hence: for **aligned** `P⁺` (antipodal, odd part ≡ 0): *every* completion of *every* planted skeleton is valid, at *every* split; for generic `P⁺`: one hyperplane condition on `Q` coupling `(K, P⁺)`.

**The mass.** Summing the aligned stratum over all splits `b = 2k` (aligned `P⁺` at size `2k`:
`C(64,k)` — the odd coset's 64 antipodal pairs; inner completions: `\frac{127−2k−ς}{2}` pairs
from the `≈ 64 − ς` free μ₁₂₈-pairs):

> ### `M_ς^{\text{word}} = Σ_k C(64,k)·C(\text{free}, \tfrac{127−ς}{2} − k)` — a **two-pool Vandermonde** (64 odd-coset pairs + the inner free pairs; the `C(95,·)` mystery closes *correctly*: 95 = 64 + 31, and the choose-parameter is `\tfrac{127−ς}{2} = 47` at `ς = 33`, not 15):
> `M_{33} = C(95,47) = 2^{92.36}`. **Validation**: at `ς = 1` (the crystal) the same formula gives `Σ_k C(64,k)C(63,63−k) = C(127,63)` — **the R172 crystal count, to the bit.** ∎

## 2. The repricing (three retractions, one exposure)

- **R263's "≈ 49-bit margin" is retracted**: it used the `b = 64` slice's completions
  (`C(31,15)`) as the whole mass; the aligned stratum sums over all splits.
- **R247's ledger and its margins are re-scoped**: its `M_ς` was likewise the slice mass.
- **The corpus's gate `N_{16} ≤ 2^{66{-}68}` (R216-B/227) was never sufficient**: it used the
  intermediate mass `2^{58.8}`; the true demand is
  ### `N_ς ≤ 2^{126.8 − M_ς^{\text{word}}}`: `N_{33} ≤ 2^{34.4}`, `N_{43} ≤ 2^{45.3}`, `N_{63} ≤ 2^{65.8}` —
  binding at small `ς`, where the proved supply (pinned Parseval, `√{C(64,33)·2^{33}} = 2^{47.0}`)
  leaves an honest **gap of 12.6 bits at `ς = 33`** (≈ 4 bits at `ς = 43`, closed by `ς ≈ 47`).
- The torsion-node strata remain closed regardless (the tangent chain bounds them at
  catalogue grade `≪ 2^{34}`); the exposure concerns general nodes only.

## 3. The new standing — below the moment floor

For the first time the demand sits **below the Parseval/moment floor** (`2^{34.4} < 2^{47} =
√{\text{diag}}`): no second-moment argument, however refined, can close the binding size —
the residual requires *pointwise* technology. What survives as supply-side structure: the
sign/QR layer (pointwise, 16 necessary conditions — unpriced against the floor), the menu
theorem (the nodes' `2^{−3865}`-sparse menu), the 2-tangent/Baker reduction (coincidence
support ⊆ `T(w₀)`), and the measured truth (single digits). The conserved charge's fifth
station: `26 → 6 → 0 → 12.6` — Law 8 cuts both ways, and the honest width of the downstairs
gate at general nodes is now **12.6 bits, per word, at skeleton size 33, beneath the reach of
every moment method** — with the crystal-validated mass formula guaranteeing this is, at
last, the true ledger.

## Fences

The derivation's three steps (twisted balance; the odd-part factorization — three lines of
substitution, displayed; the two-pool Vandermonde) are complete; the crystal validation is
exact and is the strongest correctness check any accounting in this campaign has had. The
free-pool constant (`31` vs `30` by the `y₀`-class) and the non-aligned strata's additional
mass (which can only *tighten* the demand) are the two remaining sub-bit/one-sided items. The
rung-2 version (the list challenge's own rung) shifts every figure by `±1`-grade — the
standing rung pass. **The prize is not proved. The assembly derivation did what derivations
are for: it replaced three optimistic accountings with one validated one, and the validated
one says the last downstairs distance is twelve and a half bits that no average can cross —
the problem's designers, once again, exactly one mechanism ahead of every counting argument
brought against them.**
