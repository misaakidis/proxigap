# THE PRIZE — ROUND 227 (analytic): **the balance audit — R218's 32-bit softening is void.** Budget-critical fibers are *automatically resonant* (the bracket factorization: balance is fiber data, not a per-skeleton condition), so every planted exotic carries full completion mass and the gate budget reverts to `N₁₆ ≤ 2^{66–68}`-grade; the fiber functional factors through the band residue (`Λ = Σ c_j G(σ_j)`), collapsing the downstairs residue to **one line**; plus the cluster theorems the pencil chase produced on the way (`M₁₇ ≤ 7`)

**2026-08-17.** The round set out to prove the pencil's divisor-sparsity (R226-D's 7-bit target)
and instead found, three steps in, that the budget it was chasing is unsound. Per the campaign's
discipline (Law 3: write it symbol-clean and the error shows), the audit is the round's main
result; the pencil structure theorems are kept — they retarget rather than close.

---

## 0. Finding 227-0 — the bracket factorization, and the collapse of R218's accounting

**(a) Balance is not a per-skeleton condition.** 218-A's balance coordinates are
`β_j(K) = α_{ρ_j}P_K(ρ_j) + α_{−ρ_j}P_K(−ρ_j)`, with the `α`'s the fiber functional's Prony
weights — **fiber data, carrying no `K`-index** (re-derivation: for the evaluation form
`Λ(F) = Σ_{±ρ_j} α_ρ F(ρ)`, linearity gives `Λ(P_K·Q_I(x²)) = Σ_j β_j(K) Q_I(σ_j)` — exactly
218-A's display). Now impose planting: by 226-A, a planted `±`-free `K` avoids `±ρ_j` (so
`P_K(±ρ_j) ≠ 0`) and satisfies the ratio law `P_K(ρ_j)/P_K(−ρ_j) = (y₀−ρ_j)/(y₀+ρ_j)`. Hence

> ### `β_j(K) = P_K(−ρ_j)·[α_{ρ_j}(y₀−ρ_j)/(y₀+ρ_j) + α_{−ρ_j}]` — a nonzero factor times a bracket that **does not depend on `K`**. Within a fiber, either the bracket vanishes at node `j` (call the node *resonant*) or **no planted skeleton whatsoever is balanced there**. Balance, given planting, is a per-fiber dichotomy — not sixteen conditions per exotic. ∎

**(b) Budget-critical fibers are resonant at every node.** The crystal cluster's own balance
`β_j({y₀}) = α_ρ(ρ−y₀) − α_{−ρ}(ρ+y₀) = 0` is exactly R200-A's conserved per-pair balance —
i.e. the bracket condition. A fiber can only approach the budget if its crystal cluster has its
full `2^{125}` mass, which requires all sixteen brackets to vanish. Therefore in every
budget-critical fiber the brackets vanish identically, and **by (a), every planted exotic is
automatically fully balanced — every planted skeleton carries the full completion mass
(`2^{58.8}`-grade), with no extra conditions to pay.** ∎

**(c) Consequences — the retraction ledger.**
- **218-B's softening (`N₁₆ ≤ 2^{66} → 2^{98}`) is withdrawn.** Its accounting priced a heavy
  exotic at 16 pinnings + 16 balance conditions; the balance block is fiber-level and is *already
  paid by the crystal's own existence*. There is no light/heavy dichotomy inside budget-critical
  fibers, no "second full exotic overdetermined by 32", and no heavy-witness format — the
  freedom-counting argument bounded adversary tuning, not skeleton counts (the campaign's own
  Law 1, violated in-house).
- **218-C's telescope is moot** in budget-critical fibers (nothing is light).
- The gate budget reverts to 216-B's original figure: fiber `≤` crystal `+ N₁₆·2^{58.8}` against
  `2^{126.8}`, i.e. **`N₁₆ ≤ 2^{68}`-grade** (216-B said `2^{66}`; the two are one grade).
- In **dissonant** fibers (some bracket `≠ 0`) *everything* planted is light (`≤ 2^{28.4}`-grade
  mass), and the old `N₁₆ ≤ 2^{98}`-grade demand is the right one **there** — so R226's 7-bit
  position survives, but only on the dissonant stratum. The hard core is the resonant stratum —
  which contains the crystal's own fiber.
- **Repricing:** proved `N₁₆ ≤ 2^{105.2}` (226-C, unaffected — it is pure counting). The gate is
  now **`≈ 37` bits wide on the resonant stratum** and `≈ 7` bits wide on the dissonant one. The
  "30 bits" of R225 and "7.2 bits" of R226 were both measured against the unsound `2^{98}`;
  against the restored budget the campaign's true progression is: `2^{123.7} → 2^{105.2}` proved
  versus `2^{68}` needed. R224's link [D]-7 and `THE_ANSWERS.md` §4 corrected this round.

**(d) The compensating gift — the fiber functional factors through the band residue.** Resonance
pins the weight ratios, and then for *any* `F`, using 216-A at `w = ρ_j`:

> ### `Λ(F) = Σ_j c_j·G_F(σ_j)`, `c_j = 2ρ_j α_{ρ_j}/(ρ_j + y₀)` — **the budget-critical fiber functionals are exactly the linear forms in sixteen band-residue values.** ∎

With the cocycle law (`G_{P·Q(x²)} = Q·G_P`) this makes every previous structural fact
one-line: crystal members have `G ≡ 0` (kernel), their completions are free; a planted skeleton
(`S | G_K`) has every completion valid. And the whole downstairs residue compresses to:

> ### **The one-line gate (final downstairs form).** For every 16-subset `{σ_j} ⊂ μ_64` and marked point `y₀`: `#{T ⊂ μ_256, |T| = 63 : G_{P_T} ≠ 0 and S | G_{P_T}} ≤ 2^{126}`-grade.
> Equivalently (grouping by exact residue): **no nonzero coset of the crystal band contains
> `2^{68}`-grade divisors** — precisely 217-A's coset-partition statement, now reached by
> mass-free accounting with no witness formats anywhere in the chain.

## 1. Theorem 227-A (proved) — the cluster theorem, and `M₁₇ ≤ 7`

Fix a budget-critical fiber and a core `C` (`|C| = 63 − q`). The planted skeletons containing
`C` are `C ⊔ T` with the tail `T` ranging over the **split points of one explicit affine linear
system `𝒫_C` of dimension `q − 16`** (the sixteen conditions
`G_C(σ_j)G_T(σ_j) + (σ_j−y₀²)c₁(σ_j)t₁(σ_j) = 0` are linear in `T`'s fold coordinates; no node
degenerates both coefficients, by `±`-freeness of `C`). For `q = 17` the system is a **pencil**,
and:

**(pencil lemma)** In any pencil of polynomials, the split members (squarefree, roots in a fixed
set `U`) become **pairwise coprime after removing the pencil's fixed part** — so with fixed part
trivial they occupy *disjoint* root sets, and number `≤ ⌊|U|/q⌋`. *Proof:*
`gcd(U₁+cU₂, U₁+c′U₂) | (c−c′)U₂` and `gcd(U₁,U₂) = 1`. ∎

Tails live in `U = μ_256 ∖ (±C ∪ node roots)`, `|U| = 256 − 92 − 32 = 132` (avoidance 226-A
applies to tails; `±C` is excluded by `±`-freeness of the union), and companion tails are
disjoint from `A` (separation `≥ 34 = 2q`), so the fixed part is trivial:

> ### `M₁₇ ≤ ⌊132/17⌋ − 1 = 6` companions at distance 34 over any one core (7 split points including `A` itself). ∎

Equivalent geometric reading: split members of the pencil `φ = P_A/P_B` are **complete fibers of
a degree-17 rational map lying inside the 132-point torsion universe** — disjointness is the
fiber partition.

## 2. Theorem 227-B (proved) — the line lemma in systems, and the honest Fisher wall

In any linear system: all split members through two fixed common roots are collinear with fixed
part containing those roots; each line carries `≤ 1 + ⌊|U|/(q − g)⌋` split members (`g` = fixed
part degree). Separation forces pairwise root-overlaps `≤ (2q−34)/2`, so for
`q = 18`: overlaps `≤ 1`, Fisher pair-count `M₁₈ ≤ C(134,2)/C(18,2) = 58`; for `q = 19`:
overlaps `≤ 2`, triple-count `M₁₉ ≤ C(134,3)/C(19,3) ≈ 404`. **Verdict, recorded against the
greedy accounting:** closing the dissonant stratum's 7 bits by radius extraction needs total
companion multiplicity `M ≤ 3`; combinatorial bounds plateau at `10²`–`10³`, and under the
restored resonant budget a pure radius route would need radius `≈ 66` — not perturbative. The
cluster theorems therefore **retarget**: they are structure for the coset-concentration attack
(each nonzero coset's divisors are unions of low-dimensional split systems over shared cores),
not the closer.

## 3. Status — the gate, repriced and restated

```
DOWNSTAIRS, final form:  no nonzero crystal-band coset contains 2^{68}-grade divisors
                         (resonant stratum; contains the crystal's own fiber), and
                         ≤ 2^{98}-grade on the dissonant stratum (everything light there).
PROVED:                  N₁₆ ≤ 2^{105.2} per coset-family (226-C, standing).
WIDTH:                   ≈ 37 bits (resonant) / ≈ 7 bits (dissonant).
WITHDRAWN:               218-B/C softening; R224 [D]-7 as stated; the "30-bit"/"7-bit"
                         framings of R225/R226 (measured against the unsound budget).
GAINED:                  balance never needs pricing again (it is the fiber's entry fee);
                         no witness formats remain in the downstairs chain;
                         the fiber functional = Σ c_j G(σ_j) — the residue is one line.
UPSTAIRS:                unchanged ((G2-given) certificate schema; (G2-uniform) knife edge).
```

The chase order for R228+: (i) pin 227-0 against R199–R202's original `α`-provenance (the
rederivation of 218-A's display leaves little room, but the campaign's rule is to close the
loop); (ii) attack the one-line gate as what it now visibly is — **a max-fiber/concentration
statement for the linear map `T ↦ G_{P_T}` on divisors, whose kernel fiber is the crystal**:
the Littlewood–Offord frame at codimension 32, with the `(s,ε)` split, the cocycle law, and the
`|U| = 132` avoidance as the proved structure; (iii) the `2^{126}`-grade total-incidence form
(over all `S` simultaneously) as the softer intermediate target.

## Fences

227-0(a,b) are complete given three inputs re-verified this round: 218-A's displayed `β`-formula
(re-derived from linearity of the evaluation functional), 226-A's ratio law, and R200-A's
identification of the crystal's balance; the one assumption is that the `α`'s are fiber-global
Prony weights — 218-A's own notation and 199-A's reweighting law both say so, but the original
`α`-provenance in R199–202 must be re-read before the retraction is stamped final (flagged as
R228 item (i); if `α`'s were somehow cluster-local, 227-0 reduces to a documentation demand and
R218 stands). 227-0(d) and the one-line gate are exact consequences of resonance + 216-A +
226-B. 227-A/B are complete elementary proofs; their universe figures inherit F3's pinned
conventions; `M₁₈/M₁₉` are combinatorial only. The `2^{68}`/`2^{98}`/`2^{126.8}` budget figures
are grade-precision (crystal mass and `ε*|𝔽|` margins as in R216/218). **No bound moved. The
prize is not proved — the downstairs gate is one line, `≈ 37` honest bits wide, and the
campaign is again exactly as far from it as its counting theorems say, with no soft accounting
left between them.**
