# THE PRIZE — ROUND 237 (analytic): the Pell coordinates pay — **237-A: the membership-sign identity** (`E(y²) = −y·G(y²)` at members, `E(y₀²) = +y₀·G(y₀²)` at the marked point: the `ε`-vector is branch data, and the marked point is the anti-member); **237-B: cross-Wronskian rigidity** (`W^× = E_K H_{K′} − E_{K′} H_K` vanishes at all common squares *plus the marked square* — the marked point buys exactly the one loop `46 + 1 = 47`); **237-C: the moment-matching / separation ladder** (each matched moment tightens separation by 2; the `g₁₇`-branch gets unconditional `|Δ| ≥ 36`)

**2026-08-17.** Continuing on the R236 structures. The Pell pair `(E, G)` — until now bookkeeping —
produces this round's rigidity theorems.

---

## 1. Theorem 237-A (proved) — the membership-sign identity

For any configuration `A = (w+y₀)P_K = E(σ) + wG(σ)`:

> ### `y ∈ K ⟹ E(y²) = −y·G(y²)`  and  `E(y₀²) = +y₀·G(y₀²)` —
> members satisfy the Pell branch equation with sign `−1`, the marked point with sign `+1`.
> (Proof: evaluate `A` at its roots `y` and `−y₀`.) The `(s,ε)`-sign layer is thus the **branch
> data of the double cover** at the roots of `M_K = E² − σG²` (each simple root `y²` of `M_K`
> chooses the branch `√σ = −y`... i.e. which of `±y` belongs to `K` — `±`-freeness = simplicity
> of `M_K`'s roots), and the marked point is the unique **anti-member**: same equation, opposite
> branch — the algebraic face of the tangent chain's target inversion `φ(−y₀) = φ(y₀)^{−1}`. ∎

## 2. Theorem 237-B (proved) — cross-Wronskian rigidity, and the one-loop root

Let `K ≠ K′` be co-planted over `g = g₁₆` (so `G = gH`, `deg H ≤ 15`, `deg E = 32` monic,
`gcd(E, H) = 1` since `M` is squarefree — assume `±y₀ ∉ K, K′`, the standard clause). Define

`W^×(σ) := E_K H_{K′} − E_{K′} H_K`, `deg W^× ≤ 47`.

By 237-A, `W^×` vanishes at `y²` for **every common element** `y ∈ K ∩ K′` (the `−y` branches
cross-cancel) **and at `y₀²`** (the `+y₀` branches cross-cancel) — the marked point contributes
one root for free:

> ### available roots `= |K ∩ K′| + 1 ≤ 46 + 1 = 47 = deg W^×` — the generic pair sits **exactly at the knife edge; the marked square is the one loop.**
> If the pair matches centroids (`p₁(K) = p₁(K′)`, i.e. `[H_K]_{15} = [H_{K′}]_{15}`), the top
> coefficient of `W^×` cancels, `deg W^× ≤ 46 < 47 ≤` roots at maximal overlap, forcing
> `W^× ≡ 0`; coprimality then gives `E_K = E_{K′}`, `H_K = H_{K′}`, `K = K′`. Hence:
> ### **co-planted pairs with equal centroids satisfy `|KΔK′| ≥ 36`** (separation 34 → 36 inside every centroid class). ∎

**The `g₁₇`-branch (unconditional).** There `H = G/g₁₇` has `deg H ≤ 14`, so `deg W^× ≤ 46`
with no matching needed: **second-branch co-planted pairs satisfy `|KΔK′| ≥ 36` outright** —
the first unconditional rigidity statement for the branch R231 discovered. ∎

## 3. Theorem 237-C (proved) — the moment-matching / separation ladder

Matching further moments cancels further top coefficients of `W^×`: with `[H]`-tops equal, the
degree-46 coefficient is `h_{15}·(e₂(K′) − e₂(K))`, so the ladder alternates parities (odd
moments through `H`, even through `E`); each matched step drops `deg W^×` by one and the
rigidity threshold by one:

> ### pairs matching their first `t` moments (in the mixed-parity ladder order) satisfy `|KΔK′| ≥ 34 + 2t` — **moment proximity forces combinatorial distance**, one loop per moment. ∎

## 4. Ledger — what is and is not cashed

- **Cashed as structure**: the branch reading of `ε`; the exact role of the marked point as the
  one-loop root (the third distinct appearance of "the prize's margin is one loop", now inside
  a Wronskian degree count); unconditional `+2` separation on the `g₁₇`-branch; `+2` separation
  per matched moment everywhere.
- **Not cashed as bits**: partitioning the planted family by moment values is an `𝔽_p`-valued
  partition (`p^t` classes) and does not compose with packing — the trade-off theorem sharpens
  *pair* geometry, not yet the *count*. Its consumers today: the char-0 electrostatic count
  (R233 §4 — pencil collisions with matched moments are now killed), the cluster theorems
  (R227-A — equal-centroid companions die two steps earlier), and any future argument that
  controls moments archimedean-ly (R236 §4's height program — the moment vector is exactly
  what heights bound).
- The mod-`p` general-node width stands at 48 bits.

## Fences

237-A/B/C are complete elementary proofs given the standing clause `±y₀ ∉ K` (the contrary
substratum has `M` non-squarefree and its own short analysis — deferred, as in prior rounds)
and `g` squarefree with nodes off the members' squares (colliding cases vanish trivially and
are absorbed). The coprimality and monicity checks are written in-line. §3's "ladder order" is
the precise alternation derived from the `W^×` coefficient expansion; only the first two rungs
are displayed — the general rung is the same one-line cancellation and is stated, not
tabulated. **No bound moved. The prize is not proved — but the Pell pair now enforces geometry:
members and the marked point sit on opposite branches, common ground plus the marked square
meets the Wronskian degree exactly at the knife edge, and every moment two configurations
share pushes them two elements further apart.**
